# Jorrst/Qwen3.5-9B-Abliterated-VocabTrimmed

## Resumen

Jorrst/Qwen3.5-9B-Abliterated-VocabTrimmed es una variante modificada del modelo multimodal Qwen3.5-9B (Alibaba Cloud) que parte del checkpoint abliterado de huihui-ai/Huihui-Qwen3.5-9B-abliterated. El autor aplica dos cambios principales: por un lado, recorta el vocabulario del tokenizador de 248.077 a 196.545 tokens eliminando bloques de escrituras no latinas (hangul, kana, cirílico, árabe, devanagari, tailandés), lo que reduce el peso de los embeddings y de `lm_head` en unos 250-300 MB; por otro, mantiene integrada la cabeza nativa de predicción multi-token (MTP) dentro del propio archivo GGUF, de modo que los backends compatibles pueden hacer decodificación auto-especulativa sin descargar un modelo borrador aparte.

El objetivo declarado es caber por completo en GPU de 6 GB de VRAM con cuantización Q4_K_M (5,15 GiB) y proyectores de visión aparte (`mmproj`), manteniendo compatibilidad con el pipeline image-text-to-text. Se distribuyen tanto los pesos maestros en BF16 safetensors (11 shards, ~17,6 GB) para fine-tuning con LoRA/QLoRA como dos GGUF cuantizados (Q4_K_M y Q8_0) y dos proyectores de visión (Q8_0 y BF16). La licencia es Apache 2.0. La etiqueta "abliterated" indica que se ha eliminado el mecanismo de rechazo del modelo base, lo que tiene implicaciones importantes de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text), con cabeza nativa MTP (multi-token prediction); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el nombre del modelo indica 9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de referencia del autor; maxima nativa no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,15 GiB) y Q8_0 (8,69 GiB); pesos maestros BF16 safetensors; proyectores de vision mmproj Q8_0 y BF16 |
| Idiomas soportados | Ingles, indonesio, chino y malayo (etiquetas de la model card); otras escrituras no latinas podadas del vocabulario |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 11 shards, ~17,6 GB) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer multimodal con codificador de vision y proyector (`mmproj`) para tareas de imagen y texto. Sobre el checkpoint abliterado de huihui-ai, el autor realiza una poda de vocabulario: elimina 51.532 tokens (de 248.077 a 196.545) correspondientes a escrituras no latinas, manteniendo latino basico y extendido, ideogramas CJK, simbolos griegos y matematicos, y todos los tokens especiales y de control de vision. El respaldo byte-level BPE permanece intacto, por lo que los caracteres podados no rompen el tokenizador, aunque la generacion en esas escrituras queda desaconsejada. Esta poda reduce el tamano de `embed_tokens` y `lm_head` en unos 250-300 MB sin tocar pesos de atencion, MLP ni del codificador de vision.

La innovacion tecnica principal es la integracion de la cabeza MTP nativa (`mtp.*`) dentro de cada GGUF, con su matriz de vocabulario alineada al vocabulario recortado. Esto permite decodificacion auto-especulativa sin modelo borrador externo en llama.cpp y LM Studio. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original; la model card no los detalla.

## Capacidades

- Generacion de texto conversacional en ingles, indonesio, chino y malayo.
- Comprension de imagenes y OCR (pipeline image-text-to-text con `mmproj`).
- Razonamiento y modo de pensamiento (la model card menciona ajustes de muestreo para "thinking mode", con etiquetas think).
- Decodificacion especulativa auto-especulativa mediante la cabeza MTP integrada.
- Compatibilidad con llama.cpp, llama-server y LM Studio.
- Base para fine-tuning con LoRA/QLoRA (Unsloth, Axolotl, LLaMA-Factory) y cuantizaciones personalizadas (IQ4_XS, Q5_K_M, EXL2, AWQ).
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles con GPU de 6 GB: el GGUF Q4_K_M (4,74 GB en GPU segun el autor) cabe completo en VRAM con cache KV cuantizada a Q8_0, permitiendo ejecutar un modelo de 9B con vision en equipos como una RTX 4050 Laptop.
- OCR y extraccion de texto de imagenes: el proyector `mmproj-qwen3.5-9b-BF16.gguf` ofrece maxima fidelidad visual para digitalizar documentos en local sin depender de API externas.
- Asistentes conversacionales multilingues en ingles, indonesio, chino y malayo: el vocabulario recortado conserva latino extendido y CJK, adecuado para mercados del sudeste asiatico.
- Fine-tuning con LoRA/QLoRA: los safetensors BF16 recortados (~17,6 GB) sirven como base limpia para adaptar el modelo a dominios concretos con Unsloth, Axolotl o LLaMA-Factory.
- Despliegue con decodificacion especulativa en produccion: la MTP integrada en el GGUF evita gestionar un modelo borrador separado y alcanza 30-44 tok/s en la prueba del autor.
- Generacion de texto sin filtros de rechazo en entornos de investigacion controlados: el checkpoint abliterado elimina las negativas del modelo base, util para estudiar comportamientos o generar contenido que el modelo original rechaza (con las advertencias de la seccion de limitaciones).
- Cuantizacion personalizada: los pesos maestros permiten generar variantes IQ4_XS, Q5_K_M, EXL2 o AWQ segun el presupuesto de memoria del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es la prueba de hardware del autor:

| Escenario | Hardware | Configuracion | Resultado |
|---|---|---|---|
| Generacion con MTP (draft=3) | RTX 4050 Laptop 6 GB (75 W) | Q4_K_M + mmproj, contexto 8K, KV cache Q8_0 | 30-44 tok/s, aceptacion de draft ~56-60% |
| Comparacion sin recorte de vocabulario | Misma GPU | Qwen3.5-9B Q4_K_M bajo presion de VRAM | ~10-15 tok/s |

## Requisitos de hardware

- VRAM para Q4_K_M: ~4,74 GB de huella en GPU segun el autor; cabe en GPUs de 6 GB junto con cache KV cuantizada y `mmproj`.
- VRAM para Q8_0: 8,69 GiB de pesos; recomendado para GPUs de 12 GB o superiores.
- Pesos maestros BF16: ~17,6 GB; requieren GPU de 24 GB o mas para inferencia directa, o menos para fine-tuning con tecnicas de ahorro de memoria.
- GPU probada: NVIDIA RTX 4050 Laptop 6 GB (75 W TGP).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio; los safetensors son compatibles con `transformers`.
- Ajustes recomendados por el autor: Flash Attention activada, cache K y V en Q8_0 (reduce la cache de 8K de ~1,15 GB a ~0,58 GB), `--draft-max 3`, temperatura 0,6, top-p 0,95, top-k 20, presence penalty 1,2.
- Throughput estimado: 30-44 tok/s en la RTX 4050 Laptop con MTP activado; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Jorrst/Qwen3.5-9B-Abliterated-VocabTrimmed | 9B (segun nombre; no verificado) | 8K en config de referencia | Si (`mmproj`) | Apache 2.0 | Vocabulario recortado a 196.545 tokens; MTP integrada; abliterado |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9B | No disponible | Si (heredada de Qwen3.5-9B) | Apache 2.0 (heredada) | Modelo base abliterado sin recorte de vocabulario; mayor huella de embeddings |
| Qwen/Qwen3.5-9B | 9B | No disponible | Si | Apache 2.0 | Modelo original de Alibaba Cloud, con rechazos activos y vocabulario completo de 248.077 tokens |

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado el mecanismo de rechazo, por lo que puede generar contenido dañino o inapropiado; no se recomienda su despliegue publico sin filtros adicionales.
- Vocabulario recortado: no soporta hangul, kana, cirilico, arabe, devanagari ni tailandes; la generacion en esas escrituras producira resultados degradados aunque el tokenizador no falle.
- El recuento de parametros del repositorio no esta verificado; el tamano de 9B procede del nombre del modelo.
- El modelo base Qwen3.5-9B es reciente y no hay datos publicados de benchmarks en la informacion disponible para evaluar su calidad frente a alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas especificas para esta variante.
- La cuantizacion Q4_K_M introduce perdida de precision; el autor recomienda Q8_0 para contextos que exijan mayor fidelidad.
- La configuracion probada usa contexto de 8K con cache KV cuantizada; contextos mayores no estan documentados y pueden superar la VRAM de 6 GB.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterada traslada al desplegador la responsabilidad sobre el contenido generado.
- La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de likes (1) indican una variante comunitaria con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Jorrst/Qwen3.5-9B-Abliterated-VocabTrimmed
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
