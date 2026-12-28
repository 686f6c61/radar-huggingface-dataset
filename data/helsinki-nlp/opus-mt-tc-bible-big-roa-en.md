# Helsinki-NLP/opus-mt-tc-bible-big-roa-en

## Resumen

opus-mt-tc-bible-big-roa-en es un modelo de traducción automática neuronal (NMT) desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde 40 lenguas romances (incluidas el español, el catalán, el gallego, el portugués, el francés, el italiano, el rumano y multitud de lenguas minoritarias como el asturiano, el corso, el sardo, el extremeño o el valón) hacia el inglés.

El modelo emplea la arquitectura transformer-big de Marian NMT, con 233 millones de parámetros, y fue entrenado sobre el corpus opusTCv20230926max50+bt+jhubc, que combina datos paralelos de OPUS, el reto Tatoeba y el corpus bíblico masivamente paralelo. Su relevancia radica en cubrir de forma unificada un gran número de lenguas romances de bajos recursos con un único modelo multilingüe, algo poco habitual en traducción automática.

Se publica bajo licencia Apache-2.0 en formato PyTorch/safetensors, es compatible con la librería transformers y puede desplegarse en hardware modesto gracias a su tamaño contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 233.268.451 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | 40 lenguas origen (acf, an, ast, ca, cbk, co, egl, ext, fr, frm, frp, fur, gcf, gl, ht, it, kea, lad, lij, lld, lmo, lou, mfe, mo, mwl, nap, oc, osp, pap, pms, pt, rm, ro, rup, sc, scn, vec, wa, es) hacia inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), con versión original MarianNMT en zip |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, un encoder-decoder clásico con atención completa, implementado originalmente en C++ y convertido a PyTorch mediante la librería transformers. La tokenización emplea SentencePiece con vocabularios de 32.000 tokens (spm32k) tanto en origen como en destino.

Los datos de entrenamiento provienen de opusTCv20230926max50+bt+jhubc, una combinación del corpus OPUS, el Tatoeba Translation Challenge (incluyendo HPLT bilingual data v1) y el corpus bíblico masivamente paralelo. El sufijo "bt" indica el uso de back-translation y "jhubc" hace referencia a la integración de datos del corpus bíblico de la Universidad Johns Hopkins. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación por preferencias, algo esperable en un modelo NMT clásico.

## Capacidades

- Traducción automática de texto desde 40 lenguas romances hacia inglés.
- Generación de texto condicionada (text-to-text generation) en el pipeline de traducción.
- Manejo de lenguas minoritarias y regionales con pocos recursos (asturiano, corso, sardo, extremeño, valón, napolitano, etc.).
- Traducción de frases cortas y párrafos; el ejemplo de la model card muestra traducción por lotes de varias frases.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al par roa→en; no traduce entre lenguas romances ni desde inglés.

## Casos de uso

- Localización de contenidos hacia inglés: traducción de documentación, artículos o interfaces originalmente escritos en catalán, gallego, portugués o español a inglés con un único modelo, simplificando el pipeline al no requerir un modelo por par de lenguas.
- Traducción de lenguas regionales europeas: conversión al inglés de textos en asturiano, corso, sardo, extremeño o valón, lenguas con escasa cobertura en sistemas comerciales.
- Procesamiento de corpus históricos y religiosos: el entrenamiento con el corpus bíblico paralelo lo hace adecuado para traducir textos de dominio religioso o literario con registros formales.
- Normalización de datos multilingües para entrenamiento: traducción masiva al inglés de datasets multilingües para alimentar modelos downstream o sistemas de análisis.
- Atención al cliente en mercados romances: traducción de consultas entrantes en lenguas romances al inglés para su enrutamiento a equipos de soporte angloparlantes.
- Investigación en NMT de bajos recursos: como modelo de referencia multilingüe para comparar técnicas de transferencia entre lenguas romances.
- Traducción por lotes en pipelines de datos: su tamaño (233 M parámetros) permite procesar grandes volúmenes de frases en CPU o GPU modesta con la API de transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-eng (roa→en) | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 62,8 |
| Translation multi-eng (roa→en) | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0,76737 |

No se han publicado en la información disponible resultados desglosados por par de lenguas ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (233 M parámetros × 4 bytes) más memoria de activaciones, en torno a 1,5-2 GB en total.
- En FP16/BF16: alrededor de 500 MB de pesos, cómodo en cualquier GPU consumer.
- Cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU con tiempos de inferencia aceptables para lotes pequeños.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4, aunque el tamaño del modelo no exige aceleradores de gama alta.
- Opciones de despliegue: transformers (MarianMTModel), servidores de inferencia compatibles con Hugging Face (TGI, vLLM si se convierte), y despliegue en CPU con PyTorch. No se documenta soporte GGUF/llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas origen | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-roa-en | 233 M | 40 lenguas romances → en | No disponible | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-es-en | No disponible | es → en | No disponible | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-roa-en | No disponible | lenguas romances → en (versión anterior) | No disponible | Apache-2.0 | Hugging Face |
| NLLB-200 (Meta) | Hasta 54.500 M (versión 54B) | 200 lenguas | No disponible | CC-BY-NC 4.0 | Hugging Face |

El modelo aquí descrito se distingue de los modelos por par individual (como opus-mt-es-en) por cubrir 40 lenguas origen en un solo checkpoint, y de NLLB-200 por su licencia permisiva Apache-2.0 y su tamaño mucho menor, aunque con menor cobertura lingüística.

## Limitaciones y advertencias

- Sesgos: entrenado con datos públicos de OPUS, Tatoeba y el corpus bíblico, que pueden contener contenido ofensivo, estereotipos históricos y sesgos de género o culturales.
- Riesgo de alucinación: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas en frases ambiguas, nombres propios o dominios especializados.
- Cobertura de idiomas: solo traduce hacia inglés; no soporta el par inverso ni traducción entre lenguas romances.
- Idiomas de bajos recursos: la calidad en lenguas minoritarias (extremeño, valón, corso, sardo) será previsiblemente inferior a la de español, francés o portugués, aunque no se aportan métricas por par.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; revisar las condiciones del corpus fuente si se redistribuyen datos derivados.
- Caveat de producción: en transformers 5 se eliminó el pipeline `translation` que recomendaban versiones anteriores de la model card; debe usarse `MarianMTModel` directamente o instalar `transformers<5`.
- Longitud de contexto no documentada: el modelo está pensado para frases o párrafos cortos; textos largos deben segmentarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-roa-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/roa-eng/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus bíblico masivamente paralelo: https://aclanthology.org/L14-1215/
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/roa-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
- OPUS: https://opus.nlpl.eu/
