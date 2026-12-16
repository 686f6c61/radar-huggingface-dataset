# DALabCommunity/Haidass-Translate2.0-143M-INT8

## Resumen
Haidass-Translate2.0-143M-INT8 es la version cuantizada a INT8 del modelo de traduccion automatica chino-ingles Haidass-Translate2.0-143M, desarrollado por DALabCommunity. Se trata de un modelo de generacion de texto de 146,87 millones de parametros (segun metadatos del Hub) disenado especificamente para traduccion bidireccional en↔zh, con una arquitectura propia denominada "Haidass" de 31 capas Transformer y soporte nativo en `transformers` mediante `trust_remote_code`.

La relevancia de esta variante INT8 radica en su compresion: reduce el fichero `model.safetensors` de 560,38 MiB a 144,65 MiB (3,87 veces menor) manteniendo practicamente intacta la calidad respecto al original FP32 en FLORES-200 dev (34,20 → 34,16 BLEU en→zh; 22,61 → 22,57 BLEU zh→en) y FLORES+ devtest (33,69 → 33,83 BLEU en→zh; 21,21 → 21,10 BLEU zh→en). Esto lo posiciona como una opcion viable para traduccion en dispositivo (on-device) con un peso inferior a 150 MiB.

El modelo supera en calidad de traduccion a modelos mas grandes como Qwen3-0.6B (600M) y Qwen2.5-0.5B-Instruct (500M) en el par chino-ingles, y se acerca a M2M-100-418M y NLLB-200-distilled-600M con menos de la mitad de parametros, aunque queda por debajo de LLMs de mayor tamano como Hy-MT3-1.8B o Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haidass (Transformer de 31 capas, decoder-only para generacion de texto) |
| Parametros totales | 146.874.706 (146,87M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la generacion de ejemplo limita a 2048 tokens totales) |
| Tipos de cuantizacion | INT8 simetrico per-channel en proyecciones lineales; per-row INT8 en embeddings y tabla N-gram; FP32/INT64 en normas, convoluciones Canon, head gates, value residuals y claves N-gram |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pure PyTorch, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura propia llamada Haidass, descrita en la model card como un Transformer de 31 capas con elementos especificos: convoluciones Canon, head gates, value residuals y una tabla N-gram. La cuantizacion INT8 se aplica de forma selectiva: cuantizacion simetrica per-channel en todas las proyecciones lineales del Transformer, y cuantizacion per-row INT8 en los embeddings (tied) y en la tabla N-gram, mientras que las capas sensibles (normas, convoluciones Canon, head gates, value residuals y claves N-gram) permanecen en FP32/INT64. El modelo base es `DALabCommunity/Haidass-Translate2.0-143M`, del que esta version es una cuantizacion (`base_model_relation: quantized`).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un modelo de control llamado Drafter-143M, con configuracion, datos y receta identicos a Haidass-Translate-143M (1.0) pero entrenado desde inicializacion aleatoria, empleado para cuantificar la contribucion del preentrenamiento del modelo base. No se documentan innovaciones como decodificacion especulativa o attention linear.

## Capacidades
- Traduccion automatica bidireccional ingles ↔ chino simplificado, con prompts especificos por direccion ("Translate the following text from English to Simplified Chinese" y "请将以下简体中文翻译成英文").
- Generacion de texto autoregresiva con decodificacion greedy (`do_sample=False`, `num_beams=1`) como configuracion recomendada.
- Soporte de plantilla de chat mediante `apply_chat_template` (formato conversacional de un turno de usuario).
- Ejecucion en `transformers` con `trust_remote_code=True` (verificado con transformers 4.57+ y 5.2+).
- Capacidad de traduccion en dispositivo con huella de memoria inferior a 150 MiB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Traduccion en dispositivo movil o embebido: con 144,65 MiB en INT8, el modelo cabe en memoria de telefonos, Raspberry Pi o navegadores (via ONNX/WebAssembly) para traducir texto en↔zh sin conexion, manteniendo ~34 BLEU en en→zh.
- Traduccion de interfaces y contenido de producto: integrable en pipelines de localizacion para traducir cadenas cortas de UI y documentacion de soporte entre ingles y chino con latencia baja al ser un modelo de 146M.
- Atencion al cliente bilingue: el modelo puede traducir mensajes de usuarios en conversaciones de soporte en↔zh antes de pasarlos a un sistema posterior, usando la plantilla de chat de un turno.
- Traduccion de subtitulos y transcripciones: al procesar segmentos cortos con decodificacion greedy, es adecuado para traducir lineas de subtitulos o transcripciones de reuniones en tiempo casi real.
- Preprocesado en pipelines de datos multilingues: traduccion masiva de corpus en↔zh para aumentacion de datos o normalizacion antes de entrenar otros modelos, aprovechando el bajo coste computacional.
- Traduccion de correos y mensajes en aplicaciones de productividad: integracion en clientes de correo o mensajeria para traducir hilos en↔zh en local, evitando enviar datos a servicios en la nube.
- Evaluacion comparativa de cuantizacion: como referencia practica para estudiar el impacto de INT8 frente a FP32 e INT4 en un modelo de traduccion pequeno (diferencias de ~0,04 BLEU en en→zh y ~0,11 BLEU en zh→en frente a FP32).

## Benchmarks y rendimiento
Resultados en FLORES-200 dev (997 en→zh + 997 zh→en, greedy, SacreBLEU 2.6.0):

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Hy-MT3-1.8B | 1800M | LLM | 49,81 | 32,73 | 33,70 | 60,86 |
| Qwen3.8-27B (w8a8) | 27B | LLM | 44,37 | 29,08 | 30,00 | 57,37 |
| Haidass-Translate2.0-143M | 146M | Haidass | 34,20 | 23,98 | 22,61 | 51,63 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 34,16 | 24,00 | 22,57 | 51,55 |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33,17 | 23,35 | 22,01 | 50,90 |
| Qwen3-0.6B | 600M | LLM | 30,94 | 21,10 | 20,21 | 48,62 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,36 | 20,97 | 17,04 | 45,32 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 28,96 | 19,65 | 18,09 | 45,85 |
| M2M-100-418M | 418M | Seq2Seq | 28,04 | 20,53 | 20,58 | 48,79 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 22,44 | 16,74 | 25,71 | 52,28 |
| Drafter-143M (control) | 143M | LLM | 12,04 | 9,43 | 5,47 | 27,31 |

Resultados en FLORES+ devtest (1.012 en→zh + 1.012 zh→en, greedy):

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Qwen3.8-27B (w8a8) | 27B | LLM | 45,59 | 29,49 | 30,08 | 57,33 |
| Hy-MT3-1.8B | 1800M | LLM | 44,26 | 28,86 | 26,56 | 55,49 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 33,83 | 24,19 | 21,10 | 50,47 |
| Haidass-Translate2.0-143M | 146M | Haidass | 33,69 | 24,10 | 21,21 | 50,55 |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33,18 | 23,74 | 19,89 | 49,55 |
| Qwen3-0.6B | 600M | LLM | 31,76 | 21,48 | 19,66 | 48,14 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,32 | 20,63 | 16,02 | 44,53 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 29,32 | 19,95 | 18,04 | 46,00 |
| M2M-100-418M | 418M | Seq2Seq | 28,29 | 20,60 | 19,52 | 47,87 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 23,07 | 16,94 | 24,30 | 51,48 |
| Drafter-143M (control) | 143M | LLM | 10,93 | 9,00 | 5,82 | 26,83 |

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero de pesos ocupa 144,65 MiB en INT8; con overhead de activaciones y contexto, el consumo total es inferior a 1 GB, apto para GPUs consumer, CPU y dispositivos embebidos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada; tambien funciona en CPU. No se requieren A100 ni H100.
- Cabe en consumer GPU y en dispositivos de borde (telefonos, Raspberry Pi) por su tamano inferior a 150 MiB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El modelo usa `custom_code`, por lo que la conversion a GGUF no esta garantizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU (FLORES-200 dev) | zh→en BLEU (FLORES-200 dev) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Haidass-Translate2.0-143M-INT8 | 146M | no disponible | 34,16 | 22,57 | apache-2.0 | Hugging Face (este repo) |
| Qwen3-0.6B | 600M | no disponible | 30,94 | 20,21 | no disponible | Hugging Face |
| M2M-100-418M | 418M | no disponible | 28,04 | 20,58 | no disponible | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 22,44 | 25,71 | no disponible | Hugging Face |
| Hy-MT3-1.8B | 1800M | no disponible | 49,81 | 33,70 | no disponible | Hugging Face |

Haidass-Translate2.0-143M-INT8 ofrece la mejor relacion calidad/tamano en en→zh entre los modelos de menos de 1.000M de parametros, superando a Qwen3-0.6B con casi 4 veces menos parametros. En zh→en queda por detras de NLLB-200-distilled-600M (25,71 BLEU) pero por delante de Qwen3-0.6B y M2M-100-418M.

## Limitaciones y advertencias
- Solo soporta el par de idiomas en↔zh; no es un modelo multilingue general.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; revisar el codigo antes de usarlo en produccion.
- La arquitectura Haidass es propietaria y no estandar, lo que limita la portabilidad a otros runtimes (vLLM, llama.cpp, TGI no estan documentados).
- El modelo base tiene 143M de parametros; su calidad queda muy por debajo de LLMs de mayor tamano (Hy-MT3-1.8B: 49,81 BLEU en→zh frente a 34,16).
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni comportamiento fuera del dominio de traduccion.
- La longitud de contexto no esta documentada; el ejemplo de uso limita la generacion a 2048 tokens totales y `max_new_tokens` a 640.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo depende de codigo personalizado cuya licencia debe verificarse en el repositorio.
- La cuantizacion INT8 introduce una ligera degradacion en zh→en (22,61 → 22,57 BLEU en FLORES-200 dev; 21,21 → 21,10 en FLORES+ devtest), aunque en en→zh FLORES+ devtest mejora ligeramente (33,69 → 33,83).
- El modelo fue creado y actualizado en diciembre de 2026 segun metadatos del Hub, con solo 64 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- Modelo base FP32: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Variante INT4: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/umeiko/haidass-translate-app
- Repositorio de Hy-MT3-1.8B (modelo comparado): https://huggingface.co/tencent/Hy-MT3-1.8B
