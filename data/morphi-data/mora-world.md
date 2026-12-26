# morphi-data/MoRA-World

## Resumen
MoRA-World es un adaptador LoRA publicado por morphi-data que convierte el modelo generativo MiniMax-H3 en un world model condicionado por acciones para manipulacion robotica. En lugar de entrenar un modelo desde cero, se especializa el backbone multimodal MiniMax-H3 (33B, segun el modelo base referenciado SolarWM-H3-33B) mediante un adaptador para predecir video image-to-video condicionado por la accion del robot, que es la senal necesaria para planificar y evaluar politicas en robotica.

El modelo resuelve el problema de disponer de un simulador implicito de bajo coste: dado un estado visual y una accion candidata, genera la trayectoria visual esperada, lo que permite evaluar politicas sin entorno fisico y generar datos sinteticos. Su relevancia es alta porque el pipeline image-to-video esta ampliamente soportado por librerias de difusion y video, y porque el adaptador es ligero en parametros (aunque el repo pesa 23,1 GB, propio de un LoRA sobre un backbone de 33B).

No obstante, la informacion publica disponible del repo es muy limitada: no hay licencias de idiomas declaradas, no hay benchmarks publicados y el acceso esta restringido (gated). Esta ficha refleja unicamente los datos disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base multimodal de generacion de video (MiniMax-H3 / SolarWM-H3-33B); flujo image-to-video action-conditioned |
| Parametros totales | no disponible (modelo base de 33B segun la referencia SolarWM-H3-33B; el adaptador LoRA no detalla rango ni capas) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other" con acceso gated) |
| Formato de pesos | no disponible (repo de 23,1 GB; se infiere pytorch/safetensors por el tag pytorch, no confirmado) |

## Arquitectura y entrenamiento
MoRA-World se estructura como un adaptador LoRA acoplado a MiniMax-H3, y toma como modelo base de partida tanto MiniMaxAI/MiniMax-H3 como junchaoh-cs/SolarWM-H3-33B (33 mil millones de parametros). La tarea declarada es image-to-video condicionado por acciones (action-conditioned video), aplicada a manipulacion robotica y world modeling: a partir de una imagen inicial y una accion, el modelo predice la evolucion visual de la escena.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset (tipos de robots, tareas, datasets de trayectorias), si hubo RLHF/DPO ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco consta informacion sobre el rango del LoRA ni que capas se adaptan.

## Capacidades
- Generacion de video image-to-video condicionado por acciones para manipulacion robotica.
- Prediccion de trayectorias visuales dadas una imagen inicial y una accion candidata (world modeling implicito).
- Aplicable a planificacion de politicas y evaluacion de acciones sin entorno fisico.
- Tags que indican uso en robotica, manipulacion y modelado del mundo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingues: no disponibles (no se declara idioma).
- Capacidades especiales (thinking mode, vision, audio): no disponible. El pipeline image-to-video implica vision, pero no se especifican mas capacidades.

## Casos de uso
- Evaluacion de politicas en simulacion persistente: usar el modelo como world model para generar la evolucion visual de una escena tras aplicar cada accion candidata y puntuar la adherencia al objetivo, reduciendo el coste de simulacion fisica.
- Generacion de datos sinteticos de manipulacion: producir videos de trayectorias condicionadas por acciones para aumentar datasets de entrenamiento de politicas de imitacion en robotica.
- Planificacion por busqueda visual: comparar visualmente varias acciones candidatas antes de ejecutar en el robot real, como paso de validacion.
- Entrenamiento de politicas en mundo simulado: integrar el modelo en entornos simulados para RL o aprendizaje por imitacion offline.
- Validacion de tareas de manipulacion en entornos industriales: previsualizar el resultado probable de una accion antes de enviarla al brazo robotico.
- Investigacion en world models: usar el adaptador como referencia de especializacion LoRA sobre backbones de video para estudiar transferencia de dominio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamano del repo es de 23,1 GB; el backbone referenciado es de 33B, pero no se detalla la cuantizacion ni la memoria exacta de ejecucion.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (pipeline image-to-video; no se enumeran vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. No se proporcionan modelos comparables de la misma categoria ni datos de rendimiento para comparar.

## Limitaciones y advertencias
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el modelo.
- Licencia minimax-h3-community-license-agreement: se deben revisar las clausulas antes de uso comercial o redistribucion.
- Modelo muy reciente (creado y actualizado el 23 de diciembre de 2026): sin pruebas de robustez publicadas, 0 descargas y 0 likes.
- Riesgo de alucinacion visual: no hay datos publicados sobre fidelidad fisica ni tasas de error a largo plazo.
- Sin informacion sobre sesgos conocidos, idiomas ni limitaciones de contexto.
- No se especifica cuantizacion ni formato de pesos; la integracion en pipelines de produccion requerira verificar el formato real.
- Es un adaptador LoRA dependiente de MiniMax-H3/SolarWM-H3-33B; cualquier despliegue debe cargar tambien el backbone correspondiente.
- Falta documentacion de entrenamiento (datasets, tareas, robots), lo que limita saber si el adaptador generaliza fuera del dominio de manipulacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/morphi-data/MoRA-World
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base SolarWM-H3-33B: https://huggingface.co/junchaoh-cs/SolarWM-H3-33B
