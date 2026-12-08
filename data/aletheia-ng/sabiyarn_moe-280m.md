# Aletheia-ng/SabiYarn_MoE-280M

## Resumen

SabiYarn_MoE-280M es un modelo de lenguaje publicado en Hugging Face por el usuario Aletheia-ng bajo el identificador `Aletheia-ng/SabiYarn_MoE-280M`. Por su nombre y sus etiquetas (`sabiyarn`, `custom_code`, `text-generation`, `conversational`) se trata de una implementación de arquitectura de mezcla de expertos (MoE) de escala reducida, orientada a generación de texto y diálogo. El recuento real de parámetros en los ficheros safetensors es de 345.835.008, es decir, unos 346 millones, pese a que el nombre comercial indique 280M.

La relevancia de este modelo es limitada y fundamentalmente experimental: la model card es la plantilla automática de Hugging Face sin cumplimentar, no declara licencia, idiomas, datos de entrenamiento ni procedimiento de evaluación, y acumula 51 descargas y ningún "like" en el momento de la consulta. Requiere `trust_remote_code=True` por el uso de código propio (`custom_code`), lo que implica ejecutar código no auditado del autor.

El dato más llamativo es el tamaño del repositorio: 273,2 GB para un modelo de 346 millones de parámetros. Eso supone una desproporción de más de dos órdenes de magnitud respecto a lo esperable (unos 0,7 GB en fp16), lo que sugiere la presencia de checkpoints intermedios, estados de optimizador u otros artefactos de entrenamiento en el mismo repositorio. Cualquier evaluación práctica debe hacerse con cautela y verificando qué ficheros se descargan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 345.835.008 (346 M, dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Tamano del repositorio | 273,2 GB |

## Arquitectura y entrenamiento

La única informacion fiable sobre la arquitectura es la que aporta el nombre del modelo: una mezcla de expertos (MoE) con un total de 346 millones de parametros. No se especifica el numero de expertos, el numero de expertos activos por token, la dimension del modelo, el numero de capas ni el mecanismo de enrutamiento. Tampoco se indica si emplea atencion estandar o alguna variante (atencion lineal, sliding window, etc.). La etiqueta `custom_code` confirma que la implementacion no es la estandar de `transformers` y depende de codigo del propio autor.

No hay informacion sobre el corpus de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo fases de ajuste supervisado, RLHF o DPO. La model card conserva los marcadores `[More Information Needed]` en todas las secciones de datos, hiperparametros y regimen de entrenamiento. Tampoco se documenta el hardware utilizado ni el coste computacional. En resumen, la trazabilidad del entrenamiento es nula y cualquier afirmacion sobre calidad o comportamiento del modelo debe tratarse como no verificada.

## Capacidades

- Generacion de texto autoregresiva: es la unica capacidad declarada de forma explicita por la etiqueta `text-generation` del pipeline.
- Dialogo conversacional: la etiqueta `conversational` sugiere un ajuste orientado a conversacion multi-turno, aunque no se documenta el formato de prompt ni el chat template.
- Mezcla de expertos: el nombre indica enrutamiento condicional por token, lo que en teoria permite aumentar la capacidad total sin incrementar proporcionalmente el coste de inferencia, si bien no se publican los parametros activos.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible; no se declara ningun idioma.
- Vision, audio o modo "thinking": no disponible.
- Codigo y matematicas: no disponible; no hay evaluaciones ni ejemplos que lo respalden.

## Casos de uso

- Prototipado de arquitecturas MoE en entornos de investigacion: con 346 M de parametros totales, el modelo es lo bastante pequeno para experimentar con enrutamiento de expertos en una sola GPU, siempre que se aislen los ficheros de pesos reales del resto del repositorio.
- Experimentos academicos de interpretabilidad: analizar el comportamiento de los expertos y su especializacion por token o dominio requiere modelos pequenos y de codigo abierto, aunque en este caso la falta de documentacion limita la reproducibilidad.
- Generacion de texto de baja latencia en CPU o GPU de gama baja: un modelo de este tamano puede ejecutarse en hardware modesto si se convierte a formatos cuantizados, aunque el autor no publica versiones GGUF ni cuantizaciones listas para usar.
- Base para fine-tuning ligero en dominios concretos: al ser un modelo pequeno, es viable aplicar LoRA o ajuste completo sobre datos propios para tareas de clasificacion o generacion acotada, asumiendo el riesgo de una base no evaluada.
- Pruebas de integracion con `transformers` y `trust_remote_code`: util para desarrolladores que quieran validar pipelines personalizados con codigo remoto en entornos controlados y aislados.
- Docencia sobre modelos de lenguaje: sirve como ejemplo didactico de publicacion en Hugging Face con arquitectura no estandar, mostrando las carencias tipicas de una model card sin cumplimentar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia teorica, 346 M de parametros en fp16 ocupan aproximadamente 0,7 GB, y en int8 alrededor de 0,35 GB, sin contar overhead de activaciones ni el codigo personalizado.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM deberia ser suficiente para los pesos, aunque el codigo remoto puede imponer requisitos adicionales no documentados.
- Cabe en GPU consumer: previsiblemente si (RTX 3060, RTX 4060, RTX 4090, etc.), sujeto a verificacion empirica.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la unica via documentada. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF hace improbable el despliegue directo en llama.cpp u Ollama sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparacion se limita a caracteristicas estructurales. Los modelos alternativos citados son referencias generales de la categoria de modelos pequenos; sus cifras corresponden a sus model cards publicas y no a una evaluacion conjunta.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SabiYarn_MoE-280M | 346 M | no disponible | no disponible | Hugging Face, requiere codigo remoto |
| SmolLM2-360M (HuggingFaceTB) | 362 M | 8.192 tokens | Apache 2.0 | Hugging Face, transformers estandar |
| Qwen2.5-0.5B (Alibaba) | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face, amplio ecosistema |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face, muy extendido |

La diferencia clave no es de tamano sino de madurez: los tres alternativos tienen model cards completas, licencia clara, evaluaciones publicadas y soporte en herramientas de inferencia, mientras que SabiYarn_MoE-280M carece de todos esos elementos.

## Limitaciones y advertencias

- Model card sin cumplimentar: no hay informacion sobre sesgos, datos de entrenamiento, evaluacion ni uso previsto, lo que impide valorar riesgos de forma fundamentada.
- Riesgo de alucinacion: desconocido y no evaluado; al no haber benchmarks ni ejemplos, no puede descartarse un comportamiento degenerado.
- Licencia no disponible: sin licencia explicita no hay autorizacion clara para uso comercial; en la practica, la ausencia de licencia implica reserva de derechos por defecto en muchas jurisdicciones.
- Ejecucion de codigo remoto: `trust_remote_code=True` obliga a ejecutar codigo del autor no auditado; debe hacerse en entornos aislados (contenedores, sandbox) y revisando los ficheros `.py` del repositorio.
- Tamano del repositorio desproporcionado: 273,2 GB para 346 M de parametros indica artefactos adicionales (probablemente checkpoints de entrenamiento); conviene descargar solo los ficheros safetensors necesarios para evitar consumos de disco y ancho de banda innecesarios.
- Idiomas y contexto no declarados: no puede asumirse soporte de castellano ni de conversaciones largas.
- Madurez y mantenimiento: 51 descargas y ningun "like" sugieren un proyecto experimental sin comunidad ni soporte; no es una base recomendable para produccion sin una evaluacion propia exhaustiva.
- Ausencia de cuantizaciones oficiales: no hay GGUF ni versiones int8/int4 publicadas, lo que complica el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aletheia-ng/SabiYarn_MoE-280M
- Referencia citada en la model card (calculo de impacto ambiental, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Repositorio, paper y demo del autor: no disponibles
