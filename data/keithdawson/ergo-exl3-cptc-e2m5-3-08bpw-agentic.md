# keithdawson/Ergo-EXL3-CPTC-E2M5-3.08bpw-Agentic

## Resumen

Ergo-EXL3-CPTC-E2M5-3.08bpw-Agentic es una cuantizacion de 3,08 bits por peso (bpw) del modelo Ergo de Amazon (checkpoint base `Amazon-FMR/Ergo-bf16`), publicada por el usuario keithdawson como parte de un estudio comparativo de cuantizacion EXL3 en el que se evaluan distintas asignaciones de bits por experto. El modelo base es un MoE de gran escala (el estudio menciona 1,1 T de parametros) al que se aplica un codebook trellis CPTC con tablas LUT gaussianas E2M5 de 6 bits y longitud 16 (`cptc-e2m5-q6-l16`, arXiv:2611.22019), manteniendo el layout de tiles 16x16 de EXL3, el empaquetado trellis en int16 y la transformada Hadamard H128.

La variante "Arm B" de la ola 7 sustituye el codebook estandar `mul1` por CPTC E2M5 en todas las tasas, conservando las mismas anchuras por experto que la variante `mul1` de 3,08bpw (Arm A): 6 bits en tensores densos, de atencion y expertos compartidos, BF16 en `lm_head` y F32 en embeddings, con una asignacion dirigida a dominios (50% agente/SWE, 32% sistemas/hardware/ingenieria inversa, 15% STEM, 3% a 8 idiomas protegidos). El checkpoint ocupa aproximadamente 409,70 GiB en disco.

Su relevancia es doble: por un lado, demuestra que es posible comprimir un MoE de escala masiva hasta ~3 bpw con perdida muy baja frente al profesor BF16 en el panel `v3/dev` (KL de 0,011030 y 2,55% de desacuerdo top-1 en todos los tokens de asistente); por otro, documenta una degradacion concreta en los tensores K=6 densos y en el rendimiento multilingue, lo que lo convierte en una referencia tecnica util para quien disene pipelines de cuantizacion de MoE. Advertencia importante: solo incluye pesos, sin nucleos de inferencia, y no es compatible con kernels EXL3 `mul1` ni con CPTC E2M1 de Eidonix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en transformer; cuantizacion trellis EXL3 con codebook CPTC |
| Parametros totales | No disponible en la informacion (el estudio menciona "Ergo 1.1T" en losgraficos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el panel de evaluacion incluye posiciones 8–16K) |
| Tipos de cuantizacion | 3,08 bpw CPTC-trellis: 3,0405 bpw en expertos enrutados, 6 bits en tensores densos/atencion/expertos compartidos, BF16 en `lm_head`, F32 en embeddings; codebook `cptc-e2m5-q6-l16` (L=16, Q=6, K=2,3,4,6) |
| Idiomas soportados | No disponible de forma oficial; la evaluacion cubre 8 idiomas protegidos (de, ru, zh, fa, ja, fr, ar, ko) y 18 idiomas de contraste |
| Licencia | amazon-ergo-open-weights (etiquetada como "other" en Hugging Face) |
| Formato de pesos | EXL3 trellis empaquetado en int16 con layout de tiles 16x16; sin safetensors ni GGUF estandar indicados |

## Arquitectura y entrenamiento

El modelo base es un MoE de Amazon (familia Ergo) del que no se detallan en la informacion disponible ni el numero exacto de parametros, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: se parte del checkpoint BF16 `Amazon-FMR/Ergo-bf16` (2,2 TB) y se cuantiza en trozos de 2 capas con activaciones F32 mapeadas en disco (2 x 20 GiB), sobre una unica RTX 4090 (24 GiB de VRAM y 47 GiB de RAM), durante unas 19 horas y con 654k tokens y `plain_rows=65,536`.

La innovacion tecnica principal es el codebook CPTC `cptc-e2m5-q6-l16`: tablas LUT gaussianas E2M5 de 6 bits con 127 entradas espejadas y parametro K variable (2, 3, 4 y 6). Se preserva el framing y layout exactos de EXL3 (tiles 16x16 para tensor cores, empaquetado trellis int16, transformada Hadamard H128 con la formulacion `W = diag(suh) H128 W~ H128 diag(svh)`), sustituyendo unicamente la LUT `state → value`, que sigue la recurrencia `s_t = ((s_{t-1} << K) | c_t) & 0xFFFF`. La asignacion de bits por experto es identica a la variante Arm A: 90 dominios objetivo con reparto 50% agente/SWE, 32% sistemas/hardware/ingenieria inversa, 15% STEM y 3% para 8 idiomas protegidos, con 0% en 18 idiomas y 34 materias de contraste.

## Capacidades

- Generacion de texto y razonamiento multi-paso (la evaluacion incluye un slice especifico de "Reasoning" con 7 familias y 11.769 tokens).
- Uso de herramientas y llamadas a funciones (slice "Tool calls" con 10 familias y 18.715 tokens; desacuerdo top-1 del 0,4702%).
- Flujos agente y tareas de ingenieria de software (slice "Agentic target" con 10 familias y 38.668 tokens).
- Contexto largo: el panel evalua posiciones 8–16K con un desacuerdo top-1 del 1,5814%.
- Multilingue parcial: cobertura de 8 idiomas protegidos (de, ru, zh, fa, ja, fr, ar, ko), con calidad medida en un slice multilingue de 19 familias y 5.481 tokens.
- Capacidades STEM y de ingenieria inversa por la asignacion dirigida de bits por experto (no se detallan tareas concretas mas alla de la categorizacion).
- No se documentan capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Agentes autonomos y orquestacion de herramientas: el slice "Tool calls" obtiene un desacuerdo top-1 del 0,4702% frente al profesor BF16 y el modelo soporta llamadas a funciones, por lo que es adecuado para agentes que encadenan APIs y acciones estructuradas en produccion.
- Ingenieria de software asistida: al estar el 50% de la asignacion de bits dirigida a dominios agente/SWE, el checkpoint conserva mejor las capacidades de generacion y edicion de codigo que una cuantizacion uniforme de 3 bpw.
- Razonamiento en contexto largo (8–16K tokens): con un KL de 0,004447 en posiciones 8–16K, puede usarse para tareas de analisis documental y resumen de repositorios que requieran ventanas largas.
- Despliegue en hardware limitado o entornos on-premise: al ocupar ~409,70 GiB en disco y requerir el codebook CPTC en lugar de un BF16 completo (2,2 TB), permite servir un MoE de gran escala en clusters modestos de GPUs de 24–80 GiB con kernels CPTC personalizados.
- Pipelines de evaluacion y comparacion de cuantizacion: sirve como referencia reproducible (codigo y kernels en el repositorio wave7) para medir el impacto de cambiar el codebook en modelos MoE.
- Investigacion sobre asignacion de bits por experto: los datos del panel `v3/dev` permiten estudiar el compromiso entre error de proxy por tasa (K=2/3/4 mejoran con CPTC; K=6 empeora) y calidad final.
- Atencion multilingue en los 8 idiomas protegidos: aunque con un KL más alto que la variante `mul1`, el checkpoint mantiene cobertura para conversaciones en de, ru, zh, fa, ja, fr, ar y ko; deberia usarse con cautela y validacion propia.

## Benchmarks y rendimiento

Resultados del panel `v3/dev` no sellado (89 familias, 66.306 tokens de asistente) frente al profesor BF16 `Amazon-FMR/Ergo-bf16`, con 30.000 remuestreos bootstrap. Formato: KL / desacuerdo top-1 (menor es mejor). No se han ejecutado conjuntos sellados.

| Slice | Familias | Tokens | Arm B (este repo, CPTC-E2M5) | Arm A (`mul1`) | Arm C (Hawk-Match) | Hawk 3.08v2 |
|---|---:|---:|---:|---:|---:|---:|
| Todos los tokens de asistente | 89 | 66.306 | 0,011030 / 0,025458 | 0,010709 / 0,026272 | 0,011595 / 0,027268 | 0,010867 / 0,026257 |
| Ingles (91,7%) | 70 | 60.825 | 0,007514 / 0,021340 | 0,007596 / 0,022145 | 0,008228 / 0,023198 | 0,007621 / 0,021899 |
| Objetivo agente | 10 | 38.668 | 0,004643 / 0,015439 | 0,004598 / 0,016215 | 0,005087 / 0,017353 | 0,004856 / 0,016241 |
| Llamadas a herramientas | 10 | 18.715 | 0,002711 / 0,004702 | 0,002529 / 0,005236 | 0,002889 / 0,004969 | 0,002883 / 0,005664 |
| Razonamiento | 7 | 11.769 | 0,006882 / 0,025151 | 0,007132 / 0,026850 | 0,007761 / 0,030249 | 0,007086 / 0,027190 |
| Posiciones 8–16K | 7 | 14.671 | 0,004447 / 0,015814 | 0,004169 / 0,016222 | 0,004810 / 0,016836 | 0,004772 / 0,015677 |
| Multilingue (8,3%) | 19 | 5.481 | 0,050041 / 0,071155 | 0,045255 / 0,072067 | 0,048964 / 0,072432 | 0,046890 / 0,074621 |

Hallazgos principales del informe: CPTC reduce el error de proxy en expertos enrutados en un 97,5% de los casos (mediana -2,7%), pero empeora en los 256 tensores densos/atencion/compartidos K=6 (253 de 256, mediana +6,47% de error de proxy), lo que provoca un aumento del 10,58% en KL multilingue (0,050041 frente a 0,045255). No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~409,70 GiB de pesos en disco a 3,08 bpw; en inferencia hay que anadir la cache KV, no cuantificada.
- GPU recomendadas: no hay, en la informacion disponible, recomendaciones oficiales; el propio build se realizo en una RTX 4090 de 24 GiB (con 47 GiB de RAM y mapeo en disco), por lo que un despliegue completo exigiria configuraciones multi-GPU de 40–80 GiB (A100, H100 o similares).
- ¿Cabe en GPU de consumo? No cabe completo en una GPU de consumo; solo cabria mediante particionado multi-GPU o descarga desde disco, con costes de latencia altos.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI no son compatibles de forma directa, ya que el checkpoint no incluye nucleos de servicio y requiere kernels CPTC-E2M5-Q6-L16 especificos (el autor indica que hay que construir un nucleo o descompresor a partir de `codec.json` y el repositorio wave7).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL v3/dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-CPTC-E2M5-3.08bpw (este repo) | MoE ~1,1T (no confirmado) | No disponible | 0,011030 / 0,025458 | amazon-ergo-open-weights | Pesos en HF, sin nucleos de servicio |
| Ergo-EXL3-3.08bpw-Agentic (`mul1`, Arm A) | Igual al base | No disponible | 0,010709 / 0,026272 | amazon-ergo-open-weights | Pesos en HF, nucleos `mul1` estandar |
| Hawk-Match (Arm C) | No disponible | No disponible | 0,011595 / 0,027268 | No disponible | No disponible |
| Hawk 3.08v2 | No disponible | No disponible | 0,010867 / 0,026257 | No disponible | No disponible |

Los cuatro modelos comparados corresponden a la misma asignacion de bits de 3,08 bpw pero distinto codebook; el detalle del proceso de Hawk no se encuentra en la informacion disponible.

## Limitaciones y advertencias

- Solo pesos: no incluye nucleos de inferencia y no es compatible con kernels EXL3 `mul1` ni con CPTC E2M1 de Eidonix; requiere kernels o descompresores construidos a partir de `codec.json`.
- El codebook CPTC E2M5 Q6 L16 tiene peor comportamiento en los tensores densos y de atencion a K=6 (empeora en el 98,8% de esos 256 tensores), lo que penaliza especialmente la calidad multilingue (+10,58% de KL).
- El informe recomienda construir variantes futuras manteniendo `mul1` en K=6, de modo que este checkpoint no es la configuracion optima para produccion.
- No se han ejecutado conjuntos de evaluacion sellados; los datos son de un panel de desarrollo no sellado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion mide KL y desacuerdo frente al profesor, no la veracidad.
- Licencia `amazon-ergo-open-weights` con condiciones no detalladas en la informacion disponible: debe revisarse `LICENSE.md` antes de uso comercial.
- El repositorio Hugging Face muestra 0.0 GB y 0 descargas, lo que sugiere que los ficheros pueden no estar subidos o ser inaccesibles en el momento de la consulta.
- Rendimiento multilingue limitado a 8 idiomas protegidos y 0% de asignacion en 18 idiomas de contraste; los 8 idiomas protegidos no son la totalidad de los casos de uso posibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keithdawson/Ergo-EXL3-CPTC-E2M5-3.08bpw-Agentic
- Variante `mul1` (Arm A): https://huggingface.co/keithdawson/Ergo-EXL3-3.08bpw-Agentic
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Atlas interactivo de expertos/capas: https://keithdawson.github.io/ergo-tiered-exl3-study/
- Codigo, kernels CUDA y resultados (wave7): https://github.com/keithdawson/ergo-tiered-exl3-study/tree/main/wave7
- Informe completo de la ola 7: https://github.com/keithdawson/ergo-tiered-exl3-study/blob/main/docs/WAVE7_RESULTS.md
- Paper CPTC: arXiv:2611.22019
- Repositorio de tablas LUT gaussianas E2M5: ModelCloud/GPTQModel
