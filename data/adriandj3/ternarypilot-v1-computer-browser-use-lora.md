# adriandj3/TernaryPilot-v1-Computer-Browser-Use-LoRA

## Resumen

TernaryPilot v1 es un adaptador LoRA de rango 16 (alpha 32) para el modelo multimodal Ternary-Bonsai-2-9B, publicado por Adrian Ciprian Iancu (usuario adriandj3). Su proposito es dotar al modelo base de capacidades de "computer use" y "browser use": localizacion de elementos en pantalla (GUI grounding), prediccion de la siguiente accion de un agente, lectura de estado de aplicaciones y ejecucion de tareas multi-paso sobre Windows y navegador web.

El adaptador se distribuye en formato GGUF F16 (80 MB) y esta pensado para cargarse con el fork de llama.cpp de PrismML, el mismo que soporta el modelo base ternario (1.58 bits). El modelo base es un transformer multimodal de ~9B parametros con cuantizacion ternaria, y este LoRA se entrena sobre el. La relevancia practica esta en el coste de entrenamiento: el autor lo entreno en una unica GTX 1080 de 8 GB, lo que demuestra que es viable adaptar agentes de GUI en hardware consumer antiguo.

Estado importante: la model card marca esta version como obsoleta (deprecated) y recomienda migrar a TernaryPilot v2, que mantiene los mismos prompts y API (drop-in) pero se entreno desde cero con 60.516 ejemplos. Esta ficha documenta v1 por reproducibilidad y por el detalle de sus resultados, pero para produccion debe considerarse v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (modelo base Ternary-Bonsai-2-9B, cuantizacion ternaria 1.58 bits) |
| Parametros totales | 40.108.032 (adaptador LoRA); modelo base ~9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en F16 (GGUF); modelo base cuantizado ternario (PQ2_0) con proyector de vision Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA F16 de 80 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 en F16, aplicado sobre el modelo base Ternary-Bonsai-2-9B, un transformer multimodal cuyos pesos principales estan cuantizados a 1.58 bits (ternario). El modelo base procesa imagen y texto (pipeline image-text-to-text) mediante un proyector de vision separado, que en el despliegue se carga en Q8_0. El LoRA se inyecta en llama.cpp con el flag `--lora` del fork de PrismML.

El entrenamiento se realizo integramente en una GTX 1080 de 8 GB, segun el autor. Los conjuntos de datos declarados son xlangai/AgentNet, osunlp/Multimodal-Mind2Web, showlab/ShowUI-desktop, agentsea/wave-ui y ServiceNow/GroundCUA. La evaluacion se hizo con decodificacion greedy e imagenes a 1024 tokens, y las capturas de evaluacion se excluyeron del entrenamiento filtrando por hash perceptual. El autor reporta que, con el adaptador a escala 0 fuera de peticiones de GUI, 12 de 12 prompts de chat producen exactamente la misma salida greedy que el modelo base, lo que indica que el LoRA no degrada el comportamiento conversacional general.

## Capacidades

- GUI grounding: dada una captura de pantalla y un objetivo textual ("save file", "the Donate link"), devuelve coordenadas `{"x": ..., "y": ...}` en una rejilla de 0 a 1000.
- Prediccion de siguiente accion: a partir de la tarea, el historial de acciones y la pantalla actual, genera un pensamiento breve y una accion concreta (`click(x=, y=)`, `write("...")`, `press("enter")`, `hotkey("ctrl+s")`, `scroll(-3)`, `done()`, etc.).
- Tareas multi-paso: mantiene el historial y propone el siguiente paso de forma iterativa.
- Lectura de pantalla: identifica la aplicacion o sitio abierto, su estado y el texto relevante.
- Soporte de entornos Windows y web.
- Capacidad multilingue limitada: el modelo declara solo ingles, aunque el autor evalua objetivos en italiano sobre aplicaciones Windows reales.

## Casos de uso

- Automatizacion de tareas de escritorio en Windows: el modelo recibe capturas y devuelve acciones de raton y teclado, lo que permite construir agentes que rellenen formularios, guarden archivos o naveguen menus sin scripting fragil de UI Automation.
- Agentes de navegacion web: con la prediccion de siguiente accion y el grounding sobre capturas, se pueden encadenar pasos para completar flujos en webs reales (busqueda, compra, envio de formularios) manteniendo el historial de acciones.
- Asistencia a usuarios en soporte tecnico: la capacidad de lectura de pantalla permite describir el estado de la aplicacion y guiar al usuario paso a paso, o ejecutar la accion directamente.
- Testing de interfaces GUI: generar acciones candidatas y localizar elementos sirve para pruebas automatizadas de regresion visual en aplicaciones de escritorio.
- Despliegue en hardware de bajos recursos: al ser un LoRA de 80 MB sobre un modelo ternario, encaja en escenarios con poca VRAM (el autor lo entreno y evaluo en una GTX 1080 de 8 GB), util para prototipos locales sin GPU moderna.
- Investigacion en agentes de GUI: sirve como punto de partida reproducible para experimentar con adaptadores sobre modelos ternarios y comparar con el modelo base.
- Extraccion de informacion de pantallas: la lectura de estado y texto importante puede alimentar pipelines de monitorizacion o de documentacion automatica de flujos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Evaluacion en GTX 1080 con el fork de llama.cpp de PrismML, decodificacion greedy, imagenes a 1024 tokens.

| Benchmark | Casos | Modelo base | v1 |
|---|---:|---:|---:|
| ScreenSpot-v2 | 1.272 | 46,5% | 80,5% |
| ScreenSpot-v2 (solo desktop + web) | 771 | 37,0% | 78,6% |
| ScreenSpot-Pro | 423 | 1,7% | 6,4% |
| GUI-360 grounding | 2.000 | 16,9% | 42,2% |
| GUI-360 actions | 1.192 | 0,5% | 17,3% |

Resultados originales sobre subconjuntos propios:

| Prueba | Modelo base | LoRA de grounding anterior | v1 |
|---|---:|---:|---:|
| ScreenSpot-v2, subconjunto estratificado de 200 | 80/200 | 153/200 | 156/200 |
| Apps Windows reales en italiano, 37 objetivos | 2/37 | 13/37 | 15/37 |
| Webs reales, 210 objetivos con cajas DOM | 28/210 | 99/210 | 101/210 |
| Acciones correctas en 145 pasos held-out | 7/145 | 28/145 | 67/145 |
| Acciones correctas Windows (85 pasos) | 7/85 | 15/85 | 41/85 |
| Acciones correctas web (60 pasos) | 0/60 | 13/60 | 26/60 |
| Respuestas en el formato esperado | 131/145 | 93/145 | 145/145 |

Nota del autor: por limite de tiempo de la maquina, ScreenSpot-Pro solo ejecuto los primeros 423 de 1.581 casos en el orden del fichero (no es muestra aleatoria), y GUI-360 actions ejecuto 1.192 de 2.000 casos en orden aleatorio (subconjunto aleatorio).

## Requisitos de hardware

- El adaptador LoRA ocupa 80 MB en F16; el consumo real lo determina el modelo base.
- El autor entreno y evaluo en una GTX 1080 de 8 GB, lo que confirma que el conjunto (base ternario + LoRA) cabe en 8 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas para el modelo base ternario; GPUs modernas (RTX 4090, A100, H100) para mayor throughput.
- Despliegue: fork de llama.cpp de PrismML (`llama-server` con `-m` para el modelo base GGUF, `--mmproj` para el proyector de vision y `--lora` para el adaptador).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TernaryPilot v1 (este) | LoRA 40,1M sobre base ~9B | no disponible | 80,5% | Apache 2.0 | Hugging Face |
| TernaryPilot v2 | no disponible | no disponible | 60,7% | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2-9B (base) | ~9B | no disponible | 46,5% | no disponible | Hugging Face (prism-ml) |

La comparativa con modelos de GUI grounding de mayor tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Version obsoleta: el autor recomienda usar TernaryPilot v2, que es drop-in con los mismos prompts y API.
- Solo declara ingles como idioma; el rendimiento en otros idiomas no esta garantizado (la prueba en italiano sobre Windows obtuvo 15/37).
- Riesgo de alucinacion en coordenadas y en la lectura de pantalla: el grounding en ScreenSpot-Pro es solo del 6,4%, muy bajo para aplicaciones profesionales.
- Las acciones del agente aciertan en 67 de 145 pasos held-out, por lo que requiere supervision o verificacion en produccion.
- Los resultados de ScreenSpot-Pro y GUI-360 actions se obtuvieron sobre subconjuntos parciales, no sobre el benchmark completo.
- Depende de un fork especifico de llama.cpp (PrismML) y de un modelo base ternario; la portabilidad a otros runtimes no esta documentada.
- Longitud de contexto no disponible, lo que limita planificar tareas de muchos pasos.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adriandj3/TernaryPilot-v1-Computer-Browser-Use-LoRA
- Version recomendada (v2): https://huggingface.co/adriandj3/TernaryPilot-v2-Computer-Browser-Use-LoRA
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
- Repositorio de entrenamiento (GitHub): https://github.com/ArtyomITA/bonsai2-ternary-pascal/tree/master/lora-training
- Perfil del autor en GitHub: https://github.com/ArtyomITA
- Perfil del autor en Hugging Face: https://huggingface.co/adriandj3
- LinkedIn del autor: https://www.linkedin.com/in/adrian-ciprian-iancu-a2a477391
- Dataset AgentNet: https://huggingface.co/datasets/xlangai/AgentNet
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Dataset ShowUI-desktop: https://huggingface.co/datasets/showlab/ShowUI-desktop
- Dataset wave-ui: https://huggingface.co/datasets/agentsea/wave-ui
- Dataset GroundCUA: https://huggingface.co/datasets/ServiceNow/GroundCUA
