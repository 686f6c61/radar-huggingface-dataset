# DAGroup-PKU/HumanWAM-Vanilla-RoboDojo

## Resumen

HumanWAM-Vanilla-RoboDojo es un checkpoint de post-entrenamiento perteneciente a la familia HumanWAM (world-action model) del grupo DAGroup-PKU, orientado a control robotico en el benchmark RoboDojo. Se construye sobre el modelo base HumanWAM-Vanilla-Base, que parte de un preentrenamiento con datos egocentricos humanos y una adaptacion multivista EgoPro, y se afina con 3.500 demostraciones roboticas para la tarea concreta de RoboDojo.

El modelo se publica bajo la etiqueta de pipeline robotics y la categoria world-action-model, lo que indica que combina la prediccion de dinamica del entorno (world model) con la generacion de acciones (action model) para politicas de manipulacion. La model card reporta un exito medio del 14,17 % y una puntuacion media de progreso de 19,00 en RoboDojo, si bien estos resultados proceden del manuscrito asociado y no estan vinculados a ningun checkpoint publicado.

Es relevante ahora porque forma parte de una coleccion abierta (Open-HumanScale) que busca trasladar el aprendizaje a partir de video egocentrico humano a politicas roboticas reales con pocas demostraciones. No obstante, el repositorio es un marcador de posicion solo de README: no contiene pesos, configuraciones ni estadisticas de normalizacion, por lo que hoy no es ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | world-action model (world model + action model); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento

La informacion disponible describe HumanWAM-Vanilla-RoboDojo como un world-action model derivado de HumanWAM-Vanilla-Base mediante un pipeline de tres etapas: preentrenamiento con datos egocentricos humanos, adaptacion multivista EgoPro y post-entrenamiento con 3.500 demostraciones roboticas especificas de RoboDojo. No se detalla el tipo de backbone (transformer, MoE o hibrido), el numero de parametros ni la composicion exacta del dataset de entrenamiento mas alla de su origen en Open-HumanScale-50K.

El modelo base se distribuye como DAGroup-PKU/HumanWAM-Vanilla-Base y el dataset asociado es DAGroup-PKU/Open-HumanScale-50K. No se especifica si hubo RLHF, DPO u otras tecnicas de alineacion, ni innovaciones como decodificacion especulativa o atencion lineal. La model card indica que las convenciones de accion se documentaran junto con el checkpoint seleccionado y sus recursos de normalizacion correspondientes.

## Capacidades

- Control robotico mediante politicas de world-action model orientadas a tareas de manipulacion en RoboDojo.
- Prediccion de dinamica del entorno (world model) combinada con generacion de acciones.
- Post-entrenamiento con demostraciones roboticas (3.500 episodios) para adaptacion a una tarea concreta.
- Aprendizaje a partir de video egocentrico humano como fuente de preentrenamiento.
- Adaptacion multivista EgoPro para integracion de multiples camaras.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idioma declarado: en).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en world-action models: el checkpoint sirve como referencia para reproducir el pipeline de preentrenamiento egocentrico, adaptacion EgoPro y post-entrenamiento en RoboDojo, aunque hoy no sea ejecutable.
- Benchmarking de politicas roboticas: permite comparar el rendimiento reportado (14,17 % de exito medio) con otras politicas en RoboDojo una vez publicados los pesos.
- Transferencia desde video humano a robot: util para estudiar cuanto conocimiento egocentrico se retiene tras el post-entrenamiento con pocas demostraciones.
- Desarrollo de pipelines de manipulacion multivista: la adaptacion EgoPro sugiere uso en entornos con varias camaras, pendiente de validacion con pesos reales.
- Base para fine-tuning en nuevas tareas: al derivar de HumanWAM-Vanilla-Base, podria servir de punto de partida para otros dominios roboticos, sujeto a la disponibilidad futura de pesos y licencia.
- Docencia y divulgacion: el repositorio documenta el flujo de publicacion de la familia HumanWAM y puede usarse como ejemplo metodologico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Exito medio (%) en RoboDojo | 14,17 |
| Puntuacion media de progreso | 19,00 |

Estos resultados son los reportados en el manuscrito y no estan vinculados a un checkpoint publicado en el repositorio. No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se han publicado pesos ni tamano).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el pipeline es robotics y no hay paquete ejecutable.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumanWAM-Vanilla-RoboDojo | no disponible | no disponible | 14,17 % exito medio en RoboDojo | no disponible | solo README, sin pesos |
| HumanWAM-Vanilla-RoboTwin | no disponible | no disponible | no disponible | no disponible | no disponible |
| HumanWAM-Goal-RoboTwin | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- El repositorio es un marcador de posicion solo de README: no contiene pesos, configuraciones, estadisticas de normalizacion ni recursos de inferencia.
- Los resultados reportados (14,17 % de exito, 19,00 de progreso) no estan vinculados a ningun checkpoint publicado y deben tratarse como cifras del manuscrito.
- Licencia no disponible: no puede confirmarse el uso comercial.
- Idioma declarado unicamente en ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion y sesgos: no evaluable sin pesos ni documentacion adicional.
- Convenciones de accion pendientes de documentacion; sin ellas no es posible integrar el modelo en un stack robotico.
- El estado del run y la seleccion de checkpoint figuran como pendientes de confirmacion por parte de los autores.

## Enlaces

- Hugging Face: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-RoboDojo
- Modelo base: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-Base
- Dataset: https://huggingface.co/datasets/DAGroup-PKU/Open-HumanScale-50K
- Coleccion Open-HumanScale: https://huggingface.co/collections/DAGroup-PKU/open-humanscale
- Paper (arXiv): https://arxiv.org/abs/2611.06817
- Codigo (GitHub): https://github.com/DAGroup-PKU/HumanNet/tree/Open-HumanWAM/humanwam_vanilla
- Pagina del proyecto: https://dagroup-pku.github.io/open-humanscale/
- Modelo relacionado: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-RoboTwin
- Modelo relacionado: https://huggingface.co/DAGroup-PKU/HumanWAM-Goal-RoboTwin
