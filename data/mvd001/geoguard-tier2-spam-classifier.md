# mvd001/geoguard-tier2-spam-classifier

## Resumen

GeoGuard Tier 2 es un clasificador de texto de tres clases (`genuine`, `spam`, `off_topic`) construido sobre `microsoft/deberta-v3-xsmall` y afinado para filtrar reportes de incidentes en la plataforma de seguridad comunitaria GeoGuard 2.0. Su funcion es actuar como segunda capa de moderacion: recibe los reportes ambiguos que la primera capa (basada en similitud semantica con `embeddinggemma`) no resuelve con confianza, y decide si el reporte es una emergencia real, spam o contenido fuera de tematica.

El modelo es deliberadamente pequeno: 70,8 millones de parametros totales (de los cuales unos 22 millones corresponden al backbone DeBERTa-v3-xsmall), una longitud maxima de secuencia de 160 tokens y una version ONNX con cuantizacion dinamica INT8 de solo 83,2 MB. Esa combinacion permite inferencia en CPU con una latencia media de 9,2 ms y un p95 de 15,4 ms, sin dependencia de APIs externas ni de GPU.

Su relevancia practica esta en el diseno de la funcion de perdida y en la matriz de confusion: sobre el conjunto de test retenido de 750 muestras no clasifica ninguna emergencia genuina como spam (0 de 250), lo que es el requisito critico en un sistema de moderacion de alertas de seguridad. La licencia MIT y el formato ONNX lo hacen desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-xsmall) con cabeza de clasificacion de secuencia de 3 clases |
| Parametros totales | 70.831.107 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 160 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | INT8 dinamica (ONNX); checkpoint PyTorch en FP32 y entrenamiento en FP16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, ~271 MB) y ONNX (`onnx/model_quantized.onnx`, 83,2 MB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-xsmall`, un encoder DeBERTa-v3 con atencion desacoplada y embeddings de posicion relativos, al que se anade una cabeza lineal de clasificacion sobre el token `[CLS]` para tres etiquetas. La entrada se formatea de forma fija como `[category: <category>] <title> | <description>`, con diez categorias soportadas (`accident`, `crime`, `hazard`, `weather`, `fire`, `medical`, `infrastructure`, `traffic`, `noise`, `other`).

El entrenamiento se hizo sobre 7.500 muestras balanceadas (2.500 por clase), con splits de 6.000/750/750 y deduplicacion estratificada. Las fuentes son tres datasets publicos de Hugging Face (`venetis/disaster_tweets`, 2.927 muestras; `Deysi/spam-detection-dataset`, 2.790; `ucirvine/sms_spam`, 1.297) mas 486 muestras sintetizadas por un generador de dominio propio de GeoGuard para cubrir las diez categorias, reportes urgentes con erratas, posts de prueba y gibberish. La configuracion fue de 3 epocas (1.125 pasos), batch 16 en entrenamiento y 32 en evaluacion, learning rate 3e-5 con warmup lineal del 10 %, weight decay 0,01 y precision mixta FP16 sobre una RTX 2050 de 4 GB, con un tiempo de entrenamiento de 4 minutos y 5 segundos.

La innovacion destacable no esta en la arquitectura sino en la perdida: una cross-entropy con pesos `[1.15, 1.0, 1.0]` que penaliza mas los falsos negativos de la clase `genuine`, es decir, prioriza no bloquear emergencias reales aunque ello cueste algo de precision en la clase `off_topic`.

## Capacidades

- Clasificacion de texto en tres clases (`genuine`, `spam`, `off_topic`) con probabilidades por clase.
- Deteccion de spam promocional, enlaces de phishing, posts de prueba (`test 123`), alertas broma, gibberish y tecleo aleatorio.
- Distincion de lenguaje de emergencia real frente a uso metaforico o no relacionado con seguridad (por ejemplo, "my mixtape is fire").
- Manejo de reportes urgentes breves y con erratas, gracias a las muestras sinteticas de ese tipo incluidas en el entrenamiento.
- Condicionamiento por categoria de incidente mediante el prefijo `[category: ...]` en la entrada.
- Inferencia en CPU sin dependencia de APIs externas, con latencia media de 9,2 ms.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Moderacion en tiempo real de reportes ciudadanos: el modelo recibe cada reporte escalado desde la capa de similitud semantica y lo etiqueta en menos de 10 ms en CPU, lo que permite mantener un pipeline de moderacion con throughput alto en un solo servidor sin GPU.
- Proteccion de la cola de emergencias: con cero falsos positivos de spam sobre emergencias reales en el test retenido, se puede usar como filtro previo a la notificacion a operadores humanos sin riesgo medido de silenciar alertas legitimas.
- Filtrado de spam y enlaces maliciosos en formularios publicos: los reportes con URL promocionales o de phishing se clasifican como `spam` con F1 de 0,9879, lo que permite descartarlos antes de almacenarlos o de enviarlos a revision.
- Separacion de conversacion casual en canales comunitarios: los mensajes de saludo o charla se derivan a `off_topic` (F1 de 0,8889) para que no consuman capacidad de triaje de incidentes.
- Despliegue en entornos con recursos limitados: el ONNX INT8 de 83,2 MB cabe en cualquier contenedor pequeno y se ejecuta con ONNX Runtime en CPU, lo que sirve para edge computing o para municipios sin infraestructura GPU.
- Etiquetado previo y enriquecimiento de datasets de seguridad: el modelo puede pre-anotar grandes volumenes de reportes historicos para construir conjuntos de entrenamiento de modelos mayores, con la salvedad de revisar la clase `off_topic`, que es la mas debil.
- Filtro de segunda capa en arquitecturas de moderacion por niveles: encaja como Tier 2 entre un recuperador semantico y una revision humana, tal como esta disenado en GeoGuard 2.0.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test retenido de GeoGuard Tier 2 (750 muestras, 250 por clase). No estan verificados de forma independiente.

| Metrica | INT8 ONNX (CPU) | PyTorch FP32 |
|---|---:|---:|
| Accuracy | 0,9227 | 0,9200 |
| Macro F1 | 0,9231 | 0,9203 |
| Spam F1 | 0,9879 | 0,9899 |
| Genuine recall | 0,8640 | 0,9040 |

Desglose por clase del modelo INT8 ONNX:

| Clase | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| `genuine` | 0,9231 | 0,8640 | 0,8926 | 250 |
| `spam` | 1,0000 | 0,9760 | 0,9879 | 250 |
| `off_topic` | 0,8529 | 0,9280 | 0,8889 | 250 |
| Macro avg | 0,9253 | 0,9227 | 0,9231 | 750 |

Matriz de confusion (filas = real, columnas = predicho, orden `[genuine, spam, off_topic]`): `[[216, 0, 34], [0, 244, 6], [18, 0, 232]]`. No hay ninguna emergencia real clasificada como spam. El error principal es la confusion entre `genuine` y `off_topic` (34 y 18 casos).

Latencia en CPU (N = 750): media 9,2 ms, p50 8,1 ms, p95 15,4 ms con ONNX Runtime CPUExecutionProvider.

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos de proposito general (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la ruta ONNX CPU; en GPU, el checkpoint FP32 de 271 MB ocupa menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para FP32; el autor entreno en una RTX 2050 de 4 GB, que es suficiente tambien para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual (GTX 1050 en adelante).
- Cabe en CPU: si, es el modo de despliegue recomendado; el modelo INT8 de 83,2 MB se ejecuta con ONNX Runtime sin aceleracion especial.
- Opciones de despliegue: ONNX Runtime (ruta recomendada), PyTorch con `transformers`, y el tag `text-embeddings-inference` / `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: 9,2 ms de media y 15,4 ms en p95 por peticion en CPU, lo que equivale a mas de 100 peticiones por segundo por nucleo en condiciones ideales, aunque el throughput real dependera del numero de hilos y del hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, la alternativa mas directa es el modelo base `microsoft/deberta-v3-xsmall`, del que este modelo hereda la arquitectura y al que anade la cabeza de clasificacion de tres clases y el ajuste fino con la perdida ponderada. Para clasificacion de spam generica existen otros modelos publicos en Hugging Face, pero no se han proporcionado sus metricas, contexto ni condiciones de licencia, por lo que no es posible una comparacion cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| GeoGuard Tier 2 | 70,8 M | 160 tokens | 3 clases de spam de incidentes | MIT |
| `microsoft/deberta-v3-xsmall` (base) | ~22 M de backbone | 512 tokens (tipico en DeBERTa-v3) | encoder generico | MIT |
| Otros clasificadores de spam publicos | no disponible | no disponible | spam binario | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; los reportes en otros idiomas no estan cubiertos y probablemente caigan en `off_topic` o `genuine` de forma inconsistente.
- La ventana de 160 tokens trunca reportes largos; descripciones extensas pierden informacion antes de la clasificacion.
- El modelo esta ajustado al esquema de entrada exacto (`[category: ...] <title> | <description>`); usarlo con otro formato degrada el rendimiento de forma no medida.
- La clase `off_topic` es la mas debil (F1 de 0,8889) y concentra la mayor parte de los errores, con confusion bidireccional con `genuine`.
- El modelo se entreno con 486 muestras sinteticas generadas por el propio autor; ese sesgo de sintesis puede no representar la distribucion real de reportes de otras plataformas.
- Los datasets de origen (`disaster_tweets`, `sms_spam`, `Deysi/spam-detection-dataset`) introducen sesgos de dominio y de estilo que no se han auditado en la informacion disponible.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en textos ambiguos o sarcasticos.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas; conviene revisar igualmente las licencias de los datasets de entrenamiento si se redistribuye el modelo con fines comerciales.
- Para produccion en seguridad publica, se recomienda mantener revision humana en la clase `genuine` dado que el recall es de 0,8640 y no de 1,0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvd001/geoguard-tier2-spam-classifier
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Dataset `venetis/disaster_tweets`: https://huggingface.co/datasets/venetis/disaster_tweets
- Dataset `Deysi/spam-detection-dataset`: https://huggingface.co/datasets/Deysi/spam-detection-dataset
- Dataset `ucirvine/sms_spam`: https://huggingface.co/datasets/ucirvine/sms_spam
