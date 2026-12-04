# mlx-community/Qwen4-35B-A3B-6bit-text

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La variante aquí descrita, `mlx-community/Qwen4-35B-A3B-6bit-text`, es una conversión comunitaria al formato MLX (Apple Silicon) realizada por mlx-community a partir de los pesos originales en bf16. La conversión es exclusivamente de texto: se han eliminado el codificador de visión y la cabeza MTP (multi-token prediction) presentes en el modelo original.

El modelo emplea una arquitectura MoE con 55.518.000.128 parámetros totales según los safetensors del repositorio, aunque la nomenclatura "35B-A3B" del nombre sugiere del orden de 35 mil millones de parámetros y unos 3 mil millones activos por token; esta discrepancia no queda aclarada en la información disponible. El repositorio ocupa 45,1 GB tras cuantizar los pesos bf16 a 6 bits afines con tamaño de grupo 64 (aproximadamente 6,5 bits por peso), manteniendo el router en bf16.

Su relevancia radica en que permite ejecutar un MoE de gran tamaño en hardware Apple Silicon mediante MLX, con un consumo de memoria pico de unos 45 GB en una prueba corta de generación sobre un M3 Ultra. Está publicado bajo licencia Apache 2.0 y soporta un modo de razonamiento configurable (por defecto en nivel alto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, según tag `qwen4_moe` |
| Parametros totales | 55.518.000.128 (safetensors); nomenclatura del nombre sugiere ~35B |
| Parametros activos | ~3B según el sufijo "A3B" del nombre (no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, group size 64 (~6,5 bits por peso); router en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts (tag `qwen4_moe`) del que esta ficha solo cubre la conversión MLX. La model card de la conversión no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de `Qwen/Qwen4-35B-A3B`, no incluida en la información proporcionada.

La innovación técnica documentada en esta conversión es el proceso de cuantización: los pesos bf16 se transforman a 6 bits afines con tamaño de grupo 64, dejando el router en bf16 para preservar la precisión del enrutamiento entre expertos. El tokenizador es el estándar de Hugging Face con la plantilla de chat Jinja tomada de `tokenizer-compat` del repositorio original, por lo que no requiere `trust_remote_code`. La conversión se realizó con mlx-lm (PR #2140) y se probó con MLX 0.32.5. El modelo original incluye un codificador de visión y una cabeza MTP que no están presentes en esta variante.

## Capacidades

- Generación de texto conversacional en formato chat mediante la plantilla Jinja incluida.
- Modo de razonamiento configurable: por defecto en nivel alto, ajustable a "low" o desactivable mediante `enable_thinking: false` en la configuración de plantilla de chat.
- Ejecución nativa en Apple Silicon a través de MLX y mlx-lm.
- Capacidades multimodales (visión): no disponibles en esta conversión, que es solo texto.
- Multi-token prediction (MTP): no disponible en esta conversión.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en un M3 Ultra con un pico de memoria de unos 45 GB, lo que permite ejecutar un MoE de gran tamaño sin GPU dedicada ni servicios en la nube.
- Prototipado de asistentes conversacionales: la plantilla de chat Jinja y el modo de razonamiento configurable permiten alternar entre respuestas rápidas (reasoning low o desactivado) y respuestas más elaboradas durante el desarrollo.
- Experimentación con cuantización MoE: sirve como referencia para estudiar el impacto de cuantizar expertos a 6 bits manteniendo el router en bf16 sobre la calidad de generación.
- Evaluación de modelos Qwen4 en entornos sin CUDA: equipos de investigación con estaciones de trabajo Mac pueden evaluar el modelo base sin depender de infraestructura NVIDIA.
- Generación de texto por lotes en local: con `mlx_lm.generate` se pueden lanzar pipelines de generación sobre prompts fijos para tareas de anotación o síntesis.
- Base para ajuste fino con MLX: al estar en formato MLX y licencia Apache 2.0, puede servir de punto de partida para adaptaciones con herramientas del ecosistema mlx-lm, siempre que el ajuste se haga sobre la variante cuantizada o se parta del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una prueba corta de generación con un pico de memoria de aproximadamente 45 GB en un M3 Ultra; no se indican latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 45 GB en pico durante generación (dato reportado en M3 Ultra con esta cuantización de 6 bits).
- GPU recomendadas: no hay datos para GPU NVIDIA; el formato MLX está orientado a Apple Silicon.
- Cabe en consumer GPU: no disponible para GPUs de consumo; en Apple Silicon requiere configuraciones de memoria unificada alta (M3 Ultra con 96 GB o más, según el pico reportado).
- Opciones de despliegue: mlx-lm (rama del PR #2140) con MLX 0.32.5; vLLM, llama.cpp, Ollama y TGI no están indicados en la información disponible para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-6bit-text | 55.518.000.128 totales (~3B activos según nombre) | no disponible | Apache 2.0 | MLX safetensors 6-bit | Solo texto; sin vision ni MTP |
| Qwen/Qwen4-35B-A3B (original) | mismo modelo base | no disponible | Apache 2.0 | safetensors bf16 | Incluye vision y MTP |
| Otras conversiones mlx-community del mismo base | no disponible | no disponible | Apache 2.0 | MLX | No se dispone de datos de otras variantes |

No se dispone de información sobre modelos alternativos de otros fabricantes con los que comparar rendimiento, contexto o latencia.

## Limitaciones y advertencias

- Esta conversión es solo texto: no incluye el codificador de visión ni la cabeza MTP del modelo original, por lo que no puede realizar tareas multimodales ni multi-token prediction.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-04); no hay evidencia de validación comunitaria amplia.
- Requiere una rama específica de mlx-lm (PR #2140) y MLX 0.32.5; la compatibilidad con versiones posteriores no está garantizada.
- El consumo de memoria pico de 45 GB limita su uso a equipos Apple con memoria unificada alta; no es viable en portátiles con 16 o 32 GB.
- La cuantización a 6 bits puede degradar la calidad respecto a los pesos bf16 originales; no se documentan evaluaciones comparativas.
- La discrepancia entre el nombre "35B" y los 55.518.000.128 parámetros de los safetensors no se explica en la model card; conviene verificar la configuración del modelo original antes de asumir el número de parámetros activos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse sobre el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben confirmarse en su model card original.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit-text
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de mlx-lm usado para la conversión: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
