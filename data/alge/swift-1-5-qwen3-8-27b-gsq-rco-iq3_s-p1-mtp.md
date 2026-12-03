# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP

## Resumen

Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP es una cuantizacion GGUF en formato IQ3_S de un modelo derivado de la familia Qwen3.8, publicado por el usuario AlGe sobre el modelo base de UkisAI `Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF`. El modelo parte de aproximadamente 26.100 millones de parametros (26.098.922.496 segun los pesos reales) y se distribuye como un unico fichero de 11,574 GB pensado para inferencia local con llama.cpp y Ollama. La variante "P1" emplea un vocabulario podado (vocabulary pruning) orientado a ASCII estricto, con 129.006 tokens, y conserva la cabeza MTP (multi-token prediction) original de UkisAI para decodificacion especulativa.

El modelo esta orientado a generacion de texto en ingles, con enfasis en codigo y flujos agenticos (agentic coding). Su interes practico reside en que combina una cuantizacion agresiva de 3 bits (IQ3_S) con una cabeza MTP que acelera la decodificacion mediante speculative decoding, lo que permite desplegar un modelo de ~27B en hardware de consumo con un tamano de fichero inferior a 12 GB.

La licencia es la Swift Open License v1.0 (etiquetada como "other"), con la base Qwen bajo Apache 2.0. No se trata de un lanzamiento oficial de UkisAI, sino de una redistribucion cuantizada por AlGe. El repositorio no registra descargas ni likes en el momento de redactar esta ficha, y no se han publicado resultados de benchmarks propios para este fichero exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8, con cabeza MTP (multi-token prediction); no se detalla la configuracion interna exacta |
| Parametros totales | 26.098.922.496 (~26,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor por defecto en el fichero `params` de Ollama, `num_ctx 16384`) |
| Tipos de cuantizacion | IQ3_S (este fichero); el repo base ofrece otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Swift Open License v1.0 (other); base Qwen bajo Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), fichero unico de 11.574.349.600 bytes |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su origen en la familia Qwen3.8 y de la presencia de una cabeza MTP. El fichero contiene 866 tensores, de los cuales 864 tensores no pertenecientes al vocabulario son byte-identicos a la fuente IQ3_S, y conserva el tensor `qwen35.nextn_predict_layers`. La cabeza MTP incluida es la "stock" de UkisAI, compuesta por 15 tensores `blk.64.nextn.*`, y se emplea para decodificacion especulativa en llama.cpp (tipos `ngram-mod` y `draft-mtp`) con `draft_num_predict 4`.

El modelo incorpora una innovacion destacable en el plano del vocabulario: la variante P1 aplica poda de vocabulario orientada a ASCII estricto, reduciendo el vocabulario a 129.006 tokens y eliminando tipografia Unicode y matematicas Unicode. Esto reduce el tamano del fichero y esta pensado para uso en ingles y codigo puro. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; la model card no los proporciona.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Enfasis en codigo y flujos agenticos (tag `agentic-coding`).
- Decodificacion especulativa mediante cabeza MTP integrada, con `draft_num_predict 4` requerido para activarla.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp/Ollama.
- Vocabulario optimizado para ASCII estricto, adecuado para codigo y texto tecnico en ingles.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de codigo en local: el modelo, con su vocabulario ASCII estricto y su tamano de fichero de 11,6 GB, encaja en flujos de autocompletado y generacion de codigo en ingles sobre hardware de consumo mediante Ollama o llama.cpp.
- Asistentes de programacion integrados en IDE: la cabeza MTP acelera la decodificacion con `draft_num_predict 4`, lo que reduce la latencia percibida en sugerencias interactivas.
- Pipelines agenticos de codigo: la etiqueta `agentic-coding` y la compatibilidad con endpoints permiten integrarlo como backend en orquestadores de agentes que operen en ingles.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: la cuantizacion IQ3_S y el formato GGUF unico facilitan la ejecucion en CPU o GPU modestas via llama.cpp.
- Prototipado y evaluacion rapida: al ser un fichero unico cargable en Unsloth Studio u Ollama, sirve para probar un modelo de ~27B sin infraestructura de servidores.
- Procesamiento de texto tecnico en ingles: su ventana de 16.384 tokens permite manejar documentos, logs o fragmentos de codigo de longitud media en una sola pasada.
- Experimentacion con decodificacion especulativa: util para comparar la cabeza MTP stock frente a la variante reentrenada (MTP1) en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay benchmark en GPU para este fichero exacto; las mediciones de las dos cabezas se realizaron sobre el par P1G del repositorio completo, donde empatan bajo borradores greedy. No se deben inferir cifras de MMLU, HumanEval o GSM8K a partir de estos datos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB para cargar el fichero completo en memoria (11,574 GB de pesos) mas overhead de contexto; con `num_ctx 16384` conviene prever margen adicional.
- GPU recomendadas: no especificadas por el autor; por tamano, tarjetas con 16 GB o mas (RTX 4080/4090, A100, H100) permiten mantener el modelo completo en VRAM.
- GPU de consumo: cabe en tarjetas de 16 GB o superiores; en tarjetas de 12 GB puede requerir offload parcial a CPU segun el contexto configurado.
- Opciones de despliegue: llama.cpp (con `--spec-type ngram-mod,draft-mtp --spec-draft-n-max 4`), Ollama (`ollama run hf.co/AlGe/...`), Unsloth Studio (activa MTP por defecto al detectar la cabeza).
- Latencia y throughput: no disponibles; la model card solo menciona que la cabeza stock es mas rapida con `--spec-draft-sampling probabilistic` y que empata con MTP1 bajo borradores greedy, sin cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables, por lo que no es posible establecer una comparativa rigurosa con cifras.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilingue.
- El vocabulario P1 esta podado a ASCII estricto: no cubre matematicas Unicode ni tipografia Unicode, lo que puede degradar la salida en esos dominios.
- Cuantizacion IQ3_S: perdida de precision frente a pesos de mayor bit-width; no hay benchmark que cuantifique la degradacion en esta variante.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Licencia Swift Open License v1.0 ("other"): es necesario revisar `LICENSE`, `LICENSE-APACHE-2.0`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial; la base Qwen es Apache 2.0.
- No es un lanzamiento oficial de UkisAI; es una redistribucion cuantizada de terceros.
- La decodificacion especulativa requiere `draft_num_predict 4`; con `0` se desactiva y se pierde la aceleracion.
- La model card recomienda mantener una sola peticion a la vez al usar MTP en Unsloth Studio.
- Sin descargas ni validacion comunitaria registrada en el repositorio en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Repositorio completo de variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante con cabeza reentrenada (P1-MTP1): https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1-MTP1
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
