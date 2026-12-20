# mertkayacs/Karar-4B-GGUF

## Resumen

Karar-4B-GGUF es la distribucion cuantizada en formato GGUF de Karar-4B, un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por Eschatia Labs, un laboratorio de investigacion en IA open source independiente y sin animo de lucro. El modelo esta disenado especificamente para tareas de clasificacion de texto y toma de decisiones ("decision model") en turco, con soporte secundario de ingles, y esta pensado para ejecutarse en CPU de forma local.

A diferencia de los LLM generativos convencionales, Karar-4B se utiliza como un clasificador de opciones: recibe un texto y una lista de acciones etiquetadas, y selecciona la siguiente accion en una sola pasada. El autor reporta una precision del 96,8% en decisiones turcas retenidas (frente al 87,1% de Kev-4B), y la version cuantizada Q4_K_M mantiene un 96,7% de acuerdo con la seleccion de la version en precision completa.

El modelo es relevante porque demuestra que un modelo de ~4B puede ofrecer decisiones calibradas y ejecutables en hardware de consumo sin GPU, con un pico de RAM de 3,03 GB en cuantizacion Q4_K_M a 4k de contexto. Su licencia Apache-2.0 y su integracion con llama.cpp, Ollama, LM Studio y Docker lo hacen directamente desplegable en entornos de produccion locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer derivado de Karar-4B; detalles de arquitectura no especificados en la informacion) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens (4k, segun las mediciones de RAM del autor) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.). Se sabe que Karar-4B-GGUF es una cuantizacion del modelo mertkayacs/Karar-4B, con relacion `base_model_relation: quantized` y `quantized_by: mertkayacs`. El pipeline declarado es `text-classification`, y el modelo se distribuye con un archivo `calibration.json` que el servidor JevAlt aplica para obtener probabilidades de decision calibradas.

El entrenamiento se realizo sobre el dataset `mertkayacs/jevalt-data` (tambien referenciado como `eschatialabs/jevalt-data`), que forma parte del proyecto JevAlt: "Small Decision Models for English, Turkish and German". No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se utilizaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de un modelo de ~4B como clasificador de opciones con calibracion de probabilidades, midiendo el "selected-option agreement" frente a la version en precision completa sobre 61 decisiones de validacion por cuantizacion.

## Capacidades

- Clasificacion de texto y toma de decisiones por seleccion de opciones etiquetadas (routing, tagging, triage).
- Generacion de texto conversacional (el modelo es "conversational" segun los tags).
- Salida de probabilidades calibradas por opcion mediante el servidor JevAlt y `calibration.json`.
- Soporte de razonamiento opcional mediante etiquetas think (campo `reasoning` en el ejemplo de la model card).
- Capacidad de abstenerse (`abstain: false` en el ejemplo de la model card).
- Integracion con tool calling a traves de la arquitectura de acciones etiquetadas de localdive (el modelo elige la siguiente accion de una lista).
- Capacidades multilingues limitadas a turco e ingles.
- Ejecucion en CPU via llama.cpp, Ollama, LM Studio y Docker.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista de equipos etiquetados (Fatura, Teknik destek, Satis, Hesap) y devuelve la opcion mas probable con su probabilidad calibrada. El ejemplo de la model card muestra una puntuacion de 0,913536 para "Fatura" en un ticket de facturacion duplicada.
- Triage de correo y mensajes en turco: clasificacion automatica de la intencion del usuario para derivar a colas de atencion, con umbrales ajustados mediante recalibracion sobre datos propios.
- Agente de decision en localdive: el modelo actua como "decision model" en el proyecto localdive, una alternativa local y open source a OpenAI Skydive, eligiendo la siguiente accion etiquetada en cada paso del flujo.
- Clasificacion de documentos y etiquetado masivo en CPU: procesamiento por lotes en maquinas sin GPU gracias a un pico de RAM de 3,03 GB con Q4_K_M a 4k de contexto.
- Moderacion y filtrado de contenido en turco: asignacion de categorias predefinidas a textos de usuario en entornos on-device.
- Automatizacion de back-office: seleccion de acciones en flujos de facturacion, reembolsos o cambios de cuenta sin depender de APIs en la nube.
- Despliegue en entornos con requisitos de privacidad: ejecucion completamente local con llama.cpp, Ollama o LM Studio, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

| Metrica | Q4_K_M | Q5_K_M | Q8_0 | Precision completa |
|---|---|---|---|---|
| Tamano del archivo | 2,71 GB | 3,08 GB | 4,48 GB | no disponible |
| Acuerdo de opcion seleccionada | 96,7% | 100,0% | 100,0% | referencia |
| Brecha maxima de probabilidad | 0,1430 | 0,1154 | 0,0396 | referencia |
| Segundos por peticion | 15,74 | 28,17 | 18,56 | no disponible |
| Pico de RAM | 3,03 GB | 3,39 GB | 4,77 GB | no disponible |
| Ajuste de carga | no mmap, repack on | no mmap, repack on | no mmap, repack on | no aplica |

Precision en decisiones turcas retenidas del pipeline de entrenamiento: 96,8% para Karar-4B en precision completa frente a 87,1% para Kev-4B. El acuerdo de opcion seleccionada se midio sobre 61 decisiones de validacion por cuantizacion, y el autor advierte que es una comprobacion de cuantizacion, no una puntuacion de benchmark. Las mediciones de RAM y velocidad se realizaron en una maquina HF de 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el pico de RAM de 3,03 GB (Q4_K_M) y 4,77 GB (Q8_0) sirve como referencia de memoria minima.
- GPU recomendadas: no disponibles en la informacion; el modelo esta optimizado para ejecucion en CPU.
- Cabe en GPU de consumo: si, con 4 GB o mas de VRAM para Q4_K_M y 5 GB o mas para Q8_0, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub (`mertkayacs/karar-4b`), servidor JevAlt (`jevalt serve`), ModelScope y Kaggle.
- Latencia y throughput: 15,74 s por peticion con Q4_K_M, 28,17 s con Q5_K_M y 18,56 s con Q8_0, medidos en 8 vCPU con 4 hilos y contexto de 4k.
- Pico de RAM: 3,03 GB (Q4_K_M), 3,39 GB (Q5_K_M), 4,77 GB (Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en decisiones turcas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B (precision completa) | ~4,2B | 4k | 96,8% | Apache-2.0 | Hugging Face (eschatialabs/Karar-4B) |
| Kev-4B | no disponible | no disponible | 87,1% | no disponible | no disponible en la informacion |
| Deem-4B | no disponible | no disponible | no disponible | no disponible | orientado a ingles, segun la model card |
| Wahler-4B | no disponible | no disponible | no disponible | no disponible | orientado a aleman, segun la model card |

Deem-4B y Wahler-4B son los modelos hermanos del proyecto JevAlt para ingles y aleman respectivamente. No se dispone de datos de parametros, contexto ni rendimiento para ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas generativas: el modelo esta disenado para clasificacion y seleccion de opciones, no para generacion libre fiable.
- Sensibilidad a instrucciones plantadas: la model card advierte que las instrucciones plantadas ("planted instructions") siguen siendo un problema.
- Texto irrelevante largo: el rendimiento puede degradarse con textos largos e irrelevantes.
- Aritmetica de fechas: la model card indica que la aritmetica de fechas sigue siendo una limitacion.
- Calibracion: es necesario recalibrar sobre datos propios antes de fijar umbrales de decision.
- Contexto limitado a 4k tokens, lo que restringe documentos largos.
- Idiomas limitados a turco e ingles; no hay soporte declarado de castellano.
- Las mediciones de acuerdo de cuantizacion se basan en una muestra pequena (61 decisiones por cuantizacion) y no constituyen un benchmark.
- El modelo esta especializado en decisiones; su uso como LLM generativo general no esta validado.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mertkayacs/Karar-4B-GGUF
- Modelo base en precision completa: https://huggingface.co/eschatialabs/Karar-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/karar-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive (GitHub): https://github.com/EschatiaLabs/localdive
- localdive (sitio): https://localdive.info
- Juego Emberwick: https://emberwick.mertkayacs.com
- Contacto de patrocinio: founders@eschatialabs.com
