# JoshuaPeddle/keepsake-models

## Resumen

Keepsake models es un repositorio de pesos convertidos a ExecuTorch publicado por Joshua Peddle que contiene los cuatro modelos de visión por computador utilizados por Yesteryear, una aplicación privada de restauración de fotografías. No se trata de un modelo de lenguaje ni de un modelo entrenado por el autor: cada fichero es una reexportación sin reentrenamiento de un modelo abierto ya publicado (Real-ESRGAN, Bringing Old Photos Back to Life, LaMa y DDColor), transformada para ejecutarse en el dispositivo mediante ExecuTorch 1.4.

El repositorio resuelve un problema concreto de ingeniería: llevar modelos de restauración de imagen a Android e iOS sin depender de servidores, con pesos en formato `.pte` optimizados para CPU (XNNPACK, float32) y para Core ML en iOS (float16). La relevancia actual está en que ejemplifica el flujo de conversión de modelos de visión a runtimes on-device, incluyendo una variante con cuantización int8 de pesos y activaciones dinámicas que reduce el tamaño de 150 MB a 38 MB.

El tamaño total del repositorio es de 0,9 GB, la licencia es mixta (cada modelo conserva la licencia de su upstream: BSD-3-Clause, MIT y Apache-2.0) y no se dispone de información sobre idiomas ni sobre pipeline en Hugging Face. No es un modelo generativo de texto: es un conjunto de artefactos de inferencia para tareas de superresolución, detección de arañazos, inpainting y colorización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales y transformers de visión (una por tarea): Real-ESRGAN x4v3, detector de arañazos de Bringing Old Photos Back to Life, LaMa big-lama y DDColor tiny |
| Parametros totales | no disponible (no se publica el recuento por modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen; ventanas de tiles de 256, 384 y 512 px) |
| Tipos de cuantizacion | float32 (XNNPACK), float16 (Core ML) e int8 con activaciones cuantizadas dinámicamente (solo detector de arañazos) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | mixta: BSD-3-Clause (Real-ESRGAN), MIT (Bringing Old Photos Back to Life), Apache-2.0 (LaMa y DDColor); textos completos en `licenses/` y `LICENSE.md` |
| Formato de pesos | `.pte` de ExecuTorch (variantes `_xnnpack`, `_xnnpack_int8` y `_coreml`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: reexporta pesos upstream sin cambios. Real-ESRGAN general x4v3 realiza superresolución 4x sobre tiles de 256 px; el detector de arañazos de Bringing Old Photos Back to Life localiza roturas y rasguños en tiles de 384 px; LaMa (big-lama) hace inpainting sobre tiles de 512 px; y DDColor tiny coloriza imágenes de 512 px. Cada red conserva su arquitectura original (generadores GAN con bloques residuales en Real-ESRGAN, red de detección de daños en BOPBTL, red con transformada de Fourier en LaMa y arquitectura con atención y normalización espectral en DDColor).

Las modificaciones son puramente de compatibilidad con ExecuTorch y matemáticamente equivalentes, verificadas contra los modelos PyTorch originales: en LaMa la transformada de Fourier se calcula como multiplicaciones matriciales contra tablas DFT fijas; en DDColor la layer norm, la atención y el pooling se reescriben con operaciones soportadas por XNNPACK y la normalización espectral se pliega en los pesos; en todos los modelos el padding por reflexión se construye con slices y las entradas y salidas se envuelven para la aplicación (por ejemplo, LaMa recibe RGB más un canal de máscara y compone su propia salida). La variante int8 del detector de arañazos usa pesos de 8 bits con activaciones cuantizadas dinámicamente.

## Capacidades

- Superresolución de imagen 4x con Real-ESRGAN x4v3 sobre tiles de 256 px.
- Detección de arañazos y roturas en fotografías antiguas con el modelo de Bringing Old Photos Back to Life sobre tiles de 384 px.
- Inpainting de zonas dañadas con LaMa big-lama sobre tiles de 512 px, incluyendo la composición automática de la salida a partir de RGB y máscara.
- Colorización automática de fotografías en blanco y negro con DDColor tiny sobre tiles de 512 px.
- Ejecución completamente on-device: CPU con XNNPACK en Android e iOS, y Core ML con float16 en iOS.
- Variante cuantizada int8 del detector de arañazos (38 MB frente a 150 MB) con máscaras que coinciden con el modelo float con IoU de 0,95 a 0,98 en fotos de prueba.
- No soporta tool calling, agentes, razonamiento multi-step ni procesamiento de lenguaje; son modelos de visión puros.

## Casos de uso

- Restauración de fotografías familiares en aplicaciones móviles: el flujo encadena detección de arañazos, inpainting y superresolución 4x localmente, sin subir imágenes a un servidor, lo que preserva la privacidad del usuario.
- Digitalización de archivos históricos: LaMa repara roturas y rasguños en escaneos de fotografías antiguas usando máscaras generadas por el detector BOPBTL, con tiles de 512 px que permiten procesar imágenes de alta resolución por partes.
- Colorización de fondos fotográficos en blanco y negro: DDColor tiny colorea imágenes de 512 px en el propio dispositivo, adecuado para aplicaciones de consumo que no pueden asumir costes de GPU en la nube.
- Mejora de miniaturas y previsualizaciones: Real-ESRGAN x4v3 con tiles de 256 px permite aumentar la resolución de imágenes pequeñas en tiempo de ejecución en Android o iOS.
- Aplicaciones sin conectividad: al descargarse los `.pte` la primera vez que se usa una función, la restauración funciona offline, útil en entornos con red limitada o en despliegues kiosco.
- Prototipado de pipelines de visión on-device: sirve como referencia de conversión a ExecuTorch de modelos GAN y transformers de visión, incluyendo la sustitución de operaciones no soportadas por equivalentes.
- Distribución con huella de memoria reducida: la variante int8 del detector de arañazos permite incluir la detección de daños en dispositivos Android con menos almacenamiento disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la coincidencia de máscaras de la variante int8 del detector de arañazos con el modelo float, con IoU de 0,95 a 0,98 en fotos de prueba.

## Requisitos de hardware

- Inferencia en CPU móvil mediante XNNPACK (float32) en Android e iOS; en iOS existe variante Core ML float16 para Real-ESRGAN y el detector de arañazos.
- VRAM: no aplica, son modelos on-device sin GPU dedicada; el consumo es de memoria RAM del teléfono y del almacenamiento del repositorio (0,9 GB en total).
- Tamaño por fichero: el detector de arañazos int8 ocupa 38 MB frente a 150 MB en float, según la model card.
- GPU recomendadas: no disponibles; el diseño está orientado a CPU móvil, no a A100, H100 ni RTX 4090.
- Despliegue: runtime ExecuTorch 1.4; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Keepsake models (este repo) | Superresolución, detección de daños, inpainting y colorización | `.pte` ExecuTorch | Mixta (BSD-3-Clause, MIT, Apache-2.0) | Hugging Face, 148 descargas |
| Real-ESRGAN upstream | Superresolución 4x | PyTorch | BSD-3-Clause | GitHub y pesos oficiales |
| LaMa upstream (big-lama) | Inpainting | PyTorch | Apache-2.0 | GitHub y pesos oficiales |
| DDColor upstream (tiny) | Colorización | PyTorch | Apache-2.0 | GitHub y pesos oficiales |

La comparativa relevante es frente a los modelos upstream: Keepsake no aporta mejoras de calidad, sino portabilidad a ExecuTorch y variantes cuantizadas. No se dispone de datos de rendimiento comparativo entre las versiones `.pte` y los originales PyTorch más allá de la equivalencia matemática declarada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Los pesos no se han reentrenado; cualquier sesgo o limitación de los modelos upstream se hereda sin cambios.
- LaMa y DDColor solo se distribuyen en XNNPACK porque sus builds Core ML float16 no alcanzaban precisión suficiente; en iOS se usa la ruta XNNPACK para esos dos modelos.
- Los pesos de LaMa y DDColor se entrenaron con Places365 e ImageNet, cuyos términos de uso afectan a las imágenes de esos datasets.
- La licencia es mixta y cada componente conserva su licencia upstream; es imprescindible revisar `LICENSE.md` y `licenses/` antes de uso comercial.
- El repositorio está pensado para una aplicación privada concreta; no se documentan idiomas, pipeline ni parámetros totales.
- Riesgo de artefactos propios de los modelos GAN de restauración (alucinación de detalles en caras y texturas) no cuantificado en la información disponible.
- El procesamiento por tiles puede producir costuras visibles en imágenes grandes si no se solapan adecuadamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JoshuaPeddle/keepsake-models
- ExecuTorch: https://github.com/pytorch/executorch
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Bringing Old Photos Back to Life: https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life
- LaMa: https://github.com/advimman/lama
- DDColor: https://github.com/piddnad/DDColor
