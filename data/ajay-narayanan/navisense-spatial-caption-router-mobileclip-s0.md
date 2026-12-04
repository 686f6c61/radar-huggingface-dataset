# ajay-narayanan/NaviSense-Spatial-Caption-Router-MobileCLIP-S0

## Resumen

NaviSense Spatial Caption Router · MobileCLIP-S0 es un modelo de enrutamiento (router) desarrollado por el usuario ajay-narayanan que predice, antes de ejecutar ningún captioner, la calidad esperada de la descripción espacial que producirían dos backends concretos: LFM2.5-VL-450M y GPT-4o-mini. No genera texto: dado un par imagen + etiqueta de objeto, devuelve dos puntuaciones numéricas (escala 0-5) que permiten seleccionar el backend que maximiza la utilidad calidad-latencia. El modelo está pensado para aplicaciones de accesibilidad, en concreto para asistencia a personas con discapacidad visual que necesitan descripciones de escenas.

Técnicamente es un clasificador ligero construido sobre los codificadores congelados de apple/MobileCLIP-S0. Una pasada de imagen a 256×256 produce un vector global y 64 vectores locales de 512 dimensiones; tras pooling condicionado por objeto e interacciones global/texto/local se generan 2.569 características que alimentan una cabeza 2569 → 64 → 2 con 164.610 parámetros entrenables. El total del repo safetensors es de 53.969.734 parámetros (la mayoría pertenecen al codificador congelado), con un tamaño de repo de 0,2 GB.

Su relevancia es acotada pero concreta: demuestra una política de enrutamiento consciente de coste en un escenario de accesibilidad móvil, con un benchmark de 5.000 pares de test que muestra una utilidad de 0,686100 frente a 0,675941 del baseline "siempre LFM" o 0,636163 de "siempre GPT-4o-mini". Es un release de investigación, con licencia Apple AML R y sin integración Swift verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileCLIP-S0 congelado (codificadores imagen/texto) + cabeza MLP 2569 → 64 → 2 con ReLU y dropout 0,2 |
| Parametros totales | 53.969.734 (safetensors); cabeza entrenable: 164.610 parámetros + 4 constantes de corrección |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo generativo; entrada = 1 imagen 256×256 + etiqueta de objeto) |
| Tipos de cuantizacion | no disponible (pesos FP32 en safetensors; export CoreML incluido) |
| Idiomas soportados | en (inglés) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License) |
| Formato de pesos | safetensors (FP32, ~216 MB), CoreML (export separado), pytorch |

## Arquitectura y entrenamiento

El router reutiliza los codificadores de imagen y texto de MobileCLIP-S0 en modo congelado. Una única pasada de imagen a 256×256 (RGB con letterboxing EXIF-upright, resize bilineal, padding a 127 y división por 255) genera un vector global y 64 vectores locales de 512 dimensiones. Se aplica un pooling condicionado por objeto a temperatura 5 y se construyen interacciones global/texto/local junto con nueve resúmenes espaciales, dando lugar a 2.569 características de entrada a la cabeza. A diferencia del router de detector, este usa contexto de escena completo en lugar de recorte central.

La cabeza es una MLP de 2569 → 64 → 2 con ReLU y dropout 0,2 durante entrenamiento, con dos salidas sigmoideas tras corrección afín positiva, ordenadas como `[lfm_iphone, gpt4o_mini]`. Estas salidas son puntuaciones esperadas de juez sobre 5, no probabilidades de éxito. El entrenamiento usa 8.000 pares con MSE, AdamW, learning rate 0,001, weight decay 0,05, batch 256 y 35 épocas con semilla 20261126. De 2.000 pares de validación, 1.011 ajustan la corrección de salida y 989 sirven para selección de modelo; los pares de test y reserva no reciben ajuste por gradiente. El checkpoint del codificador y las revisiones de código están fijados en `config.json`. La política de enrutamiento elige el backend que maximiza `predicted_score_over_5 − 0.125 × estimated_latency_seconds`, combinando las últimas ocho llamadas seleccionadas con ocho observaciones previas de la media de entrenamiento.

## Capacidades

- Predicción de calidad de caption espacial: estima la puntuación esperada (0-5) de dos backends concretos (LFM2.5-VL-450M y GPT-4o-mini) para una imagen y una etiqueta de objeto dadas.
- Enrutamiento consciente de coste: implementa una política que combina calidad predicha y latencia estimada con factor λ = 0,125.
- Pooling condicionado por objeto: la etiqueta de objeto modula la representación de la imagen, permitiendo predicciones específicas por objeto solicitado.
- Extracción de características reutilizables: expone `encode_images` y `encode_queries`, y permite cachear embeddings de texto de objeto.
- Actualización online de latencias: `policy.observe(backend, measured_latency_ms)` actualiza únicamente el backend elegido tras su llamada.
- No genera texto, no soporta tool calling, no tiene modo thinking ni capacidades multimodales más allá de la codificación de imagen.

## Casos de uso

- Asistencia a personas con discapacidad visual: el router decide en tiempo real si merece la pena invocar un captioner caro (GPT-4o-mini) o uno ligero (LFM2.5-VL-450M) para describir un objeto concreto en una escena, optimizando batería y latencia en un dispositivo móvil.
- Aplicaciones móviles con presupuesto de latencia: en un pipeline de descripción de escenas, el router permite cumplir objetivos de latencia al elegir el backend ligero cuando la calidad esperada es suficiente.
- Control de costes en APIs de visión: en un servicio que use GPT-4o-mini para captioning, el router reduce el porcentaje de llamadas al modelo caro (30,26% frente al 100% del baseline) manteniendo una puntuación media alta.
- Investigación en enrutamiento de modelos: sirve como referencia reproducible para estudiar políticas de enrutamiento con benchmark de 5.000 pares y utilidad medida.
- Evaluación comparativa de captioners: permite estimar, sin ejecutar ambos modelos, qué backend dará mejor descripción para un objeto y escena dados.
- Prototipado de sistemas de accesibilidad en iOS: los exports CoreML incluidos permiten experimentar con integración en dispositivos Apple, aunque la integración Swift completa y la latencia real en iPhone no están verificadas.

## Benchmarks y rendimiento

Resultados del benchmark de 5.000 pares de test con λ = 0,125 y tiempos de backend almacenados (la latencia del router no se incluye):

| Política | Puntuación media /5 (%) | Latencia media backend (ms) | Llamadas GPT | Utilidad |
|---|---:|---:|---:|---:|
| Siempre LFM | 73,404 | 464,8 | 0% | 0,675941 |
| Siempre GPT-4o-mini | 79,384 | 1261,4 | 100% | 0,636163 |
| Aleatorio uniforme 50/50 | 76,394 | 863,0 | 49,98% | 0,656066 |
| Prior de media de entrenamiento | 73,404 | 464,8 | 0% | 0,675941 |
| Prior por etiqueta de objeto | 74,972 | 606,7 | 18,08% | 0,673883 |
| Umbral de coseno | 79,992 | 992,0 | 65,80% | 0,675916 |
| **Router NaviSense** | 77,392 | 702,6 | 30,26% | **0,686100** |

El límite superior privilegiado (hindsight) es 0,818180 de utilidad, no desplegable porque usa recompensas verdaderas y costes actuales. La calidad es recompensa de juez modelo, no precisión binaria ni humana. Los resultados aleatorios promedian 1.000 ensayos independientes con moneda justa. Métricas completas y procedencia en `metadata/benchmark.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero safetensors FP32 completo ocupa ~216 MB y la cabeza ~0,659 MB; la inferencia es muy ligera y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de memoria libre; RTX 4090, A100 o H100 no son necesarias, pero funcionan. También es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: el bundle incluye código de inferencia independiente (`spatial_caption_router.py`) y exports CoreML para imagen y pooling/cabeza; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: la latencia del router no está incluida en las cifras del benchmark; la latencia real en iPhone no está verificada. Las latencias medias de los backends en el benchmark son 464,8 ms (LFM) y 1261,4 ms (GPT-4o-mini).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento de captioning en la información proporcionada. La comparación más cercana disponible es la de las propias políticas de enrutamiento evaluadas en el benchmark (siempre LFM, siempre GPT-4o-mini, aleatorio, priors y umbral de coseno), detallada en la sección anterior.

## Limitaciones y advertencias

- Modelo de investigación: no hay evidencia de éxito de recuperación en usuarios ciegos reales ni de rendimiento end-to-end en teléfono.
- Las latencias de backend excluyen la inferencia del router, por lo que la utilidad real desplegada será inferior a la reportada.
- La calidad se mide con recompensa de juez modelo, no con precisión humana ni binaria; errores históricos de inspección, referencias y juez limitan la evidencia.
- Solo soporta inglés y una tarea muy específica (captioning espacial condicionado por objeto); no es un modelo generativo ni multimodal general.
- La integración Swift completa y el codificador de texto en CoreML no están verificados; la latencia real en iPhone es desconocida.
- Las características CPU recién codificadas difieren numéricamente de la caché CUDA histórica; la reproducción del benchmark sobre características cacheadas no garantiza comportamiento idéntico píxel-a-puntuación en todos los dispositivos.
- Licencia apple-amlr: es un release de investigación bajo los términos upstream de Apple; revisar la licencia antes de cualquier uso comercial.
- No se publican sesgos conocidos ni tasas de alucinación (el modelo no genera texto, por lo que el riesgo de alucinación se traslada al captioner elegido).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajay-narayanan/NaviSense-Spatial-Caption-Router-MobileCLIP-S0
- Modelo base: https://huggingface.co/apple/MobileCLIP-S0
- Dataset de entrenamiento: https://huggingface.co/datasets/ajay-narayanan/NaviSense-Spatial-Caption-Router
- Licencia Apple Machine Learning Research: incluida en `LICENSE` del repositorio
