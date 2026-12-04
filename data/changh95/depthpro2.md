# changh95/DepthPro2

## Resumen

DepthPro2 es un modelo de estimación de profundidad métrica (en metros) y longitud focal de cámara a partir de una única imagen RGB o de los fotogramas de un vídeo. El modelo original lo desarrolla Apple Machine Learning Research, y esta ficha concreta es un port de terceros publicado por el usuario changh95 para ejecutarse sobre hardware Tenstorrent p150. El repositorio contiene los pesos sin modificar descargados de los repositorios oficiales de Apple, empaquetados con tt-model-manager 0.1.0 para servir el modelo mediante contenedores Docker sobre aceleradores Tenstorrent.

La familia DepthPro2 se sirve en cuatro tamaños desde una misma imagen: S (24M parámetros), B (97M), L (334M) y H+ (872M), más un estimador de longitud focal compartido. Cada variante es un vision transformer DINOv3 con parches de 16 x 16 y tokens de clase y de registro, donde algunos bloques atienden a todos los fotogramas de un clip, seguido de un decodificador DPT y una cabeza que emiten la profundidad inversa normalizada por focal a la resolución de entrada. Un ViT-S DINOv3 compartido con cabeza de atención estima el campo de visión, del que se deriva la longitud focal en píxeles.

Su relevancia actual reside en que permite obtener profundidad métrica y calibración intrínseca de cámara sin múltiples vistas ni información de calibración previa, algo útil en robótica, reconstrucción 3D y análisis de vídeo. La licencia Apple AMLR restringe el uso a investigación no comercial, lo que limita su adopción en producción pese a su interés técnico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer DINOv3 con parches 16 x 16, tokens de clase y registro, atención entre fotogramas en algunos bloques, decodificador DPT y cabeza de profundidad inversa normalizada por focal; estimador de focal DINOv3 ViT-S con cabeza de atención |
| Parámetros totales | S: 24M; B: 97M; L: 334M; H+: 872M (más el estimador de focal compartido, tamaño no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de 16 fotogramas con 4 compartidos en streaming con búfer, o fotograma a fotograma con caché clave-valor) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | Apple AMLR (Apple Machine Learning Research Model License Agreement), solo investigación |
| Formato de pesos | no disponible en la información proporcionada (repo de 1,5 GB; pesos descargados desde los repositorios de Apple) |

## Arquitectura y entrenamiento

Cada variante de DepthPro2 es un vision transformer DINOv3 con parches de 16 x 16 que incorpora tokens de clase y de registro. En el procesamiento de vídeo, algunos bloques del encoder atienden a todos los fotogramas de un clip, lo que permite agregar información temporal. Tras el encoder, un decodificador DPT y una cabeza producen la profundidad inversa normalizada por focal a la resolución de entrada. La profundidad métrica se obtiene como `f_px / (width * inverse_depth)`, siendo infinita para el cielo. La longitud focal en píxeles se estima con un ViT-S DINOv3 compartido con cabeza de atención que predice el campo de visión, y se toma la mediana sobre el clip.

El servidor fija al arrancar una serie de buckets de resolución (480 x 640 y 640 x 480 por defecto; hasta 8 buckets desde presets como 720p o 1080p, o cualquier tamaño). Las entradas de otro tamaño se redimensionan al bucket de relación de aspecto más cercana y las salidas se reescalan de vuelta. Los vídeos se procesan como clips solapados de 16 fotogramas (4 compartidos) con cross-fade, o fotograma a fotograma con caché clave-valor de los fotogramas previos. El paquete incluye el pre y postprocesado completo: orientación EXIF y focal de 35 mm, normalización, padding, redimensionado del FOV y mediana de focal. La decodificación, el redimensionado y el postprocesado corren en la CPU host, mientras que la red se ejecuta en el dispositivo como tres megakernels persistentes (encoder, decoder y tronco del estimador de focal), un programa por forma de entrada reproducido desde trazas. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Estimación de profundidad métrica en metros a partir de una única imagen RGB.
- Estimación de longitud focal de cámara y campo de visión, sin calibración previa.
- Procesamiento de vídeo con clips solapados de 16 fotogramas (4 compartidos) y cross-fade, o streaming fotograma a fotograma con caché clave-valor.
- Cuatro tamaños de modelo servidos desde una misma imagen (S, B, L y H+) seleccionables por perfil de servicio.
- Soporte de múltiples resoluciones de entrada mediante buckets configurables al arrancar (480 x 640, 640 x 480, presets 720p/1080p u otros tamaños).
- Pre y postprocesado integrados: orientación EXIF, focal de 35 mm, normalización, padding y mediana de focal sobre el clip.
- Salida de profundidad en 16 bits (uint16 = round(depth_m * 1000)) mediante el endpoint `/predict_png`.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Reconstrucción 3D y fotogrametría: la profundidad métrica y la focal estimada permiten generar nubes de puntos calibradas a partir de una sola imagen, sin necesidad de múltiples vistas ni datos EXIF fiables.
- Robótica y navegación: un robot puede estimar distancias absolutas al entorno desde una cámara monocular, usando la profundidad en metros para planificación de trayectorias y evitación de obstáculos.
- Análisis de vídeo y streaming: el procesamiento por clips de 16 fotogramas con caché clave-valor permite generar mapas de profundidad temporales coherentes en secuencias, útil para seguimiento de objetos o segmentación por profundidad.
- Realce fotográfico y efectos de desenfoque: la profundidad métrica y la focal permiten simular profundidad de campo físicamente plausible en postproducción, con distancias reales en metros.
- Investigación en visión por computador: comparación de implementaciones y estudio de las salidas del modelo, uno de los usos explícitamente contemplados por la licencia (investigación no comercial, una petición a la vez).
- Medición de distancias en entornos controlados: aplicaciones de inspección o inventario donde se requiere estimar el tamaño o la distancia de objetos a partir de una foto, con la advertencia de que el modelo no está validado para producción.
- Generación de datasets sintéticos de profundidad: etiquetado automático de imágenes para entrenar otros modelos de profundidad o de segmentación, dentro del ámbito de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent p150. No se contempla ejecución en GPU convencional en esta ficha.
- VRAM: no aplica (no es GPU); no se dispone de estimación de memoria del dispositivo en la información proporcionada.
- GPU recomendadas: no disponible para esta variante; el modelo está empaquetado exclusivamente para p150.
- ¿Cabe en GPU de consumo? No disponible para esta variante; el port está orientado a hardware Tenstorrent.
- Despliegue: mediante `tt serve changh95/DepthPro2` (Tenstorrent CLI) o `tt-model serve changh95/DepthPro2`, que descarga la imagen Docker y los 5 checkpoints y arranca un servidor HTTP en el puerto 20000 (o el siguiente libre). Endpoints `/predict` (JSON) y `/predict_png` (PNG de 16 bits).
- Almacenamiento: aproximadamente 5,4 GB libres para los pesos de los cuatro tamaños y el estimador de focal, más la imagen del contenedor.
- Latencia y throughput: no disponible; la primera puesta en marcha compila kernels para el dispositivo y tarda varios minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepthPro2 (esta variante, p150) | 24M–872M según tamaño | Imagen o clips de 16 fotogramas | Profundidad métrica y focal | Apple AMLR (solo investigación) | Solo Tenstorrent p150 |
| DepthPro2 original (Apple) | 24M–872M según tamaño | Imagen o vídeo | Profundidad métrica y focal | Apple AMLR (solo investigación) | Hugging Face (apple/DepthPro2) |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Licencia Apple AMLR: restringe todo uso de los pesos y de los modelos derivados a fines de investigación no comercial. No apto para producción comercial.
- Es un port de terceros, no un producto de Apple, y no está afiliado ni respaldado por Apple.
- Modelo puramente de visión: no procesa texto ni soporta tool calling, agentes ni razonamiento multi-step.
- Idiomas soportados: no disponible; no aplica al no tratar lenguaje.
- Riesgo de alucinación: no disponible en la información proporcionada; al ser un modelo de regresión de profundidad, los errores se manifestarían como estimaciones de profundidad o focal inexactas, no como texto inventado.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la profundidad es infinita para el cielo; las entradas se redimensionan al bucket de relación de aspecto más cercana, lo que puede introducir errores en resoluciones muy distintas a las configuradas.
- El servidor atiende una petición a la vez según el uso previsto declarado.
- Requiere aceptar la licencia Apple AMLR antes de descargar los pesos.
- La primera compilación de kernels tarda varios minutos; no se dispone de cifras de latencia en régimen estable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/DepthPro2
- Modelo original de Apple: https://huggingface.co/apple/DepthPro2
- Variante S: https://huggingface.co/apple/DepthPro2-S
- Variante B: https://huggingface.co/apple/DepthPro2-B
- Variante L: https://huggingface.co/apple/DepthPro2-L
- Variante H: https://huggingface.co/apple/DepthPro2-H
- Estimador de focal: https://huggingface.co/apple/DepthPro2-focal
- Código oficial: https://github.com/apple-aiml-research/ml-depth-pro-2
- Licencia Apple AMLR: https://huggingface.co/apple/DepthPro2/blob/main/LICENSE
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
