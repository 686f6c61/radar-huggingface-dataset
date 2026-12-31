# Me-Daniel/Nemotron-3.5-Bolt-E2B-GGUF

## Resumen

Nemotron 3.5 Bolt E2B GGUF es una cuantización en formato GGUF de NVIDIA Nemotron 3.5 Bolt E2B, un modelo pequeno de razonamiento y uso de herramientas construido sobre Gemma 4 E2B y publicado originalmente por NVIDIA en BF16. El modelo base es multimodal (pipeline image-text-to-text), con unos 4.650 millones de parámetros totales según los metadatos del Hub, y esta versión ha sido cuantizada para su uso en llama.cpp.

El autor, Me-Daniel, aplica una cuantización selectiva: en lugar de un Q4_K_M estándar, mantiene en memoria de CPU la tabla de embeddings por capas (el 51 por ciento de los pesos, unos 1,8 GiB) y coloca en GPU solo unos 1,4 GiB (35 capas, mayoritariamente feed-forward, con atencion y partes por capa en 8 y 6 bits, y la cabeza de salida en Q5_0). El resultado es un archivo de 3,4 GB que, según la model card, queda alrededor de un 43 por ciento más cerca del modelo original (medida KL frente a BF16) que los Q4_K_M estándar, con el mismo tamano y velocidad.

Es relevante ahora porque permite ejecutar un modelo con razonamiento, tool calling y capacidades visuales/audio en equipos de gama consumer y dispositivos pequenos, con tres variantes de tamano (2,1 GB, 2,5 GB y 3,4 GB) y un proyector multimodal separado de 1,0 GB. El repositorio acumula 7.885 descargas y una actualización reciente en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basado en Gemma 4 E2B (no se detalla en la informacion disponible) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en las evaluaciones se usan ventanas de 2.048 tokens) |
| Tipos de cuantizacion | Q4_K_M (3,4 GB), Q3_K_M (2,5 GB), Q2_K (2,1 GB); capas críticas en 8 y 6 bits; tabla por capas a 4, 3 y 2 bits; Q5_0 en la cabeza de salida; IQ4_XS en embeddings de token; Q4_K en down projections del feed-forward |
| Idiomas soportados | no disponible (hay evaluaciones en ingles y aleman) |
| Licencia | openmdw-1.1 (etiquetada como other en el Hub) |
| Formato de pesos | GGUF + mmproj F16 (1,0 GB) para imagen y audio |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo base en la informacion proporcionada: no se indican tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de arquitectura más allá de que se trata de un modelo construido sobre Gemma 4 E2B con soporte de imagen y audio, y que es un modelo de razonamiento y tool calling.

La parte que si se documenta es el proceso de cuantizacion de esta version GGUF. Primero se reduce una parte del modelo a la vez y se mide el daño: las claves y valores de atencion (que reutilizan 20 capas posteriores), las puertas y proyecciones de entrada por capa y la salida de atencion representan unos 100 MB pero a 4 bits cuestan tanta precision como toda la red feed-forward, por lo que se suben a 8 y 6 bits compensando con la cabeza de salida. La tabla de embeddings por capas, en cambio, concentra la mitad de los pesos con poco daño por bit, por lo que es donde se ahorra en la version de 2,5 GB. Para la version de 2,1 GB se calculan pesos de importancia por columna derivados de la fuerza con que esa columna llega a la salida de la capa, amortiguados por una raiz cuadrada, lo que mejora la fidelidad frente al mismo esquema sin esos pesos. La imatrix procede de texto mixto renderizado con la plantilla de chat propia del modelo y con thinking activado, incluyendo conversaciones de tool calling.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Razonamiento con modo thinking activable; la model card reporta evaluaciones tanto con thinking activado como desactivado.
- Tool calling y function calling, con evaluacion especifica en BFCL v3 simple (400 llamadas).
- Seguimiento de instrucciones estrictas, evaluado con IFEval (541 prompts).
- Razonamiento matematico, evaluado con GSM8K (1.319 problemas).
- Capacidades multimodales de imagen y audio mediante el archivo `mmproj-Nemotron-3.5-Bolt-E2B-F16.gguf` (1,0 GB).
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible en detalle; las pruebas incluyen texto en ingles y aleman.

## Casos de uso

- Asistentes de razonamiento en local: con el archivo de 3,4 GB y thinking activado, el modelo mantiene el 89,9 por ciento de GSM8K y el 87,2 por ciento de IFEval respecto al BF16, adecuado para despliegues locales en portatiles con GPU consumer donde no cabe un 4-bit estandar de NVIDIA (4,1 GB).
- Agentes y automatizacion de herramientas: el modelo esta entrenado para tool calling y obtiene 88,8 por ciento en BFCL simple; sirve para orquestar llamadas a API en flujos multi-paso ejecutados con llama.cpp.
- Clasificacion y descripcion de documentos escaneados o capturas: cargando el mmproj F16 junto a cualquiera de los tres archivos, el modelo procesa pares imagen-texto (pipeline image-text-to-text) para transcripcion, resumen o extraccion.
- Analisis de audio transcrito o contenido multimedia: el proyector soporta audio segun la model card, para subtitulado o extraccion de informacion en aplicaciones de escritorio.
- Despliegue en movil y dispositivos pequenos: la version Q2_K de 2,1 GB esta pensada para telefonos, con calidad cercana a un Q4_K_M estandar (KL medio de 0,92 veces el de Q4_K_M, algo peor en aleman).
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores que estudian cuantizacion guiada por importancia y cuantizacion mixta por capa disponen de tres puntos de operacion con KL medido frente a BF16 en cinco conjuntos.
- Asistencia de codigo con contexto local: el conjunto Code registra un KL de 0,038 para el archivo de 3,4 GB frente a 0,067 del Q4_K_M de NVIDIA, lo que lo hace util para autocompletado y explicacion de codigo en entornos sin nube.
- Punto de partida para ajustes sobre llama.cpp: al ser un GGUF con libreria `llama.cpp` y conversacional, se integra en pipelines existentes de inferencia local y en prototipos con Ollama o llama-server.

## Benchmarks y rendimiento

Resultados de tareas (decodificacion greedy, thinking activado, evaluacion de NVIDIA del 9 de diciembre):

| Tarea | Original (BF16) | Esta version 3,4 GB | Q4_K_M (NVIDIA), 4,1 GB |
|---|---|---|---|
| IFEval (541 prompts, estricto) | 88,9% | 87,2% | 86,0% |
| GSM8K (1.319 problemas) | 90,1% | 89,9% | 88,9% |
| BFCL v3 simple (400 llamadas) | 89,5% | 88,8% | 90,0% |

Con thinking desactivado (IFEval, primeros 400 problemas de GSM8K y 200 llamadas BFCL):

| Tarea | Original (BF16) | 3,4 GB | 2,5 GB | 2,1 GB |
|---|---|---|---|---|
| IFEval | 84,3% | 82,6% | 83,5% | 84,3% |
| GSM8K | 90,8% | 89,5% | 88,8% | 90,2% |
| BFCL | 92,0% | 94,0% | 94,0% | 94,5% |

Divergencia KL frente a BF16 en texto retenido (16 ventanas de 2.048 tokens por conjunto; menor es mejor):

| Conjunto | Esta 3,4 GB | Esta 2,5 GB | Esta 2,1 GB | Q4_K_M (mradermacher i1), 3,4 GB | Q4_K_M (NVIDIA), 4,1 GB |
|---|---|---|---|---|---|
| English Wikipedia | 0,068 | 0,078 | 0,109 | 0,125 | 0,125 |
| Code | 0,038 | 0,042 | 0,054 | 0,065 | 0,067 |
| German Wikipedia | 0,082 | 0,102 | 0,172 | 0,155 | 0,153 |
| Books | 0,085 | 0,090 | 0,133 | 0,141 | 0,143 |
| Tool-call chats | 0,026 | 0,027 | 0,038 | 0,040 | 0,041 |
| Mismo token top-1 que BF16 | 88–97% | 88–97% | 85–97% | 84–97% | 84–97% |

Agregados: la KL media del archivo de 3,4 GB es 0,57 veces la de cualquiera de los dos Q4_K_M (intervalo del 95 por ciento: 0,55–0,59), la del 2,5 GB es 0,64 veces (0,61–0,67) y la del 2,1 GB es 0,92 veces (0,88–0,96; aproximadamente 1,1 veces en aleman). En respuestas generadas por el propio modelo (thinking activado, puntuadas solo en sus tokens): 0,59 veces en 84 prompts de chat y 0,55 en 48 prompts de tool calling para el 3,4 GB; 0,64 y 0,61 para el 2,5 GB; 0,85 y 0,80 para el 2,1 GB.

## Requisitos de hardware

- VRAM estimada: en el archivo de 3,4 GB aproximadamente 1,4 GiB en GPU y el resto (1,8 GiB de tabla de embeddings por capas, el 51 por ciento de los pesos) en memoria de CPU.
- Los tres archivos son iguales o mas pequenos que los Q4_K_M estandar tanto en disco como en GPU, segun la model card.
- GPU recomendadas: no hay lista oficial; con 1,4 GiB en GPU cabe en tarjetas consumer de gama media y baja (8 GB y superiores con margen amplio). El archivo de 2,5 GB se recomienda para Mac de 8 GB; el de 2,1 GB se orienta a telefonos y dispositivos pequenos.
- El proyector multimodal F16 ocupa 1,0 GB adicionales si se usan imagen o audio.
- Opciones de despliegue: llama.cpp (libreria declarada), archivos compatibles con endpoints; la model card menciona llama-quantize para el proceso de cuantizacion.
- Latencia y throughput: no disponible. La model card afirma misma velocidad que los Q4_K_M estandar, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E2B GGUF 3,4 GB (este) | 4.647.450.147 totales | no disponible | openmdw-1.1 | GGUF | KL 0,068 en English Wikipedia; IFEval 87,2%; GSM8K 89,9%; BFCL 88,8% |
| Q4_K_M (mradermacher i1), 3,4 GB | mismos pesos base | no disponible | openmdw-1.1 | GGUF | KL 0,125 en English Wikipedia; mismo tamano en disco |
| Q4_K_M (NVIDIA), 4,1 GB | mismos pesos base | no disponible | openmdw-1.1 | GGUF | IFEval 86,0%; GSM8K 88,9%; BFCL 90,0%; 16% mayor en disco |
| Nemotron 3.5 Bolt E2B BF16 (original) | 4.647.450.147 totales | no disponible | openmdw-1.1 | BF16 | IFEval 88,9%; GSM8K 90,1%; BFCL 89,5% |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de la misma categoria fuera de las cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todas las limitaciones del modelo base, que no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; los modelos pequenos de razonamiento con thinking activado pueden generar cadenas de razonamiento erroneas, y la model card indica que las tareas con thinking desactivado se evaluan en subconjuntos mas pequenos.
- La cuantizacion de 2,1 GB (2 bits en la tabla por capas) pierde calidad en aleman (KL 0,172 frente a 0,155 del Q4_K_M de NVIDIA) y fue la unica variante con un ajuste elegido sobre los textos de prueba, por lo que sus cifras de tareas son el control no tocado.
- La tabla de embeddings por capas se ejecuta en CPU; el rendimiento en entornos sin CPU con ancho de banda suficiente puede degradarse respecto a un despliegue totalmente en GPU.
- Idiomas soportados no documentados; no hay garantia de calidad fuera de ingles y aleman.
- Longitud de contexto no documentada; las evaluaciones usan ventanas de 2.048 tokens, por lo que no hay evidencia de comportamiento en contextos largos.
- Licencia openmdw-1.1: es una licencia propia con condiciones que hay que revisar antes de uso comercial; el Hub la etiqueta como "other".
- Compatibilidad multimodal solo con el archivo mmproj F16 adicional; sin el, el modelo opera solo texto.
- Las cifras de benchmarks procedurales (IFEval, GSM8K, BFCL) son del autor o de NVIDIA segun la model card y no se han verificado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Nemotron-3.5-Bolt-E2B-GGUF
- Modelo base en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Figuras referenciadas en la model card: `figures/hero.png` y `figures/comparison.png` dentro del repositorio
