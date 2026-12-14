# mertkayacs/Wahler-4B-GGUF

## Resumen

Wahler-4B-GGUF es la distribucion en formato GGUF de Wahler-4B, un modelo de lenguaje aleman de 4.205.751.296 parametros disenado especificamente para tareas de clasificacion de texto y toma de decisiones ("decision-model") en local. Lo desarrolla Eschatia Labs, un laboratorio de investigacion open source independiente y sin animo de lucro, y la cuantizacion la firma mertkayacs dentro del proyecto JevAlt. El modelo esta pensado para ejecutarse en CPU en equipos modestos: la build Q4_K_M ocupa 2,71 GB en disco y consume 3,03 GB de RAM pico con 4k de contexto.

Su relevancia actual radica en que propone un enfoque distinto al de los LLM generativos generalistas: en lugar de producir texto libre, expone probabilidades de siguiente token para elegir entre opciones predefinidas, con un fichero de calibracion (`calibration.json`) que permite ajustar umbrales. Segun la model card, la version en precision completa alcanza un 92,0 % de exactitud en decisiones alemanas de validacion, frente al 81,1 % de Kev-4B. El modelo base es mertkayacs/Wahler-4B, con licencia Apache-2.0 y soporte de aleman e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 4B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 4k) |
| Tipos de cuantizacion | Q4_K_M (2,71 GB), Q5_K_M (3,08 GB), Q8_0 (4,48 GB); cuantizacion con imatrix |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas, etc.). Se sabe que es un modelo de 4.205.751.296 parametros, cuantizado desde mertkayacs/Wahler-4B, y que su pipeline en el Hub es `text-classification`. La cuantizacion se ha realizado con imatrix y los ficheros GGUF estan preparados para llama.cpp, Ollama y LM Studio.

El entrenamiento se asocia al dataset `mertkayacs/jevalt-data` (tambien referenciado como `eschatialabs/jevalt-data`), orientado a decisiones y clasificacion en aleman. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Como innovacion tecnica destacable, el proyecto JevAlt expone las probabilidades de siguiente token para las opciones candidatas y aplica una calibracion externa (`calibration.json`) para convertir esas probabilidades en decisiones calibradas; el servidor JevAlt lee esas probabilidades a traves de llama-cpp-python.

## Capacidades

- Clasificacion de texto y toma de decisiones con opciones predefinidas (choice), devolviendo etiqueta y puntuacion de confianza.
- Enrutamiento de tickets y triage en aleman (por ejemplo, asignar un ticket a Abrechnung, Technischer Support, Vertrieb o Konto).
- Etiquetado (tagging) y categorizacion de documentos.
- Modo de razonamiento opcional (`reasoning` on/off); la model card recomienda desactivarlo en aleman porque no mejoro la exactitud en las pruebas de fecha, numero y politica.
- Opcion de abstencion (`abstain`) para casos en los que el modelo no debe decidir.
- Soporte de aleman e ingles.
- Ejecucion en CPU con llama.cpp, Ollama y LM Studio; API compatible con endpoints mediante el servidor JevAlt (`/v1/systemone`).
- No se mencionan capacidades de generacion de codigo, matematicas, vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Enrutamiento de tickets de soporte en aleman: el modelo recibe el texto del ticket y un conjunto de categorias (por ejemplo, facturacion, soporte tecnico, ventas, cuenta) y devuelve la opcion mas probable con su puntuacion. La model card incluye un ejemplo real con un ticket de facturacion duplicada que se clasifica como "Abrechnung" con 0,9176 de confianza.
- Triage de correo entrante: clasificar mensajes de clientes en bandejas o equipos sin necesidad de un LLM generativo, con bajo consumo de RAM (3,03 GB en Q4_K_M) y ejecucion en CPU.
- Etiquetado de documentos y contenidos: asignar etiquetas a articulos, formularios o registros en aleman dentro de pipelines de procesamiento por lotes.
- Moderacion y clasificacion de contenido: decidir entre categorias predefinidas con umbrales ajustados mediante recalibracion sobre datos propios.
- Automatizacion on-device en entornos con privacidad estricta: al ejecutarse en local con llama.cpp u Ollama, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.
- Clasificacion de bajo coste en produccion: con 10,03 segundos por peticion en Q4_K_M sobre una maquina de 8 vCPU (medicion de la model card), es adecuado para cargas asincronas o por lotes mas que para tiempo real estricto.
- Decisiones con abstenccion: en flujos donde es preferible derivar a un humano cuando la confianza es baja, usando la opcion `abstain` y la calibracion externa.

## Benchmarks y rendimiento

| Modelo | Exactitud en decisiones alemanas de validacion |
|---|---|
| Wahler-4B (precision completa) | 92,0 % |
| Kev-4B | 81,1 % |

La comparativa es en precision completa; la model card indica que la concordancia de los GGUF se mide por separado. Los datos de concordancia de cuantizacion (40 decisiones de validacion por cuantizacion) son:

| Fichero | Tamano | Concordancia con opcion seleccionada | Brecha maxima de probabilidad | Segundos por peticion | RAM pico |
|---|---|---|---|---|---|
| Q4_K_M | 2,71 GB | 97,5 % | 0,3419 | 10,03 | 3,03 GB |
| Q5_K_M | 3,08 GB | 95,0 % | 0,1494 | 17,33 | 3,39 GB |
| Q8_0 | 4,48 GB | 97,5 % | 0,0315 | 11,58 | 4,76 GB |

Las mediciones de RAM y velocidad se realizaron en un proceso nuevo sobre una maquina de 8 vCPU de Hugging Face, con 4 hilos, contexto de 4k, sin mmap y con repacking activado. La propia model card advierte que mas precision no garantiza mayor concordancia en una muestra tan pequena.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,03 GB de RAM pico con Q4_K_M y contexto de 4k; 3,39 GB con Q5_K_M; 4,76 GB con Q8_0.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta orientado a ejecucion en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4-5 GB de memoria libre para Q4_K_M, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub (`mertkayacs/wahler-4b`) y el servidor JevAlt (`pip install "jevalt[serve,gguf] @ git+https://github.com/mertkayacs/jevalt"`).
- Latencia y throughput estimados: 10,03 s por peticion en Q4_K_M, 17,33 s en Q5_K_M y 11,58 s en Q8_0, medidos en 8 vCPU con 4 hilos y contexto de 4k.
- Configuracion de carga recomendada en los ficheros: sin mmap y con repacking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en decisiones alemanas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wahler-4B (precision completa) | 4,2B | no disponible | 92,0 % | Apache-2.0 | Hugging Face |
| Wahler-4B-GGUF (este modelo) | 4,2B | no disponible | 97,5 % de concordancia con precision completa en Q4_K_M (40 decisiones) | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 81,1 % | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Las instrucciones plantadas (prompt injection), el texto largo irrelevante y la aritmetica de fechas siguen siendo casos de fallo segun la model card.
- La autorizacion debe mantenerse fuera del modelo; no debe usarse para decisiones de control de acceso.
- Es necesario recalibrar (`calibration.json`) sobre datos propios antes de fijar umbrales.
- El modo de razonamiento no mejoro la exactitud en aleman en las pruebas de fecha, numero y politica; se recomienda desactivarlo.
- El widget del Hub registra una respuesta en precision completa, no de la cuantizacion.
- La concordancia de cuantizacion se midio sobre solo 40 decisiones de validacion por cuantizacion, por lo que es una comprobacion orientativa y no un benchmark.
- Los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado; para la API Jev y decisiones calibradas hay que usar el servidor JevAlt.
- El modelo esta orientado a clasificacion y decisiones, no a generacion de texto libre; su ambito linguistico se limita a aleman e ingles.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mertkayacs/Wahler-4B-GGUF
- Modelo base en precision completa: https://huggingface.co/eschatialabs/Wahler-4B
- Repositorio GitHub de JevAlt: https://github.com/mertkayacs/jevalt
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmarks: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
