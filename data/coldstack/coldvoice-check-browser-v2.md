# Coldstack/coldvoice-check-browser-v2

## Resumen

ColdVoice Check Browser v2 es un detector de texto generado por IA publicado por Coldstack bajo licencia Apache 2.0. Se trata de un clasificador de texto derivado de BAAI/bge-small-en-v1.5 (un encoder BERT de 12 capas y 384 dimensiones ocultas) al que se le ha sustituido la cabeza de clasificación original por una cabeza dual de pooling `[CLS]` más media enmascarada, seguida de LayerNorm, una capa lineal de 768 a 256, GELU y una capa final de 256 a 1. El modelo se distribuye como ONNX cuantizado a INT8 con un tamano de 32,71 MB.

Su proposito es detectar si un texto en ingles ha sido escrito por un modelo de lenguaje o por un humano, con un enfoque de despliegue local: funciona integramente en el navegador mediante Transformers.js y ONNX Runtime Web, o en CPU con `onnxruntime`, sin llamadas a servidor ni envio de datos. Esto lo hace relevante para casos donde la privacidad del texto es critica y no se puede externalizar el contenido.

La version v2 se destila del modelo mayor Coldstack/coldvoice-check-large-v1.1 (395M parametros) y se entrena sobre documentos completos sin fuga de datos y parrafos cortos limpios. El autor reporta mejoras sobre la v1.1 en metricas de holdout no visto, incluyendo un AUROC de 0,99834 en 4.261 documentos bloqueados y una reduccion de falsos positivos sobre texto humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base BAAI/bge-small-en-v1.5) con cabeza de clasificacion dual `[CLS]` + masked-mean pooling |
| Parametros totales | No disponible (el modelo base bge-small-en-v1.5 tiene 33M; el autor indica que se destila de un modelo de 395M, pero no especifica los parametros finales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (QUInt8 dinamico por canal en el encoder; cabeza de clasificacion en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compatible con Transformers.js y ONNX Runtime Web) |

## Arquitectura y entrenamiento

El modelo parte del encoder BERT de BAAI/bge-small-en-v1.5 (12 capas, 384 dimensiones ocultas). La innovacion principal respecto a la v1.1 es la eliminacion del `BertPooler(tanh)` original, que introducia un techo de saturacion, y su sustitucion por un pooling dual que combina el token `[CLS]` con la media enmascarada de los tokens, seguido de LayerNorm, Linear(768, 256), GELU y Linear(256, 1). La cabeza de clasificacion se mantiene en FP32 mientras que el encoder se cuantiza a INT8 con cuantizacion dinamica por canal QUInt8, con una diferencia media de probabilidad de 0,00068 respecto a FP32 segun el autor.

El entrenamiento se realiza por destilacion desde Coldstack/coldvoice-check-large-v1.1 (395M) sobre documentos completos sin fuga de datos y parrafos cortos limpios, con cero solapamiento respecto a los 5.124 documentos de holdout no vistos y 100 documentos de parrafos mixtos. El autor no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni menciona el uso de RLHF o DPO (no aplica a un clasificador). Se incluye un fichero `calibration.json` con temperatura 4,721402 y umbrales de veredicto: `p_ai < 0,25` humano, `0,25 <= p_ai < 0,962532` mixto/incierto, `p_ai >= 0,962532` probable IA, y un umbral de parrafo `tau_para_high = 0,90`.

## Capacidades

- Clasificacion binaria de texto como generado por IA o escrito por humano en ingles.
- Deteccion a nivel de documento completo y a nivel de parrafo dentro de documentos mixtos (pinpoint de parrafos generados por IA).
- Funcionamiento 100% local en navegador via Transformers.js / ONNX Runtime Web, sin llamadas a servidor.
- Ejecucion en CPU mediante `onnxruntime` con pesos INT8 de 32,71 MB.
- Salida calibrada con bandas de veredicto (humano, mixto/incierto, probable IA) y umbral de parrafo.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Moderacion de contenido en plataformas web: el modelo puede ejecutarse en el propio navegador del moderador o integrarse en el frontend para marcar textos sospechosos de ser generados por IA sin enviar el contenido a un servidor, preservando la privacidad de los usuarios.
- Verificacion de originalidad en entornos educativos: permite comprobar localmente si un ensayo o parrafo ha sido generado por IA, con umbrales calibrados que reducen falsos positivos sobre estudiantes no nativos de ingles (0,20% de FPR reportado en 500 documentos ESL).
- Deteccion de parrafos generados por IA dentro de documentos mixtos: gracias al umbral `tau_para_high = 0,90`, puede senalar que parrafos concretos de un documento han sido generados por IA y cuales son humanos, util en auditoria de contenidos.
- Filtrado de resenas y opiniones en comercio electronico: clasificacion local de resenas para detectar texto sintetico antes de publicarlas, con despliegue en el cliente sin coste de servidor.
- Analisis forense de documentos en entornos con requisitos de privacidad: el modelo puede ejecutarse en un portatil sin conexion para analizar textos sensibles (contratos, comunicaciones internas) sin que salgan del dispositivo.
- Integracion en extensiones de navegador: al ser un ONNX de 32,71 MB compatible con Transformers.js, puede empaquetarse en una extension que marque en tiempo real el texto generado por IA en formularios, correos o redes sociales.
- Deteccion de texto "humanizado" por herramientas comerciales: el autor reporta una tasa de deteccion del 98,5% (a umbral >= 0,50) sobre 330 muestras procesadas por 10 humanizadores comerciales, lo que permite usarlo como filtro en pipelines de control de calidad editorial.

## Benchmarks y rendimiento

Resultados reportados por el autor en holdout no visto (5.124 documentos y 100 documentos de parrafos mixtos), comparando Browser v1.1 y Browser v2:

| Metrica | v1.1 (32,50 MB) | v2 (32,71 MB) | Delta |
|---|---:|---:|---:|
| AUROC holdout bloqueado (4.261 docs) | 0,99735 | 0,99834 | +0,00099 |
| FPR humano (`tau_high`) | 0,31% (7/2236) | 0,27% (6/2236) | -0,04 pts |
| FPR humano hablado pre-2022 (`tau_high`) | 0,00% (0/336) | 0,00% (0/336) | 0,00% |
| FPR estudiante ESL pre-2022 (500 docs, `tau_high`) | 0,20% (1/500) | 0,20% (1/500) | 0,20% |
| IA frontier diciembre 2026 sin procesar (33, `tau_high`) | 84,8% | 90,9% | +6,1 pts |
| 10 humanizadores comerciales (330, >= 0,50) | 95,5% | 98,5% | +3,0 pts |
| 10 humanizadores comerciales (330, `tau_high`) | 56,4% | 71,8% | +15,4 pts |
| Pinpoint exacto parrafo IA sin procesar en doc mixto (0,90) | 60,0% (15/25, 12% FPR Hu) | 80,0% (20/25, 4% FPR Hu) | +20,0 pts |
| Pinpoint exacto parrafo StealthGPT en doc mixto (0,90) | 52,0% (13/25) | 72,0% (18/25) | +20,0 pts |
| Control humano puro 5 parrafos exacto limpio (0,92 / `tau_high`) | 44,0% / 100,0% | 80,0% / 100,0% | +36,0 pts |

No se han publicado resultados en benchmarks estandar de clasificacion (MMLU, GLUE, etc.) en la informacion disponible; las metricas anteriores son internas del autor.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo es de 32,71 MB en INT8 y esta pensado para ejecucion en CPU o en el navegador.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU, en WebGPU via Transformers.js o en cualquier GPU consumer sin problema.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en cualquier dispositivo con navegador moderno con soporte de WebAssembly o WebGPU.
- Opciones de despliegue: Transformers.js, ONNX Runtime Web, `onnxruntime` (CPU), integracion en extensiones de navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdVoice Check Browser v2 | No disponible (base 33M) | No disponible | Deteccion IA en navegador, ONNX INT8 32,71 MB | Apache 2.0 | Hugging Face |
| ColdVoice Check Large v1.1 | 395M | No disponible | Deteccion IA, modelo mayor del que se destila v2 | No disponible | Hugging Face (referenciado) |
| BAAI/bge-small-en-v1.5 | 33M | No disponible | Embeddings / retrieval (modelo base) | MIT (segun modelo original) | Hugging Face |

No se dispone de datos de benchmarks comparables con detectores de IA de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Es un clasificador, no un generador: no puede explicar por que un texto se clasifica como IA, solo devuelve una probabilidad calibrada.
- Riesgo de falsos positivos sobre texto humano, especialmente en dominios no representados en el entrenamiento; el autor reporta 0,27% de FPR en su holdout, pero no hay garantia fuera de esa distribucion.
- Riesgo de falsos negativos frente a modelos de lenguaje muy recientes o frente a texto humanizado de forma agresiva; la deteccion a umbral alto (`tau_high`) de humanizadores comerciales es del 71,8%, no del 100%.
- El modelo se destila de un modelo mayor (395M) y se cuantiza a INT8; aunque el autor reporta una diferencia media de probabilidad de 0,00068 frente a FP32, pueden existir casos limite no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el fichero NOTICE incluye terminos de atribucion y marca de ColdStack que deben respetarse.
- No se documenta la longitud de contexto soportada, lo que limita el uso sobre documentos muy largos sin truncado previo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay validacion independiente de las metricas reportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coldstack/coldvoice-check-browser-v2
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo del que se destila (referenciado): https://huggingface.co/Coldstack/coldvoice-check-large-v1.1
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
