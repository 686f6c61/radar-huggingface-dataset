# latentdivergence/gfpgan-v14-onnx

## Resumen

GFPGAN v1.4 en formato ONNX es una réplica no modificada del modelo de restauración facial GFPGAN (Generative Facial Prior-GAN), desarrollado originalmente por Tencent ARC Lab y publicado en CVPR 2021. Resuelve el problema de la restauración facial a ciegas en imágenes del mundo real: reconstruye rostros degradados por baja resolución, ruido, compresión JPEG o artefactos de generación, utilizando un prior facial generativo derivado de StyleGAN2.

Esta ficha corresponde a la copia subida por el usuario latentdivergence el 25 de diciembre de 2026, que redistribuye el archivo `GFPGANv1.4.onnx` (0,3 GB) tomado del repositorio de Meeperomi, sin cambios respecto al original. El interés práctico de esta variante es que ofrece el modelo en formato ONNX, lo que permite ejecutarlo con ONNX Runtime, OpenCV DNN o TensorRT en lugar de depender del stack de PyTorch original.

Al tratarse de un modelo de visión por computador (no un LLM), no dispone de parámetros de lenguaje, ventana de contexto ni capacidades de generación de texto. La información técnica disponible se limita a lo publicado en la model card y en el repositorio original de Tencent ARC Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN con prior facial generativo (StyleGAN2 como prior + red de restauración con bloques RRDB) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (archivo ONNX único de 0,3 GB; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (procesa imágenes, no texto) |
| Licencia | gfpgan-license (Apache 2.0 con excepciones para componentes de terceros) |
| Formato de pesos | ONNX (`GFPGANv1.4.onnx`) |

## Arquitectura y entrenamiento

GFPGAN combina una red generativa facial previa basada en StyleGAN2 con una red de restauración compuesta por bloques RRDB (Residual-in-Residual Dense Block) y mecanismos de atención espacial. El prior generativo aporta información semántica de rostros reales que guía la reconstrucción de detalles finos (ojos, piel, cabello) que se han perdido en la imagen degradada, evitando el aspecto artificial típico de los modelos de superresolución puramente discriminativos. La arquitectura incluye además una red discriminadora y pérdidas de identidad y fidelidad durante el entrenamiento.

El modelo original fue entrenado por Tencent ARC Lab sobre conjuntos de datos faciales de alta calidad (FFHQ y CelebA-HQ en el repositorio original), con un pipeline que degrada artificialmente las imágenes para simular condiciones reales. Los detalles concretos de número de tokens o pasos de entrenamiento no están disponibles en la información proporcionada. La versión aquí descrita es únicamente una conversión a ONNX del checkpoint v1.4 sin reentrenamiento ni modificación de pesos (SHA-256 documentado en la model card: `cd7311b8d9e13cdb1e208b12363182da58c7bf45e26d1aa67bbeac4751aae92e`).

## Capacidades

- Restauración facial a ciegas de imágenes degradadas (baja resolución, ruido, desenfoque, compresión).
- Reconstrucción de detalles faciales guiada por prior generativo (ojos, piel, rasgos).
- Superresolución de rostros con salida de mayor calidad visual que la entrada.
- Integración en pipelines de visión por computador mediante ONNX Runtime, OpenCV DNN, TensorRT o DirectML.
- Procesamiento de imágenes individuales; no se documenta soporte de vídeo por lotes ni de tool calling (no aplica).
- No dispone de capacidades de texto, razonamiento, agentes, tool calling ni multilingües.

## Casos de uso

- Restauración de fotos antiguas o escaneadas: el modelo reconstruye rostros degradados en archivos familiares o históricos digitalizados, usando el prior de StyleGAN2 para recuperar rasgos perdidos por el envejecimiento del papel o el escaneo a baja calidad.
- Mejora de retratos de baja resolución en aplicaciones móviles: el archivo ONNX puede ejecutarse con ONNX Runtime en dispositivos con aceleración por GPU/NPU, permitiendo restaurar avatares o fotos de perfil capturadas con poca luz.
- Limpieza de imágenes generadas por IA: en pipelines de generación de retratos, el modelo corrige artefactos faciales comunes (distorsiones en ojos o piel) antes de la entrega final.
- Post-procesado en aplicaciones de edición fotográfica: integrado en herramientas de retoque, mejora caras en fotos de grupo o recortes ampliados sin necesidad de PyTorch.
- Recuperación de fotogramas en vídeo de vigilancia o baja calidad: se aplica fotograma a fotograma para obtener rostros más nítidos en tareas de identificación visual (con las advertencias de licencia y sesgo pertinentes).
- Prototipado en entornos sin PyTorch: al ser ONNX, permite desplegar el modelo en servicios ligeros (por ejemplo, con ONNX Runtime Web o servidores C++) sin instalar el stack completo de entrenamiento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del archivo (0,3 GB) se espera un consumo moderado (del orden de 1-2 GB con overhead de runtime), aunque no hay cifras publicadas.
- GPU recomendadas: no disponible; funciona en GPUs con soporte ONNX Runtime (CUDA, DirectML o ROCm) y también en CPU.
- Compatibilidad con GPU de consumo: previsiblemente sí en RTX 3060/4060 o superiores por el tamaño reducido del modelo, aunque no hay datos verificados en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), OpenCV DNN, TensorRT, DirectML; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| GFPGAN v1.4 (ONNX, esta ficha) | Restauración facial | ONNX | gfpgan-license (Apache 2.0 + excepciones) | Hugging Face (copia de comunidad) |
| GFPGAN v1.4 original | Restauración facial | PyTorch (.pth) | gfpgan-license | GitHub TencentARC/GFPGAN |
| CodeFormer | Restauración facial | PyTorch | S-Lab License (no comercial en versiones base) | GitHub sczhou/CodeFormer |
| GPEN | Restauración facial | PyTorch | Licencia propia (investigación) | GitHub yangxy/GPEN |

No hay datos de benchmarks comparativos en la información disponible para cuantificar diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: los modelos de restauración facial como GFPGAN pueden alterar la identidad de la persona y están sesgados hacia rostros presentes en los datasets de entrenamiento (FFHQ, CelebA-HQ), con menor fidelidad en tonos de piel, edades o etnias subrepresentadas.
- Riesgo de alucinación visual: el prior generativo puede inventar detalles faciales que no existían en la imagen original, lo que es problemático en contextos forenses o de identificación.
- Licencia restrictiva: aunque GFPGAN se distribuye bajo Apache 2.0, la licencia incluye excepciones para componentes de terceros (StyleGAN2, DFDNet) con términos no comerciales. Es obligatorio revisar el archivo `LICENSE` antes de cualquier uso comercial.
- Esta copia es una redistribución de comunidad sin verificación oficial de Tencent ARC Lab; el autor original no respalda este repositorio.
- Limitaciones de contexto o idioma: no aplica (modelo de visión), pero no se documenta soporte multilingüe ni metadatos de idioma.
- Caveats para producción: no hay información sobre latencia, estabilidad numérica en ONNX Runtime ni pruebas de calidad con el archivo ONNX concreto; conviene validar el SHA-256 y probar el modelo con datos propios antes de integrarlo.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/latentdivergence/gfpgan-v14-onnx
- Copia de origen del archivo ONNX: https://huggingface.co/Meeperomi/GFPGANv1.4-onnx
- Repositorio original: https://github.com/TencentARC/GFPGAN
- Paper: "Towards Real-World Blind Face Restoration with Generative Facial Prior" (Wang, Li, Zhang, Shan, CVPR 2021)
