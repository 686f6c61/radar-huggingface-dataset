# mfazrinizar/ViMesaNet-baselines

## Resumen

ViMesaNet-baselines es un repositorio de checkpoints de referencia (baselines) reentrenados por los autores del método ViMesaNet para la configuración estricta del "Setting 2" descrito en su artículo (arXiv:2604.03134). No se trata de un modelo único, sino de una colección de 20 modelos SD-FSMIS (4 configuraciones de órganos por 5 folds) destinados a segmentación de imagen médica few-shot.

Cada checkpoint parte de Stable Diffusion v1.5 y añade un proyector de imagen entrenado con DINOv2-B congelado, siguiendo el método SD-FSMIS. El repositorio pesa 160,6 GB y agrupa únicamente las partes entrenadas (`unet/` e `image_projector/`); las partes congeladas (VAE de SD 1.5 y DINOv2-B) no se incluyen y deben obtenerse por separado.

Su relevancia es metodológica: proporciona los pesos exactos necesarios para reproducir comparativas justas contra ViMesaNet en segmentación few-shot de riñones, hígado y bazo sobre CHAOS T2-SPIR y BTCV (Synapse). No son publicaciones oficiales de los autores de SD-FSMIS, sino reproducciones realizadas por el equipo de ViMesaNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (U-Net de Stable Diffusion v1.5) con proyector de imagen condicionado por DINOv2-B congelado |
| Parametros totales | No disponible (el repositorio contiene 20 checkpoints parciales: `unet/` e `image_projector/`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | CreativeML Open RAIL-M (derivado de Stable Diffusion v1.5); código SD-FSMIS bajo MIT |
| Formato de pesos | Safetensors (formato de guardado del código de SD-FSMIS) |

## Arquitectura y entrenamiento

Cada baseline SD-FSMIS se construye sobre Stable Diffusion v1.5: se conserva el VAE congelado y la U-Net se adapta para la tarea de segmentación, incorporando un proyector de imagen que inyecta características de DINOv2-B congelado. El entrenamiento sigue el protocolo del artículo de SD-FSMIS (commit `4211727` del repositorio oficial), con 15.000 pasos y semilla 42 por modelo.

El repositorio cubre cuatro configuraciones estrictas: riñones (izquierdo y derecho) y liver-spleen sobre CHAOS T2-SPIR (MRI abdominal) y sobre BTCV/Synapse (TC abdominal). Para cada configuración se entrenan 5 folds (fold0 a fold4), lo que da 20 modelos en total. En la configuración estricta se excluyen del entrenamiento todas las slices que contengan cualquiera de los dos órganos del par de test, evitando fuga de información. Cuando el artículo y el código publicado discrepaban, los autores declaran haber seguido el artículo.

## Capacidades

- Segmentación de imagen médica few-shot en modalidades MRI (CHAOS T2-SPIR) y TC (BTCV/Synapse).
- Segmentación binaria/multiclase de riñones (izquierdo y derecho), hígado y bazo según la configuración del checkpoint.
- Condicionamiento mediante características visuales de DINOv2-B congelado y generación latente vía U-Net de difusión.
- Evaluación reproducible por folds (5 folds por configuración) para comparativas controladas.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión para segmentación.

## Casos de uso

- Reproducción de experimentos de segmentación few-shot: cargar los checkpoints `sd-fsmis/abd-mri_strict_kidneys/fold*` y evaluar con el código oficial de SD-FSMIS para validar los resultados del artículo frente a ViMesaNet.
- Comparativa justa de métodos: usar estos baselines reentrenados bajo el mismo protocolo estricto (exclusión de slices con órganos de test) para evitar sesgos por diferencias de preprocesado o splits.
- Estudio de segmentación de órganos abdominales en TC: los checkpoints `abd-ct_strict_liver-spleen` permiten analizar el comportamiento de SD-FSMIS en hígado y bazo sobre BTCV/Synapse.
- Investigación en segmentación de riñones en MRI: los checkpoints `abd-mri_strict_kidneys` sirven para experimentos de delineación renal en CHAOS T2-SPIR con 5 folds para estimación de varianza.
- Validación cruzada en pipelines de investigación: los 5 folds permiten análisis de estabilidad y significancia estadística en publicaciones académicas.
- Referencia para ablaciones de métodos de difusión: punto de partida para modificar el proyector DINOv2-B o el número de pasos sin recomenzar desde cero el protocolo de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (Dice, IoU, etc.) ni comparativas numéricas; únicamente describe el protocolo de entrenamiento y la organización del repositorio.

## Requisitos de hardware

- Al ser derivados de Stable Diffusion v1.5, la inferencia requiere cargar la U-Net (aprox. 860 M parámetros), el VAE de SD 1.5 y DINOv2-B congelado, además del `image_projector` de cada checkpoint.
- VRAM estimada para inferencia en precisión completa: no disponible en la información proporcionada; por analogía con SD 1.5, se requerirían varios GB, pero no se especifica.
- GPU recomendadas: no disponible; por tamaño de los componentes, GPUs de gama alta (A100, H100) o consumer de gama superior (RTX 4090) serían las candidatas naturales, aunque no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: el repositorio usa la librería `diffusers` y el código oficial de SD-FSMIS; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de segmentación).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViMesaNet-baselines (SD-FSMIS reentrenados) | Segmentación few-shot con difusión + DINOv2-B | No disponible (20 checkpoints parciales) | No aplica | CreativeML Open RAIL-M | Hugging Face (repo actual) |
| ViMesaNet | Segmentación few-shot (método propuesto) | No disponible | No disponible | No disponible | Hugging Face (`mfazrinizar/ViMesaNet`) |
| SD-FSMIS original | Segmentación few-shot con difusión + DINOv2-B | No disponible | No disponible | MIT (código) | GitHub (`Galaxy-Knight-Lee/SD-FSMIS`) |
| Stable Diffusion v1.5 | Generación de imagen | Aprox. 860 M (U-Net) | No aplica | CreativeML Open RAIL-M | Hugging Face |

## Limitaciones y advertencias

- No son versiones oficiales de los autores de SD-FSMIS; cualquier citación debe referirse al artículo original y al código oficial.
- Uso exclusivamente de investigación: no son un dispositivo médico y no deben emplearse para diagnóstico ni tratamiento.
- Licencia CreativeML Open RAIL-M con restricciones de uso de su Anexo A; los checkpoints son derivados modificados de la U-Net de Stable Diffusion v1.5.
- El repositorio no incluye imágenes, etiquetas ni predicciones, y los datasets (CHAOS, BTCV/Synapse) siguen bajo los términos de sus proveedores.
- Las partes congeladas (VAE de SD 1.5 y DINOv2-B) no están en el repo y deben descargarse aparte; sin ellas los checkpoints no son funcionales.
- No hay métricas publicadas en el repositorio, por lo que no se puede verificar el rendimiento numérico sin ejecutar la evaluación.
- Riesgo de sesgos: los modelos se entrenan en conjuntos médicos pequeños y específicos (CHAOS, BTCV), sin evaluación de generalización fuera de dominio disponible.
- Repositorio muy grande (160,6 GB) para 20 checkpoints parciales; requiere espacio en disco significativo solo para descargarlo.
- No aplica a tareas de texto, agentes, tool calling ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/mfazrinizar/ViMesaNet-baselines
- Repositorio ViMesaNet (pesos): https://huggingface.co/mfazrinizar/ViMesaNet
- Código ViMesaNet: https://github.com/mfazrinizar/ViMesaNet
- Artículo arXiv (ViMesaNet): https://arxiv.org/abs/2604.03134
- Código SD-FSMIS: https://github.com/Galaxy-Knight-Lee/SD-FSMIS (commit `4211727`)
- Stable Diffusion v1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
