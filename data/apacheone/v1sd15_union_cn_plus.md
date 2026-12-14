# ApacheOne/v1sd15_union_cn_plus

## Resumen

v1sd15_union_cn_plus es un ControlNet unificado para Stable Diffusion 1.5 desarrollado por el usuario ApacheOne. Empaqueta cuatro condiciones de control distintas (Canny++, Depth++, segmentación ADE20K++ y NormalBAE) en un único checkpoint de 635 MB, destilado a partir de tres ControlNet++ y un ControlNet v1.1 originales. El objetivo es sustituir los 2.890 MB que ocuparían los cuatro ControlNets por separado y permitir inferencia en una sola pasada, con una aceleración declarada de 2,64x.

El paquete incluye además una cabeza de predicción directa de píxeles sin VAE (denominada DWD, Direct Pixel Prediction Head) de 11,45 MB, calibrada para dos backbones: el modelo base Lykon/dreamshaper-8-lcm en FP16/BF16 y la variante cuantizada ApacheOne/SD15_MACaQ_pruned_fullwidth en MXFP4 W4A4. Esta cabeza decodifica latentes y características multi-tap de la U-Net directamente a RGB 512x512 sin usar el decodificador VAE, con una latencia declarada de 2,53 ms y 30,85 dB de PSNR sobre el backbone MXFP4.

El modelo está pensado para pipelines de generación de imagen condicionada por mapa (text-to-image con ControlNet) en entornos con restricciones de VRAM o de latencia, donde el ahorro de memoria y la eliminación del VAE resultan relevantes. La licencia es CreativeML OpenRAIL-M y el repositorio ocupa 2,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet union sobre U-Net de Stable Diffusion 1.5 (destilacion multi-condicion) |
| Parametros totales | no disponible (checkpoint de 635 MB en FP8 mixto + cabeza DWD de 11,45 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de salida 512x512) |
| Tipos de cuantizacion | FP8 mixto (cuerpo FP8, stems BF16) en el ControlNet; MXFP4 W4A4 en el backbone MACaQ; FP16/BF16 en el backbone DreamShaper 8 LCM |
| Idiomas soportados | no disponible (el prompt de texto depende del codificador de texto del backbone SD 1.5, tipicamente ingles) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | .pt (PyTorch): sd15_union_cn_plus_v5_slim_fp8.pt, sd15_dwd_macaq_adapted_ema.pt, sd15_dwd_l4_ema.pt |

## Arquitectura y entrenamiento

El componente principal es un ControlNet union de rango 48 basado en descomposición SVD de una base de tareas, con cuerpo en FP8 y stems en BF16. Integra 13 zero-convs y mezcladores de interacción entre condiciones, lo que permite apilar las cuatro señales de control en una sola pasada. La destilación parte de tres ControlNet++ (Canny++, Depth++ y ADE20K Seg++) más un ControlNet v1.1 (NormalBAE), y el autor reporta una similitud coseno de residuo de 0,90–0,94 para condición única y 0,89 al apilar las cuatro.

El mecanismo de apilado utiliza un reparto por frecuencia y etapa (opción --freq-split): Canny++ y NormalBAE se enrutan a las etapas finas 64x64/32x32, mientras que Depth++ y ADE20K Seg++ van a las etapas gruesas 16x16/8x8/mid. Además, se aplican topes RMS calibrados de 13 capas (res_rms_p95) para evitar la saturación de activaciones en el backbone MXFP4 W4A4. La cabeza DWD se entrena para predecir píxeles directamente desde latentes y características multi-tap de la U-Net, eliminando el decodificador VAE; se ofrecen dos versiones, una adaptada a MACaQ (30,85 dB PSNR) y otra para DreamShaper 8 LCM (31,96 dB PSNR, 0,0758 LPIPS). No se detalla en la información disponible el volumen de datos de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Generación de imagen text-to-image condicionada por mapa de control sobre Stable Diffusion 1.5.
- Control unificado de cuatro modalidades en un solo checkpoint: Canny (bordes), Depth (profundidad), segmentación semántica ADE20K y normales de superficie (NormalBAE).
- Apilado simultáneo de las cuatro condiciones en una única pasada de inferencia, con reparto por frecuencia y etapa.
- Decodificación sin VAE mediante la cabeza DWD, que genera RGB 512x512 directamente desde latentes y características de la U-Net.
- Compatibilidad con dos backbones: DreamShaper 8 LCM en FP16/BF16 y SD15_MACaQ_pruned_fullwidth en MXFP4 W4A4.
- Inferencia en una pasada (1-pass) con scripts autónomos incluidos (infer_sd15_union_dwd.py e infer_sd15_dwd_l4.py).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de texto; es un modelo exclusivamente de imagen.

## Casos de uso

- Generación de imagen controlada por boceto en producción: usar la condición Canny++ para convertir bocetos o line-art en imágenes finales manteniendo la composición, con una sola pasada y sin cargar cuatro ControlNets distintos.
- Reconstrucción con profundidad: emplear Depth++ para generar imágenes coherentes con un mapa de profundidad de entrada, útil en tareas de novela visual o previsualización de escenas 3D.
- Segmentación semántica a imagen: usar ADE20K Seg++ para transformar mapas de segmentación en imágenes fotorrealistas, por ejemplo en edición de interiores o generación de datasets sintéticos etiquetados.
- Transferencia de normales de superficie: aplicar NormalBAE para conservar el detalle de relieve en texturizado o en la generación de materiales para motores gráficos.
- Despliegue en GPU con VRAM limitada: el checkpoint unificado de 635 MB y la cabeza DWD de 11,45 MB reducen la huella frente a los 2.890 MB de los cuatro ControlNets, lo que permite ejecutar el pipeline en tarjetas de gama media.
- Pipelines de baja latencia sin VAE: la decodificación DWD en 2,53 ms (54,6x más rápida que el SD-VAE según el autor) encaja en servicios de generación interactiva o por lotes donde el decodificador VAE es el cuello de botella.
- Integración con backbones cuantizados: usar la versión DWD adaptada a MACaQ MXFP4 W4A4 para servir el modelo con cuantización de 4 bits manteniendo una calidad declarada de 30,85 dB PSNR.

## Benchmarks y rendimiento

| Metrica | Valor declarado |
|---|---|
| Similitud coseno de residuo, condicion unica | 0,90–0,94 |
| Similitud coseno de residuo, 4 condiciones apiladas | 0,89 |
| Aceleracion de inferencia 1-pass vs. 4 ControlNets | 2,64x |
| Tamano del ControlNet union vs. 4 ControlNets | 635 MB vs. 2.890 MB |
| Latencia de decodificacion DWD (MACaQ MXFP4) | 2,53 ms |
| Aceleracion DWD vs. SD-VAE | 54,6x |
| PSNR DWD sobre MACaQ MXFP4 W4A4 | 30,85 dB |
| PSNR DWD sobre DreamShaper 8 LCM | 31,96 dB |
| LPIPS DWD sobre DreamShaper 8 LCM | 0,0758 |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ControlNet union ocupa 635 MB y la cabeza DWD 11,45 MB, a lo que se suma el backbone SD 1.5 (DreamShaper 8 LCM en FP16 o MACaQ en MXFP4 W4A4 de 467 MB).
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de los checkpoints, el pipeline es compatible con GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido tamaño del ControlNet y de la cabeza DWD, pero no se detallan modelos ni VRAM mínima.
- Opciones de despliegue: los scripts incluidos son infer_sd15_union_dwd.py e infer_sd15_dwd_l4.py (PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de imagen.
- Latencia y throughput: solo se declara la latencia de la cabeza DWD (2,53 ms) y la aceleración de 2,64x en inferencia 1-pass; no hay datos de throughput global del pipeline.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Condiciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v1sd15_union_cn_plus | ControlNet union destilado | 635 MB + 11,45 MB DWD | 4 en 1 (Canny++, Depth++, Seg++, NormalBAE) | CreativeML OpenRAIL-M | Hugging Face (ApacheOne) |
| ControlNet++ (Canny++, Depth++, ADE20K Seg++) | ControlNet individual | no disponible | 1 por checkpoint | no disponible | Hugging Face |
| ControlNet v1.1 NormalBAE | ControlNet individual | no disponible | 1 (normales) | no disponible | Hugging Face |
| Stable Diffusion 1.5 + VAE estándar | Modelo base | no disponible | sin control | CreativeML OpenRAIL-M | Hugging Face |

La comparativa se limita a los componentes citados en la model card; no se dispone de datos de rendimiento de los ControlNets originales para contrastar FID o similitud coseno de forma independiente.

## Limitaciones y advertencias

- Modelo de imagen, no de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso; cualquier uso en esos escenarios requeriría un modelo adicional.
- Dependencia del backbone: el ControlNet está destilado para SD 1.5 y calibrado para DreamShaper 8 LCM y SD15_MACaQ_pruned_fullwidth; su comportamiento con otros backbones SD 1.5 no está documentado.
- Resolución limitada a 512x512, propia de SD 1.5; no se documenta soporte para resoluciones superiores.
- La cabeza DWD sustituye al VAE, pero su calidad se ha medido solo con PSNR y LPIPS sobre los backbones indicados; no hay evaluación perceptual independiente.
- Los topes RMS (res_rms_p95) están calibrados específicamente para MXFP4 W4A4; usarlos con otras cuantizaciones puede degradar la calidad o saturar activaciones.
- Sesgos y riesgo de alucinación visual: no documentados en la información disponible; al heredar el backbone SD 1.5, arrastra los sesgos del dataset de entrenamiento original.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibición de usos dañinos o ilegales recogidos en la licencia); conviene revisar sus cláusulas antes de un despliegue en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni informes independientes de calidad.
- El identificador arxiv:2611.22287 aparece en las etiquetas, pero no se dispone del contenido del paper para verificar los métodos declarados.

## Enlaces

- Hugging Face: https://huggingface.co/ApacheOne/v1sd15_union_cn_plus
- Backbone MACaQ: https://huggingface.co/ApacheOne/SD15_MACaQ_pruned_fullwidth
- Backbone base: https://huggingface.co/Lykon/dreamshaper-8-lcm
- Paper referenciado en etiquetas: arxiv:2611.22287 (contenido no disponible en la información proporcionada)
