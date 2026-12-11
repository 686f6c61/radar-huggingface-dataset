# AbrahamPJ/facefusion-mobile-models

## Resumen

FaceFusion Mobile model sets es una colección de modelos convertidos y optimizados para FaceFusion Mobile, un port para Android de la popular herramienta de intercambio de caras FaceFusion. El repositorio no contiene un modelo de lenguaje, sino un conjunto de redes neuronales especializadas (detección facial, landmarks, reconocimiento, intercambio de caras, mejora, sincronización labial y edición facial) empaquetadas para ejecutarse íntegramente en el dispositivo, sin conexión a servidores externos.

El autor, AbrahamPJ, publica dos familias de artefactos: binarios de contexto compilados con QAIRT 2.49.0 para la NPU Hexagon de Qualcomm, organizados en cuatro niveles de arquitectura (v68, v73, v79, v81), y un conjunto alternativo en formato ncnn con almacenamiento fp16 para el resto de teléfonos, que se ejecuta sobre Vulkan con retroceso a CPU. La aplicación detecta el chip al arrancar y descarga automáticamente el conjunto adecuado; el usuario no elige y no debe mezclar niveles.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de despliegue de visión por computador en el borde con cuantización W8A16 por canal y compilación de grafos para NPU; por otro, establece un patrón de empaquetado reproducible (manifiesto con SHA256, conjuntos por arquitectura, verificaciones de integridad) que resulta útil para cualquier proyecto que quiera llevar pipelines de imágenes a móviles de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes convolucionales especializadas (YOLOFace, FAN 2D, ArcFace, HyperSwap, GPEN, Wav2Lip, LivePortrait) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión/audio, no de lenguaje) |
| Tipos de cuantización | QAIRT W8A16 por canal (Hexagon); fp16 (ncnn) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | other / mixed-per-model; enlace a la licencia de FaceFusion |
| Formato de pesos | binarios de contexto QAIRT (.bin) y pares .param/.bin de ncnn |
| Tamaño del repositorio | 6,2 GB |
| Pipeline | image-to-image |
| Versión de QAIRT | 2.49.0 |
| Niveles de contexto Hexagon | v68 (360,1 MB), v73 (360,6 MB), v79 (361,1 MB), v81 (355,4 MB) |
| Conjunto ncnn | 604,1 MB |
| Resolución de entrada | detector 640x640, swapper 256x256, enhancer 256x256, lipsync 96x96 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte y cuantiza los modelos por defecto del pipeline de intercambio de caras de FaceFusion. Cada nivel de Hexagon contiene seis componentes principales más el verificador de contenido: un detector facial YOLOFace a 640x640, un localizador de landmarks 2D FAN cortado en el nodo `heatmaps`, un reconocedor ArcFace que produce embeddings de 512 dimensiones, el intercambiador HyperSwap a 256x256 (demotado a fp32 antes de cuantizar), el mejorador GPEN a 256x256 y el sincronizador labial Wav2Lip a 96x96. Los modelos opcionales de edición y animación facial corresponden a LivePortrait y se distribuyen en cuatro ficheros que deben usarse juntos (`lp_feature_`, `lp_motion_`, `lp_gencut_`, `lp_mlp_`).

La innovación técnica más destacable es la compilación de grafos QAIRT fijados a una arquitectura Hexagon concreta: un binario no carga en otra. El autor advierte explícitamente que el nivel de contexto no equivale a la arquitectura en tiempo de ejecución; por ejemplo, un Snapdragon 8 Gen 3 es silicio v73 que consume el nivel de contexto v68 pero necesita el runtime V73 incluido en el APK. La cuantización W8A16 por canal logra métricas de relación señal-ruido de despliegue medibles: 44,30 dB en el peor de seis casos retenidos para Wav2Lip (frente a 47,61 dB del build en coma flotante), 30,87 dB para el swapper y 38,23 dB para el enhancer. El mejorador GPEN se optimizó colapsando 18 bloques de desenfoque en una convolución agrupada, lo que redujo su latencia de 23,35 ms a 2,45 ms por cara en v79 sin pérdida de precisión.

## Capacidades

- Detección facial en imágenes de 640x640 mediante YOLOFace.
- Localización de landmarks faciales 2D con FAN, con corte de grafo en el nodo `heatmaps`.
- Reconocimiento e identificación facial mediante embeddings de 512 dimensiones de ArcFace.
- Intercambio de caras (face swap) a 256x256 con HyperSwap, con 31,93 GMAC por cara.
- Mejora de detalle de la cara intercambiada con GPEN a 256x256, 8,57 GMAC por cara.
- Sincronización labial con Wav2Lip: acepta una ventana de 200 ms de audio del propio clip como espectrograma mel de 80x16 junto al recorte facial con la mitad inferior en blanco.
- Edición y animación facial con LivePortrait (cuatro subgrafos que deben usarse conjuntamente).
- Verificación de contenido NSFW obligatoria, con tres variantes de fichero según arquitectura y versión de la app.
- Ejecución totalmente en el dispositivo, sin llamadas de red en inferencia.
- Aceleración por NPU Hexagon (QAIRT) o por GPU Vulkan con retroceso a CPU (ncnn).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Intercambio de caras en tiempo real en aplicaciones móviles: el conjunto v79 procesa un fotograma 720p en 75 ms sobre la NPU del Snapdragon 8 Elite, lo que permite previsualización fluida en la propia app sin enviar imágenes a un servidor.
- Procesado por lotes de vídeo en el teléfono: con el conjunto ncnn a unos 325 ms por fotograma 720p, resulta viable convertir clips cortos en segundo plano manteniendo la privacidad del material original.
- Sincronización labial de doblajes caseros: Wav2Lip redibuja la boca a partir del audio del propio clip con un coste de 1,03 ms por fotograma y 28 ms por segundo de audio en la preparación del mel, adecuado para vídeos de creadores que doblan su propio contenido.
- Restauración de detalle en caras generadas: GPEN a 2,45 ms por cara en v79 corrige la pérdida de nitidez típica del intercambio a 256x256, útil en flujos de retoque fotográfico móvil.
- Filtrado previo de contenido en apps de edición: el verificador NSFW obligatorio actúa como puerta de inicialización, de modo que una app de terceros puede reutilizar el mismo patrón para bloquear material no apto antes de mostrar resultados.
- Prototipado de pipelines de visión en el borde: los pares `.param`/`.bin` de ncnn y los binarios QAIRT sirven como referencia para medir el impacto real de la cuantización W8A16 frente a fp16 en hardware móvil, comparando latencias y SNR entre ambas rutas.
- Investigación sobre robustez de la cuantización: las métricas publicadas por componente (30,87 dB del swapper frente a 44,30 dB de Wav2Lip) permiten estudiar qué topologías toleran mejor la cuantización a 8 bits.

## Benchmarks y rendimiento

| Componente | Métrica | Valor |
|---|---|---|
| Wav2Lip (v79) | SNR de despliegue, peor de 6 retenidos | 44,30 dB (float: 47,61 dB) |
| Wav2Lip (v79) | Latencia por fotograma | 1,03 ms |
| Wav2Lip (v79) | Primera carga | 13 ms |
| HyperSwap | SNR de despliegue | 30,87 dB |
| GPEN | SNR de despliegue | 38,23 dB |
| GPEN (v79) | Latencia por cara (build actual) | 2,45 ms |
| GPEN (v79) | Latencia por cara (build anterior) | 23,35 ms |
| HyperSwap | Carga computacional | 31,93 GMAC por cara |
| GPEN | Carga computacional | 8,57 GMAC por cara |
| Pipeline completo (v79, 720p) | Latencia por fotograma | ~75 ms |
| Pipeline ncnn (8 Elite sin NPU, 720p) | Latencia por fotograma | ~325 ms |
| ncnn frente a NPU | Concordancia del resultado | 42,7 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por tratarse de modelos de visión y audio.

## Requisitos de hardware

- Almacenamiento: entre 355,4 MB y 361,1 MB para un nivel Hexagon, o 604,1 MB para el conjunto ncnn completo.
- NPU: Qualcomm Hexagon con arquitectura v68, v73, v79 o v81; cada binario de contexto está fijado a una arquitectura y no carga en otra.
- SoCs compatibles: Snapdragon 888 y anteriores, 8 Gen 1 y cualquier pieza con menos de 8 MB de VTCM usan v68; 8 Gen 2, 8 Gen 3 y piezas v79 distintas del SM8750 usan v73; Snapdragon 8 Elite (SM8750) usa v79; Snapdragon 8 Elite Gen 5 usa v81.
- Alternativa sin NPU: cualquier teléfono, incluidos los no Qualcomm, puede usar el conjunto ncnn sobre Vulkan con retroceso a CPU; dos etapas quedan fijadas a CPU independientemente del teléfono.
- Memoria: no disponible en la información proporcionada.
- Despliegue: la app FaceFusion Mobile resuelve el conjunto en el arranque; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia observada: 75 ms por fotograma 720p en NPU v79 y 325 ms en ncnn sobre el mismo SoC con la NPU desactivada.
- Verificación: `manifest.json` lista cada fichero con tamaño y SHA256; la app comprueba cada hash antes de usar nada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FaceFusion Mobile model sets | Pipeline de face swap en el borde | no disponible | no aplica | other / mixed-per-model | Hugging Face, 6,2 GB |
| FaceFusion (upstream) | Pipeline de face swap en escritorio | no disponible | no aplica | ver licencia de FaceFusion | GitHub |
| InsightFace (ArcFace) | Reconocimiento facial | no disponible | no aplica | no disponible | Repositorio propio |
| Wav2Lip original | Sincronización labial | no disponible | no aplica | no disponible | Repositorio propio |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada: no se publican parámetros totales ni resultados de benchmarks frente a otros pipelines de intercambio de caras.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier evaluación con benchmarks de NLP carece de sentido.
- Un binario de contexto Hexagon solo carga en la arquitectura para la que fue compilado; mezclar niveles o usar un fichero truncado provoca fallo en la carga, no un resultado degradado.
- El nivel de contexto no coincide con la arquitectura en tiempo de ejecución: un 8 Gen 3 toma el nivel v68 pero requiere el runtime V73 del APK.
- El verificador de contenido NSFW es obligatorio; la app trata su ausencia como fallo de inicialización, no como permiso para continuar sin comprobación.
- El build cuantizado del verificador desplaza el estadístico de decisión unos +0,087 hacia el marcado, por lo que los niveles inferiores rechazan marginalmente más que v79.
- Wav2Lip opera sobre el audio tal como se grabó: no se incluye el extractor de voz de 66,8 MB del pipeline original, de modo que un clip con música de fondo recibe una entrada distinta a la que esperaría el modelo upstream.
- El conjunto ncnn tiene dos etapas fijadas a CPU en cualquier teléfono, lo que limita el rendimiento en dispositivos sin NPU utilizable.
- La licencia es mixta por modelo y remite a la licencia de FaceFusion; debe revisarse componente a componente antes de uso comercial.
- No se documentan sesgos demográficos ni tasas de alucinación o falsos positivos del detector y del verificador de contenido.
- El uso de intercambio de caras conlleva riesgos legales y éticos en materia de consentimiento y suplantación; la ficha no avala usos distintos de los permitidos por la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/facefusion-mobile-models
- FaceFusion Mobile (app Android): https://github.com/AbrahamPaulJ/facefusion-mobile
- FaceFusion upstream: https://github.com/facefusion/facefusion
- Licencia de FaceFusion: https://github.com/facefusion/facefusion/blob/master/LICENSE.md
