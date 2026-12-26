# AbrahamPJ/facefusion-mobile-models-0.1.0

## Resumen
FaceFusion Mobile model sets 0.1.0 es un repositorio de modelos convertidos creado por AbrahamPJ para FaceFusion Mobile, un port para Android de la ruta de face swap por defecto de FaceFusion que se ejecuta íntegramente en el teléfono. El repositorio no contiene un modelo generativo único, sino un conjunto completo de modelos de visión (detector facial, landmarker 2D, reconocedor, swapper, enhancer, lip syncer, editor y animador de rostro) empaquetados en dos variantes: gráficos QAIRT compilados para la NPU Hexagon de Qualcomm y pares `.param`/`.bin` de ncnn para el resto de dispositivos.

El problema que resuelve es la ejecución de un pipeline de face swap de varios estadios en hardware de consumo móvil, con una selección automática de variante en el arranque según la arquitectura del chip. Los binarios de contexto Hexagon se distribuyen en cuatro tiers (`v68`, `v73`, `v79`, `v81`) de unos 355-361 MB cada uno, mientras que el conjunto ncnn ocupa 604,1 MB al almacenarse en fp16.

Es relevante ahora porque muestra un patrón de despliegue edge-AI realista: cuantización W8A16 por canal con QAIRT 2.49.0, verificación de integridad mediante `manifest.json` y SHA256, y un modelo obligatorio de comprobación de contenido (NSFW) como puerta de inicialización. El repo ocupa 6,2 GB, no tiene descargas registradas y cuenta con 12 likes.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales por estadio (YOLOFace, FAN2D, ArcFace, HyperSwap, GPEN, Wav2Lip, LivePortrait) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de imagen; ventana de audio de 200 ms para el lip syncer) |
| Tipos de cuantizacion | W8A16 por canal (QAIRT); fp16 (ncnn); fp32 en `nsfw_v79.bin` y en HyperSwap antes de cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (mixed-per-model), enlace a LICENSE.md de FaceFusion |
| Formato de pesos | Binarios de contexto QAIRT (`.bin`) y pares ncnn (`.param`/`.bin`) |

## Arquitectura y entrenamiento
El repositorio agrupa seis modelos por tier. Cada tier contiene `yoloface_<tier>.bin` (detector facial 640x640), `fan2d_<tier>.bin` (landmarker 2D con el grafo cortado en `heatmaps`), `arcface_<tier>.bin` (reconocedor con embedding de 512 dimensiones), `hyperswap_<tier>.bin` (swapper 256x256, con fp32 demotado antes de cuantizar), `gpen_<tier>.bin` (enhancer 256x256, opcional) y `wav2lip_<tier>.bin` (lip syncer 96x96, opcional). La edición y animación de rostro usa cuatro ficheros LivePortrait (`lp_feature_`, `lp_motion_`, `lp_gencut_`, `lp_mlp_`) que deben estar todos presentes.

Las cifras técnicas conocidas son parciales: el enhancer consume 8,57 GMAC por rostro frente a los 31,93 GMAC del swapper; el wav2lip consta de un grafo de 143 nodos de convoluciones, ReLU y sumas. En el enhancer, la fusión de 18 bloques de desenfoque en una convolución agrupada redujo la latencia de 23,35 ms a 2,45 ms por rostro en v79 sin pérdida de precisión. No se detallan en la información disponible volúmenes de entrenamiento, composición de datasets ni si hubo RLHF/DPO, dado que no se trata de modelos entrenados en este repositorio sino de conversiones de modelos de terceros.

## Capacidades
- Detección de rostro a 640x640 y regresión de landmarks faciales 2D.
- Reconocimiento facial mediante embeddings de 512 dimensiones para selección de objetivo.
- Face swap imagen a imagen a 256x256 (HyperSwap), con etapa opcional de mejora de detalle (GPEN).
- Sincronización de labios (Wav2Lip) condicionada por un espectrograma mel de 80x16 sobre una ventana de 200 ms del audio del clip.
- Edición y animación de rostro del tipo LivePortrait mediante cuatro grafos encadenados.
- Comprobación de contenido NSFW como puerta obligatoria de inicialización.
- Ejecución offline en dispositivo: NPU Hexagon vía QAIRT o GPU mediante Vulkan con respaldo CPU vía ncnn.
- No dispone de generación de texto, razonamiento, código ni capacidades multilingües.

## Casos de uso
- Procesado de vídeo local en Android: el pipeline completo de seis estadios corre en el teléfono sin enviar rostros a la nube, lo que evita transferencias de datos biométricos y reduce costes de servidor.
- Aplicaciones de privacidad para publicar contenido: sustituir rostros de vídeos antes de compartirlos, usando el enhancer para preservar detalle y el lip syncer para mantener la consistencia de la boca con el audio.
- Prototipado de filtros de realidad aumentada: el animador LivePortrait permite animar retratos con vídeo de conducción en dispositivos con GPU Vulkan.
- Anonimización de material audiovisual: el reconocedor ArcFace con embedding de 512 dimensiones puede usarse como etapa de identificación previa a la sustitución en flujos de ocultación de identidad.
- Evaluación de rendimiento NPU frente a GPU: con 75 ms por fotograma a 720p en Snapdragon 8 Elite con NPU y unos 325 ms con la NPU desactivada, el conjunto sirve como referencia comparativa de rutas de aceleración.
- Verificación de integridad en despliegues móviles: `manifest.json` con tamaños y SHA256 permite validar descargas de 355-604 MB antes de inicializar la inferencia, útil para canalizar artefactos de modelos a través de CDN.
- Investigación de cuantización edge: las métricas de SNR (30,87 dB en el swapper, 38,23 dB en el enhancer, 44,30 dB en el wav2lip y 42,7 dB de acuerdo entre ncnn y la NPU) permiten estudiar el impacto de W8A16 frente a fp16 por tipo de red.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks comparativos estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay métricas internas de latencia y calidad de cuantización:

| Modelo | Metrica | Valor |
|---|---|---|
| Pipeline completo (v79, 720p) | Latencia por fotograma | 75 ms |
| Pipeline completo (ncnn, 8 Elite sin NPU) | Latencia por fotograma | ~325 ms |
| `gpen` | GMAC por rostro | 8,57 |
| `hyperswap` | GMAC por rostro | 31,93 |
| `gpen` (v79) | Latencia por rostro | 2,45 ms (build previo: 23,35 ms) |
| `wav2lip` | Latencia (v79) | 1,03 ms por fotograma; 13 ms de primera carga |
| `wav2lip` | SNR de despliegue (peor de 6) | 44,30 dB (float: 47,61 dB) |
| `hyperswap` | SNR de cuantización | 30,87 dB |
| `gpen` | SNR de cuantización | 38,23 dB |
| ncnn frente a NPU | Acuerdo de salida | 42,7 dB |
| Preparación de audio | Coste | ~28 ms por segundo de audio, una vez por clip |

## Requisitos de hardware
- Qualcomm NPU Hexagon obligatoria para los binarios de contexto QAIRT; cada binario está fijado a una arquitectura y no carga en otra distinta.
- Tiers por chip: `v68` (360,1 MB) para Snapdragon 888 y anteriores, 8 Gen 1 o cualquier parte con menos de 8 MB de VTCM; `v73` (360,6 MB) para 8 Gen 2, 8 Gen 3 y partes v79 distintas del SM8750; `v79` (361,1 MB) para Snapdragon 8 Elite (SM8750); `v81` (355,4 MB) para Snapdragon 8 Elite Gen 5.
- Conjunto `ncnn/` (604,1 MB) para el resto de teléfonos, incluidos los no Qualcomm, con ejecución en GPU vía Vulkan y respaldo en CPU.
- El tier de contexto no equivale a la arquitectura de runtime: un 8 Gen 3 es silicio v73 que usa el tier de contexto v68 pero requiere el runtime V73 incluido en el APK.
- En Snapdragon 8 Elite, la ruta NPU rinde a 75 ms por fotograma 720p y la ruta ncnn con NPU desactivada a unos 325 ms.
- Dos etapas del conjunto ncnn están fijadas a CPU independientemente del dispositivo (detalle no completado en la información disponible).
- No se especifican opciones de despliegue genéricas como vLLM, llama.cpp u Ollama, ya que los formatos son binarios QAIRT y ncnn propietarios del pipeline.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FaceFusion Mobile model sets 0.1.0 | no disponible (6 modelos por tier) | no disponible | 75 ms/fotograma 720p en v79; 325 ms en ncnn | other (mixed-per-model) | Repo HF 6,2 GB, sin descargas registradas |
| FaceFusion (escritorio, upstream) | no disponible | no disponible | no disponible | otras condiciones (ver LICENSE.md) | Repositorio GitHub público |
| ncnn (framework) | no aplica | no disponible | no disponible | no disponible | Repositorio público |
| QAIRT / QNN (runtime Qualcomm) | no aplica | no disponible | no disponible | no disponible | Distribución Qualcomm |

No se dispone de datos comparativos de otros conjuntos on-device equivalentes en la información proporcionada.

## Limitaciones y advertencias
- Licencia `other` (`mixed-per-model`): la licencia final depende de cada modelo incluido y se remite al LICENSE.md de FaceFusion. Es imprescindible revisarla antes de cualquier uso comercial.
- Los binarios de contexto Hexagon están fijados a una arquitectura y no cargan en otra; mezclar tiers invalida la ejecución.
- Un binario truncado puede parecer válido y fallar al cargar, por lo que la verificación SHA256 contra `manifest.json` es imprescindible.
- El modelo de contenido NSFW es obligatorio: su ausencia se trata como fallo de inicialización, no como arranque sin control.
- Existe un modelo NSFW obsoleto, `nsfwq_<tier>.bin`, calibrado sobre un rango de entrada incorrecto, que solo se conserva por compatibilidad con la app 0.2.1.
- El build cuantizado del NSFW desplaza el estadístico de decisión unos +0,087 hacia el marcado, de modo que los tiers inferiores rechazan marginalmente más.
- El lip syncer se ejecuta sobre el audio tal cual, sin el extractor de voz de 66,8 MB del proyecto original (no convertido): con música de fondo, la entrada difiere de la esperada por el modelo upstream. Solo funciona con clips que contengan audio.
- El enhancer es la única etapa de la que la app prescinde si falta el binario.
- Los modelos operan sobre imagen y audio; no hay cobertura multilingüe ni de texto.
- Riesgo de artefactos y de falsos negativos en la comprobación NSFW no cuantificados en la información disponible.
- El repositorio no registra descargas, lo que limita la evidencia de uso comunitario.

## Enlaces
- Hugging Face: https://huggingface.co/AbrahamPJ/facefusion-mobile-models-0.1.0
- Repositorio FaceFusion Mobile: https://github.com/AbrahamPaulJ/facefusion-mobile
- Repositorio FaceFusion: https://github.com/facefusion/facefusion
- Licencia: https://github.com/facefusion/facefusion/blob/master/LICENSE.md
