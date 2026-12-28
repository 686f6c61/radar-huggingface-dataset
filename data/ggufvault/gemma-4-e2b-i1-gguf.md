# ggufvault/gemma-4-E2B-i1-GGUF

## Resumen

gemma-4-E2B-i1-GGUF es un repositorio de cuantizaciones GGUF en formato iMatrix del modelo google/gemma-4-E2B, publicado por el usuario ggufvault el 14 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4 de Google, con arquitectura Gemma4ForConditionalGeneration, y está orientado a tareas multimodales de tipo image-text-to-text (entrada de imagen y texto, salida de texto). Los archivos GGUF están pensados para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante el runtime multimoral mmproj.

El repositorio incluye tres cuantizaciones principales: IQ4_NL (4,03 GB), IQ4_XS (3,98 GB) e IQ3_M (3,80 GB), todas generadas con calibración iMatrix sobre un corpus híbrido (bartowski_v6) que combina chat multi-turno, function calling, razonamiento matemático tipo chain-of-thought y código. La disponibilidad de estas cuantizaciones reduce el peso del modelo a menos de 4,5 GB, lo que permite desplegarlo en GPUs consumer con 8 GB de VRAM. El modelo se publica bajo licencia Apache 2.0.

El repositorio acumula 5.976 descargas y 1 like, con un tamaño total de 11,8 GB (sumando todos los archivos). La relevancia actual radica en ofrecer una alternativa local y cuantizada de un modelo de visión de Google, con nombres de archivo y parámetros de ejecución documentados para su uso en pipelines de inferencia locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration |
| Parametros totales | 5.12B (según la model card); 4.647.450.147 pesos completos según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repo separado ggufvault/gemma-4-E2B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B, con arquitectura Gemma4ForConditionalGeneration, una arquitectura multimodal que procesa imagen y texto para producir texto. No se dispone en la información proporcionada de detalles sobre el mecanismo interno de atención, el número de capas, la dimensión del estado oculto, ni sobre el proceso de entrenamiento del modelo base (composición del dataset, número de tokens, técnicas de alineamiento como RLHF o DPO).

La cuantización i1-GGUF se generó con llama.cpp e iMatrix (importance matrix) sobre el corpus de calibración bartowski_v6, con configuración `--chunks 40` y `--chunk 512` (~20.480 tokens de calibración). La mezcla de calibración está compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca preservar fidelidad en chat multi-turno, tool calling, razonamiento matemático y generación de código. El perfil de cuantización es tensor-protected (`sota_protect`). La model card indica que las cuantizaciones están construidas con `mmproj`, el componente del proyector multimodal de llama.cpp.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline image-text-to-text, any-to-any).
- Comprensión de imágenes y respuesta en lenguaje natural (capacidad multimodal).
- Soporte de tool calling / function calling nativo al usar el flag `--jinja` en llama-server.
- Soporte de conversaciones multi-turno según el formato de prompt de Gemma 4.
- Razonamiento y matemáticas (la calibración incluye gsm8k, aunque no se confirma evaluación).
- Generación de código (la calibración incluye python_code_instructions).
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan modos de thinking, audio ni otras modalidades en la información proporcionada.

## Casos de uso

- Reconocimiento y descripción de imágenes en local: el modelo puede recibir una imagen y texto y generar una descripción o respuesta, usando el proyector mmproj en llama.cpp; adecuado para prototipos offline.
- Asistente multimodal en escritorio con VRAM limitada: gracias a que las cuantizaciones IQ4_XS e IQ4_NL pesan ~4 GB y requieren ~4,9 GB de RAM/VRAM, cabe en GPUs consumer con 8 GB.
- Chatbot multi-turno con instrucciones de sistema: el formato de prompt de Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`, stop tokens `<turn|>` y `<eos>`) permite mantener conversaciones con diferentes roles.
- Integración en pipelines con tool calling: al lanzar `llama-server` con `--jinja`, exponer una API OpenAI-compatible y conectar Open WebUI o LM Studio, el modelo puede invocar herramientas externas.
- Prototipado de aplicaciones de visión en entornos sin acceso a APIs cloud: las cuantizaciones GGUF se ejecutan en CPU o GPU local sin conexión.
- Evaluación cualitativa de cuantizaciones: útil para comparar IQ4_NL, IQ4_XS e IQ3_M en tareas de imagen-texto, matemáticas y código con el corpus de calibración declarado.
- Ejecución con Ollama mediante el Modelfile proporcionado: conversión directa a modelo Ollama con `num_ctx 8192`, `temperature 0.7` y stop tokens configurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- IQ4_NL: peso 4,03 GB; RAM/VRAM mínima ~4,9 GB (~4,50 bpw, 4-bit no lineal con iMatrix).
- IQ4_XS: peso 3,98 GB; RAM/VRAM mínima ~4,9 GB (~4,25 bpw, 4-bit compacto con iMatrix). Es la cuantización recomendada como "daily driver".
- IQ3_M: peso 3,80 GB; RAM/VRAM mínima ~4,6 GB (~3,66 bpw, 3-bit con calibración de importancia).
- Cabe en GPUs consumer con 8 GB o más de VRAM ejecutando una sola instancia.
- Para GPU de datacenter no se ofrecen recomendaciones específicas en la información disponible.
- Opciones de despliegue documentadas: llama.cpp (llama-mtmd-cli, llama-server), Ollama (Modelfile), LM Studio, Jan, Open WebUI y llama-swap.
- Throughput y latencia: no disponibles.
- Comando de ejemplo: `llama-mtmd-cli -hf ggufvault/gemma-4-E2B-i1-GGUF:IQ4_XS --mmproj-auto -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E2B-i1-GGUF (este) | 5.12B | no disponible | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | HF, 5.976 descargas |
| gemma-4-E2B-GGUF (mismo autor) | 5.12B | no disponible | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | HF, repo separado |
| google/gemma-4-E2B (base) | 5.12B | no disponible | safetensors (no cuantizado) | Apache 2.0 | HF |
| Otras alternativas multimodales locales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo, evaluación de alucinación ni idiomas soportados.
- La longitud de contexto no está documentada; el Modelfile de Ollama usa `num_ctx 8192` como valor sugerido, sin confirmación oficial.
- El modelo es multimodal; su calidad depende de que el proyector mmproj se cargue correctamente en llama.cpp (`--mmproj-auto`).
- La licencia es Apache 2.0 (según los metadatos), lo que permite uso comercial sujeto a los términos de la licencia de Google para los modelos Gemma; supone un cambio respecto a versiones anteriores de Gemma bajo "Gemma Terms of Use", aunque en la información disponible solo consta apache-2.0.
- Al ser cuantizaciones agresivas (3 y 4 bits), es previsible cierta pérdida de calidad frente al modelo base sin cuantizar, aunque no hay medida publicada.
- El número de parámetros difiere entre la model card (5.12B) y los metadatos del Hub (4.647.450.147), lo que puede corresponder a distintos conteos de pesos (incluyendo o no embeddings/proyector).
- La model card no indica el modelo proyector mmproj por nombre ni su tamaño.
- Actividad del repositorio: 1 like y actualización el 28 de diciembre de 2026; conviene verificar la integridad de los archivos antes de producción.
- No se ofrecen garantías sobre el comportamiento del modelo en tareas de seguridad, health o dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Cuantizaciones K-quant separadas: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- IQ4_NL (4,03 GB): https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/blob/main/gemma-4-E2B.i1-IQ4_NL.gguf
- IQ4_XS (3,98 GB): https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/blob/main/gemma-4-E2B.i1-IQ4_XS.gguf
- IQ3_M (3,80 GB): https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/blob/main/gemma-4-E2B.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
