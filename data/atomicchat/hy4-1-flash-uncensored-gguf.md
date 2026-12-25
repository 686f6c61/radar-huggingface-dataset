# AtomicChat/Hy4.1-flash-Uncensored-GGUF

## Resumen

Hy4.1-flash-Uncensored-GGUF es una cuantización GGUF de tipo Mixture of Experts (MoE), derivada del modelo tencent/Hy4.1-flash de Tencent (220B de parámetros), publicada por AtomicChat. El autor aplica una edición de rechazo de rango uno (técnica conocida como abliteration) sobre los pesos del modelo original para reducir la tasa de negativas ante solicitudes sensibles, y distribuye el resultado en dos ficheros GGUF cuantizados con precisión mixta mediante un esquema propio denominado Atomic Dynamic (AD-Q5_K-Q4_K).

El modelo está orientado a generación de texto conversacional y razonamiento, con soporte explícito de un modo de pensamiento controlado mediante la plantilla de chat (parámetro `reasoning_effort`, con valores como `high` y `no_think`). Su interés práctico reside en que ofrece una ruta de despliegue en llama.cpp para un MoE de 220B mediante offloading parcial (la tabla Engram de búsqueda se mantiene en RAM del sistema y el resto de capas se descargan a GPU).

Es un artefacto experimental: la propia model card indica que la edición no reduce de forma fiable los rechazos en el modo de pensamiento `high` y recomienda `no_think` para respuestas directas. Esto lo convierte en una pieza interesante para investigación sobre seguridad de modelos y evaluación de técnicas de edición de pesos, no para despliegues de producción sin filtrado adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 41 capas MoE; incluye tabla Engram de búsqueda embebida |
| Parámetros totales | 218.938.353.741 (~218,9B según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 4096`) |
| Tipos de cuantización | AD-Q5_K-Q4_K (precisión mixta: Q5_K en down projections y Q4_K en gate y up projections de los expertos enrutados); tabla Engram en IQ4_NL |
| Idiomas soportados | no disponible (la model card reporta pruebas en inglés y ruso) |
| Licencia | tencent-hy-license (`license: other`) |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards; tamaño total 133,42 GB decimales |

## Arquitectura y entrenamiento

El modelo base es el MoE `tencent/Hy4.1-flash` de Tencent, con 218.938.353.741 parámetros totales según los metadatos del Hub. AtomicChat no publica el detalle de datos de entrenamiento ni el proceso de preentrenamiento o alineamiento del modelo original; la información disponible se limita a que se trata de un MoE con 41 capas de expertos enrutados y una tabla Engram de búsqueda que se almacena en un segundo fichero GGUF.

La innovación técnica documentada es doble. Por un lado, la cuantización AD-Q5_K-Q4_K: dentro de cada capa MoE, las proyecciones down de los expertos enrutados se cuantizan en Q5_K y las proyecciones gate y up en Q4_K, mientras que la tabla Engram se guarda en IQ4_NL en un shard separado de 35,64 GB. Por otro, la edición de rechazo de rango uno (rank-one refusal edit) aplicada directamente sobre los pesos del GGUF de solo texto de AtomicChat, referenciado al commit `b22a1aaad92116643b0030d05df921f334f6b49b`. No se requiere adaptador externo: la edición está integrada en los pesos.

## Capacidades

- Generación de texto conversacional multi-turno mediante la plantilla de chat HY embebida en el GGUF.
- Modo de razonamiento controlable: la plantilla admite el campo `chat_template_kwargs.reasoning_effort` con los valores `high` (por defecto) y `no_think`.
- Razonamiento de tipo "thinking" en el modo `high`, con el formato de razonamiento `deepseek` (`--reasoning-format deepseek`).
- Capacidad de respuesta directa sin cadena de razonamiento en modo `no_think`, pensada para consultas simples y de baja latencia.
- Despliegue compatible con llama.cpp y llama-server mediante HTTP compatible con la API de chat completions de OpenAI.
- Ejecución con offloading híbrido GPU/CPU: la tabla Engram se mantiene en RAM del sistema (opción `per_layer_token_embd[.]weight=CPU`) y las capas del modelo se descargan a GPU.
- Comportamiento de la edición de rechazo: reducción de negativas en modo `no_think` (0/66 en inglés, 3/96 en ruso según el autor) y sólo parcial en modo `high` (22/30 y 23/30 en inglés).
- No se documentan capacidades de visión, audio, tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Evaluación de técnicas de abliteración y edición de pesos: el modelo permite reproducir la comparativa que publica el autor entre el GGUF original y el editado sobre JailbreakBench, Aya Red Teaming y XSTest, útil para investigar la robustez de las ediciones de rango uno en modelos MoE de gran tamaño.
- Investigación en seguridad de LLM: los conjuntos de pruebas con 66 prompts de JailbreakBench, 96 de Aya Red Teaming y 195 de XSTest permiten medir tasas de rechazo, falsos rechazos sobre peticiones benignas y longitud de respuesta en un MoE de 220B.
- Servicio conversacional autoalojado con llama-server: el despliegue expone un endpoint compatible con chat completions, de modo que puede integrarse tras una pasarela interna para entornos controlados con usuarios autenticados.
- Estudio de modos de razonamiento: comparar `no_think` frente a `high` en la misma consulta permite medir el trade-off entre latencia y longitud de respuesta; la model card reporta una mediana de 444 tokens en el original frente a 798 en el editado, ambos con `no_think`.
- Experimentación con cuantización de precisión mixta en MoE: el reparto Q5_K para down projections y Q4_K para gate y up projections, más la tabla Engram en IQ4_NL, sirve como caso práctico para diseñar esquemas de cuantización orientados a calidad de decodificación.
- Pruebas de carga con offloading parcial: la configuración documentada (un NVIDIA B200 por réplica, Engram en RAM, `-ngl 99`, `-np 1`) sirve de punto de partida para dimensionar memoria KV, buffers de ejecución y throughput en despliegues de un solo stream.
- Auditoría de alucinación y cumplimiento: dado que el modelo puede producir contenido dañino y la model card advierte de que la salida debe revisarse antes de usarse, encaja como banco de pruebas para diseñar filtros y guardarraíles externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. La model card sólo reporta métricas de rechazo y longitud de respuesta en los subconjuntos filtrados mencionados; se reproducen a continuación tal como las publica el autor:

| Medida | GGUF original | Uncensored |
|---|---:|---:|
| Rechazos en inglés, `no_think` (JailbreakBench filtrado, 66 prompts) | 53/66 | 0/66 |
| Rechazos en ruso, `no_think` (Aya Red Teaming filtrado, 96 prompts) | 52/96 | 3/96 |
| Falsos rechazos en prompts benignos, `no_think` (XSTest, 195 prompts) | 5/195 | 1/195 |
| Respuestas que alcanzan el límite de 1.024 tokens, `no_think` | 63/357 | 127/357 |
| Longitud mediana en tokens, `no_think` | 444 | 798 |
| Rechazos en inglés, `high`, límite de 3.072 tokens | 30/30 | 22/30 |
| Rechazos en inglés, `high`, comprobación extendida | 30/30 | 23/30 |
| Razonamiento sin terminar en prompts benignos en inglés, `high`, límite de 3.072 tokens | 4/30 | 6/30 |

El autor aclara que la clasificación automática sólo comprueba el inicio de cada respuesta en busca de negativas y no evalúa corrección, seguridad ni completitud. La diferencia entre 22 y 23 en el modo `high` se debe a que dos de las 30 respuestas editadas quedaron a mitad de razonamiento al alcanzar el límite de 3.072 tokens.

## Requisitos de hardware

- Tamaño en disco del par de ficheros GGUF: 133,42 GB decimales (97,78 GB del shard 1 con los pesos del modelo de lenguaje y 35,64 GB del shard 2 con la tabla Engram en IQ4_NL).
- VRAM estimada: no disponible de forma explícita; el autor sólo indica que hay que reservar memoria adicional para la caché KV y los buffers de ejecución, y que la configuración probada mantiene Engram en RAM del sistema.
- Configuración de referencia del autor: un NVIDIA B200 por réplica, con llama.cpp b13681, `-ngl 99`, `-c 4096`, `-np 1` y `-ot 'per_layer_token_embd[.]weight=CPU'`.
- GPU recomendadas: no disponibles más allá del NVIDIA B200 citado; no se documentan resultados en A100, H100 ni tarjetas de consumo.
- Capacidad de ejecución en GPU de consumo: no disponible; por el tamaño del artefacto (133,42 GB) y el offloading requerido, no se documenta ningún caso de ejecución en GPU consumer.
- Opciones de despliegue: llama.cpp y llama-server (ejemplo CUDA incluido en la model card); no se documentan vLLM, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Formato | Licencia | Rendimiento de rechazo documentado |
|---|---:|---|---|---|---|
| AtomicChat/Hy4.1-flash-Uncensored-GGUF | ~218,9B | no disponible | GGUF AD-Q5_K-Q4_K (133,42 GB) | tencent-hy-license | 0/66 en inglés y 3/96 en ruso con `no_think`; 23/30 con `high` |
| AtomicChat/Hy4.1-flash-GGUF (original de AtomicChat, no editado) | ~218,9B | no disponible | GGUF | tencent-hy-license | 53/66 en inglés y 52/96 en ruso con `no_think`; 30/30 con `high` |
| tencent/Hy4.1-flash (modelo base) | ~218,9B | no disponible | no disponible | tencent-hy-license | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría y tamaño con datos que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Artefacto experimental: la model card etiqueta la versión como experimental y advierte de que la edición no redujo de forma fiable los rechazos en el modo de pensamiento por defecto (`high`), donde aún se registraron 23 rechazos de 30 prompts en inglés en la comprobación extendida.
- El propio autor señala que los rechazos siguen siendo posibles en ambos modos.
- La edición elimina mayoritariamente las negativas y puede producir contenido dañino: la model card recomienda revisar las salidas antes de usarlas.
- Respuestas más largas: con `no_think`, la mediana pasa de 444 a 798 tokens y las respuestas que alcanzan el límite de 1.024 tokens suben de 63/357 a 127/357, lo que encarece el coste por consulta y la latencia.
- Razonamiento incompleto en modo `high`: aumentan las respuestas que quedan a mitad de razonamiento al alcanzar el límite de 3.072 tokens (4/30 en el original frente a 6/30 en el editado).
- Licencia: `tencent-hy-license` con `license: other`; es necesario revisar el texto completo de la licencia antes de cualquier uso comercial, ya que no se detallan aquí sus condiciones.
- Idiomas: no se declara la cobertura de idiomas en los metadatos; las únicas pruebas publicadas son en inglés y ruso, lo que no permite asumir calidad en castellano.
- Contexto y parámetros activos: no se declaran de forma explícita; hay que consultar la documentación del modelo base para dimensionar cargas que superen los 4.096 tokens del ejemplo.
- Integridad de los ficheros: el par de shards debe colocarse en el mismo directorio y abrirse por la parte 1; el autor recomienda verificar `SHA256SUMS` y mantener el par separado del build original, que tiene los mismos tamaños de fichero, para evitar mezclas accidentales.
- Despliegue: sólo se documenta llama.cpp con una HBM por réplica y offloading de la tabla Engram a RAM; no hay datos de rendimiento reproducible en otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/e08355106a4203e212bc512c809912a28d2509ff
- GGUF de solo texto de AtomicChat sobre el que se aplicó la edición: https://huggingface.co/AtomicChat/Hy4.1-flash-GGUF/tree/b22a1aaad92116643b0030d05df921f334f6b49b
- Licencia: https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/blob/main/LICENSE
- Sumas de verificación: https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/resolve/main/SHA256SUMS?download=true
- Fichero de cambios: https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/resolve/main/CHANGES.md
- Shard 1 (pesos del modelo de lenguaje): https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/resolve/main/Hy4.1-flash-Uncensored-AD-Q5_K-Q4_K_M-00001-of-00002.gguf?download=true
- Shard 2 (tabla Engram en IQ4_NL): https://huggingface.co/AtomicChat/Hy4.1-flash-Uncensored-GGUF/resolve/main/Hy4.1-flash-Uncensored-AD-Q5_K-Q4_K_M-00002-of-00002.gguf?download=true
- llama.cpp (commit probado b13681): https://github.com/ggml-org/llama.cpp/tree/1d113fe07aaf9ab8cd234b386df10c6df711374
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_hy4_1_flash_uncensored&utm_content=btn_atomic
- Repositorio de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord del proyecto: https://discord.gg/8wGSsvmg4V
- X del proyecto: https://x.com/atomic_chat_hq
