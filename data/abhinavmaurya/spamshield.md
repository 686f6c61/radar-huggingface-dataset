# AbhinavMaurya/SpamShield

## Resumen

SpamShield es un sistema de moderación de contenido desarrollado por AbhinavMaurya, publicado en Hugging Face bajo licencia MIT. No es un modelo generativo de lenguaje, sino una suite de clasificadores ONNX de propósito específico para la detección de spam y la categorización de amenazas en entornos de chat en tiempo real (Telegram, Discord, aplicaciones web). Combina un clasificador binario spam/ham, un clasificador multiclase de seis categorías de amenaza y un modelo de visión para escaneo de imágenes NSFW.

Su relevancia radica en el rendimiento en latencia: ejecución nativa de grafos ONNX sin la sobrecarga de un transformer pesado, con tiempos de inferencia declarados entre 1,5 y 4,8 ms según variante, y un consumo de RAM inferior a 20 MB. Esto lo hace apto para despliegue en CPU, entornos offline y dispositivos de borde, donde un modelo de lenguaje grande resultaría inviable por coste y latencia.

El modelo se distribuye en tres variantes (Lite, Flash y Edge) que intercambian tamaño de vocabulario y precisión, y declara soporte para ocho idiomas: inglés, hindi, español, árabe, chino, francés, alemán y ruso. El repositorio ocupa 0,1 GB e incluye los pesos en formato ONNX junto con el modelo de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores ONNX (no transformer generativo); vocabulario de palabras y caracteres con normalizacion Unicode. Vision: backbone MobileNet/EfficientNet exportado a ONNX |
| Parametros totales | No disponible (los artefactos se miden en tamano de fichero: 273 KB Lite, 706 KB Flash, 1,28 MB Edge para el clasificador binario) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos ya se distribuyen como grafos ONNX ligeros) |
| Idiomas soportados | Ingles, hindi, espanol, arabe, chino, frances, aleman, ruso |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime) |

## Arquitectura y entrenamiento

SpamShield no emplea una arquitectura transformer generativa. El núcleo son clasificadores exportados a ONNX Runtime que operan sobre representaciones de vocabulario: la variante Flash, por defecto, usa 12.000 features de palabra y 7.000 de carácter; Lite usa 5.000 y 2.500; Edge usa 22.000 y 12.000. El pipeline incorpora normalización NFKD, decodificación de leetspeak, supresión de repeticiones de caracteres y transliteración de homoglifos cirílicos y griegos, lo que aporta robustez frente a evasiones típicas en spam.

El repositorio incluye además un modelo de visión para escaneo de imágenes NSFW con backbone MobileNet/EfficientNet exportado a ONNX, entrada de tensores RGB de 224x224 y salida de clasificación (el detalle de las clases de salida no está completo en la información disponible). El conjunto de datos de entrenamiento se referencia como `AbhinavMaurya/SpamShield-Datasets`, pero no se especifican en la información proporcionada el número de tokens, la composición del dataset ni si hubo ajuste por RLHF o DPO, algo esperable dado que no es un modelo generativo.

## Capacidades

- Clasificación binaria spam/ham con umbral de decisión ajustable por variante (0,6719 en Lite, 0,5452 en Flash, 0,4818 en Edge).
- Categorización multiclase en seis vectores: phishing, job_scams, crypto, adult, marketing y giveaway.
- Detección de phishing con portales falsos de login, recolectores de credenciales y dominios suplantados.
- Detección de estafas laborales: falsas ofertas freelance o remotas, pagos por tareas y solicitudes de depósito previo.
- Detección de fraude cripto: drainers de airdrops, peticiones de seed de wallet, bots de trading falsos y señales de pump-and-dump.
- Detección de contenido adulto textual y enlaces a medios ilícitos.
- Detección de marketing masivo no solicitado y spam cruzado entre canales.
- Detección de falsos sorteos, tarjetas regalo y manipulación de recompensas en redes sociales.
- Escaneo de imágenes adjuntas mediante el modelo de visión NSFW incluido en el subdirectorio `nsfw/`.
- Robustez multilingüe y frente a homoglifos, leetspeak y repetición de caracteres.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un agente.

## Casos de uso

- Moderación en tiempo real de grupos de Telegram o Discord: el clasificador Flash, con unos 3,2 ms de latencia media, permite evaluar cada mensaje entrante antes de publicarlo y derivar los positivos al clasificador de categorías para etiquetar la amenaza.
- Filtrado de comentarios en aplicaciones web de alto tráfico: al ejecutarse en CPU con menos de 20 MB de RAM, se puede desplegar junto al servidor de aplicación sin GPU dedicada ni coste de API externa.
- Detección de campañas de phishing en canales de soporte: la categoría phishing identifica portales falsos y dominios suplantados, lo que permite bloquear enlaces antes de que los usuarios interactúen.
- Protección de comunidades cripto: la categoría crypto detecta drainers de airdrops y solicitudes de seed de wallet, escenario frecuente en canales de trading y grupos de inversión.
- Moderación de imágenes adjuntas en chats: el modelo de visión NSFW escanea adjuntos de 224x224 antes de su publicación, complementando la clasificación textual.
- Filtrado de ofertas de empleo fraudulentas en plataformas freelance: la categoría job_scams marca solicitudes de depósito previo y esquemas de pago por tareas, reduciendo el fraude hacia trabajadores remotos.
- Despliegue en dispositivos de borde o bots móviles: la variante Lite, de unos 273 KB, cabe en entornos embebidos con memoria muy limitada y mantiene una precisión de spam del 98,50%.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre conjuntos de test multilingües (inglés, alemán, ruso, español, hinglish, hindi y árabe):

| Metrica | Lite | Flash | Edge |
|---|---|---|---|
| Precision binaria (accuracy) | 95,85% | 97,17% | 97,60% |
| Precision de spam | 98,50% | 98,20% | 98,13% |
| Recall | 93,36% | 96,28% | 97,20% |
| F1 | 0,9587 | 0,9723 | 0,9766 |
| Umbral optimo de spam | 0,6719 | 0,5452 | 0,4818 |
| Latencia media de inferencia | ~1,5 ms | ~3,2 ms | ~4,8 ms |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y esas métricas no aplican.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con ONNX Runtime y un consumo de RAM declarado inferior a 20 MB.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. El proveedor de ejecución por defecto es `CPUExecutionProvider`.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; la variante Lite (~273 KB) está pensada para móviles y bots de borde.
- Opciones de despliegue: ONNX Runtime (Python, con `pip install onnxruntime numpy`); el modelo de visión también se ejecuta con ONNX Runtime.
- Latencia estimada: ~1,5 ms (Lite), ~3,2 ms (Flash), ~4,8 ms (Edge) por inferencia en CPU. El throughput no se especifica en la información disponible, pero a esas latencias un solo núcleo puede procesar cientos de mensajes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Latencia |
|---|---|---|---|---|---|
| SpamShield (Flash) | Clasificador ONNX específico | ~706 KB | 8 idiomas | MIT | ~3,2 ms |
| Modelos transformer de moderación (p. ej. variantes BERT pequeñas) | Clasificador transformer | Decenas a cientos de MB | Variable | Variable | Decenas de ms en CPU |
| APIs comerciales de moderación | Servicio externo | No aplica | Amplio | Propietaria | Depende de red |

La ventaja diferencial de SpamShield frente a clasificadores transformer es el tamaño (tres órdenes de magnitud menor) y la latencia, a costa de una cobertura semántica más limitada. No se dispone de comparativas numéricas directas con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de propósito específico, no un modelo generativo: no puede razonar, resumir ni mantener conversaciones.
- Los benchmarks son declarados por el autor y no se han verificado de forma independiente; las cifras de precisión y latencia deben tratarse con cautela hasta su reproducción.
- El umbral de decisión es crítico y varía por variante; un umbral mal configurado degrada la precisión o el recall de forma significativa.
- La cobertura lingüística declarada incluye ocho idiomas, pero el rendimiento por idioma no se desglosa en la información disponible; el rendimiento en idiomas distintos del inglés podría ser inferior.
- Riesgo de falsos positivos en mensajes legítimos que contengan enlaces, promociones o terminología cripto, especialmente con umbrales bajos.
- El modelo de visión NSFW solo procesa imágenes de 224x224 y su arquitectura exacta y métricas no están detalladas en la información disponible.
- El repositorio está marcado como `not-for-all-audiences` por el contenido de las categorías que detecta (adulto, NSFW).
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento referenciado.
- El modelo tiene 0 descargas y 1 like en Hugging Face en la fecha de consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbhinavMaurya/SpamShield
- Dataset de entrenamiento: https://huggingface.co/datasets/AbhinavMaurya/SpamShield-Datasets
- ONNX Runtime: https://onnxruntime.ai/
- Licencia MIT: https://opensource.org/licenses/MIT
- Python: https://www.python.org/downloads/
