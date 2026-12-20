# mertkayacs/Wahler-4B-GGUF

## Resumen
Wahler-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Wahler-4B, un modelo de lenguaje aleman de ~4.200 millones de parametros desarrollado por Eschatia Labs y publicado por el usuario mertkayacs. Su proposito no es la generacion libre de texto, sino la clasificacion y la toma de decisiones: recibe un contexto y una lista de opciones etiquetadas, y devuelve cual de ellas es la mas adecuada junto con su probabilidad calibrada.

El modelo esta disenado para ejecutarse en CPU con llama.cpp, Ollama o LM Studio, con un consumo de pico de unos 3,03 GB de RAM en cuantizacion Q4_K_M y contexto de 4.000 tokens. Se ofrece en tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) y se integra con el framework JevAlt y con localdive, un servidor local de decisiones alternativo a los servicios en la nube.

Su relevancia radica en que cubre un nicho poco atendido: modelos pequenos, alemanes y orientados a clasificacion con probabilidades calibradas, ejecutables en hardware modesto sin envio de datos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; no se especifica en la informacion) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las pruebas de RAM se hicieron con contexto de 4.000 tokens) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento
No se proporcionan detalles sobre la arquitectura interna del modelo base Wahler-4B (tipo de transformer, atencion, capas) ni sobre el numero de tokens de entrenamiento o la composicion del dataset. El autor indica que el modelo esta entrenado sobre el dataset `mertkayacs/jevalt-data` y que se apoya en un proceso de calibracion de probabilidades: el servidor JevAlt lee las probabilidades del siguiente token mediante llama-cpp-python y aplica un fichero `calibration.json` para obtener decisiones calibradas.

La innovacion tecnica principal no esta en la arquitectura, sino en el paradigma de uso: en lugar de generar texto libre, el modelo recibe un contexto y un conjunto de opciones etiquetadas y devuelve la opcion seleccionada con su distribucion de probabilidad. El autor recomienda recalibrar sobre datos propios antes de fijar umbrales de decision.

## Capacidades
- Clasificacion de texto y toma de decisiones entre opciones etiquetadas (routing, tagging, triage).
- Generacion de texto basica mediante endpoints de chat de llama.cpp, Ollama y LM Studio.
- Salida con probabilidades calibradas por opcion (integracion con el servidor JevAlt).
- Soporte multilingue limitado a aleman e ingles.
- Capacidad de abstraste (el widget incluye el campo `abstain`).
- Modo de razonamiento desactivable (`reasoning: off` en el ejemplo del widget).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso
- Enrutamiento de tickets de soporte en aleman: el modelo recibe el texto del ticket y una lista de equipos (Abrechnung, Technischer Support, Vertrieb, Konto) y devuelve el equipo asignado con su probabilidad; el ejemplo del widget muestra una puntuacion de 0,917 para Abrechnung.
- Triage de correo entrante: clasificacion de mensajes en categorias etiquetadas antes de derivarlos a un agente humano, con umbral de confianza ajustable.
- Etiquetado de datos en pipelines de anotacion: asignacion automatica de etiquetas a grandes volumenes de texto aleman en CPU, sin coste de API.
- Moderacion de contenido en aleman: seleccion de la categoria adecuada entre opciones predefinidas con probabilidades calibradas.
- Agentes locales con localdive: el modelo actua como decisor que elige la siguiente accion etiquetada en un bucle de ejecucion local, alternativa a servicios en la nube.
- Clasificacion en dispositivos con recursos limitados (on-device): con Q4_K_M cabe en 3,03 GB de RAM, lo que permite desplegarlo en portatiles o equipos sin GPU.
- Clasificacion de formularios y solicitudes: seleccion de la categoria de una peticion entre un conjunto cerrado de opciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en decisiones alemanas retenidas (Wahler-4B full precision) | 92,0 % |
| Precision en decisiones alemanas retenidas (Kev-4B) | 81,1 % |
| Acuerdo de opcion seleccionada Q4_K_M vs full precision | 97,5 % (40 decisiones de validacion) |
| Acuerdo de opcion seleccionada Q5_K_M vs full precision | 95,0 % (40 decisiones de validacion) |
| Acuerdo de opcion seleccionada Q8_0 vs full precision | 97,5 % (40 decisiones de validacion) |
| Brecha maxima de probabilidad Q4_K_M | 0,3419 |
| Brecha maxima de probabilidad Q5_K_M | 0,1494 |
| Brecha maxima de probabilidad Q8_0 | 0,0315 |
| Segundos por peticion Q4_K_M | 10,03 |
| Segundos por peticion Q5_K_M | 17,33 |
| Segundos por peticion Q8_0 | 11,58 |

Las mediciones de RAM y velocidad se realizaron en una maquina de Hugging Face con 8 vCPU, 4 hilos, contexto de 4.000 tokens, sin mmap y con repacking activado. El acuerdo de opcion seleccionada es una comprobacion de cuantizacion, no una puntuacion de benchmark.

## Requisitos de hardware
- VRAM/RAM estimada: 3,03 GB de pico en Q4_K_M, 3,39 GB en Q5_K_M y 4,76 GB en Q8_0 (contexto de 4.000 tokens).
- GPU recomendadas: no se especifican; el modelo esta orientado a ejecucion en CPU.
- Cabe en GPU de consumo: no se documenta; por tamano cabria en GPUs consumer con al menos 4-5 GB de VRAM, pero no hay datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub, ModelScope, Kaggle y el servidor JevAlt (`jevalt serve`).
- Latencia y throughput: entre 10 y 17 segundos por peticion en CPU de 8 vCPU con 4 hilos (segun cuantizacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wahler-4B-GGUF | ~4,2 B | no disponible | 92,0 % en decisiones alemanas (full precision) | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub |
| Kev-4B | no disponible | no disponible | 81,1 % en decisiones alemanas | no disponible | mencionado en la model card |
| Deem-4B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card (ingles) |
| Karar-4B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card (turco) |

Los tres modelos comparables pertenecen a la misma familia JevAlt del mismo autor y cubren ingles (Deem-4B), turco (Karar-4B) y aleman (Wahler-4B). No se dispone de datos de parametros, contexto ni licencia de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta orientado a clasificacion y decisiones, no a generacion abierta de texto de alta calidad.
- Soporte idiomatico limitado a aleman e ingles; no se garantiza rendimiento en otros idiomas.
- Las probabilidades requieren recalibracion sobre datos propios antes de fijar umbrales de decision.
- El acuerdo de cuantizacion se midio sobre solo 40 decisiones de validacion, una muestra pequena.
- Mayor precision no garantiza mayor acuerdo (Q5_K_M obtuvo 95,0 % frente a 97,5 % de Q4_K_M y Q8_0).
- Los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado, no decisiones calibradas; para el API JevAlt se necesita el servidor JevAlt.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.

## Enlaces
- Hugging Face: https://huggingface.co/mertkayacs/Wahler-4B-GGUF
- Modelo base full precision: https://huggingface.co/eschatialabs/Wahler-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Repositorio localdive: https://github.com/EschatiaLabs/localdive
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Benchmarks: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Sitio de localdive: https://localdive.info
- Play Emberwick: https://emberwick.mertkayacs.com
