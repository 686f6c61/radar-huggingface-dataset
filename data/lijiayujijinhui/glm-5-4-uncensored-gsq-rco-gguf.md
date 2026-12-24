# lijiayujijinhui/GLM-5.4-Uncensored-GSQ-RCO-GGUF

## Resumen

GLM-5.4 Uncensored GSQ-RCO GGUF es una cuantización experimental en formato GGUF del modelo GLM-5.4 de Z.ai (zai-org/GLM-5.4-BF16), publicada por el usuario lijiayujijinhui y atribuida en la model card a AtomicChat. Se trata de una variante "uncensored": la edición que reduce rechazos (refusal edit) está integrada directamente en los pesos, por lo que no requiere adaptadores LoRA adicionales. El modelo base es un transformer de tipo MoE (mixture of experts) con 743.377.032.194 parámetros totales según los metadatos del Hub.

La ficha de modelo indica dos builds: IQ1_M (185,00 GB en cinco ficheros GGUF) e IQ2_XXS (211,42 GB en seis ficheros), ambos con sumas SHA-256 publicadas. La arquitectura del modelo base incluye una innovación denominada GLM Loop: de los 78 bloques de pesos, 28 se ejecutan dos veces con entradas de caché KV separadas, lo que requiere una versión de llama.cpp con soporte específico (PR #35707).

Su relevancia ahora es limitada: el repositorio tiene 0 descargas y 0 likes, el soporte en llama.cpp y Atomic Chat está en desarrollo y el propio autor advierte de fallos de colocación de shards en GPU al recargar. Es interesante como referencia técnica de cuantización extrema de un MoE de gran tamaño, no como opción de despliegue estable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con mecanismo GLM Loop: 28 de 78 bloques se ejecutan dos veces con entradas KV separadas |
| Parámetros totales | 743.377.032.194 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; los ejemplos de inferencia usan `-c 4096` |
| Tipos de cuantización | IQ1_M (GGUF, 185,00 GB, 5 ficheros) e IQ2_XXS (GGUF, 211,42 GB, 6 ficheros); cuantización experimental GSQ-RCO con imatrix |
| Idiomas soportados | No disponible |
| Licencia | `other` / `glm-5.4` (enlace a la licencia del modelo base en el repo de zai-org/GLM-5.4-BF16) |
| Formato de pesos | GGUF (multipart; solo se carga el primer shard `00001-of-0000N`) |

## Arquitectura y entrenamiento

El modelo base, GLM-5.4 de Z.ai, es un transformer de tipo MoE. La cuantización conserva una peculiaridad arquitectónica llamada GLM Loop: de los 78 bloques de pesos, 28 se ejecutan dos veces con entradas de caché KV independientes, lo que incrementa el coste de memoria de la caché y exige un runtime que entienda este esquema. Según la model card, solo las builds de llama.cpp con soporte GLM Loop (PR #35707 del proyecto ggml-org) pueden cargar los pesos correctamente.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). En cuanto al proceso de cuantización, la model card indica que se trata de una cuantización experimental denominada GSQ-RCO, texto único, realizada por AtomicChat sobre GLM-5.4-BF16, con aplicación de imatrix, y que la edición de reducción de rechazos está aplicada a los pesos. Los adaptadores de cribado y ficheros de experimento del proceso de edición se publican por separado en el repositorio AtomicChat/GLM-5.4-Ablit.

## Capacidades

- Generación de texto conversacional en un solo turno o multiturno, con etiquetas de chat gestionadas mediante `--jinja` en llama-server.
- Modo "uncensored": reducción de rechazos integrada en los pesos, sin LoRA adicional.
- Soporte de tool calling: la model card menciona explícitamente el caso de uso de tool calls, aunque advierte de que requiere probarlo con contexto largo.
- Soporte potencial de contexto largo (la model card menciona "long contexts" como escenario de prueba), aunque no se publica la ventana máxima.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Visión o audio: no disponible (la cuantización es explícitamente text-only).
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Investigación en alineación y seguridad**: la variante integra una edición de reducción de rechazos en los pesos; resulta útil para estudiar cómo varía el comportamiento de un modelo después de la ablación o edición de pesos, comparando contra el build sin editar (AtomicChat/GLM-5.4-GSQ-RCO-GGUF).
- **Experimentación con cuantización de MoE a precisión extrema**: los builds IQ1_M (185 GB) e IQ2_XXS (211 GB) permiten estudiar la degradación de calidad de un modelo de ~743.000 millones de parámetros comprimido a 1-2 bits por peso, con comparación directa entre los dos niveles.
- **Evaluación de infraestructura de inferencia local**: la model card documenta pruebas en ocho A100 de 40 GB con pipeline-parallel y el problema de fallback de colocación de shards CUDA; el modelo sirve para validar runtimes con soporte GLM Loop (llama.cpp PR #35707).
- **Auditoría de reproducibilidad en cuantizaciones**: con SHA-256 para todos los shards y pruebas de igualdad de logits entre builds CPU (commit 24cc58d, ocho entradas cortas), es adecuado como caso de prueba para pipelines de verificación de GGUF multipart.
- **Relatos interactivos sin filtros**: la edición de rechazos permitiría generar ficción o contenido sensible dentro de un entorno controlado; la model card indica que IQ2_XXS elimina menos rechazos que IQ1_M.
- **Prototipado de chat con `--jinja`**: sirve para desarrollar clientes compatibles con plantillas Jinja y `endpoints_compatible`, usando `llama-server` como backend local antes de migrar a una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

La model card incluye únicamente una evaluación parcial de rechazos y una prueba de estabilidad de carga:

| Prueba | Resultado |
|---|---|
| IQ1_M frente a IQ2_XXS | IQ2_XXS elimina menos rechazos que IQ1_M |
| Reproducibilidad IQ2_XXS (15 prompts de validación) | Distribuciones idénticas del primer token de respuesta en cargas repetidas; build de un fichero y de seis ficheros iguales |
| Recarga de un shard (build editado) | El token superior cambia en 4 de 15 prompts; KL media top-50 = 0,156 |
| Recarga de un shard (build sin editar) | El token superior cambia en 1 de 15 prompts; KL media = 0,056 |
| Igualdad de logits IQ1_M (CPU, commit 24cc58d) | Logits idénticos en 8 entradas cortas |

## Requisitos de hardware

- **VRAM estimada**: el modelo no cabe completo en una sola GPU consumer. La model card menciona pruebas con ocho A100 de 40 GB (320 GB de memoria total), y ambas builds (185 GB y 211,42 GB) más caché KV y buffers de runtime superan ese tamaño.
- **GPU recomendadas**: 8 x NVIDIA A100 40 GB con pipeline-parallel, configuración efectivamente probada. No se han probado otras configuraciones.
- **Consumer GPU**: no cabe en ninguna GPU consumer actual por tamaño de pesos. La model card menciona como propuesta no documentada una configuración con GPU de 12 GB y 32 o 64 GB de RAM con offload NVMe, pero el texto queda cortado y no hay datos de rendimiento.
- **Despliegue**: `llama-server` de una build de llama.cpp con soporte GLM Loop (PR #35707; commit probado en GPU: 2f8813f). Ejemplo: `llama-server -m GLM-5.4-Uncensored-GSQ-RCO-IQ1_M-00001-of-00005.gguf -ngl 999 -c 4096 -np 1 --jinja`. Soporte en Atomic Chat en desarrollo.
- **Latencia y throughput**: no disponibles. La model card advierte de que `llama-server` a veces cambia de colocación de GPU al recargar cuando el buffer de cómputo CUDA no cabe en el intento de pipeline-parallel.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo con modelos de la misma categoría (MoE de ~700.000 millones de parámetros en GGUF). Alternativas relacionadas publicadas por el mismo autor:

| Modelo | Base | Cuantización | Tamaño | Diferencia clave |
|---|---|---|---|---|
| GLM-5.4-Uncensored-GSQ-RCO-GGUF (esta ficha) | GLM-5.4-BF16 | IQ1_M / IQ2_XXS | 185,00 / 211,42 GB | Edición de rechazos en los pesos |
| AtomicChat/GLM-5.4-GSQ-RCO-GGUF | GLM-5.4-BF16 | GSQ-RCO | No disponible | Sin edición de rechazos |
| AtomicChat/GLM-5.3-GGUF | GLM-5.3 | GGUF | No disponible | Versión anterior del modelo base |

## Limitaciones y advertencias

- **Sesgos y contenido**: el modelo base GLM-5.4 de Z.ai no tiene publiados datos de evaluación de sesgos en esta información. La edición "uncensored" reduce rechazos, lo que aumenta el riesgo de generar contenido dañino; úsese con políticas de contenido externas.
- **Alucinación**: no hay benchmarks que cuantifiquen la degradación; las cuantizaciones IQ1_M e IQ2_XXS son extremadamente agresivas y la model card no publica métricas de calidad.
- **Inestabilidad de carga**: en pruebas con ocho A100, el token superior de respuesta cambió en 4 de 15 prompts al recargar un shard del build editado. Dos cargas con la misma colocación dieron resultados idénticos; cargas con colocación distinta, no.
- **Fragmentación por carpeta**: los builds IQ1_M e IQ2_XXS tienen tamaños distintos y comparten nombres de fichero parciales; deben descargarse en directorios separados. Solo se carga `00001-of-0000N`, dejando el resto de shards en la misma carpeta.
- **Dependencia de runtime**: exige una build de llama.cpp con GLM Loop (PR #35707). El soporte en Atomic Chat está en desarrollo. No hay garantía de compatibilidad con otros runtimes (vLLM, TGI, Ollama, etc.).
- **Contexto**: no se publica la ventana máxima; los ejemplos usan 4096 tokens y la model card no confirma que contextos largos y tool calls funcionen en la práctica.
- **Licencia**: licencia `other` con nombre `glm-5.4`, enlazada al fichero LICENSE del repositorio de zai-org/GLM-5.4-BF16. No se describen en esta información las restricciones de uso comercial; es necesario consultar el texto de la licencia antes de cualquier despliegue productivo.
- **Idiomas**: no disponibles; el rendimiento multilingüe no está documentado.
- **Procedencia**: el repositorio de esta ficha (lijiayujijinhui) tiene 0 descargas y 0 likes; la model card original pertenece a AtomicChat. No hay verificación independiente de los pesos publicados aquí.

## Enlaces

- Repositorio de la ficha: https://huggingface.co/lijiayujijinhui/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Repositorio BF16 de referencia y licencia: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/cc29741e07738f2658a64edb0279031cff54cac4/LICENSE
- Repositorio original de AtomicChat: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF/tree/main
- Build sin editar: https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF
- Adaptadores y ficheros de experimento: https://huggingface.co/AtomicChat/GLM-5.4-Ablit
- GLM-5.3 GGUFs (autor original): https://huggingface.co/AtomicChat/GLM-5.3-GGUF
- Web de AtomicChat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de AtomicChat: https://x.com/atomic_chat_hq
- llama.cpp PR con soporte GLM Loop: https://github.com/ggml-org/llama.cpp/pull/35707
- Commit de llama.cpp probado en GPU: https://github.com/AtomicBot-ai/llama.cpp/commit/2f8813fff5d54c2c8fbf736daddb16d0b0650890
- Commit de llama.cpp probado en CPU: https://github.com/AtomicBot-ai/llama.cpp/commit/24cc58d7fc4d439bc5a736f8c1813ef7aefece57
- API "Uncensored" mencionada en la model card: https://aimlapi.com/uncensored-ai
