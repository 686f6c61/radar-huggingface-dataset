# JJchih/Swift-Qwen4-35B-A3B-zhTW-oQ8e

## Resumen

Swift-Qwen4-35B-A3B-zhTW-oQ8e es una cuantización de precisión mixta en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva del Qwen/Qwen4-35B-A3B de Alibaba. El autor, JJchih, publica esta variante orientada a ejecución local en hardware Apple Silicon, con pesos cuantizados mediante la herramienta oMLX 0.8.6rc1 en el esquema denominado oQ8e. El modelo conserva la arquitectura MoE multimodal de Qwen4 y añade ajustes de inferencia para favorecer la salida en chino tradicional de Taiwán.

El problema que aborda es doble: por un lado, reducir el coste de memoria de un modelo de aproximadamente 56.800 millones de parámetros totales (con 35B en la denominación comercial y 3B de parámetros activos por token, según el esquema MoE de Qwen4) para que pueda ejecutarse en equipos con memoria unificada; por otro, ofrecer una capa de control de idioma mediante plantilla de chat y supresión de tokens. Es relevante porque demuestra un flujo de cuantización reproducible con cobertura de expertos verificada y porque integra instrucciones de estilo regional sin reentrenar los pesos.

La ficha debe leerse con cautela: el autor declara explícitamente que no se han ejecutado pruebas de generación, benchmarks ni pruebas de contexto largo sobre esta versión, y que el control de chino tradicional es una configuración de inferencia, no un ajuste fino. La licencia es Apache-2.0 y el repositorio ocupa 62,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE), con pesos MTP conservados |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (según la denominación A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (MLX affine de precisión mixta, `oq_level=8`, `enhanced=true`, group size 64, tensores no cuantizados en BF16) |
| Idiomas soportados | no disponible (orientado a chino tradicional de Taiwán mediante configuración de inferencia) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (13 shards, 62.053.903.613 bytes), librería MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de Qwen4, con torre de visión y pesos de predicción multi-token (MTP) que esta cuantización conserva explícitamente. No se ha aplicado la variante `text_only`, por lo que las capacidades image-text-to-text del modelo original permanecen disponibles. El repositorio contiene 3.260 tensores en el índice, de los cuales 76 corresponden a MTP.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La contribución técnica de esta ficha es la cuantización: se empleó oMLX 0.8.6rc1 con `quantize_oq_streaming`, calibración sobre `oqe_code_multilingual` con 1.024 muestras procesadas y 785 ítems de calibración, y una cobertura de expertos de 31.476 de 31.488 activaciones (12 expertos no activados). Los tensores sensibles reciben mayor número de bits, de modo que no todos los pesos son de 8 bits. Los tensores PLE y N-gram de Qwen4 se procesaron con la política por defecto del cuantizador, sin preservar precisión original.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4 (etiquetas think presentes en el ecosistema del modelo, según los tags de razonamiento).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con pesos de visión conservados.
- Predicción multi-token (MTP) disponible por la conservación de esos pesos.
- Salida orientada a chino tradicional de Taiwán mediante plantilla de chat y supresión de 27.618 tokens en `generation_config.json`.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta versión.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible para esta versión.
- Capacidades multilingües: no disponibles; la model card solo documenta el control de chino tradicional.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización oQ8e permiten cargar los 62 GB de pesos en equipos con memoria unificada amplia, evitando depender de GPUs dedicadas para pruebas y prototipos.
- Generación de texto en chino tradicional de Taiwán: la plantilla de chat incorpora instrucciones de estilo regional y la supresión de tokens reduce la probabilidad de caracteres simplificados en la salida, útil para contenidos dirigidos a ese mercado.
- Asistentes conversacionales con entrada de imagen: al conservar la torre de visión, puede emplearse en escenarios de descripción de imágenes o respuesta a preguntas visuales dentro de una aplicación de chat.
- Evaluación de pipelines de cuantización: el repositorio incluye el informe `oq_imatrix_report.json` con cobertura de expertos y datos de calibración, lo que lo convierte en un caso de estudio para validar flujos de cuantización MoE con oMLX.
- Investigación sobre control de idioma en inferencia: la combinación de `chat_template.jinja`, `suppress_tokens` y los recursos de `zhTW/` sirve para estudiar hasta qué punto el enmascaramiento de tokens condiciona la variedad lingüística sin reentrenar.
- Base para experimentos de decodificación especulativa con MTP: la conservación de los pesos MTP permite probar técnicas de predicción multi-token en un entorno MLX.
- Prototipado de aplicaciones multimodales sin GPU: desarrolladores con Mac de gama alta pueden validar ideas de producto antes de migrar a infraestructura con GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutaron pruebas de generación, evaluaciones de referencia ni pruebas de contexto largo, y que no se proporcionan datos sobre la diferencia de capacidad respecto a la versión BF16.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 62,05 GB en safetensors; se necesita al menos esa cantidad más el espacio para el contexto y el estado de inferencia, por lo que conviene disponer de 80 GB o más de memoria unificada.
- GPU recomendadas: no aplica de forma directa al ser un formato MLX; el destino natural son equipos Apple Silicon con memoria unificada amplia (por ejemplo, configuraciones de 96 GB o 128 GB).
- GPU de consumo: no cabe en GPUs de consumo convencionales de 24 GB o 48 GB en esta cuantización; requeriría cuantizaciones más agresivas no publicadas en este repositorio.
- Opciones de despliegue: oMLX (versión 0.8.6rc1 o superior) con soporte MLX; es necesario conservar en el directorio raíz `generation_config.json`, `chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json` y todos los shards de pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-zhTW-oQ8e (este) | 56,8B | no disponible | Apache-2.0 | safetensors MLX oQ8e | Cuantización mixta con control de chino tradicional |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 (según modelo base) | no disponible | Modelo de origen directo, sin cuantizar en este repositorio |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | no disponible | Modelo base original de Alibaba |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El control de chino tradicional es una configuración de inferencia (plantilla de chat y supresión de tokens), no un ajuste fino; no garantiza que todas las rutas de decodificación produzcan solo caracteres tradicionales.
- Los recursos de `zhTW/` (tabla Unicode de guarda) requieren un cargador externo compatible y no se ejecutan por sí solos.
- No se han realizado pruebas de generación, benchmarks ni pruebas de contexto largo; se desconoce la degradación respecto a BF16.
- La herramienta de cuantización oMLX 0.8.6rc1 está marcada como versión candidata de publicación (pre-release), lo que introduce riesgo de cambios de comportamiento.
- Doce expertos MoE no se activaron durante la calibración, lo que podría afectar a dominios poco representados en el corpus `oqe_code_multilingual`.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados más allá del control de chino tradicional.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia y las condiciones del modelo base y del modelo intermedio.
- El tamaño de 62 GB limita el despliegue a equipos con memoria unificada muy amplia; no es viable en GPUs de consumo estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Swift-Qwen4-35B-A3B-zhTW-oQ8e
- Modelo de origen directo: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
