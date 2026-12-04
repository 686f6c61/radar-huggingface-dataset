# Chungulus/Qwen4-35B-A3B-Uncensored-Q3_K_S-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q3_K_S-GGUF es una cuantizacion en formato GGUF de tipo Q3_K_S del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado sin censura de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El autor de la cuantizacion es Chungulus, que la genero directamente desde los pesos originales con llama.cpp. El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva capacidades multimodales de entrada de imagen.

La relevancia de esta publicacion es practica: ofrece una version comprimida a 3 bits (Q3_K_S) que reduce el peso en disco a aproximadamente 27,8 GB en un repositorio dividido en tres shards, ademas de un fichero independiente para el embedding n-gram de Qwen4 y un proyector multimodal F16 separado. Esto permite ejecutar un modelo de gran tamano en hardware de consumo o en servidores con VRAM moderada mediante llama.cpp.

No obstante, la informacion publicada es muy escasa: no hay datos de benchmarks, no se detallan los idiomas soportados ni la composicion del entrenamiento, y el numero de parametros declarado en los safetensors del modelo base (20.480.458.752) no coincide con la denominacion comercial "35B-A3B", lo que conviene tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun la denominacion A3B del modelo base; detalles no disponibles |
| Parametros totales | 20.480.458.752 (dato de safetensors del modelo base); la denominacion comercial indica 35B |
| Parametros activos | 3B (inferido de la nomenclatura A3B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_S (esta publicacion); el repositorio incluye ademas un fichero de embedding n-gram en Q4_0 y un proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres shards Q3_K_S, fichero separado de embedding n-gram Q4_0 y mmproj F16) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts, tal como indica la nomenclatura "35B-A3B": un total declarado de 35.000 millones de parametros con aproximadamente 3.000 millones activos por token. La model card de esta cuantizacion menciona explicitamente la presencia del "embedding n-gram de Qwen4", almacenado en un fichero independiente para permitir su colocacion separada en disco, lo que sugiere una innovacion de arquitectura orientada a memorizacion de secuencias o recuperacion de n-gramas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La cuantizacion se genero con llama.cpp y el autor afirma haber verificado todas las codificaciones de tensores, la estructura de ficheros y los digests SHA-256 subidos. El repositorio separa el proyector multimodal (mmproj, F16) del cuerpo del modelo, lo que permite usar el modelo solo como text-to-text o habilitar entrada de imagen con el flag correspondiente en llama-cli. No hay datos publicados sobre la estrategia de alineacion ni sobre el proceso de "descensura" aplicado al modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de entrada de imagen y texto (pipeline image-text-to-text), mediante el proyector mmproj incluido en el repositorio.
- Modo de razonamiento configurable: la model card muestra el flag `--reasoning off`, lo que indica soporte de etiquetas think y de un modo de razonamiento activable o desactivable.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base Qwen4 suele ser multilingue, pero no se confirma aqui.
- Variante sin censura: el nombre del modelo base indica un ajuste para reducir rechazos en contenido sensible, aunque no se documenta el alcance exacto.

## Casos de uso

- Inferencia local en hardware de consumo: la cuantizacion Q3_K_S reduce el peso a unos 27,8 GB repartidos en tres shards, lo que permite ejecutarlo con llama.cpp en equipos con 32 GB de RAM o VRAM, usando el modelo como asistente general offline.
- Procesamiento de documentos con imagenes: gracias al proyector mmproj F16 y al pipeline image-text-to-text, se puede usar para extraer texto de capturas, facturas o diagramas y resumirlos en local, sin enviar datos a servicios externos.
- Generacion de texto creativo sin restricciones de contenido: la variante Uncensored resulta adecuada para escritura de ficcion, guiones o narrativa que requiera tono explicito, siempre que se cumplan las obligaciones legales aplicables.
- Despliegue en servidores con VRAM limitada: al ser un MoE con 3B activos, el coste computacional por token es bajo en comparacion con un modelo denso de 35B, lo que permite servir peticiones concurrentes en una unica GPU de gama media-alta.
- Experimentacion e investigacion: util para estudiar el comportamiento de modelos MoE cuantizados a 3 bits, comparar la calidad frente a cuantizaciones Q4 o Q5 y evaluar el impacto del embedding n-gram separado.
- Prototipado de asistentes multimodales: el flag `--image` de llama-cli permite integrar rapidamente un asistente que describa imagenes o responda preguntas sobre ellas en entornos de desarrollo sin infraestructura cloud.
- Analisis de sesgos y seguridad: al tratarse de un modelo sin censura, sirve como caso de estudio para evaluar riesgos de contenido inapropiado y disenar filtros externos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 27,8 GB para los pesos Q3_K_S, mas el fichero de embedding n-gram Q4_0 y, si se usa vision, el mmproj F16; se recomienda un minimo de 32 GB de memoria unificada o VRAM.
- GPU recomendadas: no hay datos oficiales; por tamano, encajan GPU con 24-48 GB de VRAM como RTX 3090/4090 (24 GB, ajustado), A6000 (48 GB), A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en RTX 3090 o RTX 4090 con 24 GB solo si se aplica offloading parcial a RAM del sistema; con 32 GB o mas de memoria unificada (por ejemplo, Apple Silicon de gama alta) es viable completamente en memoria.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo sin conversion.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos se espera un throughput superior al de un modelo denso equivalente, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored Q3_K_S (este) | 35B declarados / 3B activos | no disponible | Apache 2.0 | GGUF | Variante sin censura, multimodal |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B declarados / 3B activos | no disponible | Apache 2.0 | safetensors | Pesos completos, sin cuantizar |
| Cuantizaciones Q4_K_M o Q5_K_M del mismo base | 35B declarados / 3B activos | no disponible | Apache 2.0 | GGUF | Mayor calidad a costa de mas espacio en disco |
| Modelos MoE densos comparables de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes para una comparacion rigurosa |

No se dispone de informacion sobre benchmarks ni sobre modelos alternativos concretos de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a Q3_K_S degrada la calidad respecto a los pesos originales; se espera una perdida notable en tareas de razonamiento y codigo frente a Q4 o Q5.
- El modelo base es una variante "Uncensored", lo que implica mayor probabilidad de generar contenido inapropiado, ofensivo o legalmente sensible; requiere filtros y moderacion externos en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje.
- No se documentan los idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta publicada, lo que impide planificar casos de uso con documentos largos.
- La discrepancia entre la denominacion "35B" y los 20.480.458.752 parametros de safetensors debe verificarse antes de dimensionar infraestructura.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede incumplir normativas locales; la responsabilidad recae en el desplegador.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria de la calidad de la cuantizacion.
- El uso de vision requiere cargar el mmproj F16 adicional, lo que incrementa el consumo de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q3_K_S-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision concreta del modelo base usada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp usada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
