# arthrod/gliner-opf-ptbr-pii-v1

## Resumen

`arthrod/gliner-opf-ptbr-pii-v1` es un ajuste fino del modelo OpenAI Privacy Filter (`openai/privacy-filter`) especializado en la deteccion de informacion personal identificable (PII) en portugues de Brasil. A pesar del nombre historico del repositorio, no se trata de un modelo GLiNER, sino de un fine-tune del filtro de privacidad de OpenAI sobre 914.452 filas de texto natural, entrenado en un esquema por rondas (9 rondas: 3 epocas x 3 fragmentos). El autor es arthrod y la licencia es Apache 2.0.

El modelo resuelve un problema concreto: la redaccion y deteccion de datos personales en textos en portugues brasileno, con relevancia directa para el cumplimiento de la LGPD (Lei Geral de Protecao de Dados). Con 1.399.650.672 parametros (1,40B) en bf16, el checkpoint liberado ocupa aproximadamente 2,8 GB. Su principal fortaleza declarada es el mejor F1 parcial (0,897) en el conjunto de validacion PT-BR de su familia y una tasa de falsos positivos muy baja en textos sin PII (64 sobre 2.419 filas).

Es relevante ahora porque la mayoria de los filtros de PII estan optimizados para ingles; este modelo traslada esa capacidad al portugues brasileno con un espacio de etiquetas de 72 clases de entidad (24 canonicas PT-BR, 47 cruzadas entre fuentes y una clase adicional), lo que lo hace util para pipelines de anonimizacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tune de OpenAI Privacy Filter (modelo de token-classification; no es GLiNER pese al nombre del repo) |
| Parametros totales | 1.399.650.672 (1,40B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint liberado en bf16) |
| Idiomas soportados | Portugues (pt), portugues de Brasil (pt-BR), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (config.json + model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del OpenAI Privacy Filter, un modelo de clasificacion de tokens orientado a la deteccion y redaccion de PII. El checkpoint liberado corresponde a la ronda 9 (`e3_c3`, ronda final) y se distribuye en bf16 con 1,40B de parametros. El repositorio incluye ademas ocho carpetas de checkpoints intermedios (`checkpoint-e1_c1` a `checkpoint-e3_c2`), cada una con su propio `config.json`, `model.safetensors`, `finetune_summary.json` y `USAGE.txt`.

El entrenamiento se realizo sobre 914.452 filas de texto natural del dataset `arthrod/oai-pf-ptbr-chunked-v2` (privado), en un esquema por rondas de 9 pasos (3 epocas x 3 fragmentos). Las fuentes de datos declaradas incluyen `ai4privacy/open-pii-masking-500k-ai4privacy`, `ai4privacy/pii-masking-400k` y `nvidia/Nemotron-PII`. El espacio de etiquetas es `ptbr_pii_v1`: la clase `O` mas 72 clases de entidad (24 canonicas PT-BR, 47 cruzadas entre fuentes y `berco_de_tiradentes`). No se detalla en la informacion disponible si hubo RLHF o DPO; el entrenamiento se describe como ajuste supervisado por rondas.

## Capacidades

- Deteccion de PII en portugues de Brasil mediante clasificacion de tokens, con 72 clases de entidad sobre la clase `O`.
- Redaccion de texto: el runtime `OPF` expone un metodo `redact` que sustituye las entidades detectadas (por ejemplo, CPF y telefonos) en la salida.
- Modo de salida tipado (`output_mode="typed"`) y modo solo texto (`output_text_only`), segun la configuracion del runtime.
- Evaluacion por linea de comandos (`opf eval`) sobre ficheros JSONL.
- Capacidad multilingue declarada, aunque el foco principal es pt-BR.
- No se documentan en la informacion disponible capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo de clasificacion de tokens.

## Casos de uso

- Anonimizacion de registros de atencion al cliente: el modelo detecta CPF, telefonos y otras entidades en transcripciones en portugues brasileno y las redacta antes de almacenarlas, apoyando el cumplimiento de la LGPD.
- Saneamiento de logs y tickets de soporte: se aplica sobre texto libre de sistemas de ticketing para eliminar PII antes de exportar datos a herramientas de analitica o terceros.
- Preparacion de datasets para entrenamiento: se usa como paso previo de redaccion sobre corpus en pt-BR para evitar que datos personales entren en pipelines de entrenamiento de otros modelos.
- Filtrado de correos de spam y phishing: gracias a su baja tasa de falsos positivos en textos sin PII (64 sobre 2.419 filas), es adecuado para clasificar grandes volumenes de mensajes sin generar alertas espurias.
- Cumplimiento normativo en pipelines ETL: integrado como etapa de token-classification en procesos de ingestion de datos para marcar o eliminar campos sensibles antes de persistirlos.
- Revision de documentos legales o financieros: deteccion de identificadores personales en contratos y extractos en portugues brasileno antes de su publicacion o comparticion interna.
- Moderacion y publicacion de contenido: redaccion automatica de PII en textos enviados por usuarios antes de mostrarlos publicamente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| Deteccion de PII (pt-BR) | PT-BR PII bench v1 (val, 24 etiquetas), split `val_5k` | Partial F1 (nervaluate) | 0,897 |
| Deteccion de PII (pt-BR) | PT-BR PII bench v1 (val, 24 etiquetas), split `val_5k` | Exact F1 (nervaluate) | 0,853 |
| Falsos positivos en texto sin PII | PT-BR PII bench v1 (spam y phishing), split `negatives` | Falsos positivos | 64 |
| Falsos positivos en texto sin PII | PT-BR PII bench v1 (spam y phishing), split `negatives` | Filas sin PII | 2.419 |

El autor indica que este modelo tiene el mejor F1 parcial en el conjunto de validacion compartido de la familia, pero que queda por detras del modelo GLiNER sobre mmBERT-small en fuentes no vistas (held-out).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bf16 ocupa aproximadamente 2,8 GB en disco; en GPU se necesita espacio adicional para activaciones y el runtime, por lo que se recomienda al menos 8-12 GB de VRAM para un uso comodo.
- GPU recomendadas: el ejemplo oficial usa `device="cuda"`; tarjetas como RTX 4090, A100 o H100 son adecuadas. Al ser un modelo de 1,40B, tambien deberia caber en GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: si, en principio en tarjetas con 8 GB o mas de VRAM en bf16; no se especifican requisitos exactos.
- Opciones de despliegue: el modelo requiere el paquete `opf` (https://github.com/openai/privacy-filter) y su runtime `OPF`; se documenta uso por Python y por linea de comandos (`opf`, `opf eval`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arthrod/gliner-opf-ptbr-pii-v1 | 1,40B | No disponible | Partial F1 0,897; Exact F1 0,853; 64 FP en 2.419 filas sin PII | Apache 2.0 | Hugging Face |
| arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1 | No disponible | No disponible | Mejor en fuentes held-out segun el autor; 8.666 FP en texto sin PII | No disponible | Hugging Face |
| arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1 | ~68M | No disponible | No disponible | No disponible | Hugging Face |
| arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1 | ~32M | No disponible | No disponible | No disponible | Hugging Face |

Los tres modelos GLiNER de la familia son alternativas directas por tarea y dominio; el de mmBERT-small es el mas fuerte en generalizacion a fuentes no vistas, mientras que este fine-tune del Privacy Filter destaca en el conjunto de validacion y en la reduccion de falsos positivos.

## Limitaciones y advertencias

- El nombre del repositorio induce a error: no es un modelo GLiNER, sino un fine-tune de OpenAI Privacy Filter; requiere el paquete `opf`, no las librerias habituales de GLiNER.
- El autor reconoce que el modelo queda por detras del GLiNER sobre mmBERT-small en fuentes held-out, por lo que su ventaja esta ligada al conjunto de validacion en distribucion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Riesgo de alucinacion: al ser un modelo de clasificacion de tokens, el riesgo se traduce en falsos positivos y falsos negativos en la deteccion de entidades, no en texto generado.
- Cobertura limitada al portugues de Brasil y multilingue declarado; no se detalla el rendimiento en otros idiomas.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/privacy-filter` y de los datasets de entrenamiento.
- El dataset de entrenamiento principal (`arthrod/oai-pf-ptbr-chunked-v2`) es privado, lo que limita la reproducibilidad del ajuste.
- El numero de descargas (51) y likes (0) es bajo, por lo que la validacion por parte de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Modelo base: https://huggingface.co/openai/privacy-filter
- Repositorio del paquete `opf`: https://github.com/openai/privacy-filter
- Dataset de benchmark: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Demo Gradio: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
- GLiNER ettin-32m: https://huggingface.co/arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1
- GLiNER ettin-68m: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1
- GLiNER mmBERT-small: https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Dataset de comparacion previa: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- DOI: 10.57967/hf/8525
