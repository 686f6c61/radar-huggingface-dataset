# APLUX-Pandora/HMR2-Pose3D

## Resumen

HMR2-Pose3D es una adaptación cuantizada del modelo HMR2.0 ViT-Base (`hmr_vit-base_d3-a8x24-m384`) orientada a la estimación de pose humana 3D, forma corporal SMPL y parámetros de cámara a partir de una sola imagen RGB. Lo publica APLUX-Pandora como un paquete listo para ejecutarse sobre NPU de Qualcomm, con soporte para los SoC QCS8550, QCS9075, QCS8625 y QCS8275. El modelo base declarado en la model card es `nttcom/TruncHierVFM`, del repositorio de NTT Communications.

El interés de esta ficha es doble: por un lado, es un ejemplo de despliegue de un modelo de visión 3D en hardware embebido con cuantización w8a16 y formato propietario AIDEM; por otro, su licencia no es estándar (una licencia propia de APLUX combinada con los derechos MIT del modelo original), lo que obliga a revisar los términos antes de cualquier uso comercial. El repositorio ocupa 0,7 GB y se distribuye con carpetas de destino específicas por SoC.

No hay información pública sobre el entrenamiento, los datos utilizados ni métricas de evaluación en la model card, de modo que esta ficha se limita a los datos disponibles y marca explícitamente los huecos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HMR2.0 ViT-Base (`hmr_vit-base_d3-a8x24-m384`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | w8a16 (activaciones de 8 bits, pesos de 16 bits); formato AIDEM para NPU Qualcomm |
| Idiomas soportados | no disponible (entrada de imagen, sin componente textual) |
| Licencia | `aplux-pandora-model-adaptations` (licencia propia) sobre modelo base MIT |
| Formato de pesos | AIDEM (SDK propietario de APLUX-Pandora), organizado en `targets/<soc>_qnn248/` |

## Arquitectura y entrenamiento

La arquitectura declarada es HMR2.0 ViT-Base, un transformer de visión (ViT-Base) que predice parámetros de pose humana 3D, forma corporal en el espacio SMPL (`betas`), puntos clave 3D (`joints_3d`), puntos clave 2D (`joints_2d`) y parámetros de cámara (`pred_cam`). El identificador `hmr_vit-base_d3-a8x24-m384` sugiere una variante ViT-Base con parche de 384 píxeles, aunque la model card no detalla la configuración de capas ni de atención.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni técnicas de aumento de datos. Tampoco se describe ninguna innovación técnica adicional más allá de la cuantización a w8a16 y la compilación a formato AIDEM para ejecución en NPU Qualcomm. El modelo base es `nttcom/TruncHierVFM`, del que hereda la arquitectura y los pesos originales bajo licencia MIT.

## Capacidades

- Estimación de pose humana 3D a partir de una imagen RGB.
- Predicción de forma corporal SMPL (`betas`).
- Predicción de puntos clave 3D (`joints_3d`) y 2D (`joints_2d`).
- Estimación de parámetros de cámara (`pred_cam`).
- Ejecución en NPU de Qualcomm con cuantización w8a16.
- Soporte para múltiples SoC: QCS8550, QCS9075, QCS8625 y QCS8275.
- API Python (`HMR2Estimator`) con carga de modelo desde directorio local y precisión configurable.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Análisis de postura en tiempo real en dispositivos embebidos: el modelo se ejecuta sobre NPU Qualcomm con cuantización w8a16, lo que permite estimar pose 3D en el propio dispositivo sin enviar vídeo a la nube. Es adecuado para aplicaciones de gimnasio, rehabilitación o ergonomía.
- Seguimiento de movimiento en robótica: la salida de puntos clave 3D y parámetros de cámara permite reconstruir la pose de una persona para interacción humano-robot en tiempo real sobre SoC QCS8550 o QCS9075.
- Aplicaciones de realidad aumentada: la estimación de cámara y forma corporal SMPL permite superponer elementos virtuales alineados con el cuerpo de la persona en el dispositivo.
- Control de calidad en líneas de producción: detección de posturas anómalas o ergonomía incorrecta de operarios mediante una cámara y un SoC QCS8625 o QCS8275.
- Análisis deportivo en directo: extracción de pose 3D por fotograma para calcular ángulos articulares y métricas de movimiento en un dispositivo portátil.
- Telemedicina y seguimiento domiciliario: estimación de postura y forma corporal para seguimiento de ejercicios o rehabilitación, con procesamiento local que evita transmitir imágenes sensibles.
- Investigación en visión por computador: uso como baseline cuantizado de HMR2.0 para comparar precisión frente a la versión en punto flotante en hardware Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,7 GB y el modelo está pensado para NPU Qualcomm, no para GPU convencional.
- GPU recomendadas: no aplica; el formato AIDEM y el SDK `pandora_hmr2_pose3d` están orientados a NPU de Qualcomm.
- SoC soportados: QCS8550 (`qcs8550_qnn248`), QCS9075 (`qcs9075_qnn248`), QCS8625 (`qcs8625_qnn248`) y QCS8275 (`qcs8275_qnn248`).
- Requisito de dispositivo: Aidlux LMS instalado (`sudo lms check` debe devolver true); no requiere instalación separada de QNN.
- Opciones de despliegue: SDK Python `HMR2Estimator` con precisión `w8a16`; demo web incluida en el repositorio GitHub `APLUX-Pandora/hmr2-pose3d-demo`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMR2-Pose3D (APLUX-Pandora) | no disponible (ViT-Base) | no aplica | no disponible | `aplux-pandora-model-adaptations` sobre MIT | Hugging Face, 0 descargas |
| HMR2.0 original (NTT Communications) | no disponible (ViT-Base) | no aplica | no disponible en esta ficha | MIT | Repositorio `nttcom/TruncHierVFM` |
| Otros estimadores de pose 3D SMPL (no especificados) | no disponible | no aplica | no disponible | variable | no disponible |

La comparativa se limita al modelo base declarado, ya que no se han proporcionado datos de alternativas concretas ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No se han publicado métricas de precisión ni comparativas frente al modelo original en punto flotante; se desconoce la pérdida de exactitud introducida por la cuantización w8a16.
- La licencia `aplux-pandora-model-adaptations` es propia y restrictiva; la model card indica que los derechos MIT del modelo original se mantienen, pero la aplicación de la licencia de APLUX a las contribuciones propias debe revisarse antes de uso comercial.
- El modelo depende del SDK propietario `pandora_hmr2_pose3d` y del formato AIDEM, lo que limita su portabilidad fuera del ecosistema Qualcomm/Aidlux.
- No hay información sobre sesgos, dominios de entrenamiento ni comportamiento fuera de distribución (por ejemplo, oclusiones severas o poses atípicas).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria pública.
- La model card menciona una grabación de demo "reservada para después del lanzamiento", lo que indica que el material de evaluación aún no está disponible.
- No se especifican requisitos de memoria ni latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/HMR2-Pose3D
- Repositorio demo en GitHub: https://github.com/APLUX-Pandora/hmr2-pose3d-demo
- Documentación de la API Python: https://github.com/APLUX-Pandora/hmr2-pose3d-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/hmr2-pose3d-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/HMR2-Pose3D/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Modelo base: https://github.com/nttcom/TruncHierVFM
