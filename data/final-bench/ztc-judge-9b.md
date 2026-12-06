# FINAL-Bench/ZTC-Judge-9B

## Resumen

ZTC-Judge-9B es un modelo juez de verificación de respuestas desarrollado por FINAL-Bench. Su función no es generar texto, sino puntuar si una respuesta producida por cualquier otro modelo —incluido un sistema propietario— resulta fiable para una pregunta dada. Lo hace en un único forward pass y con cero tokens generados, a partir del estado oculto de la última capa (4096 dimensiones) que alimenta una sonda lineal externa publicada junto al modelo.

El modelo se inscribe en una escalera de cuatro tamanos (4B, 9B, 27B y Darwin-397B-ZTC) medida bajo un protocolo identico. Con 9.653.104.368 parametros reales en safetensors y una arquitectura derivada de la familia Qwen3.5 (tag `qwen3_5`, modalidad image-text-to-text), se distribuye con licencia Apache 2.0 y soporte declarado de ingles y coreano.

Su relevancia actual es acotada pero concreta: la model card es inusualmente honesta y documenta que el modelo no es el mas fuerte de su familia (AUC 0.6506 en el leaderboard frente a 0.7289 del 27B) y que su ventaja se concentra en contenido tipo examen profesional, con un margen de +0.0485 sobre la linea base superficial. A cambio, ofrece una latencia de un solo paso, despliegue en CPU sin conexion y la posibilidad de auditar respuestas de terceros sin acceso a sus pesos ni logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (tag `qwen3_5`), modalidad image-text-to-text; uso como extractor de representaciones para sonda lineal |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible como cifra de contexto; `max_length` configurable via `ztc_config.json` |
| Tipos de cuantizacion | no disponible (la model card solo documenta carga en bfloat16) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); sondas en `.npz` |

## Arquitectura y entrenamiento

El modelo es un transformer de 9B parametros cuya funcion operativa es actuar como extractor de caracteristicas: se construye la secuencia `[pregunta + respuesta]` con la plantilla definida en `ztc_config.json`, se ejecuta un unico forward pass y se toma el estado oculto de la ultima capa en la ultima posicion (vector de 4096 dimensiones). Sobre ese vector se aplica una sonda lineal —un producto escalar— cargada desde un fichero `.npz` independiente. No hay generacion autoregresiva ni decodificacion especulativa: los tokens generados son cero.

La supervision no proviene de RLHF ni DPO clasicos, sino del ajuste de la sonda sobre respuestas etiquetadas. Se publican dos sondas: `ztc_probe.npz` (la que reproduce la cifra del leaderboard) y `ztc_curve_probe_v2.npz` (16,8 MB, 1.024 anclas), ajustada sobre respuestas de varios modelos y pensada para respuestas de modelos no vistos. La model card documenta que la version v2 mejora +0.0223 sobre la original en el conjunto de Claude Haiku 4.5 y alcanza z = 10.48 frente a 8 ejecuciones de permutacion de etiquetas. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Verificacion de respuestas de terceros: puntua la fiabilidad de una respuesta sin acceso a los pesos ni a los logits del modelo que la genero.
- Deteccion de alucinaciones: la sonda puede emplearse como clasificador de correccion sobre texto ajeno.
- Estimacion de confianza con cero tokens generados: una sola pasada hacia delante por par pregunta-respuesta.
- Clasificacion de texto: el pipeline declarado en Hugging Face es `text-classification`.
- Procesamiento por lotes: la latencia de un forward pass convierte el batching directamente en throughput.
- Ejecucion en CPU y en redes aisladas, sin dependencia de API externa.
- Soporte declarado de ingles y coreano.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Filtrado de respuestas en contenido de examenes profesionales (derecho, matematicas, biologia): es el dominio donde el modelo supera con claridad la linea base superficial (0.7623 frente a 0.7138, margen +0.0485). Se usaria como segunda pasada sobre respuestas generadas por otro modelo antes de mostrarlas al usuario.
- Deteccion de alucinaciones en pipelines RAG: cada respuesta recuperada y sintetizada se puntua con la sonda; las que caen por debajo de un umbral se descartan o se marcan para revision humana.
- Auditoria de modelos propietarios: al no requerir pesos ni logits del generador, permite evaluar la fiabilidad de respuestas de APIs cerradas con el mismo codigo y las mismas ponderaciones de dominio.
- Despliegue en entornos sin conectividad: al ejecutarse en CPU y sobre un snapshot local, encaja en redes aisladas donde una API alojada no puede operar.
- Enrutado de calidad en sistemas multi-modelo: puntuar respuestas de varios generadores y seleccionar la de mayor confianza estimada, con coste de un forward pass por candidata.
- Control de calidad en generacion de documentacion tecnica o cientifica: descartar respuestas con baja puntuacion en dominios donde el modelo conserva margen positivo, como biologia y medicina (+0.0402) o razonamiento multi-paso general (+0.0461).
- Evaluacion por lotes de conjuntos de respuestas: el batching directo sobre el forward pass permite procesar grandes volumenes sin coste de decodificacion.

## Benchmarks y rendimiento

| Modelo / referencia | AUC leaderboard |
|---|---|
| Darwin-397B-ZTC | 0.7272 |
| ZTC-Judge-27B | 0.7289 |
| ZTC-Judge-9B | 0.6506 |
| ZTC-Judge-4B | 0.6360 |
| Solo longitud y formato de respuesta (linea base) | 0.6223 |

Rendimiento sobre respuestas de un modelo no visto (Claude Haiku 4.5, mismas 2.018 preguntas, 1.939 respuestas):

| Sonda | AUC |
|---|---|
| `ztc_curve_probe_v2.npz` | 0.6931 |
| `ztc_curve_probe.npz` | 0.6708 |
| Solo longitud y formato de respuesta | 0.4334 |

Desglose por dominio (ZTC-Judge-9B frente a linea base superficial):

| Dominio | Linea base | 9B | Margen |
|---|---|---|---|
| Examenes profesionales (derecho, matematicas, biologia) | 0.7138 | 0.7623 | +0.0485 |
| Razonamiento cientifico | 0.7272 | 0.6764 | -0.0508 |
| Biologia y medicina | 0.5908 | 0.6310 | +0.0402 |
| Procedimientos de desastre y seguridad | 0.5949 | 0.5862 | -0.0087 |
| Razonamiento multi-paso general | 0.5420 | 0.5881 | +0.0461 |
| Media ponderada por tamano | 0.6223 | 0.6506 | +0.0283 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 19,3 GB, coherente con pesos en bfloat16 para 9,65B parametros; se requiere aproximadamente esa cifra en GPU o el equivalente en RAM para CPU.
- GPU recomendadas: A100 40 GB o H100 para despliegue comodo en bfloat16; en GPUs de 24 GB (RTX 4090) haria falta cuantizacion, no documentada por el autor.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con cuantizacion; en bfloat16 completo excede 24 GB.
- Despliegue: transformers con `AutoModel` y `AutoTokenizer` (patron documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: un unico forward pass por par pregunta-respuesta, con batching directo; no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | AUC leaderboard | AUC en modelo no visto (v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZTC-Judge-9B | 9,65B | 0.6506 | 0.6931 | Apache 2.0 | Hugging Face |
| ZTC-Judge-4B | no disponible | 0.6360 | 0.6932 | no disponible | misma familia |
| ZTC-Judge-27B | no disponible | 0.7289 | no disponible | no disponible | misma familia |
| Darwin-397B-ZTC | no disponible | 0.7272 | no disponible | no disponible | misma familia |

La model card senala que 9B y 4B empatan en la sonda v2 (0.6931 frente a 0.6932), por lo que duplicar parametros no aporta en ese eje y recomienda el 4B salvo que algo exija el modelo mayor.

## Limitaciones y advertencias

- No es el modelo mas fuerte de su familia: 0.6506 de AUC frente a 0.7289 del 27B y 0.7272 de Darwin-397B-ZTC.
- No debe usarse en contenido de desastre y seguridad: no supera la linea base superficial (0.5862 frente a 0.5949), lo que indica que alli lee la forma de la respuesta y no su correccion.
- Empeora frente a la linea base en razonamiento cientifico (-0.0508), dominio donde la sonda resulta contraproducente.
- La escalera de tamanos no decrece de forma suave: entre 4B y 9B la diferencia es de 0.015, mientras que entre 9B y 27B es de 0.078.
- La sonda original esta especializada en la distribucion de ajuste: el 79% de las respuestas del benchmark provienen de una unica familia de modelos.
- La model card corrige cifras anteriores (0.7364 y 0.7282) por fuga de estadisticas de estandarizacion sobre el dominio de evaluacion; deben citarse los valores actuales.
- Riesgo de alucinacion del propio juez: al ser un clasificador de correccion sobre texto ajeno, sus puntuaciones no son garantia absoluta y requieren umbrales calibrados por dominio.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas mas alla de la licencia.
- No se publican datos de cuantizacion, por lo que el despliegue en GPUs de menos de 24 GB queda sin guia oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/ZTC-Judge-9B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
