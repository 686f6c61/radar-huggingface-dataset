# DALabCommunity/Haidass-2.0-146M-Translate

## Resumen

Haidass-2.0-146M-Translate (denominado en la model card como Haidass-Translate2.0-143M) es un modelo de traduccion automatica bidireccional ingles-chino simplificado desarrollado por DALabCommunity. Con 146,4 millones de parametros, esta disenado especificamente como un modelo pequeno para traduccion en dispositivo ("on-device"), con una longitud de contexto nativa de 2.048 tokens y licencia Apache 2.0.

El modelo se presenta como una alternativa compacta frente a LLM genericos de mayor tamano: segun los datos de la model card, supera a Qwen3-0.6B (600M, 4 veces mas grande) en BLEU en ambas direcciones sobre FLORES+ devtest, y mejora respecto a su version 1.0 en +3,37 BLEU (en→zh) y +5,19 BLEU (zh→en). La arquitectura se etiqueta como "Haidass", con codigo personalizado (`custom_code`), y el repositorio ocupa 0,6 GB en formato safetensors.

Su relevancia actual radica en la combinacion de tamano reducido, cuantizacion a INT8 e INT4 con perdida minima y un rendimiento competitivo frente a modelos seq2seq clasicos (M2M-100-418M, NLLB-200-distilled-600M) y LLM pequenos, lo que lo hace apto para despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haidass (transformer autoregresivo con codigo personalizado, `custom_code`) |
| Parametros totales | 146.420.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 (repositorio principal), INT8 (145 MiB), INT4 (94 MiB) en repositorios separados |
| Idiomas soportados | Ingles (en) y chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como "Haidass" y el pipeline como `text-generation`, con carga mediante `AutoModelForCausalLM` y `trust_remote_code=True`. Esto indica un transformer autoregresivo de tipo causal LM con implementacion personalizada, aunque no se detalla en la informacion disponible el numero de capas, dimensiones ocultas, atencion (MHA/GQA/MQA) ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la informacion proporcionada no especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona un modelo de control llamado Drafter-143M, con configuracion, datos y receta de entrenamiento identicos a Haidass-Translate-143M (1.0) pero entrenado desde inicializacion aleatoria, cuyo proposito es cuantificar la contribucion del preentrenamiento del modelo base. Este control obtiene BLEU muy inferiores (10,93 en→zh y 5,82 zh→en en FLORES+ devtest), lo que evidencia que el modelo parte de un modelo base preentrenado.

El uso se realiza mediante plantilla de chat (`apply_chat_template`) con prompts especificos por direccion: "Translate the following text from English to Simplified Chinese." para en→zh y "请将以下简体中文翻译成英文。" para zh→en. La generacion recomendada es greedy (`do_sample=False`, `num_beams=1`, `use_cache=False`) con un limite de 640 tokens nuevos.

## Capacidades

- Traduccion automatica bidireccional ingles ↔ chino simplificado.
- Generacion de texto en formato conversacional mediante plantilla de chat.
- Contexto nativo de 2.048 tokens, adecuado para parrafos y documentos cortos.
- Inferencia en dispositivo con versiones cuantizadas INT8 (145 MiB) e INT4 (94 MiB) para `transformers` sin dependencias adicionales.
- Compatibilidad con `transformers` 4.57+ y 5.2+.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion en dispositivo de frases y parrafos: con 146M de parametros y versiones INT4 de 94 MiB, el modelo cabe en moviles, navegadores o dispositivos embebidos para traducir texto introducido por el usuario sin conexion a la nube.
- Localizacion de interfaces y contenidos breves: para cadenas de texto, descripciones de producto y mensajes de aplicacion entre ingles y chino simplificado, aprovechando su baja latencia y su contexto de 2.048 tokens.
- Traduccion de correos y mensajes de chat: el formato conversacional con plantilla de chat permite integrarlo en asistentes de mensajeria que traduzcan conversaciones en tiempo real.
- Procesamiento por lotes de documentos cortos: en pipelines offline, el modelo puede traducir grandes volumenes de parrafos (hasta aproximadamente 2.000 tokens de entrada) con coste computacional muy reducido en GPU consumer.
- Servicio de traduccion de bajo coste en produccion: desplegado con vLLM o TGI en una unica GPU pequena, puede atender peticiones de traduccion con throughput alto gracias a su tamano reducido.
- Filtrado y normalizacion de datos multilingues: para construir datasets paralelos o traducir anotaciones en proyectos de investigacion, con la ventaja de la licencia Apache 2.0 para uso comercial y modificacion.
- Traduccion asistida en entornos con requisitos de privacidad: al ejecutarse localmente, evita enviar contenido sensible a servicios externos.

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

Observaciones: el modelo supera a Qwen3-0.6B en ambas direcciones, mejora claramente a su version 1.0 y a los modelos seq2seq M2M-100-418M y NLLB-200-distilled-600M en en→zh (aunque NLLB-200-distilled-600M obtiene mejor BLEU en zh→en). Las cuantizaciones INT8 e INT4 pierden menos de 1 punto de BLEU respecto a FP32.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3-0,6 GB en FP32/BF16 (146M de parametros), aproximadamente 145 MiB en INT8 y 94 MiB en INT4.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100 y tambien en GPU consumer de gama baja y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, incluso integradas, y en dispositivos moviles con la version INT4.
- Opciones de despliegue: `transformers` (verificado con 4.57+ y 5.2+) con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo de 146M el despliegue con `transformers` es ligero.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card recomienda `use_cache=False` y greedy decoding, con un limite de 640 tokens nuevos por generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU (devtest) | zh→en BLEU (devtest) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Haidass-Translate2.0-143M | 146M | 2.048 | 33,69 | 21,21 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | no disponible | 31,76 | 19,66 | no disponible | Hugging Face |
| M2M-100-418M | 418M | no disponible | 28,29 | 19,52 | no disponible | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 23,07 | 24,30 | no disponible | Hugging Face |

El modelo de DALabCommunity ofrece el mejor BLEU en→zh de la comparativa con el menor numero de parametros, mientras que NLLB-200-distilled-600M mantiene ventaja en zh→en a costa de 4 veces mas parametros. Frente a Qwen3-0.6B, el modelo es 4 veces mas pequeno y obtiene +1,93 BLEU en→zh y +1,55 BLEU zh→en en devtest.

## Limitaciones y advertencias

- Solo soporta ingles y chino simplificado; no hay soporte documentado para otros idiomas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos sin troceado previo.
- Calidad inferior a modelos grandes: Hy-MT3-1.8B y Qwen3.8-27B obtienen BLEU muy superiores (44-50 en→zh frente a 33,69); el modelo esta pensado para escenarios de recursos limitados, no para traduccion de maxima calidad.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo del repositorio antes de ejecutarlo en produccion.
- La model card recomienda `use_cache=False`, lo que puede penalizar la latencia en generaciones largas.
- Riesgo de alucinacion y errores en nombres propios o clausulas omitidas, segun los propios ejemplos de la model card que documentan fallos de la version 1.0 corregidos en la 2.0.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de FLORES.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion.
- El numero de descargas (276) y likes (1) es bajo, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate
- Version INT8: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- Version INT4: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Version 1.0: https://huggingface.co/DALabCommunity/Haidass-Translate-143M
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/umeiko/haidass-translate-app
- Modelo de comparacion Hy-MT3-1.8B: https://huggingface.co/tencent/Hy-MT3-1.8B
