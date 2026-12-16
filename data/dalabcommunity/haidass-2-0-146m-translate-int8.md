# DALabCommunity/Haidass-2.0-146M-Translate-INT8

## Resumen

Haidass-2.0-146M-Translate-INT8 es la version cuantizada a INT8 del modelo de traduccion automatica chino-ingles Haidass-Translate2.0-143M, desarrollado por DALabCommunity. Se trata de un modelo de lenguaje de 146,9 millones de parametros orientado especificamente a traduccion bidireccional en->zh y zh->en, disenado para ejecutarse en dispositivos con recursos muy limitados ("on-device"). La cuantizacion reduce el peso de 560,38 MiB a 144,65 MiB (3,87 veces menor) manteniendo una calidad practicamente identica al modelo original en FP32.

El modelo emplea una arquitectura propia denominada Haidass, con 31 capas Transformer y mecanismos especificos como convoluciones Canon, head gates, residuales de valor y una tabla de N-gramas. Su relevancia actual radica en que ofrece traduccion de calidad competitiva con un modelo de apenas 146M de parametros, superando en BLEU a modelos mas grandes como Qwen2.5-0.5B-Instruct o M2M-100-418M en el par chino-ingles, todo con licencia Apache 2.0 y un tamano de repositorio de solo 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haidass (Transformer de 31 capas con convoluciones Canon, head gates, residuales de valor y tabla de N-gramas) |
| Parametros totales | 146.874.706 (146,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (inferido del ejemplo de uso: `2048 - inputs["input_ids"].shape[1]`) |
| Tipos de cuantizacion | INT8 simetrica per-channel en proyecciones lineales; INT8 per-row en embeddings y tabla de N-gramas; FP32/INT64 en normas, convoluciones Canon, head gates, residuales de valor y claves de N-gramas |
| Idiomas soportados | en, zh (ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Haidass-Translate2.0-143M es un modelo de lenguaje causal de 31 capas Transformer con una arquitectura propietaria denominada Haidass. Incorpora innovaciones estructurales como convoluciones Canon, head gates, residuales de valor y una tabla de N-gramas, elementos que se mantienen en precision FP32/INT64 durante la cuantizacion para preservar la calidad. El modelo se deriva de un modelo base preentrenado y se especializa en traduccion chino-ingles mediante ajuste supervisado y formato conversacional.

La cuantizacion INT8 aplica precision simetrica per-channel a todas las proyecciones lineales del Transformer y per-row a los embeddings compartidos (tied embeddings) y a la tabla de N-gramas. Segun la model card, la cuantizacion es practicamente sin perdida: en FLORES-200 dev, el modelo INT8 obtiene 34,16 BLEU en en->zh frente a 34,20 del FP32, y 22,57 frente a 22,61 en zh->en. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traduccion automatica bidireccional chino-ingles (en->zh y zh->en) con prompts especificos por direccion.
- Generacion de texto en formato conversacional mediante plantilla de chat (`apply_chat_template`).
- Decodificacion greedy determinista (`do_sample=False`, `num_beams=1`) para resultados reproducibles.
- Ejecucion en dispositivo con huella de memoria muy reducida (145 MiB en INT8).
- Soporte de inferencia directa con `transformers` (verificado con versiones 4.57+ y 5.2+).
- Capacidad de generacion autoregresiva con `max_new_tokens` configurable (hasta 640 tokens en el ejemplo).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion en el navegador o en el cliente: con 145 MiB en INT8, el modelo puede embeberse en aplicaciones web o moviles para traducir texto chino-ingles sin conexion a servidores, gracias a su reducido tamano y a la licencia Apache 2.0.
- Subtitulado y traduccion de contenido en tiempo real: el modelo procesa hasta 640 tokens nuevos por generacion con decodificacion greedy, adecuado para traducir frases y parrafos cortos en pipelines de video o chat.
- Traduccion de documentacion tecnica en pipelines de CI/CD: al ejecutarse con `transformers` puro y pesos safetensors, puede integrarse en scripts de localizacion que traduzcan cadenas de recursos entre ingles y chino de forma automatizada.
- Asistencia a la traduccion en editores de texto: el modelo puede ofrecer sugerencias de traduccion en linea para usuarios que redactan en chino o ingles, con latencia baja al residir en el propio dispositivo.
- Procesamiento de correos y mensajes multilingues: integrado en un backend ligero, puede traducir automaticamente correos o mensajes de soporte entre ambos idiomas antes de mostrarlos al usuario.
- Traduccion de catalogos y fichas de producto: para comercio electronico con inventario en chino e ingles, el modelo permite generar descripciones traducidas por lotes con un coste computacional minimo.
- Evaluacion comparativa y linea base de investigacion: su tamano reducido y su rendimiento documentado en FLORES-200 y FLORES+ lo convierten en una referencia practica para experimentos de cuantizacion o destilacion en traduccion.

## Benchmarks y rendimiento

Resultados en FLORES-200 dev (997 en->zh + 997 zh->en, greedy, SacreBLEU 2.6.0):

| Modelo | Parametros | Arquitectura | en->zh BLEU | en->zh chrF++ | zh->en BLEU | zh->en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Hy-MT3-1.8B | 1800M | LLM | 49,81 | 32,73 | 33,70 | 60,86 |
| Qwen3.8-27B (w8a8) | 27B | LLM | 44,37 | 29,08 | 30,00 | 57,37 |
| Haidass-Translate2.0-143M | 146M | Haidass | 34,20 | 23,98 | 22,61 | 51,63 |
| **Haidass-Translate2.0-143M-INT8** | **146M** | **Haidass** | **34,16** | **24,00** | **22,57** | **51,55** |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33,17 | 23,35 | 22,01 | 50,90 |
| Qwen3-0.6B | 600M | LLM | 30,94 | 21,10 | 20,21 | 48,62 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,36 | 20,97 | 17,04 | 45,32 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 28,96 | 19,65 | 18,09 | 45,85 |
| M2M-100-418M | 418M | Seq2Seq | 28,04 | 20,53 | 20,58 | 48,79 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 22,44 | 16,74 | 25,71 | 52,28 |
| Drafter-143M | 143M | LLM | 12,04 | 9,43 | 5,47 | 27,31 |

Resultados en FLORES+ devtest (1012 en->zh + 1012 zh->en, greedy):

| Modelo | Parametros | Arquitectura | en->zh BLEU | en->zh chrF++ | zh->en BLEU | zh->en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Qwen3.8-27B (w8a8) | 27B | LLM | 45,59 | 29,49 | 30,08 | 57,33 |
| Hy-MT3-1.8B | 1800M | LLM | 44,26 | 28,86 | 26,56 | 55,49 |
| **Haidass-Translate2.0-143M-INT8** | **146M** | **Haidass** | **33,83** | **24,19** | **21,10** | **50,47** |
| Haidass-Translate2.0-143M | 146M | Haidass | 33,69 | 24,10 | 21,21 | 50,55 |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33,18 | 23,74 | 19,89 | 49,55 |
| Qwen3-0.6B | 600M | LLM | 31,76 | 21,48 | 19,66 | 48,14 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,32 | 20,63 | 16,02 | 44,53 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 29,32 | 19,95 | 18,04 | 46,00 |
| M2M-100-418M | 418M | Seq2Seq | 28,29 | 20,60 | 19,52 | 47,87 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 23,07 | 16,94 | 24,30 | 51,48 |
| Drafter-143M | 143M | LLM | 10,93 | 9,00 | 5,82 | 26,83 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 145 MiB para los pesos INT8, mas el overhead de activaciones y cache; cabe holgadamente en cualquier GPU con mas de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en dispositivos integrados.
- Opciones de despliegue: inferencia directa con `transformers` (verificado con 4.57+ y 5.2+); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y requiere `trust_remote_code=True` por el codigo personalizado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en->zh BLEU (FLORES-200 dev) | zh->en BLEU (FLORES-200 dev) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Haidass-2.0-146M-Translate-INT8 | 146M | 2048 | 34,16 | 22,57 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | no disponible | 30,94 | 20,21 | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | 28,96 | 18,09 | no disponible | Hugging Face |
| M2M-100-418M | 418M | no disponible | 28,04 | 20,58 | no disponible | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 22,44 | 25,71 | no disponible | Hugging Face |

Frente a modelos de mayor tamano como Hy-MT3-1.8B (49,81 / 33,70 BLEU) o Qwen3.8-27B (44,37 / 30,00 BLEU), el modelo de DALabCommunity queda por debajo en calidad bruta, pero con un tamano 12 a 180 veces menor. En su rango de 146M de parametros supera a Qwen3-0.6B y Qwen2.5-0.5B-Instruct en ambas direcciones, y a M2M-100-418M en en->zh aunque queda por debajo en zh->en.

## Limitaciones y advertencias

- Solo soporta el par de idiomas chino-ingles; no esta entrenado para otros idiomas.
- La ventana de contexto es de 2048 tokens, limitada para documentos largos; el ejemplo de uso limita la generacion a 640 tokens nuevos.
- Riesgo de alucinacion y errores en nombres propios, clausulas omitidas o terminologia especializada, segun los ejemplos de la model card que documentan fallos de la version 1.0 corregidos en la 2.0; persisten limitaciones propias de un modelo de 146M.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- El modelo es una version cuantizada; aunque la perdida de calidad es minima (0,04 BLEU en en->zh y 0,04 en zh->en en FLORES-200 dev), no es identica al FP32.
- No se documentan sesgos especificos ni restricciones adicionales de uso comercial; la licencia Apache 2.0 permite uso comercial con atribucion.
- No se documentan integraciones con motores de inferencia optimizados (vLLM, llama.cpp, Ollama, TGI), lo que puede limitar el throughput en despliegues de produccion.
- El numero de descargas (64) y likes (0) es bajo, por lo que el ecosistema y la validacion comunitaria son limitados.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate-INT8
- Modelo base FP32: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Version INT4: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/umeiko/haidass-translate-app
- Modelo de referencia Hy-MT3-1.8B: https://huggingface.co/tencent/Hy-MT3-1.8B
