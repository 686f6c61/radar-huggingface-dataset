# GCSA-AiLab/LFM3-1.7B-Uncensored-INT8

## Resumen

LFM3-1.7B-Uncensored-INT8 es una variante cuantizada a INT8 del modelo LFM3-1.7B de LiquidAI, publicada por GCSA-AiLab. Se trata de una version "uncensored" (mediante la tecnica de abliteration) del modelo base, orientada a despliegue en el borde (edge deployment) y a tareas acotadas de generacion de texto, extraccion de datos estructurados y uso de herramientas. El modelo original esta disenado para agentes locales y aplicaciones especializadas, con soporte de 16 idiomas.

La arquitectura del modelo base combina 24 capas con 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con un total de 1,73 mil millones de parametros y una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Esta version concreta aplica cuantizacion INT8 mediante `compressed-tensors`, reduciendo el peso en disco a aproximadamente 2,093 GiB.

Su relevancia radica en ofrecer una alternativa ligera y de bajo consumo de memoria para ejecucion local con contextos muy largos, aunque con las advertencias propias de un modelo pequeno y de una modificacion que elimina los mecanismos de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 gated short convolutions, 5 capas de sliding-window attention y 6 capas de atencion global |
| Parametros totales | 1,73B (especificacion del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | INT8 (compressed-tensors) |
| Idiomas soportados | zh, en (el modelo base declara soporte de 16 idiomas) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (formato transformers) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de LiquidAI emplea una arquitectura hibrida que combina convoluciones cortas con compuerta, atencion de ventana deslizante y atencion global en 24 capas. Esta mezcla busca reducir el coste computacional frente a un transformer puramente atencional, manteniendo una ventana de contexto de 256K tokens. El modelo original fue entrenado para uso de herramientas y salida estructurada, lo que le permite extraer campos de conversaciones y generar argumentos conformes a una definicion de funcion.

La variante publicada por GCSA-AiLab aplica una modificacion de tipo abliteration (eliminacion de direcciones de rechazo) sobre el modelo BF16 original y posteriormente lo cuantiza a INT8. Segun la model card, en un conjunto fijo de 100 prompts de Abliterix el modelo original rechazo 15; en 100 prompts benignos separados, la divergencia KL media entre el modelo original y el exportado fue de aproximadamente 0,022028 en una posicion por prompt. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base dentro de la informacion disponible.

## Capacidades

- Generacion de texto conversacional en chino e ingles (el modelo base declara 16 idiomas).
- Extraccion de campos y generacion de salida estructurada (JSON, argumentos de funciones).
- Uso de herramientas (tool calling) y function calling, segun las capacidades declaradas del modelo base.
- Tareas acotadas de procesamiento de lenguaje natural con contexto largo (hasta 256K tokens).
- Adecuado para agentes locales y aplicaciones de borde (edge deployment).
- El modelo base esta disenado para fine-tuning en datos de dominio con terminologia y formatos especificos.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito ("thinking mode") en la informacion disponible.

## Casos de uso

- Extraccion de datos estructurados de conversaciones: el modelo puede recibir un texto con instrucciones de tipo "devuelve JSON con propietario, tarea y fecha limite" y generar la salida estructurada correspondiente, aprovechando su entrenamiento en salida estructurada.
- Agentes locales de automatizacion: al soportar tool calling y ejecutarse en memoria reducida (INT8, ~2,1 GiB en disco), puede integrarse en asistentes de escritorio o dispositivos con recursos limitados.
- Procesamiento de documentos largos: su ventana de 262.144 tokens permite resumir o consultar documentos extensos en una sola pasada, aunque el modelo pequeno puede degradarse en razonamiento complejo.
- Clasificacion y etiquetado de texto en entornos sin conexion: util para pipelines de moderacion o categorizacion en ingles y chino donde no se dispone de GPU de gran capacidad.
- Generacion de argumentos para APIs: el modelo puede traducir peticiones en lenguaje natural a llamadas de funcion con parametros validos, integrándose en flujos de automatizacion.
- Prototipado y experimentacion con modelos "uncensored": investigadores que necesitan estudiar el comportamiento de modelos sin mecanismos de rechazo pueden usar esta variante cuantizada para pruebas locales.
- Fine-tuning ligero en dominios especificos: al ser un modelo de 1,73B en INT8, es viable ajustarlo en GPU de consumo para terminologia y formatos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de evaluacion de la modificacion: 15 rechazos sobre 100 prompts del conjunto Abliterix y una divergencia KL media de aproximadamente 0,022028 frente al modelo BF16 original en 100 prompts benignos. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,093 GiB en disco en INT8; el consumo en memoria depende del runtime y de la longitud de contexto, pero deberia situarse en el rango de 2 a 3 GB para contextos cortos y crecer con el contexto.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es apto para GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, asi como para aceleradores de borde.
- Cabe en GPU de consumo: si, dado el tamano de 1,73B en INT8.
- Opciones de despliegue: se requiere un runtime que soporte la arquitectura `lfm3` y cuantizacion INT8 con `compressed-tensors`. La model card no confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; solo indica transformers como libreria.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-INT8 | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Hugging Face (GCSA-AiLab) |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Hugging Face (LiquidAI) |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pequeno (1,73B): la propia model card advierte que es adecuado para tareas acotadas y puede tener dificultades con razonamiento multi-paso complejo o programacion autonoma.
- Riesgo de alucinacion: al ser un modelo pequeno sin datos de benchmarks publicados, la fiabilidad en tareas de conocimiento es limitada; se recomienda incluir material de referencia en tareas intensivas en conocimiento.
- La modificacion "uncensored" elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o danino; debe usarse con cautela en produccion.
- La evaluacion de la abliteration se limita a 100 prompts de rechazo y 100 prompts benignos con una metrica KL en una sola posicion; no mide la calidad completa de las respuestas ni el porcentaje de capacidad retenida.
- Idiomas: aunque el modelo base declara 16 idiomas, la model card de esta variante solo lista zh y en.
- Licencia: lfm-open-license-v1.0 (etiquetada como "other"); deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de desplegar.
- Compatibilidad: requiere un runtime que soporte `lfm3` y `compressed-tensors` INT8; no se confirma soporte en herramientas habituales como llama.cpp u Ollama.
- Las variantes cuantizadas pueden diferir del modelo BF16 original en comportamiento y calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Repositorio de archivo y evaluacion tecnica: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- Evaluacion tecnica (BF16): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/docs/en.md
