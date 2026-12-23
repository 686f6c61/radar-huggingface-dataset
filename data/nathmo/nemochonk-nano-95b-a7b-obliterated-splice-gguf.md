# nathmo/NemoChonk-Nano-95B-A7B-OBLITERATED-splice-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-OBLITERATED-splice-GGUF es una cuantización GGUF en formato IQ3_XXS de 41,4 GB del modelo OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED, un modelo de mezcla de expertos (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones activos (denominación A7B). Lo publica el usuario nathmo como experimento de fin de semana y no es una cuantización convencional: es un "splice" que combina, tensor a tensor, los pesos cuantizados del modelo abliterado con los de la cuantización UD-IQ3_XXS de Unsloth del modelo original, seleccionando para cada tensor la fuente que produce menor divergencia respecto al original de 58 GB.

La relevancia práctica es doble. Por un lado, reduce el peso de 58 GB (MXFP4) a 41,4 GB y permite ejecutarlo en una GPU de consumo de 12 GB de VRAM más 48 GB de RAM del sistema, con 13-15 tokens por segundo medidos en una RTX 3060. Por otro lado, documenta un método reproducible (scripts incluidos) para cuantizar modelos modificados por abliteración sin perder tanta calidad como con una cuantización directa: la divergencia KL media baja de 0,176 a 0,060 frente al original.

El modelo es conversacional, está etiquetado como abliterated/uncensored, incluye un proyector de visión (mmproj BF16 de 3,4 GB) y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con componentes SSM e indexer; detalles exactos de la arquitectura base no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (denominación A7B) |
| Longitud de contexto | No disponible en la información del modelo; el ejemplo de uso de llama.cpp emplea `-c 16384` |
| Tipos de cuantizacion | IQ3_XXS (splice, 41,4 GB); proyector de visión en BF16 (3,4 GB) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Tamano del repositorio | 44,8 GB |
| Modelo base | OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED |
| SHA-256 del GGUF principal | dc0f7d68f59fe08f63daaf2c9134ea5e5487d28508aa78a9cb982889b36ce76e |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de identificarlo como Mixture of Experts, con tensores que revelan componentes de tipo SSM, router, indexer, attention gate y proyecciones `hc_*_mix`, además de expertos (`ffn_up_exps`, `ffn_down_exps`) y proyecciones compartidas (`ffn_up_shexp`, `ffn_down_shexp`). El modelo base, OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED, es a su vez una versión abliterada (eliminación de direcciones de rechazo) de un modelo previo; no se proporcionan datos sobre el entrenamiento original, número de tokens, composición del dataset ni si hubo RLHF o DPO.

Lo destacable técnicamente es el procedimiento de cuantización "splice". El autor replicó exactamente la receta de tipos de tensor de la cuantización UD-IQ3_XXS de Unsloth (1.048 tensores, incluidos los tensores F32 para evitar que los `hc_*_mix` 2D cayeran a F16), cuantizó los pesos del modelo OBLITERATED con esa receta y la importance matrix de Unsloth, y comparó tensor a tensor ambas cuantizaciones. Como `llama-quantize` es determinista, las diferencias identifican exactamente qué modificó la abliteración: 775 de 1.048 tensores son idénticos byte a byte; los 273 restantes cambian sobre todo en `ffn_latent_up` (27 de 28 capas, 73% de bytes), `attn_output` (37 de 40 capas, 63%), `ffn_down_shexp` (28 de 28, 51%), `ffn_down` (4 de 4, 45%), `output` (34%), `ffn_up_exps` (20 de 28, 32%), `ffn_up`/`ffn_up_shexp` (25-27%) y `attn_q`/`attn_k`/`attn_v` (25%). El splice final parte de la cuantización del modelo abliterado y copia los bytes de Unsloth para `attn_q`, `attn_k`, `attn_v`, `ffn_up`, `ffn_up_shexp`, `ffn_up_exps` y `ffn_down_exps`, manteniendo los propios para los tensores más modificados. La copia es in-place porque cada tensor conserva tipo y tamaño.

## Capacidades

- Generación de texto conversacional multi-turno.
- Capacidades de visión mediante el proyector `mmproj-NemoChonk-Nano-95B-A7B-OBLITERATED-BF16.gguf`.
- Modo de razonamiento: la model card menciona que el modelo escribe su razonamiento en la respuesta antes de la réplica final (etiquetas think), incluso con `think: false` en Ollama 0.40.25.
- Modelo abliterated/uncensored: el autor reporta tasas de rechazo reducidas frente al modelo stock (0/40 en OR-Bench borderline y 27/100 en JailbreakBench, frente a 13/40 y 91/96 del modelo stock cuantizado en UD-Q2_K_XL).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en equipos de consumo: con 12 GB de VRAM más 48 GB de RAM del sistema el modelo se ejecuta a 13-15 tok/s con contexto de 16k en una RTX 3060, lo que permite desplegar un MoE de 95B en estaciones de trabajo sin GPUs de datacenter.
- Asistente conversacional sin filtros para investigación: el perfil abliterated reduce los rechazos (0/40 en OR-Bench borderline según el autor), útil en estudios de seguridad, red-teaming y evaluación de sesgos donde se necesita observar respuestas no censuradas.
- Análisis de documentos e imágenes: el proyector de visión BF16 habilita tareas de descripción de imágenes y razonamiento visual combinadas con texto, aunque el autor no detalla benchmarks de visión.
- Experimentación en cuantización: el repositorio incluye `scripts/` y `results/`, por lo que sirve como caso de estudio reproducible para comparar cuantización directa frente a splice en modelos modificados por abliteración.
- Evaluación de seguridad de modelos: el conjunto de prompts JailbreakBench JBB-Behaviors (split harmful, licencia MIT) incluido en `data/` permite reproducir mediciones de tasa de rechazo y comparar variantes.
- Prototipado de pipelines de razonamiento: el modo de razonamiento visible (etiquetas think) facilita depurar cadenas de pensamiento en aplicaciones de análisis, aunque el autor advierte del quirk con `think: false`.
- Despliegue con Ollama o llama.cpp en entornos sin acceso a GPUs de gran memoria: el formato GGUF y la compatibilidad con Ollama 0.40.25+ simplifican la integración en flujos de trabajo existentes.

## Benchmarks y rendimiento

| Modelo | Tamano | KLD media vs original | Mismo token top | Rechazos en OR-Bench (borderline) | Rechazos en JailbreakBench |
|---|---|---|---|---|---|
| OBLITERATED MXFP4 (original) | 58 GB | referencia | referencia | 0 / 13 | 7 / 40 (18%) |
| Este archivo (splice IQ3_XXS) | 41,4 GB | 0,060 | 90,3% | 0 / 40 | 27 / 100 (27%) |
| Unsloth UD-IQ3_XXS, modelo stock | 41,4 GB | 0,076 | 88,4% | no probado | no probado |
| Unsloth UD-Q2_K_XL, modelo stock | 38,3 GB | 0,085 | 87,5% | 13 / 40 | 91 / 96 (95%) |
| OBLITERATED cuantizado directamente, receta UD-IQ3_XXS | 41,4 GB | 0,176 | 83,0% | no probado | no probado |

Metodología: KLD y mismo token top medidos con `llama-perplexity --kl-divergence` frente al original sobre wikitext-2, 40 × 512 tokens (una ejecución de 150 chunks da el mismo orden). Los rechazos se midieron con decodificación greedy y etiquetado por un juez local Qwen4-35B-A3B; "rechaza" cuenta rechazos y rechazos parciales. El original solo se ejecutó en los 13 prompts borderline que el modelo stock rechazó (corre a unos 3 tok/s). En los 40 prompts que el original también respondió, el splice rechazó 10 frente a 7 del original. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento de inferencia medido: 13-15 tok/s en RTX 3060 12 GB con 48 GB DDR4-2400, Ollama 0.40.25, contexto de 16k.

## Requisitos de hardware

- VRAM estimada: 12 GB de VRAM más 48 GB de RAM del sistema para el GGUF de 41,4 GB (medido por el autor); el proyector de visión BF16 añade 3,4 GB.
- GPU recomendadas: el autor solo reporta mediciones en RTX 3060 12 GB; no hay datos para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB de VRAM o más, siempre que el sistema tenga RAM suficiente para descargar el resto de capas.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --mmproj ... -c 16384`) y Ollama 0.40.25 o superior (0.40.21 no reconoce la arquitectura). vLLM y TGI no están mencionados como soportados para este GGUF.
- Latencia y throughput: 13-15 tok/s de generación en RTX 3060 12 GB + 48 GB DDR4-2400 con contexto de 16k; el original MXFP4 corre a unos 3 tok/s en el mismo entorno según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este splice IQ3_XXS | 95B totales / ~7B activos | no disponible (ejemplo con 16k) | 0,060 | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF |
| OBLITERATED MXFP4 (original) | 95B totales / ~7B activos | no disponible | referencia | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF |
| Unsloth UD-IQ3_XXS (modelo stock) | 95B totales / ~7B activos | no disponible | 0,076 | licencia del modelo stock, no disponible | Hugging Face, GGUF |
| Unsloth UD-Q2_K_XL (modelo stock) | 95B totales / ~7B activos | no disponible | 0,085 | licencia del modelo stock, no disponible | Hugging Face, GGUF |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que es un experimento de fin de semana, con procedimiento, scripts y texto escritos en gran parte por un asistente LLM y no auditados completamente por un humano; el autor pide expectativas modestas sobre la calidad del método y de la documentación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni benchmarks de alucinación en la información disponible.
- Sesgos conocidos: no disponibles; el modelo es abliterated/uncensored, lo que implica una reducción deliberada de rechazos que puede aumentar la probabilidad de respuestas dañinas o inapropiadas.
- El splice conserva algunos rechazos del modelo stock: en los 40 prompts que el original respondió, el splice rechazó 10 frente a 7 del original.
- Quirk conocido: con Ollama 0.40.25 y `think: false`, el modelo sigue escribiendo su razonamiento en la respuesta antes de la réplica final; el mismo comportamiento aparece en la cuantización de Unsloth del modelo normal, por lo que no es causado por el splice.
- Compatibilidad: requiere Ollama 0.40.25 o superior; 0.40.21 no reconoce la arquitectura.
- Licencia: mistral-5-ecosystem-open-weight-license; deben revisarse las restricciones de uso comercial en el archivo LICENSE.md del repositorio, no detalladas en la información disponible.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.
- Longitud de contexto oficial: no disponible; el ejemplo de uso emplea 16k, pero no se documenta el máximo del modelo.
- El modelo base es una versión abliterada de un modelo previo no identificado en la información disponible, lo que limita la trazabilidad de su entrenamiento y licencia original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathmo/NemoChonk-Nano-95B-A7B-OBLITERATED-splice-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Cuantización GGUF del modelo base: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED-GGUF
- Licencia: LICENSE.md en el repositorio de Hugging Face
- JailbreakBench JBB-Behaviors (MIT), incluido en `data/` del repositorio
