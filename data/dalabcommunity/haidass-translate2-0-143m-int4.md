# DALabCommunity/Haidass-Translate2.0-143M-INT4

## Resumen

Haidass-Translate2.0-143M-INT4 es la version cuantizada a 4 bits en precision mixta del modelo de traduccion automatica chino-ingles Haidass-Translate2.0-143M, desarrollado por DALabCommunity. Se trata de un modelo de lenguaje de 146 millones de parametros (92,5 millones en los pesos empaquetados del checkpoint) disenado especificamente para traduccion bidireccional ingles-chino en dispositivos con recursos muy limitados.

El checkpoint comprime el modelo original de 560,38 MiB a 94,35 MiB (5,94 veces menor), quedando por debajo de los 100 MiB, mediante cuantizacion INT4 simetrica por grupos (group_size=64, con dos valores de 4 bits empaquetados en uint8) en las proyecciones lineales de las 31 capas del Transformer, junto con INT8 por filas en los embeddings atados y la tabla de N-gramas. Las normas, convoluciones Canon, puertas de atencion, residuales de valor y claves de N-gramas se mantienen en FP32 o INT64.

Su relevancia radica en que, con solo 94 MiB, supera en BLEU y chrF++ a modelos mucho mayores como Qwen3-0.6B (600M) y a la version 1.0 del propio Haidass-Translate-143M en FLORES-200 dev y FLORES+ devtest, en ambas direcciones. Esta pensado para inferencia en el dispositivo con `transformers` estandar (requiere `trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 31 capas (familia Haidass), con convoluciones Canon, puertas de atencion, residuales de valor y tabla de N-gramas; `custom_code` |
| Parametros totales | 146M (92.568.658 parametros en los pesos del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso limita `max_new_tokens` a `min(640, 2048 - longitud_entrada)`, lo que sugiere una ventana de 2048 tokens) |
| Tipos de cuantizacion | INT4 simetrica por grupos (group_size=64, empaquetado 2x4-bit en uint8) en proyecciones lineales; INT8 por filas en embeddings atados y tabla de N-gramas; FP32/INT64 en normas, convoluciones Canon, puertas, residuales y claves |
| Idiomas soportados | Ingles (en) y chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo pertenece a la arquitectura Haidass, un Transformer de 31 capas con innovaciones propias: convoluciones Canon, puertas de atencion (*head gates*), residuales de valor y una tabla de N-gramas auxiliar. La cuantizacion es de precision mixta: las proyecciones lineales usan INT4 simetrico por grupos de 64 con empaquetado de dos valores de 4 bits por byte, mientras que los embeddings atados y la tabla de N-gramas usan INT8 por filas; los componentes sensibles (normas, convoluciones Canon, puertas, residuales y claves de N-gramas) permanecen en FP32/INT64 para preservar la calidad.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un modelo de control, Drafter-143M, entrenado con la misma configuracion, datos y receta que Haidass-Translate-143M (1.0) pero desde inicializacion aleatoria, para cuantificar la contribucion del preentrenamiento del modelo base; sus resultados muy inferiores (12,04 / 5,47 BLEU en dev) indican que el preentrenamiento aporta la mayor parte del rendimiento. La inferencia recomendada es greedy pura (`do_sample=False`, `num_beams=1`).

## Capacidades

- Traduccion automatica bidireccional ingles-chino simplificado (en→zh y zh→en) con prompts especificos por direccion.
- Generacion de texto conversacional mediante plantilla de chat (`apply_chat_template`).
- Inferencia en dispositivo con `transformers` estandar y `trust_remote_code=True`.
- Decodificacion greedy determinista, adecuada para traduccion reproducible.
- Modelo extremadamente compacto (94 MiB), apto para entornos con memoria muy restringida.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion en el dispositivo en aplicaciones moviles o de escritorio: con 94 MiB de pesos, el modelo cabe en memoria de un telefono o un navegador con WebAssembly y ofrece traduccion en→zh y zh→en sin conexion, con calidad superior a modelos 4 veces mayores segun FLORES-200.
- Traduccion de interfaz de usuario y contenido dinamico: integrado en un backend ligero, traduce cadenas cortas de forma determinista (`do_sample=False`) con baja latencia y sin necesidad de GPU dedicada.
- Subtitulacion y transcripcion en tiempo real: al ser tan pequeno, puede ejecutarse junto a un modelo de reconocimiento de voz en el mismo dispositivo, traduciendo segmentos cortos con la ventana de contexto disponible.
- Procesamiento por lotes de corpus bilingues: la evaluacion greedy sobre 997 o 1.012 frases por direccion demuestra que es viable traducir grandes volumenes con throughput alto en CPU o GPU consumer.
- Traduccion asistida en herramientas de desarrollo: integrar el modelo en editores o pipelines de documentacion para traducir comentarios, mensajes de commit o cadenas de recursos entre ingles y chino.
- Filtrado y normalizacion de datos multilingues: usar el modelo para generar traducciones de referencia en pipelines de limpieza de datasets, aprovechando su licencia Apache 2.0 y su huella minima.
- Demos y prototipos en Hugging Face Spaces: existe una demo publica del modelo en Spaces, lo que facilita evaluar la calidad antes de desplegar.

## Benchmarks y rendimiento

Resultados en FLORES-200 dev (997 frases en→zh + 997 zh→en, greedy, SacreBLEU 2.6.0):

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Hy-MT3-1.8B | 1800M | LLM | 49,81 | 32,73 | 33,70 | 60,86 |
| Qwen3.8-27B (w8a8) | 27B | LLM | 44,37 | 29,08 | 30,00 | 57,37 |
| Haidass-Translate2.0-143M | 146M | Haidass | 34,20 | 23,98 | 22,61 | 51,63 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 34,16 | 24,00 | 22,57 | 51,55 |
| **Haidass-Translate2.0-143M-INT4** | **146M** | **Haidass** | **33,17** | **23,35** | **22,01** | **50,90** |
| Qwen3-0.6B | 600M | LLM | 30,94 | 21,10 | 20,21 | 48,62 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,36 | 20,97 | 17,04 | 45,32 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 28,96 | 19,65 | 18,09 | 45,85 |
| M2M-100-418M | 418M | Seq2Seq | 28,04 | 20,53 | 20,58 | 48,79 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 22,44 | 16,74 | 25,71 | 52,28 |
| Drafter-143M (control) | 143M | LLM | 12,04 | 9,43 | 5,47 | 27,31 |

Resultados en FLORES+ devtest (1.012 frases en→zh + 1.012 zh→en, greedy):

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Qwen3.8-27B (w8a8) | 27B | LLM | 45,59 | 29,49 | 30,08 | 57,33 |
| Hy-MT3-1.8B | 1800M | LLM | 44,26 | 28,86 | 26,56 | 55,49 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 33,83 | 24,19 | 21,10 | 50,47 |
| Haidass-Translate2.0-143M | 146M | Haidass | 33,69 | 24,10 | 21,21 | 50,55 |
| **Haidass-Translate2.0-143M-INT4** | **146M** | **Haidass** | **33,18** | **23,74** | **19,89** | **49,55** |
| Qwen3-0.6B | 600M | LLM | 31,76 | 21,48 | 19,66 | 48,14 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,32 | 20,63 | 16,02 | 44,53 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 29,32 | 19,95 | 18,04 | 46,00 |
| M2M-100-418M | 418M | Seq2Seq | 28,29 | 20,60 | 19,52 | 47,87 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 23,07 | 16,94 | 24,30 | 51,48 |
| Drafter-143M (control) | 143M | LLM | 10,93 | 9,00 | 5,82 | 26,83 |

La cuantizacion INT4 pierde alrededor de 1 punto de BLEU en en→zh y 0,5-1,3 puntos en zh→en respecto al modelo FP32, pero mantiene la ventaja sobre Qwen3-0.6B y sobre la version 1.0.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 94,35 MiB; con activaciones y cache de clave-valor para una ventana de hasta 2048 tokens, la inferencia cabe en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer, incluidas GTX 1060, RTX 3060 o RTX 4090, y tambien CPU; no requiere A100 ni H100.
- Cabe en GPU consumer y en dispositivos de borde; el modelo esta disenado explicitamente para inferencia en dispositivo.
- Opciones de despliegue: `transformers` con PyTorch (metodo oficial documentado, con `trust_remote_code=True`); no se documentan conversiones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU (dev) | zh→en BLEU (dev) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Haidass-Translate2.0-143M-INT4 | 146M | No disponible (sugiere 2048) | 33,17 | 22,01 | Apache 2.0 | Hugging Face, 94 MiB |
| Haidass-Translate2.0-143M | 146M | No disponible | 34,20 | 22,61 | Apache 2.0 | Hugging Face, 560 MiB |
| Qwen3-0.6B | 600M | No disponible | 30,94 | 20,21 | No disponible en la informacion | Hugging Face |
| M2M-100-418M | 418M | No disponible | 28,04 | 20,58 | No disponible en la informacion | Hugging Face |
| NLLB-200-distilled-600M | 600M | No disponible | 22,44 | 25,71 | No disponible en la informacion | Hugging Face |

Frente a M2M-100-418M y NLLB-200-distilled-600M, el modelo de DALabCommunity es entre 2,8 y 4 veces menor en parametros y mantiene ventaja en en→zh; NLLB-200-distilled-600M supera al modelo en zh→en (25,71 frente a 22,01 BLEU en dev). Frente a Qwen3-0.6B, el modelo gana en ambas direcciones con un cuarto de los parametros.

## Limitaciones y advertencias

- Solo soporta ingles y chino simplificado; no hay soporte para otros idiomas.
- La cuantizacion INT4 introduce una perdida medible de calidad (aproximadamente 1 punto de BLEU en en→zh y hasta 1,3 en zh→en respecto al FP32).
- El modelo esta disenado para traduccion con prompts concretos por direccion; usarlo como chatbot generico probablemente degrade la calidad.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Riesgo de alucinacion en entradas fuera de dominio o muy largas; no se documentan mecanismos de mitigacion.
- El ejemplo oficial usa `use_cache=False`, lo que penaliza la latencia en generaciones largas.
- No se documentan sesgos conocidos ni detalles del dataset de entrenamiento, por lo que no es posible evaluar sesgos de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo personalizado deben verificarse en el repositorio.
- El numero de descargas (64) y likes (0) indica una adopcion muy baja; el soporte de la comunidad es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Modelo base FP32: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Version INT8: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/umeiko/haidass-translate-app
- Repositorio de Hy-MT3-1.8B (modelo comparado): https://huggingface.co/tencent/Hy-MT3-1.8B
