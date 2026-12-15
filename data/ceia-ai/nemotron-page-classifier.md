# CEIA-AI/Nemotron-Page-Classifier

## Resumen

Nemotron-Page-Classifier es un clasificador binario de paginas de edital de licitacion en portugues, desarrollado por CEIA-AI en el contexto del proyecto LICIA-BENCH (referencia LICI-4950). Su funcion es decidir, a partir del texto en Markdown de una pagina, si esa pagina contiene items extraibles (lote, item, objeto, cantidad, valor) y actuar como filtro previo al LLM extractor dentro del procesador `nemotron_mlp_extract`.

Tecnicamente no es un modelo de lenguaje generativo, sino un pipeline de dos etapas: utiliza como encoder el modelo de embeddings `nvidia/Nemotron-3-Embed-1B-BF16` en su version base, sin ajuste fino, y sobre el embedding resultante aplica una MLP de 2048 a 256 (GELU) a 1. La entrada se construye con el prefijo `"passage: "` concatenado a la pagina, truncada a 4096 tokens, con pooling por media de tokens y normalizacion.

Su relevancia radica en que reduce de forma sustancial el coste computacional de pipelines de extraccion documental: con un umbral calibrado para recall del 98% de paginas positivas, el filtro descarta aproximadamente el 66% de las paginas en el conjunto de test, evitando llamadas al LLM extractor sobre paginas sin contenido relevante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de embeddings (Nemotron-3-Embed-1B-BF16, sin ajuste fino) + cabeza MLP 2048 a 256 (GELU) a 1 |
| Parametros totales | No disponible (el encoder base es de ~1B; la MLP tiene ~0,52M parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (truncado) |
| Tipos de cuantizacion | No disponible (el encoder se carga en bfloat16) |
| Idiomas soportados | Portugues (pt) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`mlp_base_cur.pt`, cargado con `weights_only=False`) + encoder SentenceTransformer |

## Arquitectura y entrenamiento

El modelo combina un encoder de embeddings preentrenado con una cabeza clasificadora ligera. El encoder es `nvidia/Nemotron-3-Embed-1B-BF16` en su version base, sin ajuste fino; la pagina se procesa con el prefijo `"passage: "`, truncada a 4096 tokens, con pooling por media de tokens y normalizacion L2 del embedding. Sobre el embedding estandarizado (media y escala calculadas en entrenamiento) se aplica una MLP de dos capas: 2048 a 256 con activacion GELU y 256 a 1, que produce un logit continuo.

El etiquetado de las paginas es debil y generado automaticamente: una pagina se considera positiva si las salidas de Qwen3.8-Flash en el entorno de ventana (`window_item_sequential`) realizan alguna Adicion, Edicion o Remocion sobre ella. La division de datos se hace por edital siguiendo la version v1.6: 15.710 paginas de entrenamiento, 1.782 de validacion y 1.334 de test (50 editais, 281 positivas). El codigo de entrenamiento se encuentra en `train/Page-Classifier` (`build_pages.py`, `embed.py --kind base`, `train_head.py`).

## Capacidades

- Clasificacion binaria de paginas de edital de licitacion en portugues: decide si una pagina contiene items extraibles (lote, item, objeto, cantidad, valor).
- Salida continua (logit) y salida booleana con umbral configurable segun recall objetivo (0.95, 0.98 o 0.99).
- Procesamiento por lotes de paginas (`logits` con `batch_size` configurable).
- Integracion como filtro previo a un LLM extractor en pipelines de extraccion documental.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.
- Soporte multilingue limitado al portugues.

## Casos de uso

- Filtrado previo en pipelines de extraccion de editales: el clasificador descarta aproximadamente el 66% de las paginas antes de invocar al LLM extractor, reduciendo coste y latencia en el procesador `nemotron_mlp_extract` de LICIA-BENCH.
- Procesamiento de documentos largos divididos por saltos de pagina: el pipeline divide el Markdown con `<!-- PAGE BREAK -->` y evalua cada pagina de forma independiente con `clf.logits(paginas)` y `clf.predict(p, recall=0.98)`.
- Control de calidad con umbral ajustable: en escenarios donde las paginas positivas no pueden perderse, se selecciona `recall=0.99` (limiar de logit -10.66) para priorizar sensibilidad sobre reduccion de paginas procesadas.
- Analisis de licitaciones publicas en portugues: identificacion automatica de paginas que contienen lotes, items, objetos, cantidades o valores dentro de editales de compra publica.
- Enrutamiento de documentos en sistemas de gestion documental: decidir que paginas de un expediente requieren extraccion estructurada y cuales pueden archivarse sin procesamiento adicional.
- Evaluacion comparativa de clasificadores: servir como referencia en LICIA-BENCH frente a alternativas como Nemotron-Token-Locator o Qwen3-4B SFT+RL con pregunta si/no.

## Benchmarks y rendimiento

| Classificador | AUC test | Recall objetivo 98%: recall obtenido / paginas saltadas |
|---|---|---|
| Nemotron base (media) + MLP (este) | 0,978 | 97,5% / 66% |
| Nemotron base + logreg | 0,960 | No disponible |
| Nemotron-Token-Locator (media) + MLP | 0,972 | 95,0% / 66% |
| Qwen3-4B SFT+RL, pregunta si/no | 0,882 | 96,8% / 21% |

LICIA-BENCH extremo a extremo, con extractor Qwen3.8-Flash y metrica final: 0,659 en el subset 2026-09 y 0,531 en 2026-10-conlicitacao. Sin filtro (`one_page_windowing`), la metrica es 0,673 y 0,543. El filtro salto el 55% de las paginas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el encoder base de ~1B en bfloat16 requiere aproximadamente 2-3 GB de VRAM, mas el overhead de SentenceTransformer y el batch de paginas.
- GPU recomendadas: no especificadas por el autor; el codigo usa `cuda` si esta disponible y `cpu` en caso contrario.
- Cabe en GPU de consumo: si, el encoder de ~1B en bfloat16 es compatible con GPU de consumo con al menos 4 GB de VRAM, aunque el autor no publica mediciones.
- Opciones de despliegue: el codigo de referencia usa `sentence-transformers` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | AUC test | Recall 98% / paginas saltadas | Licencia |
|---|---|---|---|---|
| Nemotron-Page-Classifier (este) | Embedding + MLP | 0,978 | 97,5% / 66% | No disponible |
| Nemotron base + logreg | Embedding + regresion logistica | 0,960 | No disponible | No disponible |
| Nemotron-Token-Locator (media) + MLP | Embedding + MLP | 0,972 | 95,0% / 66% | No disponible |
| Qwen3-4B SFT+RL, pregunta si/no | LLM generativo | 0,882 | 96,8% / 21% | No disponible |

## Limitaciones y advertencias

- El etiquetado de entrenamiento es debil y depende de las salidas de Qwen3.8-Flash en el entorno `window_item_sequential`; los errores del extractor pueden propagarse al clasificador.
- El clasificador esta especializado en editales de licitacion en portugues; no se ha validado en otros dominios ni idiomas.
- La ventana de contexto esta truncada a 4096 tokens, por lo que paginas mas largas pueden perder informacion relevante.
- En la evaluacion extremo a extremo de LICIA-BENCH, el filtro reduce ligeramente la metrica final (0,659 frente a 0,673 en 2026-09; 0,531 frente a 0,543 en 2026-10-conlicitacao), por lo que debe considerarse el compromiso entre ahorro computacional y calidad de extraccion.
- La licencia no esta declarada en la informacion disponible, por lo que no puede confirmarse el uso comercial.
- El checkpoint se carga con `weights_only=False`, lo que implica ejecutar codigo arbitrario contenido en el fichero; debe verificarse la procedencia antes de cargarlo.
- El repositorio no incluye pesos del encoder; depende de la descarga de `nvidia/Nemotron-3-Embed-1B-BF16` desde Hugging Face.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, controlado mediante el umbral de recall.

## Enlaces

- Hugging Face: https://huggingface.co/CEIA-AI/Nemotron-Page-Classifier
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Codigo de entrenamiento: `train/Page-Classifier` (`build_pages.py`, `embed.py --kind base`, `train_head.py`) en el repositorio del proyecto LICIA-BENCH (referencia LICI-4950)
