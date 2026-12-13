# esatapedico/ScarletKc-2.0-NVFP4-GGUF

## Resumen

ScarletKc-2.0-NVFP4-GGUF es una familia de nueve cuantizaciones GGUF del modelo denso ScarletKc-2.0, publicado por el usuario esatapedico a partir del modelo base de ScarletKc. El modelo subyacente es un transformer denso de 27 320 698 304 parámetros (aproximadamente 27B) que combina capas Gated DeltaNet con Gated Attention, incorpora una torre de visión nativa y lleva embebida una cabeza MTP (*multi-token prediction*) para decodificación especulativa. La relevancia de esta publicación no está en el modelo en sí, sino en el trabajo de conversión numérica: nueve niveles de cuantización que comparten un mismo backbone NVFP4 de 448 tensores y que difieren únicamente en la precisión de la cabeza LM, el *token embedding* y la cabeza MTP.

El formato NVFP4 (FP4 con escala por bloque) está orientado a las GPU Blackwell con capacidad de cómputo sm_120, de modo que estos ficheros están pensados para servirse con llama.cpp sobre hardware de esa generación. Cada uno de los nueve GGUF conserva la cabeza MTP, lo que permite activar decodificación especulativa sin necesidad de un modelo *drafter* separado, simplemente pasando `--spec-type draft-mtp` al servidor.

El rango de tamaños va de 14,73 GB (STARVED) a 19,69 GB (VERY-HIGH), con lo que toda la familia cabe en una GPU de consumo de 16 GB si se elige el nivel adecuado. La licencia es Apache 2.0 y el modelo declara soporte de inglés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet + Gated Attention, con torre de visión nativa y cabeza MTP embebida |
| Parametros totales | 27 320 698 304 (≈27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en el backbone (448 tensores) + mezcla por tensor: Q2_K, Q3_K, Q4_K, Q5_0, Q6_K, Q8_0, IQ4_XS y BF16 según el nivel; 48 vectores `ssm_alpha` en F32 |
| Idiomas soportados | Inglés y multilingüe (sin lista cerrada de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (nueve ficheros) + `mmproj` para la torre de visión |

## Arquitectura y entrenamiento

El modelo base ScarletKc-2.0 es un transformer denso de unos 27B parámetros que alterna capas de Gated DeltaNet (un mecanismo de estado recurrente con compuertas, orientado a secuencias largas con coste lineal) con capas de Gated Attention convencional. Incorpora además una torre de visión nativa, lo que lo convierte en un modelo multimodal de entrada de imagen, y una cabeza MTP de predicción multi-token (`qwen35.nextn_predict_layers=1`, `qwen35.block_count=65`) que actúa como *drafter* interno para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO: la model card de esta publicación se centra exclusivamente en el proceso de cuantización. Lo que sí está documentado es el pipeline de conversión: se parte de ficheros de *override* (`overrides-<tier>.txt`) con 1122 entradas cada uno, de las cuales 496 quedan fijadas a `nvfp4`; el resultado son 448 tensores NVFP4 más 48 vectores F32 `ssm_alpha`, siguiendo la convención de `llama-quantize`. La atención llega ya pre-cuantizada en NVFP4 y no se recuantiza, razón por la que no existe un nivel HIGHEST. Cada nivel se verificó tensor a tensor contra el nivel MID-HIGH (el passthrough ORIG se mantiene en 256/256).

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento (etiquetas think) que termina correctamente según las pruebas de humo del autor.
- Razonamiento y matemáticas: los *gates* de MMLU (78,40 %–81,94 %) y GSM8K (90,00 %–92,00 %) confirman competencia sólida en ambas áreas.
- Comprensión de imágenes mediante la torre de visión nativa, servida con el fichero `mmproj` adjunto.
- Decodificación especulativa integrada: la cabeza MTP está presente en los nueve ficheros, de modo que se activa con `--spec-type draft-mtp` sin drafter externo.
- Soporte multilingüe declarado, aunque sin desglose por idioma.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso como modelo de texto en pipelines estándar de Hugging Face.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional autoalojado en una GPU de 16 GB: eligiendo BUDGET o VERY-LOW (13,83 GiB de VRAM), un solo usuario puede servir un modelo de 27B con decodificación especulativa activa, algo impensable con los pesos en BF16.
- Razonamiento matemático en producción: con GSM8K por encima del 90 % en todos los niveles, el modelo es apto para resolución de problemas aritméticos y verificación de cálculos en pipelines internos, usando MEDIUM o MID-HIGH si se prioriza calidad sobre huella de memoria.
- Procesamiento de documentos con imágenes: la torre de visión más el fichero `mmproj` permiten extraer información de capturas, formularios o diagramas y continuar la conversación en texto, todo dentro del mismo modelo.
- Evaluación comparativa de cuantizaciones: los nueve niveles con métricas de perplejidad, `pp512` y `tg128` publicadas permiten a un equipo medir el compromiso precisión/velocidad en su propio hardware antes de fijar un nivel para producción.
- Despliegue en clúster Blackwell con llama.cpp: los ficheros NVFP4 aprovechan el cómputo FP4 de sm_120, y el nivel VERY-HIGH (BF16 en cabeza LM, embedding y MTP) sirve como referencia de máxima fidelidad cuando la VRAM no es limitante.
- Chat multilingüe de bajo coste: con licencia Apache 2.0 y pesos GGUF, se puede integrar en productos comerciales sin obligaciones de atribución adicionales más allá de las de la licencia.
- Investigación en decodificación especulativa: al conservar la cabeza MTP en los nueve ficheros, sirve como banco de pruebas para medir el impacto del *drafting* interno en el throughput real (`tg128` entre 28,11 y 32,73 tokens/s según nivel).

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización (no del modelo base):

| Nivel | Tamano | Perplejidad | VRAM | pp512 (tok/s) | tg128 (tok/s) | MMLU | GSM8K |
|---|---|---|---|---|---|---|---|
| VERY-LOW | 14,86 GB | 3,8039 ± 0,09155 | 13,83 GiB | 2467,35 ± 24,84 | 32,39 ± 0,19 | 79,98 % (814/1000) | 91,50 % (200/200) |
| COMPACT-LOW | 15,16 GB | 3,7894 ± 0,09109 | 14,11 GiB | 2471,50 ± 29,25 | 32,04 ± 0,19 | 80,65 % (775/1000) | 90,00 % (200/200) |
| LOW | 15,53 GB | 3,7664 ± 0,09079 | 14,46 GiB | 2451,41 ± 27,79 | 31,70 ± 0,11 | 79,87 % (745/1000) | 90,00 % (200/200) |
| MEDIUM | 16,38 GB | 3,7351 ± 0,08920 | 15,24 GiB | 2443,64 ± 26,61 | 30,58 ± 0,19 | 78,56 % (751/1000) | 91,50 % (200/200) |
| MID-HIGH | 16,91 GB | 3,7686 ± 0,09051 | 15,74 GiB | 2461,06 ± 26,39 | 30,50 ± 0,20 | 81,94 % (753/1000) | 92,00 % (200/200) |
| HIGH | 17,57 GB | 3,7351 ± 0,08920 | 16,35 GiB | 2403,77 ± 26,13 | 28,11 ± 0,06 | 78,40 % (750/1000) | 92,00 % (200/200) |
| VERY-HIGH | 19,69 GB | 3,7522 ± 0,09004 | 18,33 GiB | 2352,72 ± 144,63 | 28,14 ± 0,08 | 80,71 % (762/1000) | 91,00 % (200/200) |
| BUDGET | 14,86 GB | 3,8039 ± 0,09155 | 13,83 GiB | 2465,86 ± 20,89 | 32,36 ± 0,12 | 79,98 % (814/1000) | 90,00 % (200/200) |
| STARVED | 14,73 GB | 3,9274 ± 0,09509 | 13,71 GiB | 2470,68 ± 29,65 | 32,73 ± 0,19 | 80,43 % (787/1000) | 90,00 % (200/200) |

No se han publicado resultados del modelo base frente a otros modelos en la información disponible; las cifras anteriores corresponden a la evaluación de cada cuantización con el arnés del autor.

## Requisitos de hardware

- VRAM estimada: entre 13,71 GiB (STARVED) y 18,33 GiB (VERY-HIGH) según el nivel, más el espacio del contexto KV-cache.
- GPU objetivo: Blackwell con capacidad de cómputo sm_120, ya que el backbone está en NVFP4 y requiere ese soporte de cómputo FP4.
- GPU de consumo: sí, los niveles BUDGET, VERY-LOW y STARVED caben en tarjetas de 16 GB; MEDIUM y MID-HIGH quedan justos en 16 GB y holgados en 24 GB; VERY-HIGH requiere 24 GB o más.
- Despliegue: llama.cpp (librería declarada), con `--spec-type draft-mtp` para activar la cabeza MTP; el fichero `mmproj` es necesario para las capacidades de visión.
- Throughput publicado: `pp512` entre 2352,72 y 2471,50 tokens/s; `tg128` entre 28,11 y 32,73 tokens/s, medidos en el hardware del autor (no especificado).
- vLLM, TGI y Ollama no están confirmados en la información disponible; el formato NVFP4 y la dependencia de sm_120 limitan las alternativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ScarletKc-2.0-NVFP4-GGUF | ≈27B | No disponible | GGUF NVFP4 | Apache 2.0 | Cuantización de terceros; requiere Blackwell sm_120 |
| ScarletKc/ScarletKc-2.0 (base) | ≈27B | No disponible | Safetensors | Apache 2.0 | Pesos originales; sin conversión NVFP4 |
| Alternativas de ≈27B en GGUF | No disponible | No disponible | GGUF | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se han proporcionado resultados de benchmarks del modelo base frente a alternativas de la misma categoría, por lo que no es posible establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- Dependencia de hardware: el backbone NVFP4 exige GPU Blackwell sm_120; en generaciones anteriores el modelo no podrá servirse con este formato.
- No existe nivel HIGHEST: la atención llega pre-cuantizada en NVFP4 y no se recuantiza, de modo que no hay una versión de máxima fidelidad más allá de VERY-HIGH.
- La perplejidad no es monótona con el tamaño: MEDIUM y HIGH empatan en 3,7351 y VERY-HIGH empeora ligeramente (3,7522) frente a ellos; la elección de nivel debe basarse en las métricas de la tarea, no solo en el tamaño del fichero.
- Los resultados de MMLU oscilan entre 78,40 % y 81,94 % sin una tendencia clara por nivel, con tamaños de muestra distintos (745–814 de 1000), lo que introduce ruido en la comparación.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos generativos de esta escala.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: solo se declara inglés y multilingüe sin lista cerrada; el rendimiento en castellano no está verificado.
- Tool calling y comportamiento agéntico: no confirmados, por lo que no deberían asumirse en producción sin validación previa.
- Licencia Apache 2.0 permite uso comercial, pero la cuantización es de un tercero (esatapedico) y no del autor original; conviene verificar la cadena de licencias del modelo base.
- El repositorio ocupa 292,3 GB en total por acumular los nueve ficheros y el `mmproj`; la descarga selectiva de un solo nivel es imprescindible en la práctica.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/esatapedico/ScarletKc-2.0-NVFP4-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-2.0
- Sitio del autor de la conversión: https://www.esatapedico.com
