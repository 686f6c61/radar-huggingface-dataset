# DAVIAN-Robotics/PointmapVLA-Pretrained

## Resumen
PointmapVLA-Pretrained es un modelo vision-language-action (VLA) para robotica desarrollado por DAVIAN-Robotics, aceptado en ICLR 2027. Parte del backbone vision-language Qwen3.5-4B y anade dos componentes: un codificador de pointmaps metricos XYZ en el marco de la base del robot, cuyas caracteristicas se suman a los tokens RGB, y un experto de acciones DiT de 32 capas con flow-matching por capas que predice chunks de acciones normalizadas.

El modelo tiene 5.44 B de parametros en bf16 y se distribuye como checkpoint de preentrenamiento, no como politica lista para servir: su cabeza de accion generica de 32 dimensiones (17 reales: posicion del efector final, rotacion 6-D, gripper y 7 articulaciones) debe reajustarse a la configuracion de cada robot mediante fine-tuning. Es relevante porque ofrece una inicializacion 3D-aware para tareas de manipulacion, entrenada sobre 76.3 M de frames de robot enriquecidos con pointmaps y 10.7 M de muestras de VQA espacial 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-4B + codificador de pointmaps + experto de acciones DiT de 32 capas con flow-matching |
| Parametros totales | 5.44 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos derivados de Qwen3.5-4B, Apache 2.0) |
| Formato de pesos | safetensors (3 shards, ~11 GB, bf16) |

## Arquitectura y entrenamiento
El modelo combina un backbone Qwen3.5-4B (vision-language) con un codificador de pointmaps que es una copia del vision tower y consume pointmaps metricos XYZ en el marco de la base del robot, construidos a partir de profundidad, parametros intrinsecos, extrinsecos camara-mundo y pose de la base. Las caracteristicas del codificador se suman patch a patch a los tokens RGB. La cabeza de accion es un DiT de 32 capas con flow-matching por capas que lee los estados ocultos del backbone en cada capa mediante proyecciones por capa y predice un chunk de acciones normalizadas con 4 pasos Euler en inferencia.

El preentrenamiento consta de dos etapas sobre 76.3 M de frames de robot con pointmaps y 10.7 M de muestras de VQA espacial 3D emparejadas con pointmaps, con batch global de 368. La etapa 1 (50.000 pasos) realiza next-token prediction sobre VQA y prediccion discreta de acciones tokenizadas sobre datos de robot. La etapa 2 (50.000 pasos) aplica flow-matching con el experto DiT coentrenado con los datos de VQA. Las pointmaps usadas en el preentrenamiento tienen resolucion 256 x 320.

## Capacidades
- Generacion de acciones roboticas como chunks normalizados mediante flow-matching (4 pasos Euler).
- Comprension de instrucciones en lenguaje natural junto con vistas RGB y estado propioceptivo.
- Razonamiento espacial 3D mediante VQA con pointmaps metricos en el marco de la base del robot.
- Integracion multimodal de profundidad: requiere profundidad, intrinsecos, extrinsecos y pose de base para construir el pointmap.
- Inicializacion para fine-tuning en distintos robots y layouts de accion (reparametrizacion de las cuatro tensores dependientes del layout: entrada del codificador de estado, entrada del codificador de accion, peso y sesgo de salida del decodificador de accion).
- No soporta tool calling, agentes ni modos de pensamiento segun la informacion disponible.

## Casos de uso
- Investigacion en modelos VLA 3D-aware: usar el checkpoint como punto de partida para estudiar el efecto de pointmaps metricos en tareas de manipulacion.
- Fine-tuning para manipulacion en simulacion: partir de este checkpoint y entrenar con las recetas de RoboCasa kitchen y LIBERO incluidas en el repositorio.
- Adaptacion a un robot fisico con layout propio: reasignar la cabeza de 32-D/17-D al espacio de acciones del robot destino y reentrenar con datos propios.
- Generacion de datos de VQA espacial 3D: aprovechar la coetrenza con VQA para tareas de pregunta-respuesta sobre escenas 3D.
- Evaluacion comparativa de arquitecturas VLA: servir de baseline preentrenado frente a otros backbones VLM en benchmarks de manipulacion.
- Desarrollo de pipelines de investigacion reproducibles: usar config.yaml, dataset_statistics.json y el harness del repositorio para replicar el preentrenamiento y la evaluacion.

## Benchmarks y rendimiento

El checkpoint de preentrenamiento no se evalua directamente. Los fine-tunes derivados publicados por el autor reportan:

| Fine-tune | Benchmark | Success rate (%) |
|---|---|---|
| PointmapVLA-RoboCasa | RoboCasa kitchen-24 | 78.2 ± 0.9 |
| PointmapVLA-LIBERO | LIBERO (4 suites) | 99.0 ± 0.1 |
| PointmapVLA-LIBERO | LIBERO-Plus | 92.4 ± 0.3 |

No se han publicado resultados de benchmarks del checkpoint preentrenado en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; los pesos en bf16 ocupan ~11 GB, por lo que se requiere al menos una GPU con mas de 11 GB para cargar el checkpoint completo.
- Fine-tuning: el autor indica que se necesitan como minimo 4 GPUs; no se especifica el modelo concreto.
- GPU recomendadas: no disponible; por tamano, encaja en GPUs de 24 GB o superiores en bf16, aunque el autor no lo confirma.
- Opciones de despliegue: la libreria pointmapvla y el repositorio starVLA (clase PointmapVLA); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; solo se indica que la inferencia del experto usa 4 pasos Euler.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna del propio autor, los fine-tunes PointmapVLA-RoboCasa y PointmapVLA-LIBERO alcanzan 78.2 ± 0.9 en RoboCasa kitchen-24 y 99.0 ± 0.1 en LIBERO respectivamente.

## Limitaciones y advertencias
- No es una politica servible: el servidor de evaluacion necesita el registro de datos de fine-tuning para desnormalizar acciones, y los embodiments de preentrenamiento (`interndata_m1`, `droid`) no forman parte de esta release.
- No debe ejecutarse tal cual: hay que hacer fine-tuning en el robot y layout de accion destino; los fine-tunes publicados solo cubren benchmarks de simulacion.
- Requiere profundidad para construir el pointmap; el modelo se entreno con pointmaps presentes y sin profundidad no hay pointmap.
- Las acciones se predicen en espacio normalizado y deben desnormalizarse con estadisticas del conjunto de fine-tuning.
- No validado en robots fisicos en esta release.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: los pesos son MIT y derivan de Qwen3.5-4B (Apache 2.0), pero el preentrenamiento uso datasets publicos con restricciones de uso no comercial (InternData-M1, RoboInter-VQA, CA-1M); cualquier uso de esos datos debe respetar sus terminos.
- El codigo de preentrenamiento no forma parte de la release.

## Enlaces
- Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained
- Paper: https://arxiv.org/abs/2612.43639
- Repositorio de codigo: https://github.com/DAVIAN-Robotics/PointmapVLA
- Coleccion PointmapVLA: https://huggingface.co/collections/DAVIAN-Robotics/pointmapvla-6ad5c4aca150e48c97576ffd
- Fine-tune RoboCasa: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-RoboCasa
- Fine-tune LIBERO: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-LIBERO
