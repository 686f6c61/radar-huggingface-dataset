# Cloak121210/TinyBrainBot-360M-A75M-v6-Chat-GGUF

## Resumen

TinyBrainBot-360M-A75M-v6-Chat-GGUF es una distribucion en formato GGUF de un modelo de lenguaje conversacional de pequeno tamano, publicado por el usuario Cloak121210 en Hugging Face bajo licencia Apache 2.0. El nombre del repositorio indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 360 millones de parametros totales y 75 millones de parametros activos por token, en su version 6 y ajustada para chat.

El modelo esta orientado a entornos con recursos muy limitados, donde el bajo numero de parametros activos reduce el coste computacional por token en comparacion con un modelo denso del mismo tamano total. La publicacion se realiza directamente en GGUF, el formato nativo de llama.cpp, lo que facilita su ejecucion en CPU, GPU de consumo y dispositivos de borde.

La informacion publicada es minima: la model card solo declara la licencia Apache 2.0 y no incluye detalles sobre datos de entrenamiento, contexto, idiomas o resultados de evaluacion. Cualquier uso en produccion deberia ir precedido de una evaluacion propia, dado que no existen benchmarks ni documentacion tecnica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el nombre del repositorio; detalles no disponibles |
| Parametros totales | 360M (segun el nombre del repositorio) |
| Parametros activos | 75M (segun el nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El nombre del repositorio sugiere una arquitectura de mezcla de expertos con 360 millones de parametros totales y 75 millones activos, lo que implicaria una tasa de activacion cercana al 21 % y un coste de inferencia mas proximo a un modelo denso de 75M que a uno de 360M. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento, la dimension de las capas ni el tipo de atencion utilizada.

Tampoco hay datos publicados sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni la existencia de fases de ajuste fino supervisado, RLHF o DPO. El sufijo "Chat" indica que el modelo ha recibido algun tipo de ajuste conversacional, pero no se documenta su metodologia. La version "v6" sugiere iteraciones previas del mismo autor, aunque no se enlazan en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun el sufijo "Chat" del nombre.
- Razonamiento y conocimiento general: no disponible, sin evaluaciones publicadas.
- Generacion de codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: al distribuirse en GGUF y tener solo 75M de parametros activos, el modelo puede ejecutarse en un portatil sin GPU mediante llama.cpp para validar flujos de chat antes de invertir en modelos mayores.
- Evaluacion de arquitecturas MoE de bajo coste: sirve como banco de pruebas para medir latencia y consumo de memoria de una MoE pequena frente a un modelo denso equivalente en tareas de generacion de texto.
- Clasificacion y etiquetado de texto en dispositivos de borde: su huella reducida permite integrarlo en Raspberry Pi o moviles para tareas sencillas de categorizacion, siempre que se valide la calidad con datos propios.
- Generacion de respuestas breves en sistemas embebidos: util en aplicaciones de domotica o interfaces de voz donde el coste por token y la memoria disponible son criticos.
- Filtrado previo en pipelines de datos: puede emplearse como primera etapa para descartar o resumir documentos antes de pasarlos a un modelo mayor, reduciendo el coste total del pipeline.
- Educacion e investigacion sobre cuantizacion GGUF: el repositorio permite estudiar el empaquetado de una MoE pequena en GGUF y comparar niveles de cuantizacion, aunque no se documenten los niveles incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 360M de parametros en FP16 ocuparian aproximadamente 0,7 GB, y en cuantizaciones de 4 bits alrededor de 0,2 GB; son estimaciones basadas en el tamano declarado, no datos del autor.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060 o RTX 4090, y probablemente en GPUs integradas.
- Cabe en GPU de consumo: si, previsiblemente en practicamente cualquier GPU con al menos 1-2 GB de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TinyBrainBot-360M-A75M-v6-Chat-GGUF | 360M totales / 75M activos (segun nombre) | no disponible | Apache 2.0 | GGUF | Hugging Face, 0 descargas |
| SmolLM2-360M-Instruct | 360M densos | 8K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 500M densos | 32K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |
| TinyLlama-1.1B-Chat | 1.1B densos | 2K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |

La comparativa se basa en datos publicos de modelos de tamano similar; para TinyBrainBot no hay benchmarks ni documentacion que permitan afirmar paridad de calidad con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card solo declara la licencia, sin datos de entrenamiento, contexto, idiomas ni evaluaciones.
- Riesgo elevado de alucinacion: con 75M de parametros activos y sin benchmarks, la fiabilidad factual es muy incierta.
- Sesgos desconocidos: no se documenta la composicion del dataset, por lo que no se pueden evaluar sesgos de genero, idioma o cultura.
- Contexto no disponible: se desconoce la ventana maxima, lo que impide planificar aplicaciones que requieran contexto largo.
- Idiomas no disponibles: no se declara soporte multilingue; asumir solo ingles o un rendimiento pobre en castellano.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la falta de evaluaciones hace recomendable una validacion propia antes de desplegarlo.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o correcciones.
- Fecha de creacion inusual (2026-12-19): conviene verificar la autenticidad y procedencia del repositorio antes de integrarlo en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/Cloak121210/TinyBrainBot-360M-A75M-v6-Chat-GGUF
