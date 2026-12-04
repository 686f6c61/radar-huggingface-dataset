# FlowAIVideo/Flow-AI-Video-Generator

## Resumen

Flow AI Video Generator no es un modelo de pesos abiertos, sino un servicio alojado en la nube cuyo repositorio en Hugging Face actúa como página de presentación y punto de acceso. La plataforma, desarrollada por FlowAIVideo, permite generar vídeo a partir de texto o de una imagen inicial combinando en un único menú varios modelos propietarios de terceros: Veo 3.1 (en variantes Lite, Fast y Quality) de Google, Gemini Omni Flash de Google, Seedance 2.0 Mini y 2.5 de ByteDance, y Kling 4.0 Flash y 4.0 de Kuaishou. Además integra modelos de imagen fija (Nano Banana 2.1, Nano Banana Pro, GPT Image 2.6 y Seedream 5.5) para crear el fotograma inicial.

El valor diferencial no reside en una arquitectura propia, sino en la agregación: el usuario puede probar la misma idea sobre varios generadores sin cuentas ni claves separadas, con salida en MP4 con audio sincronizado y soporte de fotograma final y modo referencia (hasta nueve imágenes o vídeos de referencia según el modelo). Es relevante ahora porque concentra en una sola interfaz los generadores de vídeo más punteros del mercado, aunque no expone pesos, arquitectura ni datos de entrenamiento.

No se dispone de información técnica sobre parámetros, arquitectura interna ni proceso de entrenamiento de los modelos subyacentes, ya que son sistemas cerrados accesibles únicamente vía API. La ficha se limita, por tanto, a documentar las capacidades observables del servicio y sus condiciones de uso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; agrega modelos propietarios de Google, ByteDance y Kuaishou) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (duración de clip: 3-30 s según modelo) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en, es, pt, fr |
| Licencia | flow-ai-video-terms (other) |
| Formato de pesos | no disponible (salida en MP4; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura de los modelos subyacentes. El servicio orquesta modelos cerrados de terceros: Veo 3.1 (Lite, Fast, Quality) y Gemini Omni Flash de Google, Seedance 2.0 Mini y 2.5 de ByteDance, y Kling 4.0 Flash y 4.0 de Kuaishou. Cada uno tiene sus propias limitaciones de duración, resolución y entradas: Veo 3.1 genera clips de 8 s a 720p, 1080p o 4K con audio siempre activo; Gemini Omni Flash admite 4-10 s de 360p a 4K y hasta siete referencias (imágenes o un vídeo); Seedance 2.5 llega a 30 s y 1080p con nueve imágenes, vídeo y audio de referencia; Kling 4.0 alcanza 30 s a 1080p con audio estéreo.

Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La única información operativa es la de la interfaz: modos texto a vídeo, imagen a vídeo (con fotograma final opcional en varios modelos) y modo referencia, además de la generación de audio sincronizado con la imagen en todos los modelos de vídeo listados.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con control de sujeto, acción, lugar y cámara.
- Generación de vídeo a partir de una imagen inicial (image-to-video), con fotograma final opcional en Veo 3.1, Gemini Omni Flash, Seedance y Kling 4.0.
- Modo referencia: construcción de escenas a partir de hasta nueve imágenes (Seedance y Kling), siete referencias en Gemini Omni Flash (incluyendo un vídeo corto que ocupa dos slots).
- Audio sincronizado con la imagen en todos los modelos de vídeo: efectos (lluvia, pasos) y diálogo hablado.
- Generación de imágenes fijas mediante modelos integrados (Nano Banana 2.1, Nano Banana Pro, GPT Image 2.6, Seedream 5.5) para crear el fotograma inicial.
- Selección de relación de aspecto 16:9 o 9:16.
- Soporte multilingüe de prompts en inglés, español, portugués y francés.
- Descarga del resultado en MP4 y almacenamiento en la sección "My Videos".
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un servicio de generación, no un LLM conversacional.

## Casos de uso

- Publicidad y redes sociales: generación de clips verticales de 9:16 de hasta 30 s con audio para campañas en TikTok o Reels, eligiendo el modelo según la duración y resolución necesarias.
- Prototipado de storyboards: convertir un guion en varios clips cortos de 8 s con Veo 3.1 para validar una secuencia antes de producirla en vídeo real.
- Imagen a vídeo para e-commerce: subir una foto de producto como primer fotograma y animarla con movimiento de cámara controlado para fichas de producto.
- Doblaje y diálogo: usar la generación de audio con líneas entre comillas y hablante identificado para crear escenas con voz sincronizada en español, inglés, portugués o francés.
- Previsualización de efectos visuales: emplear el modo referencia con varias imágenes para mantener coherencia de personaje o escenario entre planos.
- Creación de material didáctico: generar clips explicativos cortos con sonido ambiente y narración para cursos o presentaciones.
- Pruebas comparativas de generadores: evaluar la misma idea sobre Veo, Gemini, Seedance y Kling desde una sola cuenta para decidir qué modelo encaja en un flujo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FVD, CLIP score, MOS) ni comparativas numéricas entre los modelos agregados.

## Requisitos de hardware

- No aplica: el servicio se ejecuta en la nube del proveedor; el usuario solo necesita un navegador en móvil o escritorio.
- No se requiere VRAM local ni GPU propia.
- No es posible el despliegue local: no se distribuyen pesos (ni safetensors ni GGUF), por lo que no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- El consumo se mide en créditos por ejecución; una cuenta nueva recibe créditos de bienvenida suficientes para un clip corto y las ejecuciones fallidas o filtradas devuelven los créditos.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Servicio | Modelos incluidos | Duración máx. | Resolución máx. | Audio | Licencia / acceso |
|---|---|---|---|---|---|
| Flow AI Video | Veo 3.1, Gemini Omni Flash, Seedance 2.0/2.5, Kling 4.0 | 30 s (Seedance 2.5, Kling 4.0) | 4K (Veo 3.1, Gemini Omni Flash) | Sí, en todos | Propietaria (flow-ai-video-terms), acceso vía web |
| Google Veo 3.1 (acceso directo) | Solo Veo 3.1 | 8 s | 4K | Sí | Propietaria, acceso vía API de Google |
| ByteDance Seedance 2.5 (acceso directo) | Solo Seedance | 30 s | 1080p | Sí | Propietaria, acceso vía API de ByteDance |
| Kuaishou Kling 4.0 (acceso directo) | Solo Kling | 30 s | 1080p | Sí, estéreo | Propietaria, acceso vía API de Kuaishou |

La ventaja de Flow AI Video frente al acceso directo a cada proveedor es la unificación de cuentas y la comparación en una sola interfaz; la desventaja es la capa adicional de dependencia y el modelo de créditos.

## Limitaciones y advertencias

- No es un modelo de pesos abiertos: no hay acceso a arquitectura, parámetros ni datos de entrenamiento, lo que impide auditoría técnica o ajuste fino.
- Dependencia de terceros: la disponibilidad, calidad y precios dependen de las APIs de Google, ByteDance y Kuaishou, que pueden cambiar sin aviso.
- Riesgo de alucinación visual y de audio: los modelos generativos pueden producir movimientos incoherentes, texto ilegible o diálogos desincronizados.
- Sesgos: no documentados, pero heredados de los modelos subyacentes; no hay información sobre sesgos demográficos o culturales.
- Limitaciones de idioma: los prompts se aceptan en en, es, pt y fr, pero no se garantiza la calidad del audio hablado en todos ellos.
- Licencia restrictiva: el uso se rige por los términos de servicio de Flow AI Video; el usuario conserva derechos comerciales sobre lo generado, pero una imagen subida requiere derechos propios y consentimiento de las personas reconocibles.
- Restricciones de contenido: las ejecuciones pueden filtrarse y, en tal caso, se devuelven los créditos, lo que indica moderación automática con posibles falsos positivos.
- Consumo por créditos: el coste se muestra antes de ejecutar, pero no se publica una tabla de precios en la información disponible.
- Sin garantías de reproducibilidad: no se documentan semillas ni parámetros de control fino.

## Enlaces

- Hugging Face: https://huggingface.co/FlowAIVideo/Flow-AI-Video-Generator
- Sitio del servicio: https://flowaivideo.me/
- Términos de servicio: https://flowaivideo.me/terms-of-service
