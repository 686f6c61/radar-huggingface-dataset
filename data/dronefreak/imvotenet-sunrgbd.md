# dronefreak/imvotenet-sunrgbd

## Resumen

ImVoteNet es un modelo de deteccion 3D de objetos que combina nubes de puntos con informacion visual procedente de imagenes RGB para mejorar la localizacion tridimensional. Este checkpoint concreto corresponde a la etapa 2 del pipeline (detector 3D con backbone PointNet++), entrenado sobre el dataset SUN RGB-D con 10 clases de objetos de interior. Lo desarrollaron Charles R. Qi, Xinlei Chen, Or Litany y Leonidas J. Guibas (Facebook AI Research) y se presento en CVPR 2020.

El repositorio `dronefreak/imvotenet-sunrgbd` es un espejo no oficial de los pesos publicados por OpenMMLab en MMDetection3D. Los pesos son identicos a los originales; el autor anade una copia en formato `safetensors`, un `config.json` con metadatos y el checkpoint de la etapa 1 (rama de imagen, Faster R-CNN R50-FPN) bajo `pretrained/`. Es relevante porque el repositorio original de facebookresearch no publico checkpoints entrenados, de modo que estos pesos de MMDetection3D son la referencia practica para reproducir el modelo.

El modelo tiene 43,5 millones de parametros, una unica metrica reportada de AP@0.25 de 64,48 sobre las 10 clases de SUN RGB-D, y se distribuye bajo licencia Apache-2.0. No es un modelo de lenguaje: es un detector 3D especializado en escenas de interior con sensores RGB-D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ImVoteNet (MMDetection3D), etapa 2 con backbone PointNet++ y votos de imagen |
| Parametros totales | 43.465.336 (43,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no secuencial) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de deteccion visual, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch original) y `model.safetensors` (copia bit-exacta de los tensores del `state_dict`) |

## Arquitectura y entrenamiento

ImVoteNet es una arquitectura de dos etapas. La etapa 1 es una rama de imagen 2D basada en Faster R-CNN con backbone ResNet-50 y FPN, entrenada sobre SUN RGB-D 2D (AP@0.5 de 62,70). La etapa 2 es el detector 3D propiamente dicho: un backbone PointNet++ procesa la nube de puntos y fusiona "votos de imagen" (image votes) generados a partir de las detecciones 2D, proyectando informacion semantica y geometrica de la imagen sobre los puntos 3D. Esta fusion es la innovacion central del paper: los votos de imagen aportan senal visual que compensa la escasez y el ruido de las nubes de puntos en interiores.

El entrenamiento se realiza sobre SUN RGB-D, un dataset de escenas de interior con pares RGB-D y anotaciones 3D para 10 clases de objetos. El checkpoint corresponde a la variante `imvotenet_stage2_16x8_sunrgbd-3d-10class` del model zoo oficial de MMDetection3D (release `v1.0.0_models`). No se documentan en la informacion disponible detalles sobre numero de tokens, composicion exacta del dataset, ni tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). El checkpoint de la etapa 1 se incluye en `pretrained/` para permitir la inferencia completa del pipeline.

## Capacidades

- Deteccion 3D de objetos en escenas de interior a partir de pares RGB-D (nube de puntos + imagen).
- Clasificacion y localizacion de 10 clases de objetos de SUN RGB-D (mesa, silla, sofa, cama, etc., segun la taxonomia oficial del dataset).
- Fusion multimodal imagen + nube de puntos mediante votos de imagen.
- Generacion de cajas 3D con puntuaciones de confianza (la demo del autor filtra detecciones con score >= 0.4).
- Integracion con el ecosistema MMDetection3D para entrenamiento, evaluacion e inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo 3D.

## Casos de uso

- Robotica de interior: un robot movil equipado con camara RGB-D puede usar el modelo para localizar muebles y obstaculos en 3D y planificar navegacion, aprovechando la fusion de imagen y nube de puntos para robustez en escenas con oclusiones.
- Realidad aumentada y virtual: colocacion de objetos virtuales sobre superficies reales requiere estimar cajas 3D de muebles; el modelo proporciona esas cajas a partir de la captura RGB-D del dispositivo.
- Inventario y analisis de espacios: digitalizacion de habitaciones para contar y clasificar mobiliario (mesas, sillas, camas) en aplicaciones de gestion de inmuebles o staging virtual.
- Asistencia a personas con discapacidad visual: descripcion espacial de obstaculos y objetos cercanos a partir de la deteccion 3D, integrada en un pipeline de captura RGB-D en tiempo real.
- Investigacion en deteccion 3D: linea base reproducible para comparar metodos de fusion imagen-nube de puntos sobre SUN RGB-D, usando los pesos oficiales de MMDetection3D.
- Preprocesado para manipulacion robotica: generacion de cajas 3D de objetos sobre superficies para que un brazo robotico estime poses y planifique agarres, aunque requeriria un modulo adicional de estimacion de pose.
- Benchmarking de pipelines RGB-D: evaluacion de la rama 2D (Faster R-CNN R50-FPN) y de la etapa 2 de forma separada, ya que ambos checkpoints se incluyen en el repositorio.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| AP@0.25 (SUN RGB-D 3D, 10 clases) | 64,48 | Reportado por los autores para la etapa 2 (ImVoteNet) |
| AP@0.5 (SUN RGB-D 2D, etapa 1) | 62,70 | Rama de imagen Faster R-CNN R50-FPN |

No se han publicado en la informacion disponible resultados adicionales (mAP@0.5 3D, por clase, ni comparativas numericas con otros metodos). Para tablas completas y detalles de evaluacion, consultar el repositorio oficial de MMDetection3D.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 43,5 M de parametros, el peso en FP32 ocupa aproximadamente 174 MB, por lo que la VRAM necesaria vendra dominada por las activaciones de PointNet++ y la rama 2D (Faster R-CNN R50-FPN), no por los pesos.
- GPU recomendadas: cualquier GPU con suficiente memoria para la rama 2D y el backbone 3D; una RTX 3090, RTX 4090, A100 o H100 son opciones holgadas. Una GPU consumer de gama media con 8-12 GB deberia ser suficiente para inferencia, aunque no se documenta una cifra oficial.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas, aunque no hay medicion publicada en la informacion disponible.
- Opciones de despliegue: MMDetection3D (framework oficial), con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision 3D).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImVoteNet (este checkpoint) | 43,5 M | Deteccion 3D RGB-D | SUN RGB-D, 10 clases | Apache-2.0 | Pesos en HF (espejo) y MMDetection3D |
| VoteNet | no disponible en la informacion | Deteccion 3D solo nube de puntos | SUN RGB-D | Apache-2.0 (MMDetection3D) | Pesos en MMDetection3D |
| F-PointNet | no disponible en la informacion | Deteccion 3D con frustum 2D | SUN RGB-D / KITTI | Apache-2.0 (MMDetection3D) | Pesos en MMDetection3D |
| PointPillars | no disponible en la informacion | Deteccion 3D (LiDAR) | KITTI / nuScenes | Apache-2.0 (MMDetection3D) | Pesos en MMDetection3D |

La comparativa se limita a modelos del mismo ecosistema (MMDetection3D) porque no se dispone de cifras de parametros ni de rendimiento de los alternativos en la informacion proporcionada. ImVoteNet se distingue por incorporar la rama de imagen como refuerzo, mientras que VoteNet opera solo sobre nube de puntos.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor no es el desarrollador original y los pesos se redistribuyen bajo la licencia Apache-2.0 del repositorio oficial; cualquier cambio o retirada debe coordinarse con los autores.
- Modelo especializado en escenas de interior de SUN RGB-D: no generaliza a exteriores, LiDAR automotriz ni clases fuera de las 10 del dataset.
- Requiere la nube de puntos y la imagen alineadas (calibracion RGB-D); errores de calibracion degradan la fusion de votos de imagen.
- Riesgo de falsos positivos y negativos en escenas con oclusiones severas o clases poco representadas en SUN RGB-D.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; no debe evaluarse con benchmarks de NLP.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la procedencia de los pesos antes de desplegar en produccion.
- No se documentan sesgos especificos, pero al entrenarse en un dataset de interiores con distribucion limitada puede heredar sesgos de composicion de escenas y de iluminacion.
- El checkpoint original en `.pth` requiere el codigo oficial de MMDetection3D con la configuracion correspondiente; el `model.safetensors` contiene solo los tensores del `state_dict`, sin estado del optimizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/imvotenet-sunrgbd
- Dataset espejo SUN RGB-D: https://huggingface.co/datasets/dronefreak/SUN-RGBD
- Paper ImVoteNet (CVPR 2020): https://arxiv.org/abs/2001.10692
- Codigo oficial MMDetection3D: https://github.com/open-mmlab/mmdetection3d
- Repositorio original del metodo (facebookresearch): https://github.com/facebookresearch/imvotenet
