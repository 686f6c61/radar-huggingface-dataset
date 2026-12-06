# Kashif-detectors/weights-public

## Resumen

`Kashif-detectors/weights-public` es un repositorio de redistribución de checkpoints de detección de deepfakes, no un modelo generativo ni un modelo entrenado por el autor. Recopila los pesos de los detectores servidos por el sistema `qcri/deepfake-detectors` cuya licencia permite redistribución, incluido uso comercial, y los publica sin modificar bajo la licencia de sus autores originales. El repositorio ocupa 16 GB y contiene 11 detectores repartidos entre dos modalidades: imagen (7 detectores) y audio (5 detectores).

Cada fichero se organiza en la ruta `<modalidad>/<ruta>`, donde la ruta coincide con la del manifiesto `weights.manifest.json` del proyecto de origen. La herramienta `deploy/setup/fetch_weights.py` descarga desde este repositorio y verifica el sha256 de cada fichero contra dicho manifiesto, de modo que el repositorio funciona como espejo verificable de pesos de terceros.

Su relevancia es práctica: agrupa en un único punto de descarga detectores de deepfake de imagen y audio con licencias permisivas (Apache-2.0 y MIT), lo que facilita desplegar pipelines de detección de contenido sintético sin tener que rastrear cada checkpoint en su repositorio original. No es un modelo único con arquitectura y contexto definidos, sino una colección heterogénea de clasificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea de detectores: ViT (CLIP ViT-L/14, DINOv2 ViT-L/14, timm ViT-S/16) para imagen; w2v-BERT 2.0 y XLS-R (300M y 1B) para audio |
| Parametros totales | No disponible (varia por detector; el repo pesa 16 GB en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (son clasificadores, no modelos generativos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | other (cada checkpoint conserva su licencia original: Apache-2.0 o MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye checkpoints ya entrenados por sus autores. La composición es la siguiente. En imagen: `clipdet` (cabeza Apache-2.0 sobre backbone LAION CLIP ViT-L/14 CommonPool.XL, MIT), `community_forensics` (ViT-S/16 de timm afinado, MIT), `corvi2023` (Apache-2.0), `dda` (Apache-2.0, incluye DINOv2 ViT-L/14), `drct` (Apache-2.0, pesos del repositorio de ModelScope), `safe` (Apache-2.0) y `univfd` (MIT). En audio: `pellav2` (MIT, incluye w2v-BERT 2.0), `pellav3` (MIT, incluye XLS-R 1B y w2v-BERT 2.0), `spectra_0` y `spectra_aasist` (Apache-2.0 según el campo de licencia del repositorio, aunque el texto de la model card dice MIT; se incluyen ambos textos; incluyen XLS-R 300M) y `tropa_voice_mini` (Apache-2.0, incluye XLS-R 300M).

Los detectores de imagen se basan en transformers de visión (ViT) que clasifican imágenes reales frente a sintéticas, algunos con cabezas de alineación de datos o ajuste fino sobre backbones preentrenados. Los de audio emplean modelos de representación del habla (w2v-BERT 2.0 y XLS-R) como extractores de características seguidos de cabezas de clasificación. No se dispone de detalles sobre tokens de entrenamiento, composición de datasets ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Clasificación binaria de imágenes reales frente a generadas por IA (detectores de imagen).
- Clasificación de audio real frente a sintético o clonado de voz (detectores de audio).
- Detección de contenido generado por difusión y otros generadores sintéticos mediante backbones CLIP y DINOv2.
- Detección de voz sintética y deepfakes de audio mediante representaciones w2v-BERT 2.0 y XLS-R.
- Verificación de integridad de pesos mediante sha256 contra un manifiesto.
- Redistribución con trazabilidad de licencias: cada detector incluye el texto de licencia upstream en `licenses/<modalidad>/<detector>/`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: son clasificadores.

## Casos de uso

- Moderación de contenido en plataformas: integrar los detectores de imagen para marcar imágenes sospechosas de ser generadas por IA antes de su publicación, usando `clipdet`, `univfd` o `dda` según el tipo de contenido.
- Verificación de autenticidad de imágenes en prensa y redes: desplegar varios detectores en paralelo y combinar sus salidas para reducir falsos positivos en la revisión de material gráfico recibido.
- Detección de voz clonada en atención al cliente: usar `pellav3` o `tropa_voice_mini` para marcar llamadas cuyo audio presente indicios de síntesis antes de procesar la solicitud.
- Análisis forense de audio en investigaciones: aplicar `spectra_0` y `spectra_aasist` sobre grabaciones para obtener una señal adicional de manipulación o generación sintética.
- Automatización de pipelines de verificación: descargar los pesos con `fetch_weights.py`, que valida el sha256 de cada fichero, e integrarlos en un servicio de inferencia que procese lotes de imágenes o audios.
- Auditoría de licencias en productos comerciales: reutilizar únicamente los detectores con licencia Apache-2.0 o MIT (todos los listados) para incorporarlos a un producto con uso comercial, consultando los textos de licencia incluidos en el repositorio.
- Evaluación comparativa de detectores: cargar varios checkpoints de la misma modalidad y medir su acuerdo y su tasa de error sobre un conjunto de validación propio antes de elegir uno para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de cada detector. Los backbones ViT-L/14 (CLIP, DINOv2) y XLS-R 1B requieren más memoria que los ViT-S/16 y XLS-R 300M.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los backbones, los detectores basados en ViT-L/14 y XLS-R 1B se benefician de GPU con al menos 16 GB de VRAM; los basados en ViT-S/16 y XLS-R 300M pueden ejecutarse en GPU de consumo.
- ¿Cabe en GPU de consumo? Probablemente sí para los detectores ligeros (ViT-S/16, XLS-R 300M); no confirmado para los pesados.
- Opciones de despliegue: no se especifican en la información disponible; al ser pesos en safetensors, son compatibles con cargadores estándar de PyTorch y con el pipeline `qcri/deepfake-detectors` del que proceden.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Modalidades | Licencia | Formato |
|---|---|---|---|---|
| Kashif-detectors/weights-public | 11 detectores de deepfake redistribuidos | Imagen y audio | other (Apache-2.0 y MIT por checkpoint) | safetensors |
| OwensLab/commfor-model-384 | Detector único de imagen | Imagen | MIT | no disponible |
| Sadanie/pellav3-audio-deepfake-detector | Detector único de audio | Audio | MIT | no disponible |
| lab260/Spectra-AASIST | Detector único de audio | Audio | Apache-2.0 / MIT (discrepancia) | no disponible |

La comparativa se limita a los repositorios de origen citados en la model card; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier fallo, sesgo o limitación proviene de los detectores originales, que se redistribuyen sin cambios.
- No hay información sobre sesgos, tasas de error ni robustez frente a generadores no vistos en el entrenamiento de cada detector.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación.
- La licencia del repositorio es `other`; el uso comercial depende de la licencia de cada checkpoint (Apache-2.0 o MIT en todos los listados), que debe verificarse en `licenses/<modalidad>/<detector>/`.
- Existe una discrepancia de licencia en `spectra_0` y `spectra_aasist`: el campo del repositorio dice Apache-2.0 y la model card dice MIT; se incluyen ambos textos y conviene revisarlos antes de uso comercial.
- Los detectores de audio `pellav2` y `pellav3` declaran MIT sin nombrar titular de copyright, lo que puede complicar la atribución.
- No se especifican idiomas soportados ni dominios de aplicación validados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- La fecha de creación indicada (2026-12-06) es futura respecto a la información habitual de Hugging Face y conviene verificarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kashif-detectors/weights-public
- ClipBased-SyntheticImageDetection: https://github.com/grip-unina/ClipBased-SyntheticImageDetection
- LAION CLIP ViT-L/14 CommonPool.XL: https://huggingface.co/laion/CLIP-ViT-L-14-CommonPool.XL-s13B-b90K
- Community Forensics: https://huggingface.co/OwensLab/commfor-model-384
- Dual-Data-Alignment: https://huggingface.co/Junwei-Xi/Dual-Data-Alignment
- DRCT-2M (ModelScope): https://modelscope.cn/datasets/BokingChen/DRCT-2M
- Pellav2: https://huggingface.co/Sadanie/pellav2-audio-deepfake-detector
- Pellav3: https://huggingface.co/Sadanie/pellav3-audio-deepfake-detector
- SAFE: https://github.com/ouxiang-li/safe
- Spectra_0: https://huggingface.co/lab260/spectra_0
- Spectra-AASIST: https://huggingface.co/lab260/Spectra-AASIST
- Tropa Voice Mini: https://huggingface.co/wasitaigeneratedcom/ai-voice-detector-small
- UniversalFakeDetect: https://github.com/WisconsinAIVision/UniversalFakeDetect
