# AbrahamPJ/facefusion-mobile-models-0.1.0

## Resumen

FaceFusion Mobile model sets 0.1.0 es una colección de modelos convertidos para FaceFusion Mobile, un port para Android de la cadena de face-swap por defecto de FaceFusion que se ejecuta íntegramente en el teléfono. No se trata de un modelo generativo único, sino de un paquete de seis redes especializadas (detector facial, landmarker 2D, reconocedor facial, swapper, enhancer y lip-sync) más un comprobador de contenido obligatorio, distribuidas en dos formatos de despliegue. Lo publica AbrahamPJ en Hugging Face con un repositorio de 6,2 GB y licencia mixta por modelo.

La relevancia del paquete es de ingeniería de despliegue: demuestra cómo llevar un pipeline de visión por computador de varios estadios a hardware móvil con aceleración NPU. Para Qualcomm Hexagon ofrece cuatro tiers de context binaries compilados con QAIRT 2.49.0 y cuantización W8A16 por canal, cada uno anclado a una arquitectura Hexagon concreta. Para el resto de teléfonos ofrece un conjunto ncnn en fp16 que corre sobre Vulkan con fallback a CPU.

El pipeline incluye detección con YOLOFace a 640x640, landmarks 2D con FAN, embeddings de 512 dimensiones con ArcFace, swap a 256x256 con HyperSwap, restauración de detalle con GPEN y sincronización labial con Wav2Lip a 96x96. Es material de referencia para quien necesite evaluar latencias, cuantización y compromisos de precisión en inferencia on-device, no un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computador con seis redes convolucionales especializadas (YOLOFace, FAN 2D, ArcFace, HyperSwap, GPEN, Wav2Lip) más clasificador NSFW |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen y audio, no de texto) |
| Tipos de cuantización | W8A16 por canal (QAIRT 2.49.0) para Hexagon; fp16 para ncnn; un binario NSFW en fp32 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | mixed-per-model, con enlace a la licencia de FaceFusion |
| Formato de pesos | Context binaries QAIRT (`.bin`) y pares ncnn (`.param` + `.bin`) |
| Tamaño del repositorio | 6,2 GB |
| Pipeline declarado | image-to-image |
| Resoluciones de entrada | 640x640 (detector), 256x256 (swapper y enhancer), 96x96 (lip-sync), 80x16 mel (audio) |

## Arquitectura y entrenamiento

El paquete no entrena modelos nuevos: convierte los pesos por defecto de FaceFusion a dos runtimes móviles. Las redes son convolucionales clásicas. YOLOFace actúa como detector a 640x640; FAN 2D extrae landmarks con un graph cut en el nodo `heatmaps`; ArcFace produce un embedding de 512 dimensiones para reconocimiento; HyperSwap realiza el intercambio a 256x256 y se degradó a fp32 antes de cuantizar; GPEN restaura detalle a 256x256 con 8,57 GMAC por cara frente a los 31,93 del swapper; y Wav2Lip redibuja la boca a 96x96 condicionado por un espectrograma mel de 80x16 que cubre una ventana de 200 ms de audio.

La conversión a Hexagon usa QAIRT 2.49.0 con cuantización W8A16 por canal y produce grafos compilados anclados a una arquitectura concreta: un binario no carga en otra. Los cuatro tiers son v68 (360,1 MB, para Snapdragon 888 y anteriores, 8 Gen 1 o cualquier chip con menos de 8 MB de VTCM), v73 (360,6 MB, para 8 Gen 2, 8 Gen 3 y partes v79 distintas del SM8750), v79 (361,1 MB, para Snapdragon 8 Elite SM8750) y v81 (355,4 MB, para Snapdragon 8 Elite Gen 5). El conjunto ncnn ocupa 604,1 MB y se almacena en fp16, de ahí que duplique el tamaño de los tiers cuantizados. El autor advierte que el tier de contexto no equivale a la arquitectura de runtime: un 8 Gen 3 es silicio v73 que usa el tier v68 pero requiere el runtime V73 incluido en el APK.

La innovación técnica destacable es la optimización del enhancer: una versión anterior tardaba 23,35 ms por cara y la actual 2,45 ms en v79, diferencia atribuida a colapsar 18 bloques de blur en una convolución agrupada sin pérdida de precisión. El lip-syncer es el modelo que mejor cuantiza del repositorio, con un SNR de despliegue de 44,30 dB en el peor de seis casos retenidos frente a 47,61 dB de la build en coma flotante, y 1,03 ms de latencia en v79 con 13 ms de primera carga. Para comparar, el swapper mide 30,87 dB y el enhancer 38,23 dB.

## Capacidades

- Detección facial en imágenes con YOLOFace a 640x640.
- Extracción de landmarks faciales 2D con FAN, con corte de grafo en `heatmaps`.
- Reconocimiento e identificación facial mediante embeddings de 512 dimensiones con ArcFace.
- Intercambio de caras (face swap) a 256x256 con HyperSwap.
- Restauración y mejora de detalle de la cara intercambiada con GPEN, opcional en el pipeline.
- Sincronización labial con Wav2Lip a partir de audio real del clip, opcional y solo aplicable a vídeos con sonido.
- Edición y animación facial mediante LivePortrait, con cuatro binarios que deben usarse juntos (`lp_feature_`, `lp_motion_`, `lp_gencut_`, `lp_mlp_`), opcional.
- Comprobación de contenido NSFW obligatoria, con tres variantes de binario según arquitectura y versión de la app.
- Ejecución íntegra on-device, sin llamadas a servidor, con aceleración por NPU Hexagon o por GPU Vulkan.
- No soporta tool calling, agentes, razonamiento multi-step ni procesamiento de lenguaje natural.

## Casos de uso

- Filtros y efectos de vídeo en apps de cámara para Android: el pipeline completo corre en el dispositivo, de modo que una app puede aplicar face swap en tiempo real sin subir fotos a un servidor y sin coste de inferencia en la nube.
- Procesamiento por lotes de vídeo en el propio teléfono: con 75 ms por fotograma a 720p en un Snapdragon 8 Elite con NPU, un clip corto se procesa en el dispositivo mientras el usuario espera, sin depender de conectividad.
- Prototipado de investigación en edge AI: los cuatro tiers Hexagon y el conjunto ncnn permiten medir el impacto de la cuantización W8A16 frente a fp16 en un pipeline real de varias etapas, con métricas de SNR publicadas por etapa.
- Aplicaciones de doblaje o postproducción ligera: Wav2Lip permite ajustar el movimiento de la boca al audio de un clip grabado, útil para demos y contenido de redes sociales generado en móvil.
- Verificación de identidad y agrupación de rostros: ArcFace con embeddings de 512 dimensiones sirve para comparar caras y agrupar imágenes por persona dentro de una app local, sin enviar biometría fuera del dispositivo.
- Moderación de contenido en aplicaciones de edición: el comprobador NSFW obligatorio bloquea el procesamiento cuando detecta contenido inapropiado, y el diseño trata un gate ausente como fallo de inicialización en lugar de continuar sin comprobar.
- Distribución de modelos por tiers en apps móviles: el patrón de medir el chip al arrancar, descargar un único conjunto y verificar SHA256 contra `manifest.json` es reutilizable en cualquier app que despliegue modelos por hardware.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Latencia del pipeline, 720p con NPU | 75 ms por fotograma | Snapdragon 8 Elite, tier v79 |
| Latencia del pipeline, 720p sin NPU | 325 ms por fotograma | Mismo dispositivo, conjunto ncnn |
| Acuerdo NPU frente a ncnn | 42,7 dB | Mismo swap, no una aproximación |
| SNR de despliegue, lip-syncer | 44,30 dB (peor de 6 retenidos) | Float: 47,61 dB |
| SNR de despliegue, swapper | 30,87 dB | W8A16 |
| SNR de despliegue, enhancer | 38,23 dB | W8A16 |
| Latencia del enhancer | 2,45 ms por cara | v79; versión anterior: 23,35 ms |
| Latencia del lip-syncer | 1,03 ms | v79, más 28 ms por segundo de audio para preparar el mel |
| Primera carga del lip-syncer | 13 ms | v79 |
| Coste del enhancer | 8,57 GMAC por cara | Frente a 31,93 GMAC del swapper |
| Desplazamiento del gate NSFW cuantizado | +0,087 hacia el flag | Respecto a la build fp32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por tratarse de modelos de visión y audio.

## Requisitos de hardware

- Despliegue principal en SoC Qualcomm con NPU Hexagon: Snapdragon 888 y anteriores, 8 Gen 1 o chips con menos de 8 MB de VTCM usan el tier v68; 8 Gen 2, 8 Gen 3 y partes v79 distintas del SM8750 usan v73; Snapdragon 8 Elite (SM8750) usa v79; Snapdragon 8 Elite Gen 5 usa v81.
- Despliegue alternativo en cualquier Android con GPU compatible con Vulkan: conjunto ncnn de 604,1 MB con fallback a CPU. Dos etapas quedan fijadas a CPU independientemente del teléfono.
- Descarga por conjunto: entre 355,4 y 361,1 MB para los tiers Hexagon y 604,1 MB para ncnn.
- No aplica VRAM de GPU de escritorio: el paquete está diseñado para memoria unificada móvil y no se documentan requisitos para A100, H100 o RTX 4090.
- Runtimes soportados: QAIRT 2.49.0 para Hexagon y ncnn con Vulkan para el resto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelos.
- Verificación obligatoria de SHA256 contra `manifest.json` tras la descarga: un context binary truncado es un archivo de aspecto plausible que falla al cargar.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FaceFusion Mobile model sets 0.1.0 | Pipeline de face swap móvil, 6 redes | 6,2 GB de repo; 355-604 MB por conjunto | no aplica | Mixta por modelo | Hugging Face |
| FaceFusion original | Pipeline de face swap de escritorio | no disponible | no aplica | Ver licencia de FaceFusion | GitHub |
| InsightFace (ArcFace y modelos asociados) | Modelos de reconocimiento y análisis facial | no disponible | no aplica | no disponible | Repositorio propio |
| Wav2Lip original | Sincronización labial | no disponible | no aplica | no disponible | Repositorio propio |

La comparación directa con los proyectos upstream es la más informativa: este paquete no aporta pesos nuevos, sino conversiones optimizadas de los modelos por defecto de FaceFusion para ejecución móvil. Frente a InsightFace y Wav2Lip originales, la diferencia está en el formato (context binaries QAIRT y ncnn en lugar de ONNX o PyTorch) y en las métricas de despliegue publicadas. No se dispone de datos de benchmarks comparativos con otras implementaciones móviles de face swap en la información proporcionada.

## Limitaciones y advertencias

- Licencia mixta por modelo: cada red del paquete puede tener condiciones distintas, y el enlace apunta a la licencia de FaceFusion. Es imprescindible revisarla antes de cualquier uso comercial.
- Los context binaries Hexagon están anclados a una arquitectura concreta y no cargan en otra; mezclar tiers no está soportado.
- El tier de contexto no coincide con la arquitectura de runtime: un 8 Gen 3 usa el tier v68 pero necesita el runtime V73 incluido en el APK.
- El lip-syncer opera sobre el audio tal como se grabó. El extractor de voz aislada de 66,8 MB que usa el proyecto upstream no está convertido aquí, de modo que un clip con música de fondo recibe una entrada distinta de la que upstream esperaría. En voz limpia ambos caminos coinciden.
- El comprobador NSFW cuantizado desplaza la estadística de decisión unos +0,087 hacia el flag, por lo que los tiers inferiores rechazan marginalmente más que v79. El binario `nsfwq_` está calibrado sobre un rango de entrada incorrecto y solo se mantiene para instalaciones de la app 0.2.1.
- El conjunto ncnn duplica el tamaño de los tiers cuantizados por almacenarse en fp16 y es entre cuatro y cinco veces más lento que la NPU en el mismo dispositivo.
- Riesgo de uso indebido: la tecnología de face swap permite suplantación de identidad y creación de contenido no consentido. El gate NSFW mitiga contenido explícito, no el consentimiento de las personas retratadas.
- No se documentan sesgos demográficos de los modelos subyacentes (detección, reconocimiento y swap) en la información disponible.
- El repositorio tiene 0 descargas y 9 likes en el momento de la consulta, lo que limita la evidencia de uso en producción.
- No hay soporte de texto, tool calling ni razonamiento: no es un modelo de lenguaje y no debe evaluarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/AbrahamPJ/facefusion-mobile-models-0.1.0
- FaceFusion Mobile (repositorio de la app): https://github.com/AbrahamPaulJ/facefusion-mobile
- FaceFusion upstream: https://github.com/facefusion/facefusion
- Licencia de FaceFusion: https://github.com/facefusion/facefusion/blob/master/LICENSE.md
