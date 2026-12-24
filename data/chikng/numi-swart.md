# Chikng/Numi-Swart

## Resumen

Numi-Swart es un modelo de lenguaje experimental de tipo decoder-only que Chikng (proyecto Numination-AI) esta construyendo desde cero en Rust con Candle, partiendo de inicializacion aleatoria y no de un fine-tune de Qwen, Llama, Gemma ni de otro modelo preentrenado. Su objetivo de entrenamiento es un unico modelo compartido ingles-espanol con un tokenizador Unigram comun para ambos idiomas.

El repositorio recoge por ahora la implementacion del transformer, la inferencia local, un entrenador en memoria heredado para experimentos pequenos y un nuevo preentrenador bilingue en streaming que lee un documento cada vez y guarda checkpoints reanudables. El flujo principal documentado es una celda de Google Colab que descarga aproximadamente 5 GiB de texto por idioma desde FineWeb (ingles) y FineWeb2-HQ-Plus (espanol) y lanza el entrenador en Rust con contexto de 512 tokens.

Es relevante como ejemplo de entrenamiento desde cero, auditable y reproducible, en un ecosistema dominado por fine-tunes. El propio autor advierte de que el codigo fuente no es un modelo entrenado: no se reclama ningun checkpoint evaluado y un checkpoint de preentrenamiento no equivale a un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementacion propia en Rust con Candle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por defecto (`NUMI_CONTEXT=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y espanol (tokenizador Unigram compartido) |
| Licencia | Apache-2.0 para el codigo fuente; licencia del modelo/pesos no disponible |
| Formato de pesos | `model.safetensors` junto con `config.json`, `tokenizer.json`, `training_state.json` y `training_manifest.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only escrito desde cero, con inferencia local y entrenamiento mediante Candle en Rust. El tokenizador es un Unigram compartido para ingles y espanol, con tokens dedicados de desconocido, inicio, fin y relleno. No se han publicado datos sobre numero de capas, dimension de modelo, cabezas de atencion ni parametros totales.

El entrenamiento se organiza en tres fases: preentrenamiento por prediccion del siguiente token sobre texto equilibrado en ingles y espanol; ajuste supervisado (SFT) posterior con un corpus bilingue de conversaciones en formato ChatML y licencias verificadas, que no debe mezclarse con el texto crudo de preentrenamiento; y evaluacion separada en ingles y espanol (comprension, escritura, factualidad, codigo y seguimiento de instrucciones). Solo la fase 1 esta automatizada en el flujo actual de una celda de Colab.

El preentrenador en streaming usa un buffer de mezcla de 128 documentos, una muestra de 4 MiB del tokenizador por idioma, contexto de 512 tokens y un trabajo de compilacion de Cargo por defecto. Los checkpoints se guardan cada 1000 pasos (`NUMI_CHECKPOINT_EVERY=1000`) y el script reanuda reproduciendo ventanas ya consumidas; los momentos del optimizador AdamW no se persisten, por lo que el estado del optimizador se reinicia tras una interrupcion. Las fuentes de datos son FineWeb (`sample-10BT`) para ingles y FineWeb2-HQ-Plus (`spa_Latn`) para espanol, ambas bajo ODC-By 1.0 y con terminos de Common Crawl aplicables. El script rechaza documentos con patrones habituales de correo o IP y caracteres de reemplazo malformados.

## Capacidades

- Preentrenamiento bilingue ingles-espanol por prediccion del siguiente token con contexto de 512 tokens.
- Tokenizador Unigram compartido para ambos idiomas.
- Inferencia local del transformer implementado en Rust/Candle.
- Entrenamiento en streaming con checkpoints reanudables y reanudacion del cursor del corpus.
- Soporte de compilacion y pruebas via GitHub Actions.
- No disponible: generacion afinada como asistente, tool calling, function calling, comportamiento agentico, razonamiento multi-paso, modo de razonamiento explicito con etiquetas think, vision, audio y capacidades multilingues fuera de ingles y espanol.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: usar el repositorio para reproducir un pipeline completo de preentrenamiento bilingue en Rust/Candle y comparar decisiones de tokenizacion y contexto con modelos preentrenados.
- Docencia y formacion: la celda unica de Colab permite que estudiantes ejecuten un ciclo real de preentrenamiento en una Tesla T4 y observen la generacion de checkpoints, el manifiesto de entrenamiento y la reanudacion tras interrupciones.
- Experimentos de tokenizacion bilingue: el tokenizador Unigram compartido con tokens de inicio, fin, desconocido y relleno permite medir eficiencia de tokenizacion en ingles y espanol sobre los mismos documentos.
- Estudios de filtrado de datos web: el script descarta documentos con patrones de correo, IP y caracteres de reemplazo, sirviendo como base para comparar heuristicas de limpieza sobre FineWeb y FineWeb2-HQ-Plus.
- Base para fases posteriores de SFT: el checkpoint de preentrenamiento y su manifiesto permiten continuar con un corpus ChatML bilingue y evaluar el efecto del ajuste supervisado con pruebas held-out por idioma.
- Validacion de infraestructura de entrenamiento: el flujo con `cargo check`, `cargo test`, GitHub Actions y Cargo compila y prueba el workspace con la feature `candle-engine`, util como esqueleto para proyectos propios de LLM en Rust.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se han publicado parametros totales del modelo).
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no disponible; el unico dato concreto es que la configuracion prevista admite una Tesla T4 de Google Colab para el entrenamiento.
- Opciones de despliegue: inferencia local mediante Candle (Rust); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el rendimiento de entrenamiento depende de la GPU disponible y que procesar los 10 GiB de corpus en una sola sesion de Colab no esta garantizado; se recomienda poner `NUMI_CORPUS_DIR` en Google Drive (unos 10 GiB) para conservar los corpus entre reinicios.
- Variables de entorno relevantes para el entrenamiento: `NUMI_CORPUS_GB=5`, `NUMI_STEPS=50000`, `NUMI_CHECKPOINT_EVERY=1000`, `NUMI_CONTEXT=512`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de entrenamiento desde cero en Rust/Candle con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay pruebas publicadas de que exista un checkpoint entrenado y cargado: el autor afirma explicitamente que el codigo fuente no es un modelo entrenado y que no se reclama ningun peso hasta producir, cargar y evaluar un checkpoint real.
- Un checkpoint de preentrenamiento no es un asistente conversacional: el SFT y la evaluacion held-out son fases separadas y no estan completadas en el flujo actual.
- Contexto muy corto (512 tokens por defecto), insuficiente para dialogos largos o documentos extensos sin cambios de configuracion.
- Solo ingles y espanol; el tokenizador Unigram no cubre otros idiomas.
- Licencia del modelo y de los pesos no disponible; la licencia Apache-2.0 se declara solo para el codigo fuente y los datasets mantienen sus propios terminos y atribucion (ODC-By 1.0, Common Crawl).
- Riesgo de informacion personal en los pesos derivados: los corpus web pueden contener datos personales y el filtrado del script no es completo en materia de privacidad ni seguridad.
- El optimizador no persiste estado: tras interrumpir una sesion de Colab, AdamW reinicia sus momentos, lo que puede degradar la continuidad del entrenamiento.
- Partialidad del proceso: con 5 GiB por idioma, el script no garantiza procesar todo el corpus ni alcanzar calidad de produccion en una sola ejecucion en T4.
- No hay datos de parametros, cuantizaciones disponibles ni soporte documentado de tool calling, lo que impide planificar despliegues en produccion a partir de la informacion actual.

## Enlaces

- Hugging Face: https://huggingface.co/Chikng/Numi-Swart
- Repositorio GitHub: https://github.com/Numination-AI/Numi-Swart
- Script de Colab bilingue: `scripts/colab_bilingual.py` (en el repositorio)
- Entrenador bilingue en streaming: `examples/train_bilingual_streaming.rs` (en el repositorio)
- Documentacion de entrenamiento desde cero: `docs/TRAIN_FROM_SCRATCH.md` (en el repositorio)
- Documentacion de datasets para SFT: `docs/SFT_DATASETS.md` (en el repositorio)
- Dataset ingles FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset espanol FineWeb2-HQ-Plus: https://huggingface.co/datasets/epfml/FineWeb2-HQ-Plus
