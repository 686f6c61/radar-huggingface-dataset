# hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc039-learn-1t-2026-12-28-13-41-45

## Resumen

TTT-Discover Inkling 2 Mini (AHC039) es un conjunto de adaptadores LoRA experimentales resultantes de ejecuciones de optimizacion heuristica sobre AtCoder heuristical problems (de ahi el identificador AHC039, correspondiente a un concurso de heuristica de AtCoder), entrenados por el usuario hanspeterlyngsoeraaschoujensen sobre el endpoint gratuito de Inkling 2 Mini de Tinker. No se trata de un modelo base al uso, sino de un artefacto de investigacion: cada directorio de paso incluye los tensores originales de Tinker y un manifiesto para reimportar los pesos mediante la API experimental de subida de pesos externos de Tinker.

El modelo subyacente es `thinkingmachines/Inkling-2-Mini`, un LLM de la familia Inkling de Thinking Machines. El repositorio, de 3,0 GB, cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un experimento de investigacion sin validacion comunitaria.

Su relevancia actual es metodologica: ilustra un flujo de trabajo de "test-time training / discover" (ttt-discover) donde se generan adaptadores LoRA mediante busqueda y optimizacion sobre tareas de programacion heuristica, y se distribuyen los tensores y manifiestos para reproducibilidad o continuacion del entrenamiento. No hay informacion publica sobre evaluaciones de rendimiento ni sobre el proposito final del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base transformer (base: thinkingmachines/Inkling-2-Mini); arquitectura del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (tensores Tinker + manifiesto) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (no un modelo completo) entrenado sobre `thinkingmachines/Inkling-2-Mini` mediante el framework Tinker. El proceso de entrenamiento corresponde a "TTT-Discover" (test-time training discover) con optimizacion heuristica sobre problemas de AtCoder, especificamente AHC039. El optimizador Adam se inicializa desde cero en cada reejecucion; el repositorio incluye los tensores originales de Tinker y un manifiesto que describe la configuracion LoRA necesaria para reimportar los pesos a traves de la API experimental de pesos externos de Tinker.

El archivo excluye el estado del optimizador, los historiales de experimentos y el estado de busqueda, por lo que no permite reanudar el entrenamiento de forma exacta, solo continuar con una nueva inicializacion. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se utilizaron tecnicas de RLHF/DPO; el autor no documenta hiperparametros de LoRA ni el numero de pasos.

## Capacidades

- Adaptador LoRA sobre Inkling 2 Mini para tareas de optimizacion heuristica, especificamente problemas AHC (AtCoder Heuristic Contest).
- Generacion de codigo heuristica y busqueda de soluciones para problemas de optimizacion combinatoria.
- Integracion con Tinker mediante manifiesto de configuracion LoRA.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo thinking: no disponible (la model card no menciona etiquetas think).
- Vision, audio: no disponibles.

## Casos de uso

- Investigacion sobre test-time training: reproducir o continuar procesos de optimizacion heuristica sobre problemas AHC usando el manifiesto incluido y la API de pesos externos de Tinker.
- Estudios de LoRA sobre modelos base de Thinking Machines: comparar la eficacia de adaptadores generados mediante busqueda heuristica frente a ajuste supervisado clasico.
- Participacion en competiciones de heuristica (estilo AtCoder Heuristic Contest): usar los adaptadores como punto de partida para resolver tareas concretas de optimizacion bajo restricciones de tiempo.
- Analisis de infraestructura de pesos externos: validar el flujo de importacion/exportacion de tensores Tinker y su portabilidad a otros frameworks.
- Docencia e investigacion en aprendizaje automatico: ejemplos reproducibles de adaptadores distribuidos con manifiesto, utiles para ensenar gestion de checkpoints LoRA.
- Auditoria de reproducibilidad: base para verificar que las condiciones de reentrenamiento (LoRA config, Adam fresco) son consistentes con las descritas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo (3,0 GB) corresponde a tensores LoRA y manifiestos, no al modelo base, que no se incluye.
- GPU recomendadas: no disponibles. Depende del modelo base Inkling 2 Mini, cuyas especificaciones no estan documentadas en la informacion proporcionada.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: Tinker (endpoint gratuito de Inkling 2 Mini) mediante la API de pesos externos; no hay indicios de soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el artefacto es un adaptador y no un modelo empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TTT-Discover Inkling 2 Mini AHC039 | no disponible | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador LoRA experimental |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo base de Thinking Machines |
| Otros adaptadores ttt-discover | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas publicas comparables en la informacion disponible |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA experimental, no un modelo autonomo: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` y la configuracion LoRA del manifiesto.
- No incluye el estado del optimizador ni el historial de busqueda, por lo que no permite reanudar el entrenamiento original; el Adam se reinicia desde cero.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- No hay datos publicados de evaluacion, ni de sesgos, ni de robustez.
- Orientado especificamente a optimizacion heuristica en el dominio AHC; no se puede asumir generalizacion a otras tareas.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sin soporte documentado en frameworks de inferencia estandar (vLLM, llama.cpp, TGI, Ollama).
- Creado el 2026-12-28: es un artefacto muy reciente, con 0 descargas y 0 likes, sin validacion independiente.
- Limites de contexto e idioma: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc039-learn-1t-2026-12-28-13-41-45
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
