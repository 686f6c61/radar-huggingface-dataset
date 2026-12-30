# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16

## Resumen

LFM3-1.7B-Uncensored-GGUF-F16 es una exportacion en formato GGUF con cuantizacion F16 del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab el 16 de diciembre de 2026. El modelo subyacente es un transformer hibrido de 1.728.801.600 parametros (1,73B) desarrollado por Liquid AI para despliegue en dispositivos de borde y agentes locales, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida.

La diferencia principal respecto al modelo original es la modificacion del comportamiento de rechazo (etiquetado como "uncensored" y asociado a la tecnica Abliterix), que reduce las negativas del modelo a peticiones sensibles. Segun la model card, sobre un conjunto fijo de 100 prompts de Abliterix el modelo original rechazaba 15, y la divergencia media en KL entre el modelo original y la exportacion, medida en una posicion por prompt sobre 100 prompts benignos, fue de aproximadamente 0,022028.

Es relevante ahora porque ofrece una alternativa de 1,73B con ventana de 256K tokens para tareas acotadas de extraccion de campos, generacion de argumentos de funciones y salida estructurada en local, a costa de renunciar a las salvaguardas de contenido del modelo base. El repositorio tiene 220 descargas y un tamano total de 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas, de las cuales 13 son convoluciones cortas con puerta (gated short convolutions), 5 son capas de atencion de ventana deslizante y 6 son capas de atencion global |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | F16 (unica variante en este repositorio) |
| Idiomas soportados | El modelo original declara 16 idiomas, incluidos ingles, chino y japones; la metadata de este repositorio lista zh y en |
| Licencia | lfm-open-license-v1.0 (campo license: other) |
| Formato de pesos | GGUF (fichero LFM3-F16.gguf, aproximadamente 3.229 GiB) |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM3-1.7B, es un transformer hibrido de 24 capas que combina 13 convoluciones cortas con puerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla reduce el coste de atencion frente a un transformer denso equivalente y permite sostener una ventana de 262.144 tokens en un modelo de 1,73B parametros. La entrada y la salida son texto, y el modelo puede devolver texto plano, datos estructurados o llamadas a funciones.

Liquid AI indica que el entrenamiento incluyo uso de herramientas y salida estructurada, orientado a extraer campos de conversaciones y generar argumentos que encajen con la definicion de una funcion. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron RLHF o DPO. La variante publicada por GCSA-AiLab aplica una modificacion del comportamiento de rechazo mediante Abliterix sobre el modelo BF16 original; las mediciones reportadas se limitan a la tasa de rechazo (15 de 100) y a la divergencia KL aproximada de 0,022028 en una posicion por prompt.

## Capacidades

- Generacion de texto conversacional en ingles y chino (el modelo base declara 16 idiomas, pero el repositorio solo lista zh y en).
- Extraccion de campos estructurados a partir de conversaciones y generacion de salida JSON conforme a un esquema.
- Llamadas a funciones y generacion de argumentos que coinciden con una definicion de funcion.
- Ventana de contexto de 262.144 tokens compartida entre entrada y salida.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Reduccion del comportamiento de rechazo frente al modelo original (tasa de rechazo de 15 sobre 100 en el conjunto Abliterix), orientada a entornos de investigacion y pruebas controladas.
- No se mencionan en la informacion disponible capacidades de vision, audio, modo de razonamiento explicito ni agentes autonomos de multiples pasos.

## Casos de uso

- Extraccion de datos estructurados de conversaciones: el modelo convierte transcripciones o hilos en JSON con campos definidos (por ejemplo, propietario, tarea y fecha limite), gracias al entrenamiento especifico en salida estructurada.
- Generacion de argumentos para llamadas a funciones en pipelines internos: dado un esquema de herramienta, el modelo produce los parametros necesarios para invocar APIs de backoffice.
- Clasificacion y enrutado de tickets con contexto largo: la ventana de 262.144 tokens permite analizar hilos completos de soporte antes de asignar categoria y equipo.
- Prototipado de asistentes locales en dispositivos de borde: el fichero GGUF F16 (~3,229 GiB) puede ejecutarse en portatiles con GPU consumer o en CPU mediante runtimes con soporte explicito de LFM3.
- Anotacion automatica en investigacion sobre seguridad y comportamiento de LLM: al reducir los rechazos, sirve para estudiar respuestas del modelo ante prompts sensibles en entornos controlados.
- Generacion de resumenes y campos a partir de documentos largos en chino e ingles cuando la tarea esta acotada y se aporta material de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la tasa de rechazo (15 de 100 prompts en el conjunto Abliterix) y la divergencia KL media de aproximadamente 0,022028 frente al modelo original en 100 prompts benignos, medida en una posicion por prompt; no se incluyen MMLU, HumanEval, GSM8K ni otras metricas.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF F16 ocupa aproximadamente 3,229 GiB en disco; en inferencia, el consumo de memoria depende del runtime y de la longitud de contexto, y con 262.144 tokens puede crecer de forma significativa.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo cabe en GPUs consumer con al menos 6-8 GB de VRAM en F16 para contextos cortos.
- GPU consumer: si cabe en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores para contextos moderados; para la ventana completa de 256K seria necesario cuantizar o reducir el contexto.
- Despliegue: se requiere un runtime de texto con soporte explicito de LFM3; el repositorio esta etiquetado como endpoints_compatible. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16 | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Sin benchmarks publicados; rechazo 15/100 en Abliterix | GGUF F16 en Hugging Face |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Sin datos en la informacion disponible | Modelo original en Hugging Face |
| Otros modelos de 1-2B en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La reduccion de rechazos puede generar contenido sensible, controvertido o inapropiado; la model card recomienda revision manual y uso en investigacion, pruebas o entornos controlados.
- No se garantiza seguridad por defecto: el modelo no ha pasado optimizacion de seguridad rigurosa y GCSA-AiLab declara no asumir responsabilidad por su uso.
- Riesgo de alucinacion: es un modelo de 1,73B pensado para tareas acotadas; la model card advierte de que puede fallar en razonamiento de multiples pasos o programacion autonoma.
- Para tareas intensivas en conocimiento conviene incluir material de referencia en el prompt.
- Idiomas: el modelo base declara 16 idiomas, pero el repositorio solo lista chino e ingles; el castellano no figura entre los idiomas soportados.
- Licencia: lfm-open-license-v1.0 (campo license: other); es necesario cumplir los terminos upstream y conservar avisos de licencia, copyright y atribucion al redistribuir.
- Las mediciones de rechazo y divergencia KL aplican solo al entorno evaluado (modelo BF16 original) y no miden la calidad completa de las respuestas ni el porcentaje de capacidad retenida; las variantes cuantizadas pueden diferir.
- Se requiere un runtime con soporte explicito de LFM3; un runtime GGUF generico puede no cargar correctamente la arquitectura hibrida.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16
- Fichero de pesos: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/LFM3-F16.gguf
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/pt.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/LICENSE
- Modelo original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive
- README original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Ficheros fuente del archivo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
