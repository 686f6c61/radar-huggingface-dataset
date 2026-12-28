# alperenersoy/gpttrace-video-v8-frames-int8-onnx

## Resumen

GPTTrace AI-video detector v8 (grafo por fotograma) en formato ONNX int8 es una version cuantizada y no oficial del modelo `nakas/gpttrace-video-v8`, un clasificador de imagenes entrenado para distinguir fotogramas generados por IA de fotogramas reales. El desarrollo original corresponde a nakas; esta copia la publica el usuario alperenersoy y no cuenta con el respaldo del autor original. Resuelve un problema concreto de moderacion y verificacion: detectar contenido sintetico en videos cortos, como los publicados en plataformas de video social.

El modelo se deriva del fichero `onnx/frames_fp16w.onnx` (634 MB) del repositorio original. Los pesos fp16 se ensancharon a fp32 y las matrices `MatMul` y `Gemm` se cuantizaron a int8 por canal mediante `onnxruntime.quantization.quantize_dynamic`, sin reentrenamiento, reduciendo el tamaño a 337 MB (0,3 GB de repositorio). La entrada es un tensor `pixel_values` de tipo float32 con forma `[1, 3, 448, 448]` normalizado como RGB/127.5 - 1, y la salida es un unico logit float32 `[1]` donde valores mas altos indican mayor probabilidad de contenido generado por IA.

Su relevancia radica en que ofrece un detector especializado en fotogramas de video con un coste computacional bajo y un formato portable (ONNX Runtime), aunque con una tasa de deteccion moderada que exige umbrales y validaciones adicionales antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; clasificador de imagenes derivado de `nakas/gpttrace-video-v8`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 448 x 448 pixeles) |
| Tipos de cuantizacion | int8 dinamico por canal en `MatMul` y `Gemm` (pesos int8, activaciones dinamicas); fuente en fp16 ensanchada a fp32 |
| Idiomas soportados | no disponibles (modelo de vision, sin componente textual) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (int8); fichero original de referencia `onnx/frames_fp16w.onnx` en fp16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `nakas/gpttrace-video-v8`, por lo que este dato no esta disponible. Lo que si se especifica es el procedimiento de conversion aplicado a esta copia: se parte del grafo por fotograma en ONNX con pesos fp16 (634 MB), se ensanchan los pesos a fp32 y se aplica cuantizacion dinamica int8 por canal con `onnxruntime.quantization.quantize_dynamic` sobre las operaciones `MatMul` y `Gemm`. El resultado ocupa 337 MB. No hubo reentrenamiento ni ajuste fino posterior a la cuantizacion.

Tampoco se detallan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en clasificadores de vision). La model card remite a la del modelo original para los creditos de los datos de entrenamiento, que se conservan sin cambios en `ATTRIBUTION.md`.

## Capacidades

- Clasificacion binaria por fotograma: dado un fotograma RGB de 448 x 448, devuelve un logit float32 donde valores mayores indican mayor probabilidad de que el fotograma sea generado por IA.
- Deteccion de imagenes generadas por IA (etiqueta `ai-image-detection`) y de fotogramas de video generados por IA (etiqueta `ai-video-detection`).
- Procesamiento por fotograma: el grafo evalua un unico fotograma, de modo que la deteccion a nivel de video se construye agregando los logits de varios fotogramas (por ejemplo, marcando el video cuando dos fotogramas superan el umbral `served` de 2,0797).
- Inferencia en ONNX Runtime con pesos int8, pensada para despliegues ligeros y portables.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo de pensamiento, vision generativa, audio ni capacidades multilingues: es exclusivamente un clasificador de imagenes.
- Sin probabilidad calibrada: la salida es un logit, no una probabilidad calibrada.

## Casos de uso

- Moderacion de contenido en plataformas de video social: muestrear dos o mas fotogramas por video, ejecutar el grafo por fotograma y marcar el video cuando varios logits superen un umbral validado, tal como se hizo en la comprobacion publicada con 417 videos de TikTok.
- Filtrado previo en ingesta de contenido: usar el modelo int8 en el pipeline de subida para descartar o etiquetar automaticamente clips sospechosos antes de revision humana, aprovechando su tamano reducido (337 MB) y el formato ONNX.
- Verificacion de autenticidad en periodismo y fact-checking: analizar fotogramas de clips virales para obtener una senal cuantitativa de posible generacion sintetica, siempre acompanada de revision editorial por la tasa de deteccion limitada.
- Deteccion de spam visual y granjas de cuentas: clasificar lotes de miniaturas y fotogramas de clips automatizados para priorizar casos a revisar, empleando el logit como puntuacion de ordenacion.
- Investigacion sobre deteccion de deepfakes y contenido sintetico: usar el modelo como linea base cuantizada para comparar con detectores propios sobre el mismo conjunto de fotogramas de 448 x 448.
- Despliegue en entornos con recursos limitados: integracion en servicios CPU-only mediante ONNX Runtime, donde una cuantizacion int8 reduce el ancho de banda de pesos y el uso de memoria frente al fichero fp16 original.
- Sistemas de alerta temprana en conjuntos de datos: barrer archivos de imagenes o videos almacenados y marcar los fotogramas con logit alto para auditoria posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas equivalentes, al no ser un modelo de lenguaje). La unica evaluacion publicada es una comprobacion de la version int8 frente a la original:

| Metricas (417 videos de TikTok, 2 fotogramas cada uno, umbral `served` 2,0797) | Etiquetados como IA (139) | No etiquetados (278) |
|---|---|---|
| Original (pesos fp16) | 46,8 % | 2,5 % |
| Esta version int8 | 43,9 % | 1,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero int8 pesa 337 MB (repositorio de 0,3 GB); con activaciones y buffer de ONNX Runtime, la inferencia de una imagen de 448 x 448 cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 4090, RTX 3090, RTX 4060, entre otras); en servidor, A100, H100 o L4 sobran para esta carga. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de memoria libre, y tambien en CPU-only.
- Opciones de despliegue: ONNX Runtime (libreria `onnx`); el formato no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama, que no estan orientados a clasificadores ONNX int8 de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alperenersoy/gpttrace-video-v8-frames-int8-onnx` (este) | no disponible | Imagen 448 x 448 por fotograma | 43,9 % en etiquetados como IA y 1,8 % en no etiquetados (417 videos) | CC BY-SA 4.0 | Hugging Face, ONNX int8, 337 MB |
| `nakas/gpttrace-video-v8` (original, grafo por fotograma fp16) | no disponible | Imagen 448 x 448 por fotograma | 46,8 % en etiquetados como IA y 2,5 % en no etiquetados (misma prueba) | CC BY-SA 4.0 | Hugging Face, ONNX fp16, 634 MB |
| Otros detectores de imagenes generadas por IA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una copia no oficial: no esta afiliada ni respaldada por el autor original del modelo, y la responsabilidad del original recae en nakas.
- La tasa de deteccion es moderada: el original solo detecta el 46,8 % de los videos etiquetados como IA, y la version int8 baja al 43,9 %. Un falso negativo es frecuente.
- La cuantizacion int8 introduce una perdida medible frente al original: 2,9 puntos porcentuales menos en la clase etiquetada como IA y 0,7 puntos menos de falsos positivos en la prueba publicada.
- La salida es un logit sin calibrar: no debe interpretarse como probabilidad ni usarse como unica base para decisiones que afecten a personas, segun advierte la propia model card.
- El modelo trabaja fotograma a fotograma: no explota informacion temporal del video por si mismo; la agregacion entre fotogramas (umbrales, numero de fotogramas) es responsabilidad del usuario.
- Los sesgos conocidos y limitaciones del original no estan detallados en la informacion disponible; la model card remite a la del modelo base.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribucion y compartir bajo la misma licencia las obras derivadas; hay que conservar `ATTRIBUTION.md` con los creditos de los datos de entrenamiento.
- No se han publicado datos de idiomas, parametros ni latencias, lo que dificulta estimar el coste real en produccion.

## Enlaces

- Repositorio de esta version: https://huggingface.co/alperenersoy/gpttrace-video-v8-frames-int8-onnx
- Modelo base: https://huggingface.co/nakas/gpttrace-video-v8
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
