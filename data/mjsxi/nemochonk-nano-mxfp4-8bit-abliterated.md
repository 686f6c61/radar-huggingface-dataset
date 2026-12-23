# mjsxi/NemoChonk-Nano-MXFP4-8bit-Abliterated

## Resumen

NemoChonk-Nano-MXFP4-8bit-Abliterated es una conversión comunitaria de cuantización mixta del checkpoint uncensored de Spellbreak, a su vez derivado de Mistral NemoChonk Nano Preview. Lo publica el usuario mjsxi en Hugging Face y está empaquetado específicamente para MLX-Serve sobre Apple Silicon. El modelo es un Mixture-of-Experts de aproximadamente 95 000 millones de parámetros totales con unos 7 000 millones activos por token, y conserva la cabeza de predicción multi-token (MTP) y el codificador de visión del checkpoint original.

La conversión aplica precisión mixta: los expertos enrutados mantienen su formato nativo MXFP4 (grupo 32, códigos y escalas originales), mientras que los expertos compartidos, los embeddings de tokens y la cabeza de salida se cuantizan a 8 bits afines (grupo 64). Los pesos de atención, los parámetros recurrentes y el codificador de visión se mantienen en la precisión de origen (BF16 en visión). El resultado pesa 61,10 GB repartidos en cuatro shards de safetensors y se ha probado con prompts de hasta 262 024 tokens en MLX-Serve 26.12.6 con MLX 0.33.0.

Es relevante porque permite ejecutar un MoE de 95B con visión, tool calling y MTP en hardware Apple Silicon mediante MLX, con un ahorro sustancial de peso frente a una conversión uniforme a 8 bits, y porque el autor publica verificaciones numéricas y funcionales detalladas frente al checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemoChonk / `mistral_large5` (transformer MoE con capa recurrente y cabeza MTP) |
| Parametros totales | Aproximadamente 95B |
| Parametros activos | Aproximadamente 7B por token |
| Longitud de contexto | Prompt más largo probado: 262 024 tokens |
| Tipos de cuantizacion | Precisión mixta: expertos enrutados MXFP4 nativo (grupo 32); expertos compartidos, embeddings y cabeza de salida 8-bit affine (grupo 64); atención y recurrentes en precisión de origen; visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | Safetensors (4 shards, 60 981 tensores indexados, 61,10 GB) |
| Expertos enrutados | 512 por capa MoE; 10 seleccionados por token |
| Libreria de ejecucion | mlx-serve (MLX 0.33.0, MLX-Serve 26.12.6) |
| Modalidad | image-text-to-text (entrada texto e imagen, salida texto) |
| Revision fuente | `6a7173d26acc2840eaf01b717ba646338c8257c7` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NemoChonk, identificada en la model card como `mistral_large5`. Es un transformer de tipo Mixture-of-Experts con 512 expertos enrutados por capa y 10 activos por token, lo que da lugar a los aproximadamente 7B parámetros activos sobre un total de unos 95B. Además de los expertos enrutados incluye expertos compartidos, parámetros de atención y recurrentes, un codificador de visión y una cabeza de predicción multi-token (MTP) nativa cuyos pesos se distribuyen dentro de los cuatro shards principales.

No se ha realizado entrenamiento adicional ni edición de rechazos durante la conversión: el modelo hereda el estado del checkpoint de Spellbreak, que a su vez es una edición del release original de Mistral. La cuantización es mixta y no uniforme: los expertos enrutados conservan sus códigos empaquetados y escalas MXFP4 originales (grupo 32), y solo los expertos compartidos, los embeddings y la cabeza de salida se reconvierten a 8 bits afines con grupo 64. Los parámetros de atención y recurrentes no se recuantizan y el codificador de visión se mantiene en BF16.

La verificación numérica reportada incluye 60 801 tensores preservados byte a byte respecto a la fuente, 59 392 tensores de pesos y escalas de expertos enrutados y MTP byte a byte idénticos, un error de reconstrucción de 8 bits con mediana de 0,696 % y máximo de 0,792 % de RMS relativo en 60 matrices convertidas, una concordancia top-1 con teacher forcing de 54/55 posiciones (98,18 %), un solapamiento medio top-5 del 97,09 % y una perplejidad de 32,51 en la fuente frente a 32,79 en la conversión sobre la misma muestra corta. No se midieron la divergencia KL sobre el vocabulario completo ni la concordancia de selección de expertos del router.

## Capacidades

- Generación de texto en modalidad image-text-to-text: acepta texto e imágenes como entrada y produce texto.
- Razonamiento y resolución de problemas: la suite funcional de ocho casos reportada cubre lógica, matemáticas e instrucciones.
- Generación de código: uno de los casos de la suite de evaluación funcional corresponde a programación.
- Tool calling / function calling: el pipeline está etiquetado con `tool-calling` y el modelo emite llamadas estructuradas; en la prueba reportada produjo una llamada `get_weather` con argumentos vacíos en lugar de `{"city":"Paris"}`, aunque una petición reformulada devolvió el resultado correcto.
- Predicción multi-token (MTP) nativa, activable o desactivable en MLX-Serve mediante `--mtp` / `--no-mtp`; se reporta una respuesta correcta de recuperación con 4K de contexto usando MTP.
- Capacidad de visión: prueba de humo con una imagen describiendo correctamente un círculo rojo sobre fondo blanco.
- Capacidad multilingüe: no disponible (la model card no lista idiomas; la suite funcional incluye un caso de traducción).
- Modo de pensamiento con etiquetas think: no disponible en la información proporcionada.
- Contexto largo: se ha probado un prompt de 262 024 tokens.

## Casos de uso

- Asistente local en Apple Silicon: el modelo está empaquetado para MLX-Serve y se sirve con `mlx-serve --model "$DIR" --serve --host 127.0.0.1 --port 11400`, lo que permite exponer una API compatible con OpenAI en un Mac con memoria unificada suficiente para alojar los 61,10 GB de pesos.
- Automatización de agentes con tool calling: el modelo emite llamadas a funciones estructuradas y puede integrarse en bucles de agente; conviene validar los argumentos generados porque la prueba reportada mostró un fallo de argumentos en una llamada `get_weather`.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, permite describir o extraer información de capturas, diagramas y documentos escaneados; la prueba de humo con un círculo rojo confirma que la ruta de visión funciona, aunque no se ha medido la calidad de razonamiento visual.
- Recuperación sobre contexto largo: con prompts probados de hasta 262 024 tokens y una respuesta correcta de recuperación a 4K con MTP activo, es adecuado para resumir o consultar corpus extensos en local.
- Generación de código asistida en local: la suite funcional incluye un caso de programación superado, y la ejecución en MLX evita enviar código a servicios externos.
- Traducción y redacción: la suite funcional reporta casos superados de prosa y traducción, útiles para tareas de generación de texto sin censura previa en entornos de investigación.
- Investigación sobre cuantización mixta: el repositorio documenta verificaciones numéricas reproducibles (SHA256SUMS, comparación tensor a tensor, perplejidad) que sirven como referencia para estudiar el impacto de MXFP4 más 8-bit affine en un MoE de 95B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento reportados son las comprobaciones numéricas y funcionales del autor:

| Comprobacion | Resultado |
|---|---|
| Tensores de origen preservados | 60 801 byte a byte identicos |
| Tensores de pesos y escalas de expertos enrutados y MTP | 59 392 byte a byte identicos |
| Error de reconstruccion 8-bit (60 matrices) | 0,696 % mediana y 0,792 % maximo de RMS relativo |
| Concordancia top-1 con teacher forcing | 54 / 55 posiciones (98,18 %) |
| Solapamiento medio top-5 con teacher forcing | 97,09 % |
| Perplejidad en la misma muestra corta | 32,51 fuente / 32,79 conversion |
| Suite funcional de 8 casos | 7 superados, 1 fallo de argumentos en tool calling |
| Prompt mas largo probado | 262 024 tokens |

El autor advierte que estas cifras describen solo una muestra corta de ocho textos y no constituyen una evaluación exhaustiva.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 61,10 GB (GB decimales) en cuatro shards; hay que añadir la caché KV para el contexto deseado, por lo que 64 GB de memoria unificada es el mínimo ajustado y 96 GB o más deja margen para contexto largo y MTP.
- GPU recomendadas: hardware Apple Silicon con memoria unificada; el modelo está empaquetado para MLX-Serve y no se ha verificado compatibilidad con otras GPU (A100, H100, RTX 4090) ni con otros runtimes MLX o Transformers.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales de 24 GB; requiere un Mac con memoria unificada de al menos 64 GB.
- Opciones de despliegue: MLX-Serve (probado con la versión 26.12.6 y MLX 0.33.0) y MLX Core; el autor indica que la compatibilidad con otros runtimes MLX y con Transformers no está verificada.
- Comando de servicio de referencia: `mlx-serve --model "$DIR" --serve --host 127.0.0.1 --port 11400 --ctx-size 8192 --mtp`, con `--no-mtp` para desactivar la predicción multi-token.
- Latencia y throughput: no disponibles. Solo se reporta que MTP produjo una respuesta correcta de recuperación a 4K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mjsxi/NemoChonk-Nano-MXFP4-8bit-Abliterated | ~95B totales, ~7B activos | Prompt probado de 262 024 tokens | MXFP4 en expertos enrutados + 8-bit affine en no expertos | mistral-5-ecosystem-open-weight-license | Hugging Face, formato safetensors para MLX-Serve |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | ~95B totales, ~7B activos | No disponible | Precisión de origen | No disponible | Hugging Face (checkpoint fuente) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B totales, ~7B activos | No disponible | Precisión de origen | No disponible | Hugging Face (release original de Mistral) |
| ddalcu/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-MXFP4-8bit | ~95B totales, ~7B activos | No disponible | MXFP4 + 8-bit para MLX-Serve | No disponible | Hugging Face (conversión de referencia consultada por el autor) |

La conversión de mjsxi se distingue de las anteriores por partir del checkpoint uncensored de Spellbreak en lugar del release original de Mistral, por conservar los pesos de visión en BF16 y la cabeza MTP dentro de los shards principales, y por publicar verificaciones numéricas detalladas. No se dispone de datos de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- El modelo es una edición uncensored derivada de un checkpoint comunitario; el autor advierte explícitamente de que tanto la fuente como esta conversión pueden comportarse de forma distinta al release original de Mistral.
- No se ha aplicado entrenamiento ni edición adicional durante la conversión, por lo que los sesgos y el comportamiento del checkpoint de Spellbreak se heredan sin cambios.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; las únicas comprobaciones son una suite funcional de ocho casos y una muestra corta de perplejidad.
- Tool calling poco fiable en algunos casos: en la prueba reportada el modelo generó una llamada `get_weather` con argumentos vacíos en lugar de `{"city":"Paris"}`; es necesario validar y reintentar argumentos en producción.
- La calidad de razonamiento visual no está establecida: la única prueba de visión es una descripción de un círculo rojo sobre fondo blanco.
- Compatibilidad limitada: los archivos están dirigidos al cargador NemoChonk de MLX-Serve; no se ha verificado su funcionamiento con otros runtimes MLX ni con Transformers.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiqueta `other`): es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá del caso de traducción de la suite funcional.
- Las métricas de fidelidad de la cuantización (concordancia top-1, solapamiento top-5, perplejidad) se calcularon sobre una muestra de ocho textos cortos; no se midieron divergencia KL sobre el vocabulario completo ni concordancia de selección de expertos del router.
- El repositorio no registra descargas ni likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que no existe validación comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mjsxi/NemoChonk-Nano-MXFP4-8bit-Abliterated
- Checkpoint fuente (Spellbreak): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Release original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversión de referencia de ddalcu: https://huggingface.co/ddalcu/NemoChonk-Nano-95B-A7B-Preview-MLX-Serve-MXFP4-8bit
- MLX-Serve (repositorio): https://github.com/ddalcu/mlx-serve
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
