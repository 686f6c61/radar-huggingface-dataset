# mradermacher/Sleight-2B-GGUF

## Resumen

Sleight-2B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Sleight-2B, un modelo de ~1.940 millones de parametros desarrollado por el usuario xyrod6 y orientado a tareas de computer use, es decir, agentes que operan interfaces graficas (GUI) en macOS y Windows mediante acceso a arboles de accesibilidad (AX). La cuantizacion ha sido realizada por mradermacher, que publica el repositorio bajo licencia Apache 2.0.

El modelo se ha entrenado con datasets especificos de interaccion GUI (macpaw-research/Screen2AX-Tree, Screen2AX-Task y UiPad), lo que lo posiciona como una herramienta especializada para automatizar control de escritorio, testing de interfaces y flujos de accesibilidad asistida. Su tamano compacto (2B) permite ejecutarlo en GPU de consumo, y la disponibilidad de cuantizaciones desde Q2_K hasta f16, ademas de un proyector multimodal (mmproj), facilita su despliegue en entornos locales con llama.cpp y herramientas compatibles.

Su relevancia actual radica en la combinacion de un modelo pequeno, licencia permisiva y foco en agentes GUI, un nicho habitualmente dominado por modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector mmproj, segun la presencia de ficheros mmproj en el repo) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y proyector multimodal mmproj en Q8_0 y f16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base (tipo de transformer, atencion, etc.). El repositorio si indica que el modelo original xyrod6/Sleight-2B se distribuye para la libreria transformers y que esta version es una conversion a GGUF con cuantizacion estatica; la presencia de ficheros mmproj-Q8_0 y mmproj-f16 confirma que se trata de un modelo multimodal con proyector visual, necesario para procesar capturas de pantalla junto con texto.

Los datasets de entrenamiento citados (Screen2AX-Tree, Screen2AX-Task y UiPad), todos de macpaw-research, apuntan a un entrenamiento centrado en la relacion entre pantalla (screen) y arbol de accesibilidad (AX), asi como en tareas de interaccion sobre UI. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares.

## Capacidades

- Razonamiento sobre interfaces graficas: interpretacion de capturas de pantalla y arboles de accesibilidad para localizar y operar elementos de UI.
- Agentes GUI multi-paso: ejecucion de tareas encadenadas sobre escritorio (clics, escritura, navegacion) en macOS y Windows.
- Soporte multimodal: el proyector mmproj habilita entrada de imagen junto con texto.
- Conversacion: el repositorio se etiqueta como conversational.
- Ingles como unico idioma declarado.
- No hay informacion sobre soporte de tool calling, function calling, modo thinking o capacidades de audio.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio: el modelo puede interpretar la pantalla y el arbol de accesibilidad para completar formularios o navegar menus en macOS y Windows, reduciendo la necesidad de scripts fragiles basados en coordenadas.
- Testing de interfaces graficas: integrado en pipelines de QA, genera y ejecuta acciones sobre la UI de una aplicacion para validar flujos de usuario de forma automatica.
- Asistentes de accesibilidad: ayuda a usuarios con dificultades motoras a ejecutar acciones sobre la interfaz mediante instrucciones en lenguaje natural.
- Agentes de soporte remoto: diagnosticar el estado de la pantalla de un usuario y proponer o ejecutar pasos de resolucion dentro de una sesion asistida.
- Automatizacion de back-office en entornos Windows/macOS: procesos como extraccion de datos de aplicaciones de escritorio legacy sin API.
- Investigacion en agentes computer use: modelo pequeno y de licencia Apache 2.0 util como baseline o componente ligero en experimentos de agentes GUI, gracias a la variedad de cuantizaciones y a su ejecucion en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU o GPU con llama.cpp u otros motores compatibles con GGUF.
- VRAM estimada segun cuantizacion (solo pesos del modelo, sin contar KV cache ni el proyector): Q2_K ~1,1 GB; Q4_K_M ~1,4 GB; Q8_0 ~2,2 GB; f16 ~4,0 GB. Anadir ~0,5 GB (mmproj Q8_0) u ~0,8 GB (mmproj f16) si se usa la entrada multimodal.
- Cabe con holgura en GPU de consumo: RTX 3060/4060 (8 GB), RTX 4070, RTX 4090, e incluso en GPUs con 4 GB usando cuantizaciones Q4 o inferiores.
- GPU de datacenter (A100, H100) no son necesarias; el modelo es apto para ejecucion local.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), servidores compatibles con GGUF; el modelo base puede servirse con transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sleight-2B-GGUF | ~1,94B | no disponible | Computer use / GUI agent multimodal | Apache 2.0 | GGUF en Hugging Face |
| Modelos GUI-agent de mayor tamano (p. ej. familia Qwen2-VL o similares) | no disponible en esta ficha | no disponible | Vision-lenguaje general | variable | Hugging Face |
| Modelos de 2B de proposito general (p. ej. Gemma 2B, Phi-2) | ~2B | no disponible | Texto general | variable | Hugging Face |

No se dispone de datos de benchmarks ni de una comparativa detallada con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ingles: no se declara soporte de otros idiomas, incluido el castellano.
- Entrenado para macOS y Windows; el comportamiento en otros sistemas (Linux) no esta documentado.
- Al ser un modelo de 2B, es esperable una capacidad limitada de razonamiento general fuera del dominio GUI; no hay evaluaciones publicadas que lo confirmen.
- Riesgo de alucinacion en la identificacion de elementos de interfaz: conviene validar las acciones antes de ejecutarlas en entornos productivos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad; el autor recomienda Q4_K_S y Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad.
- No hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base (xyrod6/Sleight-2B) por si anade condiciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sleight-2B-GGUF
- Modelo base: https://huggingface.co/xyrod6/Sleight-2B
- Pagina de descargas del autor: https://hf.tst.eu/model#Sleight-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree, https://huggingface.co/datasets/macpaw-research/Screen2AX-Task, https://huggingface.co/datasets/macpaw-research/UiPad
