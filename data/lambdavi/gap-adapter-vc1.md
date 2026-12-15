# lambdavi/gap-adapter-vc1

## Resumen

GAP-adapter-vc1 es un adaptador espacial preentrenado por el VANDAL Lab del Politecnico di Torino como parte del trabajo "GAP: Geometric Anchor Pre-training for Data-Efficient Visuomotor Learning of Manipulation Tasks" (IROS 2026). No es un modelo de lenguaje ni un modelo generativo de proposito general: es un modulo de 3,6 millones de parametros que se acopla sobre un backbone visual congelado (VC-1 ViT-B) para producir 16 keypoints por camara mediante una capa de spatial softmax.

El adaptador se preentrena sin etiquetas de accion sobre la tarea RoboMimic Lift (100 demos, 10k pasos) usando mascaras de segmentacion del simulador como senal de supervision de un proxy task. Los keypoints resultantes rastrean objetos y transfieren a nuevas tareas y simuladores, donde el adaptador inicializa el encoder visual de una Diffusion Policy. Su relevancia radica en que reduce la necesidad de datos y de entrenamiento desde cero en aprendizaje visuomotor, y en que el checkpoint es ligero (14 MB) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador espacial sobre ViT-B congelado (VC-1); por camara: conv 3x3, conv 1x1 y spatial softmax con 16 keypoints |
| Parametros totales | 3,6 millones (solo el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en precision bf16 |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT para los pesos del adaptador; el backbone VC-1 se licencia por separado bajo CC BY-NC 4.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`gap_adapter_vc1_lift_128.pt`), con claves `visual_encoder` y `cfg` |

## Arquitectura y entrenamiento

El adaptador se inserta sobre un backbone VC-1 ViT-B congelado que no forma parte del repositorio y debe instalarse desde el proyecto `eai-vc` de Meta. Para cada una de las dos camaras (vista del agente y vista de muneca), el adaptador aplica una convolucion 3x3, una convolucion 1x1 y una capa de spatial softmax que produce 16 keypoints por camara. La entrada a la ViT se redimensiona a 128x128.

El preentrenamiento se realizo sobre RoboMimic Lift con 100 demostraciones, 10.000 pasos, batch de 64, tasa de aprendizaje 1e-4, aumento de imagenes y precision bf16. La funcion de perdida GAP combina tres terminos: centroide (peso 0,3), dispersion (peso 0,5) y diversidad (peso 2,0, con delta_min de 0,15). La supervision proviene de mascaras de segmentacion gratuitas del simulador, sin etiquetas de accion. La configuracion de preentrenamiento queda almacenada en el propio checkpoint bajo la clave `cfg`.

## Capacidades

- Extraccion de keypoints espaciales (16 por camara) sobre imagenes de manipulacion robotica.
- Seguimiento de objetos en tareas de manipulacion, entrenado sin etiquetas de accion.
- Transferencia a nuevas tareas y simuladores (RoboMimic y ManiSkill).
- Inicializacion del encoder visual de una Diffusion Policy para aprendizaje visuomotor.
- Compatibilidad con el pipeline de entrenamiento del repositorio GAP, que valida el backbone (`vision_model: vc1`) y el tamano de entrada (`vit_input_size: 128`).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingues.

## Casos de uso

- Aprendizaje visuomotor con pocas demostraciones: usar el adaptador como inicializacion del encoder visual de una Diffusion Policy en RoboMimic Square con 50 demostraciones, reduciendo el coste de entrenamiento desde cero.
- Transferencia entre simuladores: cargar el checkpoint preentrenado en Lift para inicializar el encoder en ManiSkill StackCube-e con 50 demos, aprovechando que los keypoints transfieren entre entornos.
- Investigacion en representaciones espaciales: emplear los keypoints como representacion intermedia para analizar que regiones de la imagen atiende el encoder en tareas de manipulacion.
- Prototipado rapido de politicas: al ser un checkpoint de 14 MB, permite iterar sobre configuraciones de politica sin reentrenar el backbone visual.
- Benchmarking de metodos de preentrenamiento: usar GAP-adapter-vc1 como linea base frente a encoders visuales entrenados de forma supervisada o contrastiva en tareas de manipulacion.
- Docencia y reproduccion de resultados: el checkpoint y la configuracion embebida permiten reproducir el preentrenamiento de GAP sobre RoboMimic Lift con los scripts del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 14 MB; el consumo dominante proviene del backbone VC-1 ViT-B congelado, cuyo requisito exacto no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento se realizo en bf16, lo que sugiere GPU con soporte bf16 (Ampere o posterior).
- Cabe en GPU de consumo: no disponible; depende del backbone VC-1 ViT-B, no del adaptador.
- Opciones de despliegue: scripts de entrenamiento del repositorio GAP para RoboMimic (Diffusion Policy) y ManiSkill; carga manual mediante `huggingface_hub.hf_hub_download` y `torch.load`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores espaciales preentrenados para manipulacion robotica).

## Limitaciones y advertencias

- El checkpoint contiene solo los pesos del adaptador; el backbone VC-1 ViT-B no esta incluido y debe instalarse por separado desde `eai-vc`.
- La licencia del backbone VC-1 es CC BY-NC 4.0 (no comercial), lo que restringe el uso comercial del sistema completo aunque el adaptador sea MIT.
- El adaptador esta preentrenado especificamente para entrada de 128x128 y backbone `vc1`; los scripts de entrenamiento rechazan configuraciones distintas.
- El preentrenamiento se realizo solo sobre RoboMimic Lift con 100 demostraciones; el rendimiento en otras tareas depende de la transferencia y no esta cuantificado en la informacion disponible.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento simbolico ni multilingues.
- Sesgos conocidos y riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje; no se reportan sesgos especificos en la informacion disponible.
- El repositorio figura con 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/lambdavi/gap-adapter-vc1
- Paper (arXiv): https://arxiv.org/abs/2605.15836
- IEEE: https://doi.org/10.1109/IROS61738.2026.11776654
- Codigo: https://github.com/lambdavi/GAP
- Pagina del proyecto: https://lambdavi.github.io/gap
- Backbone VC-1 (eai-vc): https://github.com/facebookresearch/eai-vc
