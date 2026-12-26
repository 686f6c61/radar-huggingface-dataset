# contactakashagarwal1/afterclick-rawnind-linear-onnx

## Resumen

RawNIND UtNet2 Linear Rec.2020 (ONNX) es una exportacion a ONNX del modelo de denoising RawNIND en su variante UtNet2 para imagenes RAW de tres canales en espacio lineal Rec.2020. Lo publica el usuario de Hugging Face contactakashagarwal1 como conversión directa del checkpoint original de PyTorch (`iter_3405000.pt`), manteniendo los pesos sin cambios. El modelo original lo desarrollan Benoit Brummer y Christophe De Vleeschouwer (UCLouvain).

El modelo resuelve el problema de restauracion de imagen RAW en sensores no-Bayer (Fujifilm X-Trans, DNG lineal, Foveon, etc.), donde los pipelines de denoising tradicionales basados en patron Bayer no aplican. Concretamente, toma una imagen RGB lineal en Rec.2020 normalizada entre 0 y 1 y devuelve una version denoised en el mismo espacio, que el llamador debe reescalar con `match_gain` frente a la entrada sin recortar.

Es relevante ahora porque permite desplegar el denoiser en entornos de inferencia ligeros sin dependencia de PyTorch, ya que el fichero ONNX pesa aproximadamente 31 MB (31.050.932 bytes) y fija la interfaz de entrada/salida en tensores float32 de forma `[1, 3, 512, 512]`. El modelo se publica bajo licencia CC BY 4.0, lo que facilita su integracion en proyectos de fotografia computacional y pipelines de revelado RAW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UtNet2 (red tipo U-Net, variante del proyecto RawNIND; tags del repo indican x-trans) |
| Parametros totales | no disponible (el peso del fichero ONNX es de 31.050.932 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (exportado en float32) |
| Idiomas soportados | no disponibles (modelo de imagen) |
| Licencia | CC BY 4.0 (original dual GPL-3.0 / CC BY 4.0) |
| Formato de pesos | ONNX (opset 17), fichero `rawnind_linear_utnet2.onnx` |

## Arquitectura y entrenamiento

El modelo corresponde a un denoiser UtNet2 de tres canales, entrenado en el proyecto RawNIND para operar sobre espacios de color lineales perfilados (linear Rec.2020 en esta variante) en lugar de mosaicos Bayer. Segun la model card, el checkpoint utilizado es `iter_3405000.pt` procedente del experimento `DenoiserTrainingProfiledRGBToProfiledRGB_3ch_2024-11-14-prgb_ms-ssim_mgout_notrans_valeither_noownpics_-1`, lo que indica una configuracion de entrenamiento RGB perfilado a RGB perfilado con objetivo combinado MS-SSIM y una salida con ganancia gestionada por el llamador (`mgout`).

La exportacion a ONNX se realizo con pesos estrictamente sin cambios (`strict=True`), en opset 17. El modelo original forma parte del trabajo *Learning Joint Denoising, Demosaicing, and Compression from the Raw Natural Image Noise Dataset* (arXiv:2501.08924), que propone entrenar conjuntamente tareas de denoising, demosaicing y compresion sobre el dataset Raw Natural Image Noise Dataset (RNIND). No se dispone de detalles adicionales sobre numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO, ya que no aplica a un modelo de restauracion de imagen.

## Capacidades

- Denoising de imagenes RAW en espacio lineal Rec.2020 con tensor de entrada `[1, 3, 512, 512]` float32 normalizado en `0..1`.
- Salida `denoised_rec2020` en el mismo espacio lineal, con escala no normalizada que el llamador reescala mediante `match_gain` frente a la entrada sin recortar.
- Compatibilidad con sensores no-Bayer: Fujifilm X-Trans, DNG lineal, Foveon y similares.
- Restauracion conjunta de ruido y demosaicing (segun el paper asociado, el modelo aprende tareas conjuntas de denoising, demosaicing y compresion).
- Ejecucion via runtime ONNX, sin dependencia de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Revelado RAW de camaras Fujifilm X-Trans: el modelo procesa directamente la imagen en espacio lineal Rec.2020, evitando pipelines Bayer tradicionales que no aplican a patrones X-Trans de 6x6.
- Pipelines de RAW lineal en DNG: integrable en flujos de conversion que ya trabajan en Rec.2020 lineal, con una unica pasada de inferencia por tesela de 512x512.
- Aplicaciones de fotografia computacional en produccion: al estar en ONNX opset 17, se puede ejecutar con `onnxruntime` en servidores CPU o GPU sin cargar PyTorch, reduciendo el footprint de despliegue.
- Procesado por teselas de imagenes de alta resolucion: la interfaz fija de 512x512 permite dividir la imagen en bloques y reconstruir tras el denoising, util para fotografia de gran formato.
- Integracion en herramientas de escritorio de edicion RAW: el tamano de 31 MB del fichero ONNX facilita su empaquetado en distribuciones de aplicaciones cliente.
- Investigacion en restauracion RAW: uso como baseline reproducible del denoiser RawNIND en espacio lineal Rec.2020 para experimentos de comparacion.
- Evaluacion de sensores no-Bayer: aplicacion en estudios de calidad de imagen sobre sensores Foveon o X-Trans donde se quiere cuantificar el beneficio del denoising neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX ocupa ~31 MB en float32; una ejecucion con un unico tensor `[1, 3, 512, 512]` requiere del orden de decenas de megabytes adicionales de activaciones, por lo que es ejecutable incluso en CPU.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) o integrada es suficiente, aunque no se han publicado cifras especificas.
- Cabe en GPU consumer: si, dado el tamano del modelo (31 MB) y la resolucion de entrada 512x512.
- Opciones de despliegue: `onnxruntime` (CPU/CUDA/DirectML), cualquier runtime compatible con ONNX opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RawNIND UtNet2 Linear Rec.2020 (ONNX) | no disponible (fichero ONNX de 31 MB) | imagen `[1, 3, 512, 512]` | CC BY 4.0 | Hugging Face (este repo) |
| RawNIND original (PyTorch, repositorio trougnouf/rawnind_jddc) | no disponible | imagenes RAW / lineales | GPL-3.0 / CC BY 4.0 | GitHub |
| Otros denoisers RAW especificos (no disponibles en la informacion proporcionada) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion sobre arquitectura detallada, datos de entrenamiento, sesgos y metricas es limitada: la model card solo describe la interfaz de entrada/salida y el origen del checkpoint.
- Riesgo de artefactos de restauracion (alucinacion visual sutil en patrones finos) no cuantificado en la informacion disponible.
- Entrada fija de 512x512: procesar imagenes de mayor resolucion requiere teselado manual y gestion de bordes.
- La salida no esta normalizada y necesita aplicacion explicita de `match_gain` frente a la entrada sin recortar; omitir este paso produce imagenes con escala incorrecta.
- Licencia CC BY 4.0: permite uso comercial y modificaciones siempre que se cite atribucion a los autores originales (Benoit Brummer y Christophe De Vleeschouwer, UCLouvain) y se indique el origen (paper arXiv:2501.08924, repositorio trougnouf/rawnind_jddc, dataset Raw Natural Image Noise Dataset).
- Se distribuye "as is", sin garantias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el modelo no ha sido validado por la comunidad.
- Modelo especifico para sensores no-Bayer; no es adecuado para mosaicos Bayer sin las adaptaciones del proyecto original.

## Enlaces

- Hugging Face: https://huggingface.co/contactakashagarwal1/afterclick-rawnind-linear-onnx
- Repositorio original: https://github.com/trougnouf/rawnind_jddc
- Paper: arXiv:2501.08924 (*Learning Joint Denoising, Demosaicing, and Compression from the Raw Natural Image Noise Dataset*)
- Dataset (RNIND): https://doi.org/10.14428/DVN/DEQCIM
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
