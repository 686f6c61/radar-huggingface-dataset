# ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF

## Resumen

Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (i1-GGUF) es una cuantización en formato GGUF del modelo del mismo nombre publicado por DavidAU, a su vez derivado de dphn/Dolphin-Mistral-24B-Venice-Edition. El repositorio lo mantiene ggufvault y emplea cuantización ponderada por matriz de importancia (imatrix) con el corpus de calibración bartowski_v6, orientada a despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo tiene 23,57 mil millones de parámetros en arquitectura MistralForCausalLM, con una ventana de contexto máxima de 32.768 tokens y soporte para inglés y chino. Incorpora un ajuste fino orientado a razonamiento explícito (etiquetas think) y a generación sin censura, con el dataset TeichAI/glm-4.7-2000x como fuente de destilación declarada. Se distribuye bajo licencia Apache 2.0.

Su relevancia práctica radica en que permite ejecutar un modelo de 24B con capacidades de razonamiento y escritura creativa en hardware de consumo mediante la cuantización IQ4_XS (13,28 GB), sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF, imatrix); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MistralForCausalLM, un transformer decoder-only denso de 23,57B parámetros. No se dispone de información sobre el número de capas, dimensiones de atención, cabezas, ni sobre el uso de atención deslizante o GQA en la documentación proporcionada.

El linaje es dphn/Dolphin-Mistral-24B-Venice-Edition, sobre el que DavidAU aplicó un ajuste fino adicional con el dataset TeichAI/glm-4.7-2000x (destilación de GLM 4.7 Flash) para dotarlo de razonamiento profundo y modo de pensamiento (etiquetas think). La cuantización i1-GGUF emplea una matriz de importancia (imatrix.dat, tensor-locked kaggle_27b_q8) calibrada con el corpus bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Mistral (soporte de `--jinja`).
- Razonamiento explícito mediante modo de pensamiento (etiquetas think) y cadena de razonamiento.
- Razonamiento matemático, con datos de calibración que incluyen GSM8K.
- Generación de código, con datos de calibración de instrucciones de Python.
- Escritura creativa y ficción, según las etiquetas del repositorio.
- Respuestas sin censura por diseño (system prompt por defecto que instruye a no aplicar restricciones de seguridad).
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints y con el formato de chat Mistral (`[SYSTEM_PROMPT]`, `[INST]`).
- No se declara soporte de visión, audio, tool calling nativo ni capacidades de agente multi-paso.

## Casos de uso

- Escritura creativa y ficción local: el ajuste "uncensored" y las etiquetas de creative/fiction writing permiten generar narrativa sin rechazos por contenido sensible, ejecutando el IQ4_XS en una GPU de consumo con ~13,3 GB de VRAM.
- Razonamiento matemático asistido: el modo de pensamiento (etiquetas think) y la calibración con GSM8K lo hacen adecuado para resolver problemas paso a paso en entornos sin conexión.
- Generación de código en local: la calibración con python_code_instructions permite completar y explicar fragmentos de Python dentro de un IDE o pipeline offline, sin enviar código a servicios externos.
- Asistente conversacional privado: con 32K tokens de contexto y despliegue en Ollama o LM Studio, sirve para conversaciones multi-turno con documentos largos en inglés o chino sin salida de datos a la nube.
- Investigación sobre alineación y seguridad: al ser un modelo explícitamente sin censura, es útil como caso de estudio para evaluar comportamientos de modelos no alineados y comparar con variantes alineadas.
- Destilación y evaluación de razonamiento: al derivar de GLM 4.7 Flash, puede emplearse para estudiar la transferencia de capacidades de razonamiento de un modelo mayor a uno de 24B en entornos de investigación con recursos limitados.
- Prototipado de chatbots bilingües inglés-chino: la ventana de 32K y el soporte de ambos idiomas permiten construir demos locales de atención al cliente o traducción asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: ~13,3 GB de pesos; se recomienda al menos 16 GB de VRAM para dejar margen a la caché KV con contexto largo (32K tokens).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB, justo para contexto moderado), A100 40/80 GB, H100 para despliegues con contexto completo y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080 y GPUs con 16 GB o más; en GPUs de 12 GB habría que recurrir a cuantizaciones menores (no incluidas en este repositorio) u offloading parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los K-quants estáticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en el repositorio ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (i1-GGUF) | 23,57B | 32K | Apache 2.0 | Cuantización imatrix IQ4_XS; ajuste uncensored con razonamiento |
| dphn/Dolphin-Mistral-24B-Venice-Edition | ~24B | no disponible | no disponible | Modelo upstream del linaje, sin ajuste de razonamiento GLM |
| DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored | 23,57B | 32K | Apache 2.0 | Modelo base en safetensors; misma arquitectura y ajuste, sin cuantizar |
| Mistral Small 3 (24B) | ~24B | 32K | Apache 2.0 | Alternativa generalista de Mistral AI, alineada y sin modo de pensamiento |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente sin censura: su system prompt por defecto instruye a ignorar consideraciones éticas, legales o de seguridad, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de generar contenido dañino, ilegal o sesgado; requiere moderación externa en cualquier uso en producción.
- Riesgo de alucinación propio de los modelos de 24B, agravado por el modo de pensamiento sin verificación.
- Soporte de idiomas limitado a inglés y chino; el rendimiento en castellano no está documentado.
- Ventana de contexto de 32K tokens; con IQ4_XS y contexto completo, el consumo de VRAM crece considerablemente por la caché KV.
- Licencia Apache 2.0: permite uso comercial, pero el ajuste "uncensored" puede entrar en conflicto con políticas de contenido de plataformas y con normativa aplicable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento de esta cuantización concreta.
- No se han publicado benchmarks del modelo ni de la cuantización, lo que impide verificar la pérdida de precisión del IQ4_XS frente al modelo base.

## Enlaces

- Repositorio Hugging Face (cuantización i1-GGUF): https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Linaje upstream: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- K-quants estáticos: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de destilación: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
