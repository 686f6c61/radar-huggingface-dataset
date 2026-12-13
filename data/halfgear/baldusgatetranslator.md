# Halfgear/baldusgateTranslator

## Resumen

BaldusgateTranslator es un modelo de traduccion automatica especializado en la traduccion de ingles a coreano de lineas de dialogo del videojuego *Baldur's Gate 3*. Lo desarrolla el usuario Halfgear como un ajuste fino (fine-tuning) del checkpoint multilingue facebook/m2m100_418M, un modelo encoder-decoder de tipo transformer con 418 millones de parametros. El modelo resuelve un problema muy concreto: la traduccion linea a linea de dialogos con contexto narrativo y registro coloquial propio de un RPG, un dominio donde los modelos generativos de proposito general rinden mal en coreano.

El modelo se entreno sobre 124.613 pares ingles-coreano extraidos de *Baldur's Gate 3* y alcanzo 21,04 BLEU en el conjunto de validacion de 500 lineas durante la segunda epoca. Es relevante por su enfoque de nicho: demuestra que un modelo pequeno y especializado puede superar ampliamente a un LLM generativo de mayor tamano en una tarea de traduccion acotada, con 20,70 BLEU-4 frente a 7,15 de Qwen2.5-3B-Instruct en modo zero-shot.

Se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors, y esta pensado para inferencia linea a linea (no para documentos largos ni para conversaciones multi-turno). Su tamano reducido permite ejecutarlo en CPU, lo que lo hace accesible para pipelines de localizacion de mods o herramientas de traduccion de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100) |
| Parametros totales | 483.905.536 (~484 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (M2M100 base: 1024 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/m2m100_418M, un transformer encoder-decoder con mecanismo de atencion multi-cabeza estandar y embeddings de idioma para forzar el idioma de destino mediante `forced_bos_token_id`. La model card no detalla modificaciones arquitectonicas: se trata de un fine-tuning convencional sobre el checkpoint base, sin cambios estructurales documentados.

El entrenamiento uso 124.613 pares de traduccion ingles-coreano extraidos de *Baldur's Gate 3*. Se realizaron dos epocas, y la segunda obtuvo la mejor puntuacion en el conjunto de validacion de 500 lineas (21,04 BLEU). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni la composicion exacta del dataset mas alla de su origen en el videojuego. Tampoco se especifican hiperparametros de entrenamiento (learning rate, batch size, hardware).

## Capacidades

- Traduccion de texto de ingles a coreano, linea a linea.
- Traduccion de texto de coreano a ingles (el checkpoint base es multilingue y el tokenizer admite `src_lang` y `tgt_lang`, aunque la model card solo valida en->ko).
- Generacion de texto condicionada por idioma mediante tokens de idioma forzados (`forced_bos_token_id`).
- Decodificacion greedy y por beams (`num_beams` configurable).
- Inferencia en CPU con Python 3.12, torch 2.8.0, transformers 4.57.6 y sentencepiece 0.2.3.
- No documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de dialogos de *Baldur's Gate 3* para mods de localizacion: el modelo esta entrenado especificamente con lineas del juego, por lo que reproduce registro, nombres propios y expresiones del titulo con mayor fidelidad que un traductor generico.
- Localizacion de mods narrativos: al procesar una linea cada vez, encaja en pipelines que extraen cadenas de archivos de dialogo y las traducen de forma masiva manteniendo el contexto de cada intervencion.
- Herramientas de traduccion asistida para modders: el modelo puede servir como primera pasada automatica que un revisor humano corrige, reduciendo el coste frente a traducir desde cero.
- Prototipado de sistemas de traduccion en->ko de bajo coste: al ejecutarse en CPU y ocupar menos de 2 GB, permite desplegar un traductor funcional en entornos sin GPU.
- Investigacion sobre fine-tuning de modelos pequenos para dominios acotados: sirve como caso de estudio reproducible de como un M2M100 de 418 M supera a un LLM de 3 B en una tarea especializada.
- Generacion de subtitulos o textos de interfaz en coreano para contenido derivado del juego: con decodificacion greedy y `max_new_tokens` de 128, cubre lineas cortas de dialogo o UI.
- Evaluacion comparativa de traductores: util como referencia de linea base especializada frente a modelos generativos zero-shot en tareas en->ko.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 lineas de validacion en ingles, con decodificacion greedy y referencias oficiales en coreano:

| Modelo | BLEU-4 corpus (ko-mecab) | BERTScore F1 medio |
|---|---:|---:|
| BG3 fine-tuned M2M100 (este modelo) | 20,70 | 0,8180 |
| Qwen2.5-3B-Instruct (zero-shot) | 7,15 | 0,7530 |

El autor indica ademas 21,04 BLEU en el conjunto de validacion durante la segunda epoca de entrenamiento. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en fp32 (484 M de parametros); en fp16 alrededor de 1 GB. La model card confirma ejecucion en CPU.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090); tambien A100 o H100, aunque son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (referencia oficial), potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor), y endpoints compatibles indicados en los tags del repositorio.
- Latencia y throughput: no disponibles. La model card solo indica que la primera ejecucion descarga unos 1,94 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU-4 (en->ko, 500 lineas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BaldusgateTranslator | 484 M | no disponible | 20,70 | Apache 2.0 | Hugging Face |
| facebook/m2m100_418M (base) | 418 M | 1024 tokens | no disponible | MIT | Hugging Face |
| Qwen2.5-3B-Instruct (zero-shot) | 3 B | 32.768 tokens | 7,15 | Apache 2.0 | Hugging Face |
| NLLB-200 distilled 600M | 600 M | 512 tokens | no disponible | CC-BY-NC 4.0 | Hugging Face |

La comparativa con NLLB se incluye como referencia de categoria (traduccion multilingue de tamano similar), pero no hay datos de BLEU en este dominio para ese modelo en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con dialogos de *Baldur's Gate 3*; su rendimiento fuera de ese registro (texto tecnico, legal, conversacional general) es desconocido y probablemente inferior.
- Traduccion linea a linea: no mantiene contexto entre lineas, lo que puede producir incoherencias en pronombres, genero o terminologia a lo largo de un dialogo.
- La model card reconoce perdida de informacion: en el ejemplo, la salida omite la parte "to rest" de la frase original.
- Riesgo de alucinacion y de inventar terminologia en lineas fuera de distribucion.
- Sesgos: no documentados por el autor; al derivar de un videojuego, puede heredar sesgos de genero o culturales presentes en el guion original y en sus traducciones.
- Idiomas limitados a ingles y coreano; no se valida su uso con otros pares idiomaticos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base m2m100_418M tiene licencia MIT y el dataset de entrenamiento procede de una obra con copyright (Larian Studios); el autor no aclara la situacion legal de los datos de entrenamiento.
- Sin datos de benchmarks fuera del conjunto de validacion propio; no hay evaluacion independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Halfgear/baldusgateTranslator
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Paper de M2M-100: https://arxiv.org/abs/2010.11125
- Documentacion de transformers para M2M100: https://huggingface.co/docs/transformers/model_doc/m2m_100
