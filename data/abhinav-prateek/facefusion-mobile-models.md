# abhinav-prateek/facefusion-mobile-models

## Resumen

FaceFusion Mobile model sets es una colección de modelos convertidos para FaceFusion Mobile, un port para Android de la ruta de face-swap por defecto de FaceFusion que se ejecuta íntegramente en el teléfono. El repositorio lo publica abhinav-prateek y contiene dos conjuntos de artefactos: binarios de contexto de Hexagon para NPU de Qualcomm (cuatro niveles: v68, v73, v79 y v81) y un conjunto ncnn para el resto de teléfonos, que se ejecuta en GPU mediante Vulkan con fallback a CPU.

No es un modelo único, sino un pipeline completo de image-to-image compuesto por detector de cara (YOLOFace 640x640), landmarker 2D (FAN2D), reconocedor (ArcFace, embedding de 512 dimensiones), swapper (HyperSwap 256x256), enhancer (GPEN 256x256), lip syncer (Wav2Lip 96x96), editor y animador facial (LivePortrait) y un comprobante de contenido NSFW obligatorio. La conversión se hizo con QAIRT 2.49.0 aplicando cuantización W8A16 por canal para los binarios Hexagon y almacenamiento fp16 para ncnn.

Su relevancia radica en el segmento edge: demuestra face-swap de calidad en dispositivo con latencias de decenas de milisegundos por fotograma sobre NPU (75 ms por fotograma 720p en Snapdragon 8 Elite, frente a 325 ms con ncnn), con verificación SHA256 de cada artefacto y selección automática del nivel según la arquitectura del chip. Los conocimientos de ingeniería publicados (cuantización, requisitos de memoria y compromisos de cada etapa) lo convierten en una referencia útil para despliegue de visión por computador en Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes convolucionales (YOLOFace, FAN2D, ArcFace, HyperSwap, GPEN, Wav2Lip, LivePortrait y gate NSFW); grafos compilados QAIRT para Hexagon o pares ncnn `.param`/`.bin` |
| Parametros totales | No disponible por modelo individual; el conjunto completo pesa 355,4-361,1 MB por nivel Hexagon y 604,1 MB en ncnn |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión); ventana de audio de 200 ms en el lip syncer |
| Tipos de cuantizacion | W8A16 por canal (QAIRT, binarios Hexagon); fp16 (ncnn); un artefacto NSFW fp32 solo para v79 |
| Idiomas soportados | No disponible (modelos de imagen; el lip syncer condiciona sobre audio) |
| Licencia | other / mixed-per-model, enlazada a la licencia de FaceFusion |
| Formato de pesos | Binarios de contexto Hexagon (no ONNX), pares ncnn `.param` y `.bin`, `manifest.json` con tamaños y SHA256 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: convierte los modelos por defecto de la ruta de face-swap de FaceFusion 3.8.2 a formatos ejecutables en Android. Para teléfonos con NPU Hexagon se generan binarios de contexto compilados con QAIRT 2.49.0 y cuantización W8A16 por canal, fijados a una arquitectura concreta de Hexagon de modo que un binario no carga en otra. Para el resto de dispositivos se ofrecen pares ncnn en fp16 que corren en GPU vía Vulkan con respaldo en CPU; ncnn ocupa aproximadamente el doble porque no está cuantizado a 8 bits.

Cada nivel incluye siete u ocho etapas: `yoloface` (detector 640x640), `fan2d` (landmarks 2D, grafo cortado en `heatmaps`), `arcface` (reconocedor, embedding 512-d), `hyperswap` (swapper 256x256, degradado a fp32 antes de cuantizar), `gpen` (enhancer 256x256, opcional), `wav2lip` (lip syncer 96x96, opcional), cuatro grafos de LivePortrait para editor y animador facial (opcionales, todos juntos) y el comprobante de contenido. Hay innovaciones de ingeniería documentadas: la reescritura del enhancer colapsando 18 bloques de blur en una convolución agrupada reduce la latencia de 23,35 ms a 2,45 ms por cara sin pérdida de precisión, y el lip syncer se cuantiza notablemente bien (SNR de despliegue de 44,30 dB frente a 30,87 dB del swapper y 38,23 dB del enhancer). El swapper cuesta 31,93 GMAC por cara y el enhancer 8,57 GMAC.

## Capacidades

- Face swap sobre imagen y vídeo: sustitución de rostro a 256x256 con detección 640x640 y reconocimiento por embedding de 512 dimensiones.
- Detección facial y extracción de landmarks 2D.
- Restauración de detalle del rostro intercambiado mediante el enhancer GPEN (etapa opcional, omitida si falta el binario).
- Sincronización labial en vídeo con audio mediante Wav2Lip, condicionada por un espectrograma mel de 80x16 correspondiente a una ventana de 200 ms del audio del propio clip.
- Edición y animación facial con LivePortrait (cuatro grafos: feature, motion, gencut y mlp).
- Filtrado de contenido NSFW obligatorio: la ausencia del grafo de control se trata como fallo de inicialización, no como permiso para continuar sin comprobar.
- Ejecución en NPU Hexagon con selección automática de nivel según el SoC, o en GPU Vulkan con fallback a CPU mediante ncnn.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües de lenguaje.

## Casos de uso

- Efectos de vídeo en tiempo real en Android: el pipeline completo opera a 75 ms por fotograma 720p sobre NPU de Snapdragon 8 Elite, adecuado para aplicaciones de cámara y creación de contenido que requieren respuesta interactiva en el dispositivo.
- Integración en aplicaciones existentes de FaceFusion Mobile: la app mide el chip al arranque y descarga un único conjunto (v68, v73, v79, v81 o ncnn), evitando la gestión manual de artefactos por parte del desarrollador.
- Doblaje y sincronización labial de clips cortos: Wav2Lip redibuja la boca a partir de 200 ms de audio propio del clip con un coste de aproximadamente 1 ms por fotograma y 28 ms de preparación de audio por segundo, útil para vídeos de redes sociales grabados con voz limpia.
- Procesado en dispositivos sin NPU de Qualcomm: el conjunto ncnn permite ofrecer la misma funcionalidad en teléfonos con GPU Vulkan o solo CPU, con equivalencia de resultado de 42,7 dB respecto a la ruta NPU.
- Retoque facial y restauración de detalle en fotografía: GPEN recupera definición en la cara intercambiada a 2,45 ms por cara en v79, por lo que puede ejecutarse de forma interactiva en edición fotográfica.
- Animación y edición de retratos con LivePortrait: los cuatro grafos opcionales permiten modificar expresión y movimiento facial dentro de la misma aplicación, siempre que se instalen de forma conjunta.
- Despliegue mediante el conjunto mínimo sin etapas opcionales: omitiendo enhancer, lip syncer y LivePortrait, la instalación reduce peso y tiempo de inferencia manteniendo el face swap básico.

## Benchmarks y rendimiento

Datos publicados en la model card (mediciones del propio autor, no comparativas con otros repositorios de modelos):

| Metrica | Valor |
|---|---|
| Latencia por fotograma 720p, Snapdragon 8 Elite con NPU activa (v79) | 75 ms |
| Latencia por fotograma 720p, mismo chip con NPU desactivada (ncnn) | 325 ms |
| Acuerdo de resultado entre ruta NPU y ruta ncnn | 42,7 dB |
| SNR de despliegue de Wav2Lip, peor de 6 casos retenidos | 44,30 dB (build float: 47,61 dB) |
| Latencia de Wav2Lip en v79 | 1,03 ms |
| Primera carga de Wav2Lip | 13 ms |
| SNR de despliegue del swapper | 30,87 dB |
| SNR de despliegue del enhancer | 38,23 dB |
| Coste del enhancer GPEN | 8,57 GMAC por cara, 2,45 ms por cara en v79 (build anterior: 23,35 ms) |
| Coste del swapper | 31,93 GMAC por cara |
| Preparacion de audio para Wav2Lip | aproximadamente 28 ms por segundo de audio, una vez por clip |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la información disponible, por tratarse de modelos de visión y audio.

## Requisitos de hardware

- El conjunto Hexagon requiere un Qualcomm NPU con arquitectura concreta: v68 para Snapdragon 888 y anteriores, 8 Gen 1 o cualquier pieza con menos de 8 MB de VTCM; v73 para 8 Gen 2, 8 Gen 3 y piezas v79 distintas del SM8750; v79 para Snapdragon 8 Elite (SM8750); v81 para Snapdragon 8 Elite Gen 5.
- El nivel de contexto no coincide con la arquitectura de ejecución: un 8 Gen 3 es silicio v73 que usa nivel v68 pero requiere el runtime V73 incluido en el APK.
- Requisitos de generación: un 8 Gen 3 exige el nivel v68 (360,1 MB) y no v73; mezclar niveles no está permitido.
- Sin NPU Hexagon: conjunto ncnn de 604,1 MB en fp16, con ejecución en GPU Vulkan y respaldo en CPU; dos etapas quedan fijadas a CPU en cualquier caso.
- Consumo de memoria RAM y VRAM no publicado; no hay requisitos de GPU de escritorio (A100, H100, RTX 4090) porque el objetivo es móvil, y el conjunto ncnn no está publicado para escritorio.
- Despliegue: aplicación Android FaceFusion Mobile (0.2.2 o posterior para el gate `nsfwq2`, 0.4.0 o posterior para el conjunto ncnn); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75 ms por fotograma 720p en NPU v79 y 325 ms con ncnn sin NPU; Wav2Lip 1,03 ms por fotograma más 28 ms por segundo de audio para preparar el mel.
- Almacenamiento: entre 355,4 MB y 361,1 MB por nivel Hexagon, 604,1 MB para ncnn y 43,7 MB adicionales para Wav2Lip por nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FaceFusion Mobile model sets (este) | No disponible; 360 MB por nivel Hexagon, 604 MB ncnn | No aplica | 75 ms por fotograma 720p en NPU v79; 325 ms en ncnn | other, mixed-per-model | Hugging Face, Android |
| FaceFusion (upstream, ruta por defecto) | No disponible | No aplica | No disponible en la información | Licencia de FaceFusion | Escritorio y servidor |
| Modelos InsightFace (arcface y similares) | No disponible | No aplica | No disponible en la información | Licencias propias de InsightFace | Hugging Face, Python |
| LivePortrait | No disponible | No aplica | No disponible en la información | No disponible en la información | Repositorio propio |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; las cuatro filas anteriores solo recogen los datos que la model card menciona de forma explícita.

## Limitaciones y advertencias

- Los binarios Hexagon están fijados a una arquitectura: no cargan en silicio distinto y no deben mezclarse niveles. Un binario de contexto truncado es un archivo de aspecto plausible que falla al cargar, por lo que hay que verificar el SHA256 de `manifest.json` antes de usar nada.
- Para el lip syncer, el audio de un clip con música bajo la voz no es lo que recibiría la versión upstream, que aísla la voz con un extractor de 66,8 MB no convertido aquí; solo en voz limpia coinciden ambos caminos.
- El lip syncer no tiene sentido en fotos ni clips sin audio y la aplicación no lo ofrece en esos casos.
- El comprobante NSFW cuantizado desplaza la estadística de decisión aproximadamente +0,087 hacia marcar contenido, de modo que los niveles inferiores rechazan con algo más de facilidad que la versión v79 fp32.
- `nsfwq_<tier>.bin` está calibrado sobre un rango de entrada incorrecto y solo se mantiene por compatibilidad con la app 0.2.1; ninguna versión más reciente lo solicita.
- La licencia es `other` y `mixed-per-model`, remitida a la licencia de FaceFusion; conviene revisar las condiciones de cada modelo subyacente antes de uso comercial.
- La ruta ncnn tiene dos etapas fijadas a CPU, lo que limita el rendimiento por debajo del de la ruta NPU en chips capaces.
- No hay datos de sesgos ni de tasas de alucinación porque no son modelos generativos de texto; el riesgo principal es la manipulación de identidad facial y el filtrado de contenido.
- No se declaran idiomas soportados ni resultados de benchmarks independientes; las cifras de latencia y SNR provienen del propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abhinav-prateek/facefusion-mobile-models
- FaceFusion Mobile (aplicación Android): https://github.com/AbrahamPaulJ/facefusion-mobile
- FaceFusion (proyecto upstream): https://github.com/facefusion/facefusion
- Licencia de FaceFusion: https://github.com/facefusion/facefusion/blob/master/LICENSE.md
