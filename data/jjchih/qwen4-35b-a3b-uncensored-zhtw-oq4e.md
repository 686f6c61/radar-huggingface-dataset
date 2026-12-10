# JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ4e

## Resumen

Qwen4-35B-A3B-Uncensored-zhTW-oQ4e es una cuantización de 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado del Qwen/Qwen4-35B-A3B original. Lo publica el usuario JJchih y su rasgo diferencial es que integra en el propio directorio del modelo un conjunto de ficheros de control (plantilla de chat y configuración de generación) que fuerzan respuestas en chino tradicional taiwanés sin necesidad de system prompt externo ni de programas de enmascaramiento adicionales. Está pensado para ejecutarse en el stack oMLX sobre hardware Apple Silicon.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. La cuantización conserva los pesos MTP (multi-token prediction) y emplea precisión mixta afín sobre MLX con grupo principal de tamaño 64, almacenando en BF16. El repositorio ocupa 35,22 GB repartidos en siete shards de safetensors con 3.260 tensores.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización MLX con informe de calibración reproducible; por otro, ilustra las técnicas de eliminación de rechazos (ablación direccional) y de control de idioma a nivel de tokenizer, con las advertencias de seguridad que ello conlleva. La licencia declarada es Apache-2.0, heredada del Qwen4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con pesos MTP conservados |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (MLX affine de precisión mixta, oq_level=4, enhanced=true, grupo principal 64); almacenamiento BF16 |
| Idiomas soportados | Chino tradicional taiwanés forzado por plantilla; resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (7 shards, 35.215.477.491 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de Qwen con 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. La variante Uncensored aplica, según la model card del autor upstream, una ablación direccional sobre 78 tensores residuales de escritura en las capas 8 a 33 para eliminar el comportamiento de rechazo. Esa modificación es una intervención sobre pesos, no un reentrenamiento con RLHF ni DPO.

La cuantización se realizó con el cuantizador `quantize_oq_streaming` de oMLX 0.8.5, en modo oQ4e con precisión mixta afín y grupo de 64. Se calibró con el dataset `oqe_code_multilingual` (1.024 muestras, 785 ítems de calibración); 12 de los 31.488 expertos no fueron activados por las muestras, por lo que el informe marca `coverage_sufficient=false`. Se refinaron 722 tensores con una reducción de error Hessiano del 8,75 % según el propio cuantizador, métrica interna que no equivale a mejora de capacidades. El repositorio incluye además un `generation_config.json` con 27.618 tokens suprimidos (27.375 provenientes de máscaras de caracteres del vocabulario Qwen4 y 243 identificadores reservados) y una plantilla de chat que inyecta instrucciones de estilo taiwanés. Esta capa de control es de inferencia, no altera los pesos del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en chino tradicional taiwanés, con preferencia por vocabulario de Taiwán.
- Razonamiento y modo thinking configurables mediante `reasoning_effort` (los ejemplos de validación usan `reasoning_effort=off`).
- Procesamiento de imagen y texto (`image-text-to-text` como pipeline declarado), aunque no se detallan los módulos de visión en la información disponible.
- Generación de código, dado que el dataset de calibración es multilingüe y orientado a código.
- Supresión controlada de caracteres simplificados mediante máscara de tokens a nivel de un solo token.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información proporcionada.
- No se documentan capacidades de audio.

## Casos de uso

- Asistentes conversacionales en taiwanés: la plantilla de chat integrada fuerza respuestas en chino tradicional de Taiwán sin system prompt, lo que simplifica el despliegue en aplicaciones de atención al usuario final en esa región.
- Generación de contenido localizado: útil para redactar textos que deben usar terminología de Taiwán (por ejemplo, «網路設定» en lugar de la variante continental), con la máscara de tokens reduciendo caracteres simplificados.
- Investigación sobre alineación y seguridad: permite estudiar el efecto de la ablación direccional y de las máscaras de tokens sobre la tasa de rechazo, comparando con el Qwen4 original.
- Prototipado en Apple Silicon: al ser MLX y oQ4e, se puede cargar en oMLX 0.8.5 en un Mac con memoria unificada suficiente, sin necesidad de GPUs dedicadas.
- Evaluación de cuantización: el repositorio incluye el informe `oq_imatrix_report.json`, útil para reproducir y auditar el proceso de cuantización de precisión mixta.
- Generación de código en entornos de desarrollo sobre macOS: el modelo base está orientado a código y la cuantización de 4 bits reduce el coste de memoria para uso interactivo.
- Experimentos de control lingüístico a nivel de tokenizer: sirve como caso de estudio de cómo aplicar máscaras de vocabulario y plantillas para condicionar el idioma de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor upstream cita una tasa de rechazo de 2/100 con thinking desactivado y 1/100 con thinking activado sobre 100 indicaciones dañinas retenidas, frente a 97/100 y 99/100 del Qwen4 original, pero esos datos son autoinformados por el autor upstream, no han sido reproducidos de forma independiente y no corresponden a esta cuantización oQ4e. El propio autor advierte que la cuantización a 4 bits puede debilitar el efecto de la ablación.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 36-40 GB para cargar los 35,22 GB de pesos más overhead de contexto y caché KV.
- Hardware objetivo: Apple Silicon con memoria unificada amplia (familias M2/M3/M4 Max y Ultra); el formato MLX no está pensado para GPUs NVIDIA.
- No cabe en GPUs de consumo con 24 GB (RTX 4090, RTX 3090) ni en Macs con 16 o 24 GB de memoria unificada.
- Despliegue: oMLX 0.8.5 con la ruta nativa de carga; el autor no ha verificado la compatibilidad con llama.cpp, vLLM, TGI ni Ollama, y advierte que es safetensors MLX, no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-zhTW-oQ4e (este) | 56,8B totales / ~3B activos | No disponible | MLX safetensors 4 bits | Apache-2.0 | Control zh-TW integrado, ablación de rechazos |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B | No disponible | BF16 safetensors | Apache-2.0 | Modelo base sin cuantizar, sin control de idioma |
| Qwen/Qwen4-35B-A3B | 35B-A3B | No disponible | safetensors | Apache-2.0 | Modelo original con alineación de seguridad intacta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La ablación de rechazos elimina barreras de seguridad: el modelo puede producir contenido dañino, y la cuantización a 4 bits podría no preservar del todo el comportamiento del BF16 original, según advierte el propio autor upstream.
- La máscara de 27.618 tokens opera a nivel de token individual y no garantiza bloquear todas las combinaciones entre tokens; no hay validación formal de salida cero en simplificado.
- La validación realizada por el autor se limita a dos pruebas de humo de texto corto con `temperature=0` y `reasoning_effort=off`; no es una evaluación de capacidades ni de tasa de rechazo.
- No se han probado contextos de un millón de tokens, estabilidad prolongada ni la brecha de capacidades frente a BF16.
- El formato MLX limita el despliegue a ecosistema Apple; no hay verificación con llama.cpp ni con motores de servidor convencionales.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede vulnerar normativas locales o las políticas de las plataformas que lo alojen.
- Riesgo de alucinación no cuantificado en la información disponible.
- Los sesgos del modelo base no se documentan en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ4e
- Modelo base de la cuantización: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio splash (técnica de ablación): https://github.com/incoai/splash
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
