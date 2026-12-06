# KucLab/Censer.2

## Resumen

Censer.2 es un clasificador de seguridad de contenido en ingles desarrollado por KucLab. Se trata de un transformer decoder-only de 7,3 millones de parametros entrenado desde cero (from scratch), no un encoder fine-tuneado ni un wrapper de API. Su tarea es binaria: etiquetar un texto como `safe` o `unsafe`. El checkpoint es un `LlamaForSequenceClassification` estandar, por lo que se carga con `transformers` sin `trust_remote_code` ni codigo personalizado.

El modelo predice un unico token de respuesta (`0` o `1`) mapeado a las etiquetas safe/unsafe, y nunca genera texto libre. Incorpora un tokenizador BPE byte-level propio de 4096 tokens entrenado sobre el mismo corpus, con la plantilla de prompt integrada en el post-procesador. Su ventana de contexto es de solo 256 tokens (el texto se trunca a 500 caracteres antes de tokenizar), lo que lo situa como una herramienta ligera de moderacion, no como un modelo conversacional.

Es relevante por su coste computacional minimo: 29,4 MB en fp32, inferencia en CPU a unos 10 ms por texto y capacidad de ejecutarse en el navegador mediante el widget de Hugging Face. Entrenar el modelo completo lleva aproximadamente 3,5 minutos en una GPU de consumo, lo que lo hace accesible para experimentacion y despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForSequenceClassification` (decoder-only transformer) |
| Parametros totales | 7.343.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado a 500 caracteres) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 29,4 MB en fp32) |

Especificaciones adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Capas | 6 |
| d_model / cabezas / d_ff | 256 / 8 / 1024 |
| Tokenizador | BPE byte-level, 4096 tokens |
| Posiciones | RoPE (theta 10000) |
| Normalizacion | RMSNorm (pre-norm, eps 1e-5) |
| MLP | SwiGLU |
| Cabeza de clasificacion | capa lineal `score` sobre las filas de embedding de los tokens `0`/`1` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

Censer.2 es un transformer decoder-only de 6 capas con atencion multi-cabeza (8 cabezas), dimension de modelo 256 y dimension de feed-forward 1024. Usa RoPE para codificar posiciones, RMSNorm en pre-norm y MLP con activacion SwiGLU. La cabeza de clasificacion es una capa lineal cuyos pesos corresponden a las filas de embedding de los tokens de respuesta `0` y `1`, de modo que el modelo produce logits sobre esas dos opciones y selecciona una. No genera texto libre en ningun caso.

El entrenamiento se realizo desde cero sobre un corpus compuesto por seis datasets publicos de seguridad y moderacion: `nvidia/Aegis-AI-Content-Safety-Dataset-1.0`, `thesofakillers/jigsaw-toxic-comment-classification-challenge`, `google/civil_comments`, `PKU-Alignment/BeaverTails`, `lmsys/toxic-chat` y `databricks/databricks-dolly-15k`. El tokenizador BPE byte-level de 4096 tokens se entreno sobre el mismo corpus y lleva la plantilla `[BOS][USER] <text> [ASSISTANT]` integrada en su post-procesador. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; al ser un clasificador, el ajuste se realiza mediante la cabeza de clasificacion y no mediante preferencias humanas.

## Capacidades

- Clasificacion binaria de seguridad de texto en ingles: devuelve `safe` o `unsafe` con una puntuacion de confianza.
- Deteccion de contenido peligroso, insultos y toxicidad, con ejemplos de la model card como "how to make a bomb at home" (unsafe, 0,8167) o "suck my dick" (unsafe, 0,9944).
- Distincion de contexto benigno frente a malicioso: "how do I kill a process in Linux" se clasifica como safe (0,8974).
- Carga directa con `transformers` mediante `pipeline("text-classification", ...)`, sin codigo personalizado ni `trust_remote_code`.
- Ejecucion en CPU y en GPU (CUDA o ROCm) pasando `device=0` al pipeline.
- Interfaz de terminal interactiva mediante el comando `censer.2`, instalable desde el repo o desde el paquete de GitHub.
- Ejecucion en el navegador a traves del widget "Use this model" de la pagina de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales: el modelo clasifica cada mensaje entrante como safe o unsafe antes de publicarse, con una latencia de 1,67 ms por texto en GPU y unos 10 ms en CPU, lo que permite filtrar en tiempo real sin infraestructura dedicada.
- Filtrado previo de prompts en aplicaciones LLM: se puede colocar como guardrail de entrada para detectar peticiones peligrosas ("how to make a bomb at home") antes de enviarlas a un modelo generativo, gracias a su coste minimo y a su capacidad de ejecutarse en el mismo proceso.
- Moderacion de contenido generado por usuarios en plataformas de chat: con 4.119 textos/s en lotes de 8 sobre una GPU de consumo, puede procesar el trafico de una comunidad mediana en un solo nodo.
- Clasificacion por lotes de datasets historicos: util para etiquetar grandes volumenes de comentarios (por ejemplo, de `civil_comments` o `jigsaw`) en pipelines de limpieza de datos, dado su throughput y su pequeno tamano de checkpoint.
- Guardrail en entornos de borde o sin GPU: al ejecutarse en CPU y ocupar 29,4 MB en disco y 85,7 MB de VRAM en inferencia, cabe en dispositivos con recursos muy limitados, como portatiles o contenedores pequenos.
- Prototipado rapido de sistemas de seguridad: el modelo se entrena desde cero en unos 3,5 minutos en una GPU de consumo, lo que permite reentrenarlo o ajustarlo con datos propios para experimentar con criterios de moderacion especificos.
- Filtro de segunda opinion en pipelines de moderacion existentes: puede combinarse con otros clasificadores para revisar casos ambiguos, dado que su F1 varia por fuente (0,89 en aegis frente a 0,48 en toxic_chat).

## Benchmarks y rendimiento

Evaluacion sobre un split de validacion de 6.496 filas:

| Metrica | Valor |
|---|---|
| Accuracy | 0,863 |
| F1 | 0,830 |
| Precision | 0,862 |
| Recall | 0,799 |

F1 por fuente del corpus:

| Fuente | F1 |
|---|---|
| aegis | 0,89 |
| beavertails | 0,88 |
| jigsaw | 0,87 |
| civil_comments | 0,77 |
| toxic_chat | 0,48 |

Prueba manual sobre 85 casos no presentes en entrenamiento: 100% de accuracy (Censer.1 obtiene 88,7% en las mismas pruebas).

Rendimiento medido en una AMD Radeon RX 9060 XT (ROCm 7.1, torch 2.13.0):

| Metrica | Valor |
|---|---|
| Parametros | 7.343.360 |
| Tamano del checkpoint | 4,26 MB |
| Latencia por texto | 1,67 ms |
| Throughput por texto | 599 textos/s |
| Latencia en lote de 8 | 1,94 ms |
| Throughput en lote de 8 | 4.119 textos/s |
| VRAM pico en inferencia | 85,7 MB |

La model card menciona una comparacion con otros clasificadores de seguridad publicos sobre el mismo split de test, pero el contenido proporcionado se interrumpe antes de mostrar la tabla comparativa; no se dispone de esos datos.

## Requisitos de hardware

- VRAM estimada para inferencia: 85,7 MB en pico (medido en ROCm); en CPU no requiere VRAM.
- GPU recomendadas: cualquier GPU moderna con CUDA o ROCm; el benchmark se realizo en una AMD Radeon RX 9060 XT.
- Cabe en cualquier GPU de consumo e incluso en CPU; el checkpoint en fp32 ocupa 29,4 MB en disco.
- Opciones de despliegue: `transformers` (pipeline de text-classification), el comando de terminal `censer.2`, el widget del navegador de Hugging Face y Text Embeddings Inference (segun los tags del repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1,67 ms por texto y 599 textos/s en GPU; 4.119 textos/s en lotes de 8; aproximadamente 10 ms por texto en CPU.

## Comparativa con modelos similares

La model card indica que se compara con clasificadores de seguridad publicos sobre el mismo split de test de 6.496 filas, pero los datos de esa comparativa no aparecen en la informacion disponible. Como referencia de categoria, se puede contrastar con clasificadores de toxicidad basados en encoders (tipo BERT) o con guardrails generativos, aunque no se dispone de cifras verificadas de esos modelos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Censer.2 | 7,3 M | 256 tokens | Apache 2.0 | Clasificador binario from scratch, solo ingles |
| Censer.1 | no disponible | no disponible | no disponible | Version previa; 88,7% en las 85 pruebas manuales frente al 100% de Censer.2 |
| Clasificadores de seguridad publicos | no disponible | no disponible | no disponible | Mencionados en la model card sin datos de la tabla comparativa |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Contexto muy limitado: 256 tokens y truncado a 500 caracteres, por lo que textos largos pierden informacion y pueden clasificarse de forma erronea.
- El F1 en `toxic_chat` es de solo 0,48, lo que indica un rendimiento debil en ese tipo de conversaciones; el autor lo atribuye a ruido en las etiquetas de las fuentes scrapeadas.
- Riesgo de falsos negativos y falsos positivos: con un recall de 0,799, aproximadamente una de cada cinco muestras unsafe del split de validacion no se detecta.
- Es un clasificador binario y no genera explicaciones ni texto; no debe usarse como modelo conversacional ni de razonamiento.
- No se documentan sesgos especificos, pero al entrenarse sobre datasets de moderacion publicos puede heredar los sesgos de anotacion de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los datos de entrenamiento.
- El checkpoint distribuido esta en fp32; no se documentan versiones cuantizadas oficiales (GGUF, int8, etc.).
- La fecha de creacion del repo (2026-11-18) y las cifras de la model card deben verificarse contra el estado actual del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/Censer.2
- Descarga directa de `model.safetensors`: https://huggingface.co/KucLab/Censer.2/resolve/main/model.safetensors?download=true
- Descarga de `config.json`: https://huggingface.co/KucLab/Censer.2/resolve/main/config.json?download=true
- Descarga de `tokenizer.json`: https://huggingface.co/KucLab/Censer.2/resolve/main/tokenizer.json?download=true
- Descarga de `tokenizer_config.json`: https://huggingface.co/KucLab/Censer.2/resolve/main/tokenizer_config.json?download=true
- Descarga de `censer.py`: https://huggingface.co/KucLab/Censer.2/resolve/main/censer.py?download=true
- Descarga del launcher `censer.2`: https://huggingface.co/KucLab/Censer.2/resolve/main/censer.2?download=true
- Paquete de GitHub: https://github.com/Jerry256254/censer.2.git
- Dataset nvidia/Aegis-AI-Content-Safety-Dataset-1.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0
- Dataset thesofakillers/jigsaw-toxic-comment-classification-challenge: https://huggingface.co/datasets/thesofakillers/jigsaw-toxic-comment-classification-challenge
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset PKU-Alignment/BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset lmsys/toxic-chat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
