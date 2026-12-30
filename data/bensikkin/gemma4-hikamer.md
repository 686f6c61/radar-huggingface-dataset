# bensikkin/gemma4-hikamer

## Resumen

`bensikkin/gemma4-hikamer` es un ajuste fino (fine-tuning) del modelo `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, derivado a su vez de Gemma 4 E4B, realizado por el usuario bensikkin. El modelo está especializado en generar respuestas con jerga de internet japonesa, concretamente el registro conocido como "Hikamer / Hikamani" (slang, memes y réplicas propias de X/Twitter), y se distribuye en formato GGUF con cuantizacion Q4_K_M.

El ajuste se hizo con QLoRA de 4 bits mediante Unsloth sobre la variante "chaos v7", orientada a producir respuestas humoristicas y caoticas priorizando el ingenio sobre la coherencia factual. El repositorio ocupa 6,3 GB e incluye el fichero GGUF principal para chat de texto y, de forma opcional, un proyector multimodal BF16 para entrada de imagenes.

Su relevancia es limitada y experimental: se trata de un modelo de nicho linguistico (solo japones) y de proposito lúdico, no apto para tareas de producción factual. Aun así, sirve como ejemplo reproducible de ajuste fino ligero sobre una base de clase E4B y de cuantizacion local para equipos con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Gemma 4 E4B, familia Gemma 4; detalles arquitectonicos no publicados en la ficha) |
| Parametros totales | No disponible (el autor no publica el numero; la nomenclatura E4B sugiere una variante de ~4B, dato no confirmado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (principal, GGUF); proyector multimodal en BF16 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF BF16 |

## Arquitectura y entrenamiento

El modelo parte de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, una variante "ultra-uncensored" de Gemma 4 E4B instruction-tuned. Sobre esa base, el autor aplico un ajuste fino con QLoRA de 4 bits usando Unsloth, un framework de entrenamiento eficiente en memoria. El dataset de entrenamiento consiste en jerga Hikamer, memes internos y conversaciones imitadas de X (Twitter), orientadas a generar respuestas con estilo humoristico y caotico.

La version publicada se identifica como "chaos v7" y se documenta como un experimento iterativo (v7) centrado en maximizar el estilo coloquial y las respuestas impredecibles ("gacha"). No se documentan numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo etapas de RLHF/DPO. La configuracion recomendada por el autor exige desactivar el modo de razonamiento (`enable_thinking: false`), lo que sugiere que el ajuste fino se realizo con la plantilla de chat sin cadena de pensamiento activa.

## Capacidades

- Generacion de texto conversacional en japones con registro informal, slang y referencias a memes de internet.
- Chat de un solo turno o multi-turno breve, con respuestas de estilo coloquial.
- Soporte de entrada de imagen si se descarga el proyector multimodal `mmproj-gemma4-e4b-hikama-chaos-v7.BF16.gguf` (el autor indica que solo se incluye si fue generado).
- Ejecucion local en llama-server y LM Studio con la plantilla de chat Jinja (`--jinja`).
- No se documentan capacidades de tool calling, function calling, uso de agentes ni modo de razonamiento (de hecho, el autor exige desactivar el thinking).
- Sin soporte documentado de otros idiomas distintos del japones.

## Casos de uso

- Generacion de respuestas con jerga japonesa de X/Twitter: el modelo esta entrenado para replicar ese registro, por lo que se usa en bots de comunidad o simuladores de conversacion con estetica "Hikamer".
- Chat de entretenimiento local en LM Studio o llama-server: con Q4_K_M se puede ejecutar en equipos modestos y producir respuestas humoristicas sin necesidad de RAG ni prompts elaborados.
- Pruebas de estilo y personalidad en experimentos de generacion de texto: sirve para estudiar efectos de fine-tuning QLoRA sobre una base E4B respecto a coherencia y estilo.
- Generacion de contenido de parodia para comunidades cerradas: se puede usar para crear guiones o respuestas ficticias con tono slang, con revision humana obligatoria.
- Demo de pipeline local GGUF: el archivo Q4_K_M permite validar la carga con `--jinja` y `enable_thinking: false` en entornos con VRAM reducida.
- Ejercicio educativo de fine-tuning con Unsloth/QLoRA: el repositorio documenta el flujo de adaptacion (base ultra-uncensored -> ajuste Hikamer -> conversion GGUF), útil como referencia formativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no confirmada por el autor; el archivo Q4_K_M ocupa una fraccion del total del repositorio (6,3 GB, incluyendo proyector BF16 opcional). Para un modelo de clase E4B en Q4_K_M se espera que quepa en GPUs de consumo, pero el dato exacto no se proporciona.
- GPU recomendadas: no disponibles en la ficha; el autor indica que, por ser E4B Q4_K_M, se puede probar en PCs con poca VRAM.
- Cabe en GPU de consumo: si, segun el autor, en equipos "comparativamente de baja VRAM" (no se especifican modelos concretos).
- Despliegue: llama.cpp (`llama-server`) y LM Studio estan documentados. vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `bensikkin/gemma4-hikamer` | No disponible (base E4B) | No disponible | Apache-2.0 | GGUF Q4_K_M | Ajuste japonés "Hikamer", experimental |
| `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic` | No disponible (base E4B) | No disponible | Apache-2.0 | No disponible | Modelo base, sin especializacion en slang |
| Gemma 4 E4B (variante oficial) | No disponible | No disponible | Terminos de Google (verificar) | No disponible | Base original; datos exactos no en la ficha |

No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho lúdico: aprende slang y memes internos; el propio autor advierte de que puede generar contenido factualmente incorrecto y alucinaciones.
- Prioriza el estilo ("chaos") sobre la coherencia: puede ignorar el contexto en favor de frases con gancho.
- Solo japones: no se documenta soporte multilingue.
- Restricciones de licencia: Apache-2.0 en el repositorio, pero conviene verificar las condiciones de la base Gemma 4 original y del modelo intermedio ultra-uncensored antes de uso comercial.
- Contenido sensible: la base es "ultra-uncensored", lo que aumenta el riesgo de salidas inapropiadas; requiere filtros y moderacion en producción.
- Configuracion de inferencia estricta: thinking OFF, system prompt vacio y temperaturas altas (0,85–0,95) recomendadas; desviarse puede degradar el estilo.
- No se documentan parametros, contexto ni benchmarks; cualquier estimacion de rendimiento debe considerarse preliminar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bensikkin/gemma4-hikamer
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
