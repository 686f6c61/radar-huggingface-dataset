# Genie256/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Genie256 en formato GGUF. La abliteracion es una tecnica que identifica y suprime la direccion residual asociada a la negativa del modelo a responder ciertas peticiones, de modo que el modelo deja de rechazar solicitudes que el modelo original filtraria. En esta variante concreta solo se han ablacionado las capas 3 a 31 (indexadas desde cero).

El modelo base es un MoE (mixture of experts) multimodal con entrada de imagen y texto, con 56.376.690.560 parametros totales segun los safetensors del repositorio, aunque el nombre comercial indica 35B. El repositorio pesa 640,2 GB y contiene pesos GGUF, lo que sugiere multiples niveles de cuantizacion. La licencia declarada es Apache 2.0.

Es relevante para investigadores que necesitan evaluar el comportamiento de modelos sin capas de rechazo, y para desarrolladores que quieren desplegar el modelo en local con llama.cpp u Ollama. El autor advierte explicitamente de que se trata de una implementacion "cruda, prueba de concepto" y desaconseja su uso en produccion o en aplicaciones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text, transformer; etiqueta qwen4_moe |
| Parametros totales | 56.376.690.560 (segun safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF, incluye al menos UD-IQ1_S (unsloth dynamic); el resto de niveles no detallado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 640,2 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal de entrada (imagen y texto), tal como indica el pipeline image-text-to-text y la etiqueta qwen4_moe. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la composicion del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La modificacion respecto al modelo original consiste en una abliteracion parcial: se han ablacionado las capas 3 a 31 (indexadas desde cero), suprimiendo la direccion de rechazo en esas capas. El autor describe el proceso como una implementacion cruda de prueba de concepto basada en remove-refusals-with-transformers, sin usar TransformerLens. Las versiones cuantizadas del directorio unsloth provienen de unsloth/Qwen4-35B-A3B-GGUF. No se detalla el proceso de cuantizacion ni los hiperparametros de la abliteracion.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas: presumible del modelo base, no verificado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Supresion de rechazos en las capas 3 a 31, lo que amplia el rango de peticiones que el modelo acepta responder.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como cambia el comportamiento del modelo al eliminar la direccion de rechazo en un subconjunto de capas, comparando respuestas frente al Qwen4-35B-A3B original en entornos controlados.
- Evaluacion de robustez de filtros: util para medir la eficacia de clasificadores de contenido externos cuando el modelo subyacente no rechaza por si mismo, en un banco de pruebas aislado.
- Despliegue local con llama.cpp: el ejemplo del autor con llama-cli y contexto de 262.144 tokens permite ejecutar el modelo en maquinas propias sin dependencia de API, usando cuantizaciones IQ1_S de bajo peso.
- Pruebas con Ollama: mediante `ollama run huihui_ai/Qwen4-abliterated` se puede levantar el modelo rapidamente para experimentacion y prototipado.
- Analisis de contenido multimodal en investigacion: al aceptar imagen y texto, sirve para estudiar como un modelo sin rechazos describe o interpreta imagenes en tareas de vision-lenguaje controladas.
- Generacion de texto creativo sin restricciones en entornos de prueba: para explorar estilos o tematicas que el modelo original filtraria, siempre con revision manual de las salidas.
- Benchmarking de cuantizaciones GGUF: el repositorio incluye varios niveles (al menos UD-IQ1_S), lo que permite comparar calidad y velocidad entre cuantizaciones sobre el mismo modelo ablacionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 56,4 mil millones de parametros totales, una cuantizacion de 1 bit (UD-IQ1_S) ocupa del orden de 7-8 GB, mientras que cuantizaciones de 4 bits rondarian los 28-30 GB; son estimaciones por tamano, no datos del autor.
- GPU recomendadas: no disponibles en la informacion. Por tamano, las cuantizaciones bajas podrian caber en GPUs consumer de 8-16 GB; las de 4 bits requeririan GPUs de 24 GB o mas (RTX 3090/4090, A100, H100).
- Cabe en GPU consumer: probable con cuantizaciones IQ1_S o Q2 en GPUs de 8-12 GB; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-cli, ejemplo oficial), Ollama (`huihui_ai/Qwen4-abliterated`), y por la libreria transformers declarada, posible integracion con otros runners que acepten GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 56,4B (MoE) | 262.144 | imagen-texto | Apache 2.0 | Abliterado capas 3-31, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,4B (MoE) | no disponible | imagen-texto | Apache 2.0 | Modelo original con rechazos |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B (MoE) | no disponible | imagen-texto | Apache 2.0 | Cuantizaciones GGUF sin abliterar |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Filtrado de seguridad muy reducido: el modelo puede generar contenido sensible, controvertido o inapropiado; el autor recomienda revision manual de las salidas.
- No apto para todas las audiencias: los outputs pueden ser inadecuados para entornos publicos, menores o aplicaciones con requisitos altos de seguridad.
- Responsabilidad legal y etica: el usuario debe cumplir la legislacion local; el autor declina toda responsabilidad sobre las consecuencias del uso.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; se desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Sin garantias de seguridad por defecto: no ha pasado optimizacion de seguridad como el modelo original.
- Abliteracion parcial: solo se ablacionaron las capas 3 a 31, por lo que el comportamiento puede ser inconsistente y algunos rechazos pueden persistir.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos de lenguaje.
- Idiomas soportados no declarados: no se puede garantizar calidad fuera de los idiomas del modelo base.
- Licencia Apache 2.0 declarada, pero el autor restringe el uso a investigacion; conviene revisar la compatibilidad con el modelo base Qwen4.
- Repositorio de 640,2 GB: requiere espacio de almacenamiento considerable y descarga de multiples ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Genie256/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion de unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama releases: https://github.com/ollama/ollama/releases
