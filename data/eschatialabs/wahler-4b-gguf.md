# eschatialabs/Wahler-4B-GGUF

## Resumen

Wahler-4B-GGUF es la distribucion cuantizada en formato GGUF de Wahler-4B, un modelo de lenguaje pequeno (4.205.751.296 parametros) desarrollado por Eschatia Labs, un laboratorio de investigacion independiente sin animo de lucro. A diferencia de los modelos generativos de proposito general, Wahler-4B esta disenado especificamente como modelo de decision: recibe un estado textual y un conjunto de preguntas con opciones predefinidas, y devuelve la opcion seleccionada junto con probabilidades calibradas. Su idioma principal es el aleman, con soporte secundario de ingles.

El modelo resuelve el problema del enrutamiento y la clasificacion de texto en entornos donde no hay GPU ni conectividad: las builds GGUF estan pensadas para ejecutarse en CPU con llama.cpp, Ollama o LM Studio. La build Q4_K_M ocupa 2,71 GB y alcanza un pico de 3,03 GB de RAM con contexto de 4k, lo que la hace viable en portatiles y equipos de gama media. Segun la model card, el modelo completo en precision nativa obtiene un 92,0% de precision frente al 81,1% de Kev-4B en decisiones alemanas retenidas del pipeline de entrenamiento.

La relevancia actual del proyecto reside en su enfoque: modelos pequenos y especializados que sustituyen a LLM grandes en tareas acotadas de clasificacion, con calibracion explicita de probabilidades y despliegue local. La version GGUF anade a la precision nativa una capa de verificacion de cuantizacion midiendo la concordancia de la opcion seleccionada respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4k (contexto de referencia usado en las mediciones de RAM y latencia) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | aleman (principal), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, mas alla de su naturaleza transformer y su tamano de 4B parametros. El modelo se entrena sobre el dataset `mertkayacs/jevalt-data` y el pipeline de evaluacion JevAlt, orientado a decisiones de clasificacion con opciones discretas. El autor indica que el razonamiento explicito (modo reasoning) no mejoro la precision en las pruebas de fecha, numero y politica reportadas, por lo que recomienda desactivarlo para aleman.

La innovacion tecnica principal no esta en el entrenamiento sino en el sistema de inferencia: el servidor JevAlt lee las probabilidades del siguiente token a traves de llama-cpp-python y aplica un fichero `calibration.json` para producir decisiones calibradas. La model card advierte que las interfaces de chat convencionales de llama.cpp, Ollama y LM Studio devuelven texto generado, no decisiones calibradas; para obtener la API Jev con probabilidades hay que usar el servidor JevAlt. El repositorio incluye `export-report.json` con las mediciones de exportacion de cada cuantizacion.

## Capacidades

- Clasificacion de texto y decision entre opciones discretas con probabilidades asociadas.
- Enrutamiento de tickets y triaje en aleman: la model card incluye un ejemplo de asignacion de un ticket de facturacion al equipo "Abrechnung" con score 0.917556.
- Etiquetado y categorizacion de documentos.
- Soporte de multiples preguntas por peticion, cada una con su tipo (por ejemplo, `choice`) e instrucciones y criterios propios.
- Modo reasoning opcional, aunque el autor recomienda dejarlo desactivado en aleman.
- Capacidad de abtencion mediante el parametro `abstain`.
- Ejecucion en CPU sin GPU mediante llama.cpp, Ollama, LM Studio, Docker y el servidor JevAlt.
- Idiomas: aleman como idioma principal de trabajo; ingles como secundario.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos posibles (facturacion, soporte tecnico, ventas, cuenta) y devuelve la asignacion con probabilidad calibrada. El ejemplo de la model card muestra este flujo con scores por opcion, adecuado para umbrales de derivacion automatica.
- Triaje de correo entrante en empresas alemanas: clasificacion por categoria y prioridad sin salir del equipo local, con 3,03 GB de pico de RAM en Q4_K_M.
- Etiquetado de documentos en pipelines internos: el modelo procesa cada documento contra un esquema de preguntas con criterios definidos, permitiendo categorizacion masiva en CPU.
- Moderacion y clasificacion de contenido en aleman: decision entre categorias predefinidas con probabilidades que permiten fijar umbrales de revision humana.
- Despliegue en dispositivos sin GPU: la build Q4_K_M (2,71 GB) y el pico de 3,03 GB de RAM permiten ejecutarlo en portatiles y equipos de oficina mediante Ollama (`ollama run mertkayacs/wahler-4b`) o LM Studio.
- Clasificacion por lotes en entornos aislados: al no requerir conectividad ni GPU, encaja en entornos con requisitos de privacidad donde los datos no pueden salir de la infraestructura local.
- Sustitucion de llamadas a API de LLM grandes en tareas de decision acotadas, reduciendo coste y latencia para volumenes altos de peticiones.

## Benchmarks y rendimiento

La model card reporta precision del modelo completo en precision nativa, no de las builds GGUF, sobre decisiones alemanas retenidas del pipeline de entrenamiento:

| Modelo | Precision en decisiones retenidas |
|---|---|
| Wahler-4B (precision completa) | 92,0% |
| Kev-4B | 81,1% |

Verificacion de cuantizacion (concordancia de la opcion seleccionada frente a precision completa, 40 decisiones de validacion por cuantizacion):

| Fichero | Tamano | Concordancia | Brecha maxima de probabilidad | Segundos por peticion | RAM pico |
|---|---|---|---|---|---|
| Q4_K_M | 2,71 GB | 97,5% | 0,3419 | 10,03 | 3,03 GB |
| Q5_K_M | 3,08 GB | 95,0% | 0,1494 | 17,33 | 3,39 GB |
| Q8_0 | 4,48 GB | 97,5% | 0,0315 | 11,58 | 4,76 GB |

Las mediciones se realizaron en una maquina de Hugging Face con 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado. La propia model card advierte que la concordancia es una comprobacion de cuantizacion, no una puntuacion de benchmark, y que una mayor precision no garantiza mayor concordancia en una muestra tan pequena. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en las builds GGUF, disenadas para CPU. El modelo base en safetensors requiere GPU, pero no se especifica VRAM en la informacion disponible.
- RAM pico medida: 3,03 GB (Q4_K_M), 3,39 GB (Q5_K_M) y 4,76 GB (Q8_0), todas con contexto de 4k.
- GPU recomendadas: no disponible; el modelo esta optimizado para CPU.
- Cabe en cualquier equipo consumer con al menos 3-5 GB de RAM libre, incluidos portatiles de gama media.
- Opciones de despliegue: servidor JevAlt (`pip install "jevalt[serve,gguf]"`), llama.cpp, Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub y ModelScope.
- Latencia medida: 10,03 s por peticion en Q4_K_M, 17,33 s en Q5_K_M y 11,58 s en Q8_0, sobre 8 vCPU con 4 hilos.
- Configuracion de carga recomendada: sin mmap y con repacking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wahler-4B (GGUF) | 4,2B | 4k | 92,0% (precision completa, decisiones retenidas) | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub |
| Kev-4B | no disponible | no disponible | 81,1% (decisiones retenidas) | no disponible | no disponible |

La model card solo menciona Kev-4B como referencia comparativa, sin detallar sus especificaciones. No se dispone de informacion sobre otros modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Las instrucciones plantadas en el texto de entrada siguen siendo un caso de fallo documentado; la autorizacion debe mantenerse fuera del modelo.
- El texto largo e irrelevante degrada el rendimiento en las decisiones.
- La aritmetica de fechas es un caso de fallo conocido.
- El razonamiento explicito no mejoro la precision en aleman en las pruebas del autor; se recomienda desactivarlo.
- La calibracion debe reajustarse sobre datos propios antes de fijar umbrales de decision.
- Las builds GGUF no estan evaluadas con benchmarks estandar; la concordancia reportada se basa en 40 decisiones de validacion por cuantizacion, una muestra pequena.
- Las interfaces de chat de llama.cpp, Ollama y LM Studio devuelven texto generado, no decisiones calibradas; para probabilidades calibradas es necesario el servidor JevAlt.
- El modelo esta orientado al aleman; su rendimiento en otros idiomas no esta documentado.
- La model card no detalla sesgos conocidos ni composicion del dataset de entrenamiento, por lo que no es posible evaluar riesgos de sesgo especificos.
- Licencia Apache-2.0: permite uso comercial, pero la model card no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Wahler-4B-GGUF
- Hugging Face (precision completa): https://huggingface.co/eschatialabs/Wahler-4B
- Modelo base: https://huggingface.co/mertkayacs/Wahler-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Repositorio GitHub: https://github.com/mertkayacs/jevalt
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Informe de exportacion: https://huggingface.co/eschatialabs/Wahler-4B-GGUF/blob/main/export-report.json
