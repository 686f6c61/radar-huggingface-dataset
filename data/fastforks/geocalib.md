# fastforks/geocalib

## Resumen

GeoCalib es un modelo de calibración de cámara a partir de una sola imagen, presentado por Veicht et al. en ECCV 2024. Resuelve un problema clásico de visión por computador: estimar los parámetros intrínsecos de una cámara (distancia focal, campo de visión vertical) y la dirección de la gravedad (roll y pitch) sin necesidad de patrones de calibración ni de múltiples vistas. El modelo predice, píxel a píxel, campos de perspectiva (vectores "up" y latitud) con sus confianzas asociadas, y posteriormente ajusta la cámara mediante un optimizador Levenberg-Marquardt diferenciable.

La ficha que nos ocupa corresponde al repositorio `fastforks/geocalib`, un empaquetado de terceros que no aloja pesos: descarga los pesos originales de los autores y los verifica contra hashes SHA-256. La red troncal es una MSCAN-L, y el modelo está etiquetado como experimental dentro del ecosistema fastforks, con dos backends (`portable` y `kernels`). Su relevancia actual radica en que permite obtener intrínsecos y orientación de cámara en un único paso, con latencias de decenas de milisegundos en GPU consumer, lo que lo hace útil para pipelines de fotogrametría, realidad aumentada o preprocesado de datasets de imágenes.

La licencia de los pesos es CC-BY-4.0 (uso comercial permitido), mientras que el código original es Apache-2.0. El modelo está pensado para imágenes RGB de cualquier resolución con lados múltiplos de 32 y al menos 32 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MSCAN-L (red de predicción de campos de perspectiva) + optimizador Levenberg-Marquardt diferenciable |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16, fp32 (TensorRT en fp16/fp32); no se documentan cuantizaciones de enteros |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | pesos CC-BY-4.0; código original Apache-2.0 |
| Formato de pesos | pesos originales de los autores (`.tar` con checkpoint); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

GeoCalib combina una red neuronal convolucional MSCAN-L que predice, para cada píxel, un campo de perspectiva (vector "up" y latitud) junto con una confianza, y un optimizador Levenberg-Marquardt diferenciable que ajusta los parámetros de la cámara (distancia focal y dirección de gravedad) minimizando el error entre los campos predichos y los que generaría una cámara candidata. De este ajuste se derivan los intrínsecos `[3,3]`, la gravedad en el sistema de la cámara, roll, pitch y el campo de visión vertical (vfov).

El entrenamiento se realizó sobre OpenPano, un dataset construido a partir de recortes en perspectiva de aproximadamente 2.800 panoramas de 360 grados públicos (PolyHaven, HDRMaps, AmbientCG, BlenderKit). Según la model card, la supervisión se basa en los campos de perspectiva generados a partir de la geometría conocida de los recortes. No se documentan en la información disponible detalles sobre RLHF, DPO ni número exacto de tokens o iteraciones de entrenamiento.

## Capacidades

- Calibración de cámara a partir de una sola imagen RGB: estima intrínsecos `[3,3]`, dirección de gravedad, roll, pitch y campo de visión vertical.
- Predicción de campos de perspectiva por píxel con mapas de confianza.
- Ajuste diferenciable de parámetros de cámara mediante Levenberg-Marquardt.
- Acepta imágenes de cualquier resolución H x W >= 32, con padding a múltiplos de 32; probado hasta 3000x4000 en fp16 con 0,5 GiB de memoria pico.
- Dos backends de ejecución: `portable` y `kernels`.
- Compatible con `torch.compile` y con exportación a ONNX/TensorRT (el motor TensorRT acelera solo el predictor de campos; el ajuste de cámara permanece en modo eager).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y geométrico.

## Casos de uso

- Preprocesado de datasets de imágenes para fotogrametría: estimar intrínsecos y orientación de cámara de cada imagen antes de un pipeline SfM, reduciendo la dependencia de calibración previa y mejorando la inicialización.
- Realidad aumentada en dispositivos: obtener roll, pitch y campo de visión vertical de una foto o frame para alinear contenido virtual con la escena sin sensores inerciales, con latencias de ~68 ms en 1080x1920.
- Corrección automática de horizonte en fotografía: usar roll y pitch estimados para enderezar imágenes en lotes, aprovechando la robustez del ajuste Levenberg-Marquardt frente a ruido en los campos predichos.
- Reconstrucción 3D y NeRF: proporcionar intrínsecos iniciales a pipelines de reconstrucción cuando los metadatos EXIF son incompletos o poco fiables, acelerando la convergencia.
- Análisis forense de imágenes: estimar la geometría de captura (vfov, orientación) para verificar coherencia de una imagen con la cámara declarada.
- Robótica y vehículos autónomos: estimar la orientación relativa a la gravedad de una cámara monocular como comprobación redundante frente a la IMU, con bajo coste computacional (277 MiB pico en backend `kernels`).
- Indexación y etiquetado de imágenes a gran escala: extraer características geométricas (vfov, roll, pitch) para enriquecer metadatos en catálogos, con throughput adecuado para lotes en GPU consumer.

## Benchmarks y rendimiento

Resultados de precisión sobre LaMAR2k (AUC@5 grados en % para roll / pitch / vfov, protocolo del paper de GeoCalib, `compute_auc(min_error=1)`):

| Variante | Dataset | original fp32 | portable | kernels | portable + torch.compile | TensorRT |
|---|---|---|---|---|---|---|
| geocalib-pinhole | LaMAR2k, 2000 imágenes | 92,6 / 76,8 / 41,6 | 92,6 / 76,8 / 41,6 | 92,6 / 76,8 / 41,6 | no disponible | 92,6 / 76,8 / 41,6 |
| geocalib-pinhole | LaMAR2k, cada 10ª (200) | 90,2 / 76,7 / 44,0 | 90,2 / 76,6 / 44,0 | 90,2 / 76,6 / 44,0 | no disponible | no disponible |
| geocalib-pinhole | LaMAR2k, cada 20ª (100) | no disponible | 89,9 / 75,0 / 43,0 | no disponible | 89,9 / 75,0 / 43,0 | no disponible |
| geocalib-pinhole | LaMAR2k, 97 retratos | no disponible | 89,6 / 74,5 / 42,6 | no disponible | no disponible | 89,6 / ... |

Rendimiento en calibración sintética 1080x1920 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original | portable | kernels | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| geocalib-pinhole | 106 ms | 68,0 ms | 68,4 ms | 1,6x | 320 / 376 | 277 / 336 |

Carga y primera llamada:

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| geocalib-pinhole | 1,80 s | 0,27 s | 0,44 s | 0,84 s | 1,84 s | 0,74 s |

Con `torch.compile` y TensorRT (1080x1920): portable 68,0 ms; compile 73,1 ms (28,4 s de compilación en frío); TensorRT con API pública no disponible. En 1920x1440: portable 123 ms; TensorRT 109 ms con motor fp32 (solo predictor de campos, build independiente, 42,9 s de construcción).

## Requisitos de hardware

- VRAM estimada: 320 MiB pico asignados (376 reservados) en backend `portable` para 1080x1920 en fp16; 277 MiB (336 reservados) en backend `kernels`; 433 MiB (560 reservados) en 1920x1440.
- Probado en RTX 5060 Ti 16 GB, sm_120, fp16; soporta imágenes de hasta 3000x4000 con 0,5 GiB pico asignados y 0,6 GiB reservados.
- Cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Opciones de despliegue: PyTorch nativo (backends `portable` y `kernels`), `torch.compile`, exportación ONNX + TensorRT (solo predictor de campos). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: ~68 ms por imagen 1080x1920 en portable/kernels; ~123 ms en 1920x1440; carga del modelo en 0,27-0,44 s; primera llamada en 0,74-1,84 s según backend.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GeoCalib (fastforks) | Campos de perspectiva + LM diferenciable | no disponible (MSCAN-L) | Imagen RGB >= 32x32 | AUC@5º roll 92,6 / pitch 76,8 / vfov 41,6 (LaMAR2k) | CC-BY-4.0 (pesos), Apache-2.0 (código) | Pesos vía enlaces de autores, verificación SHA-256 |
| Perspective Fields (Zhu et al.) | Predicción directa de campos de perspectiva | no disponible | Imagen RGB | no disponible en la información | no disponible | no disponible |
| DeepCalib | Regresión directa de intrínsecos | no disponible | Imagen RGB | no disponible en la información | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos numéricos frente a estos u otros métodos de calibración monocular; los datos de la tabla de precisión corresponden únicamente a GeoCalib bajo distintos modos de ejecución.

## Limitaciones y advertencias

- Modelo etiquetado como experimental por el empaquetador; no se garantiza estabilidad de API ni de resultados en producción.
- Solo se documenta la variante `geocalib-pinhole`; no hay variantes para cámaras con distorsión no pinhole en la información disponible.
- La precisión en vfov es notablemente inferior a la de roll (AUC@5º de 41,6 frente a 92,6 en LaMAR2k), por lo que la estimación del campo de visión vertical debe tratarse con cautela.
- Entrenado sobre OpenPano (panoramas públicos); puede presentar sesgos hacia escenas y geometrías similares a las del dataset y degradarse en dominios muy distintos (interiores extremos, macro, imágenes sintéticas).
- Riesgo de alucinación geométrica: en imágenes sin estructura rectilínea o con poca textura, los campos de perspectiva pueden ser inconsistentes y el ajuste LM puede converger a soluciones erróneas.
- El repositorio no aloja pesos; depende de enlaces externos de los autores y de verificación por SHA-256, lo que introduce un paso adicional de integridad en el despliegue.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero la model card advierte que el paquete es de uso de investigación y que deben revisarse los ficheros `LICENSE` y `LICENSE-WEIGHTS` antes de otros usos.
- TensorRT solo acelera el predictor de campos; el ajuste de cámara permanece en eager, limitando la ganancia extremo a extremo.
- No soporta texto, audio ni tareas multimodales más allá de la imagen RGB de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/geocalib
- Código del empaquetado fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de GeoCalib (commit 1dedb29f94fc): https://github.com/cvg/GeoCalib
- Pesos originales (geocalib-pinhole.tar): https://github.com/cvg/GeoCalib/releases/download/v1.0/geocalib-pinhole.tar
- Fichero de definición de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/calibration/models/geocalib/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia del código original: https://github.com/cvg/GeoCalib/blob/1dedb29f94fc11b896c5f572005978aeebccd67f/LICENSE
- README del proyecto original: https://github.com/cvg/GeoCalib/blob/1dedb29f94fc11b896c5f572005978aeebccd67f/README.md
