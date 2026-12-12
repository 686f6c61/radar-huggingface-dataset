# LunLi/act_cup_stacking_r3s

## Resumen

ACT (Action Chunking Transformer) para apilado de vasos (cup stacking), publicado por el usuario LunLi como parte de un curso de IA fisica. Se trata de un modelo de politica robotica (vision-lenguaje-accion, aunque sin componente linguistico) entrenado con la libreria LeRobot de Hugging Face sobre el dataset propio `LunLi/cup_stacking_r3`, generado en Isaac Sim. El checkpoint parte de un entrenamiento base de 50.000 pasos y se afina durante 20.000 pasos adicionales con aumento de datos basado en frames obsoletos (stale-frame augmentation).

El modelo resuelve una tarea concreta de manipulacion: apilar vasos en un entorno simulado. No es un modelo de proposito general, sino un artefacto de investigacion reproducible que sirve como linea base (baseline) antes de una cuarta ronda de entrenamiento. Su relevancia es metodologica: documenta una receta de entrenamiento concreta (ACT + temporal ensembling + re-planificacion cada 20 pasos) y ofrece resultados de evaluacion oficial medidos sobre multiples semillas, lo que permite comparar variantes.

Con 51,67 millones de parametros y un repositorio de 0,2 GB, es un modelo pequeno y ligero, disenado para inferencia en tiempo real en robots simulados o reales de bajo coste. La model card indica explicitamente que se conserva para comparacion con el checkpoint de la ronda 4, que es el envio definitivo del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | LunLi/cup_stacking_r3 |
| Pasos de entrenamiento | 50.000 (base) + 20.000 (fine-tuning con stale-frame augmentation) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de politica visomotora basada en transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales, en lugar de acciones individuales paso a paso. El modelo consume imagenes de camara y el estado del robot, y emite un bloque de acciones futuras que se ejecutan de forma abierta o con ensamblado temporal.

El entrenamiento se realizo en dos fases: una base de 50.000 pasos sobre el dataset `LunLi/cup_stacking_r3`, seguida de un fine-tuning de 20.000 pasos con aumento de datos de frames obsoletos (stale-frame augmentation), una tecnica que introduce desfases temporales en las observaciones para hacer la politica mas robusta a latencias de inferencia y a frames retrasados. El dataset se genero en Isaac Sim, segun las etiquetas del repositorio.

La configuracion de inferencia incluye dos variantes: la raiz usa temporal ensembling con `n_action_steps=1` y coeficiente 0,01; la carpeta `h20/config.json` replanifica cada 20 pasos. La model card advierte que, para ejecutar la variante h20, hay que copiar la carpeta y colocar el fichero de configuracion en la copia, sin sobrescribir el `config.json` raiz. No se documentan detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control visomotor para manipulacion robotica: predice chunks de acciones a partir de observaciones visuales y estado del robot.
- Ejecucion de la tarea de apilado de vasos (cup stacking) en entornos simulados tipo Isaac Sim.
- Ensamblado temporal de acciones (temporal ensembling) para suavizar la ejecucion y reducir ruido en las predicciones.
- Replanificacion periodica configurable (variante h20, cada 20 pasos).
- Robustez a frames obsoletos o retrasados gracias al aumento de datos aplicado en el fine-tuning.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual.
- No tiene capacidades multilingues, de vision general, audio ni modo thinking: es una politica robotica especializada, no un modelo de lenguaje.

## Casos de uso

- Linea base reproducible para experimentos de apilado de vasos: sirve para comparar el efecto de cambios en la receta de entrenamiento frente al checkpoint de la ronda 4 (`LunLi/act_cup_stacking_r4`), que es el envio definitivo del proyecto.
- Docencia y cursos de IA fisica: el modelo y su codigo asociado permiten reproducir un pipeline completo de LeRobot, desde la generacion de datos en Isaac Sim hasta la evaluacion con multiples semillas.
- Investigacion sobre robustez a latencia: el fine-tuning con stale-frame augmentation lo convierte en un caso de estudio para medir como afectan los retrasos de inferencia a politicas visomotoras.
- Evaluacion de estrategias de ensamblado temporal: las dos configuraciones publicadas (temporal ensembling con `n_action_steps=1` y replanificacion cada 20 pasos) permiten comparar politicas de ejecucion sobre el mismo checkpoint.
- Prototipado de control robotico de bajo coste: con 51,67 millones de parametros y 0,2 GB, cabe en GPUs de consumo y permite iterar rapidamente en simulacion antes de transferir a hardware real.
- Referencia para pipelines de LeRobot: el repositorio y el codigo del proyecto en GitHub sirven como plantilla para entrenar y evaluar politicas ACT en otras tareas de manipulacion.
- Validacion de tecnicas de aumento de datos en robotica: el modelo documenta una receta concreta (20.000 pasos de fine-tuning con frames obsoletos) que puede replicarse en otros dominios de manipulacion.

## Benchmarks y rendimiento

Los unicos resultados publicados son las evaluaciones oficiales de la model card, expresadas como exitos sobre intentos totales:

| Configuracion | Resultado | Semillas |
|---|---|---|
| Temporal ensembling (`n_action_steps=1`, coeff 0,01) | 398/400 | 1-7 y 42 |
| Replanificacion cada 20 pasos (h20) | 140/150 | 1, 2, 42 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo de robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (51,67 millones de parametros, aproximadamente 0,2 GB de pesos en safetensors); el consumo real dependera del codigo de LeRobot y del buffer de imagenes.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre holgadamente la inferencia.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo, e incluso podria ejecutarse en CPU para pruebas lentas.
- Opciones de despliegue: libreria LeRobot (formato nativo del checkpoint); no se han publicado variantes GGUF ni soporte documentado para vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la variante h20 replanifica cada 20 pasos, lo que reduce la frecuencia de inferencia necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LunLi/act_cup_stacking_r3s | 51,67 M | no disponible | 398/400 (TE), 140/150 (h20) | no disponible | Hugging Face |
| LunLi/act_cup_stacking_r4 | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face (checkpoint de envio) |
| ACT original (referencia de arquitectura) | no disponible | no disponible | no disponible | no disponible | Paper y repositorio publicos |

No se dispone de datos suficientes para comparar con otras politicas ACT de la misma tarea fuera del propio proyecto del autor.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (apilado de vasos) y un unico entorno simulado (Isaac Sim); no generaliza a otras tareas de manipulacion sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento simbolico.
- El rendimiento reportado (398/400 y 140/150) corresponde a evaluaciones en simulacion; no hay evidencia publicada de transferencia a un robot real.
- La licencia no esta disponible, por lo que no puede confirmarse si se permite uso comercial; conviene contactar con el autor antes de cualquier uso en produccion.
- La model card advierte de un detalle operativo: la variante h20 requiere copiar la carpeta y colocar el fichero de configuracion en la copia, sin sobrescribir el `config.json` raiz; ignorar esto puede producir una configuracion incorrecta.
- Riesgo de sobreajuste al dataset y a las condiciones de iluminacion, camara y disposicion de objetos del simulador; cambios en el entorno pueden degradar el exito de la tarea.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma en el sentido habitual, ya que no aplican a este tipo de modelo.
- El checkpoint se conserva como linea base y no como version final; el autor recomienda la ronda 4 para el envio definitivo del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LunLi/act_cup_stacking_r3s
- Dataset de entrenamiento: https://huggingface.co/datasets/LunLi/cup_stacking_r3
- Checkpoint de la ronda 4: https://huggingface.co/LunLi/act_cup_stacking_r4
- Codigo del proyecto (rama `cup-stacking`): https://github.com/LiLOUIS0803/physical-ai26-course-project
- Libreria LeRobot: https://github.com/huggingface/lerobot
