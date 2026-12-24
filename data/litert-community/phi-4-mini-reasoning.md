# litert-community/Phi-4-mini-reasoning

## Resumen

Phi-4-mini-reasoning en formato LiteRT-LM es la conversión del modelo denso de 3.8B parámetros de Microsoft, especializado en razonamiento matemático, al runtime on-device de Google (LiteRT, anteriormente TensorFlow Lite). El modelo original resuelve problemas mediante cadena de pensamiento (etiquetas think) antes de emitir la respuesta final, y esta versión lo empaqueta en un único fichero `.litertlm` con pesos cuantizados a int4 (bloque 32) de unos 2.6 GiB, pensado para ejecutarse en móviles, ordenadores de sobremesa con GPU integrada y navegadores vía WebGPU.

La relevancia de esta conversión radica en que permite ejecutar un modelo de razonamiento de casi 4B parámetros completamente en dispositivo, sin conexión a la nube, con una ventana de contexto de 4096 tokens y aceleración por GPU en Android (Galaxy S26) y Apple Silicon (Mac Studio M4 Max). El autor documenta además dos problemas conocidos del fichero `model.litertlm` (truncado del tokenizador a 1024 tokens por mensaje y copia errónea de números largos en prompts de más de ~2048 tokens en GPU) y publica un fichero corregido, `model_long_prompt_fix.litertlm`, con los mismos pesos y plantilla de chat.

La ficha corresponde a la conversión de `litert-community`, no al modelo base de Microsoft; las métricas de calidad de razonamiento subyacentes son las del Phi-4-mini-reasoning original, mientras que las métricas de velocidad y delegación de operadores son propias de esta build LiteRT-LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (implementado como `Phi3ForCausalLM`, 32 capas) |
| Parametros totales | 3.8B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 (KV cache) |
| Tipos de cuantizacion | int4 simetrico bloque 32 con OCTAV (clipping optimo); embeddings INT8 en seccion externalizada; activaciones fp16 por defecto o fp32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (`model.litertlm` y `model_long_prompt_fix.litertlm`, ~2.6 GiB cada uno) |

## Arquitectura y entrenamiento

La conversión parte de `microsoft/Phi-4-mini-reasoning`, un transformer denso de 3.8B parámetros y 32 capas. El modelo genera una cadena de razonamiento delimitada por etiquetas think antes de producir la respuesta final, un patrón habitual en modelos de razonamiento matemático. La cuantización aplicada por `litert-community` es int4 simétrico por bloques de 32 pesos con OCTAV (optimal clipping), con embeddings en INT8 almacenados en una sección externalizada y cómputo entero, lo que reduce el fichero a unos 2.6 GiB.

El grafo de inferencia emplea composites específicos del runtime LiteRT-LM: las escrituras de KV cache (antes dos `DYNAMIC_UPDATE_SLICE` por capa) se fusionan en una operación `odml.cache_update` de tipo `STABLEHLO_COMPOSITE`, y los productos de atención `BATCH_MATMUL(adjY)` se sustituyen por `odml.runtime_bmm`. Se añade una entrada de firma `param_tensor` INT32[1,1,1,7] que el runtime rellena con inicio y fin. La máscara de atención se aplica como `ADD` sobre una vista `[bk, g, T, C]` de los logits con máscara FLOAT32 difundida. El fichero `model_long_prompt_fix.litertlm` corrige el límite de 1024 tokens del tokenizador por mensaje que provoca truncados silenciosos y respuestas incorrectas en prompts largos.

No se proporciona información sobre el dataset de entrenamiento del modelo base, número de tokens, composición ni si se usaron técnicas de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático mediante cadena de pensamiento con etiquetas think.
- Resolución de problemas escolares de matemáticas y problemas numéricos de varios pasos.
- Copia fiable de números largos (hasta 48 dígitos medidos) en prompts de 2300 a 3700 tokens con el fichero `model_long_prompt_fix.litertlm`.
- Inferencia on-device en Android (GPU y CPU), Apple Silicon (GPU y CPU) y navegador vía WebGPU.
- Soporte de prompts multi-turno en formato de chat, con límite de contexto de 4096 tokens.
- Capacidad multilingüe no disponible según la información del repositorio.
- No se documenta soporte de tool calling, function calling, visión ni audio.

## Casos de uso

- Tutor de matemáticas en dispositivo: aplicación móvil Android que resuelve problemas escolares paso a paso con cadena de razonamiento, sin enviar datos a la nube. Adecuado por su tamaño de 2.6 GiB y la aceleración GPU en Galaxy S26 (decode 13.1 tok/s, prefill 321 tok/s).
- Asistente educativo offline en tablets o portátiles sin conexión: ejecución en CPU (decode 7.0 tok/s en Galaxy S26) o GPU de escritorio, con la ventana de 4096 tokens para mantener el historial de una sesión de ejercicios.
- Verificación de cálculos en pipelines de datos: uso del modelo como comprobador local para validar operaciones numéricas o copiar cadenas de dígitos en procesos ETL que no pueden salir del dispositivo, aprovechando la fiabilidad medida en copia de números de 48 dígitos.
- Chat web integrado en navegador: la demo de LiteRT-LM Web chat carga `model.litertlm` (2.78 GB) y lo ejecuta con WebGPU, útil para demos interactivas de razonamiento matemático sin backend.
- Prototipado de agentes de razonamiento en edge: desarrolladores que necesitan experimentar con modelos de chain-of-thought antes de moverlos a producción, usando Mac Studio M4 Max (decode 114.9 tok/s, prefill 1254 tok/s, TTFT 213 ms).
- Evaluación de cuantización int4 en modelos de razonamiento: comparación de precisión (GSM8K 28/30 en 30 preguntas con el fichero nuevo) frente al modelo en fp16 para decidir si la cuantización bloque 32 es aceptable en una aplicación concreta.
- Aplicaciones educativas en Raspberry Pi 5 o dispositivos ARM de bajo consumo, aunque las métricas de velocidad para esos dispositivos no están publicadas en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del modelo base en la información disponible. Los datos de rendimiento propios de la conversión son los siguientes:

| Medición | Resultado |
|---|---|
| GSM8K, 30 preguntas (max tokens 2048, greedy), Mac Studio M4 Max GPU, fichero nuevo | 28/30 |
| 8 preguntas (fp16 activations), fichero anterior vs nuevo | 8/8 en ambos |
| 16 preguntas escolares de matemáticas, mensaje de ~1900 tokens, Mac Studio M5 Max, `model_long_prompt_fix` | 14/16 al final, 11/16 al inicio; `model.litertlm` 0/32 |
| Copia de número de 48 dígitos, prompts 2300-3700 tokens, `model_long_prompt_fix` | 8/9 (el noveno con tres dígitos extra) |
| Copia de número de 48 dígitos, `model.litertlm` sin límite de 1024 tokens | 0/9 |
| 3 preguntas de matemáticas, CPU Linux x86-64, mensaje ~1900 tokens, `model_long_prompt_fix` | 3/3 |

Rendimiento en dispositivo (medido el 2026-10-05 sobre `model.litertlm`):

| Dispositivo | Modo | Decode | Prefill | TTFT | Operadores delegados |
|---|---|---|---|---|---|
| Galaxy S26 | GPU | 13.1 tok/s | 321 tok/s | 3.26 s | 1706/1706 |
| Galaxy S26 | CPU | 7.0 tok/s | 52 tok/s | 20.82 s | No disponible |
| Mac Studio M4 Max | GPU | 114.9 tok/s | 1254 tok/s | 213 ms | 1706/1706 |
| Mac Studio M4 Max (fichero nuevo) | GPU, prefill 256 tokens | No disponible | 1254 tok/s | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: ~2.6 GiB de memoria para los pesos int4 bloque 32; con KV cache de 4096 tokens y activaciones fp16, el consumo total estimado se sitúa en el rango de 3-4 GiB, aunque el autor no publica la cifra exacta.
- GPU recomendadas: Apple Silicon (M4 Max, M5 Max medidos), Android con GPU compatible con delegación completa (Galaxy S26 medido) y WebGPU en navegador.
- Cabe en GPU de consumo: sí, en GPUs integradas de Apple Silicon y GPUs móviles de gama alta; también en CPU x86-64 Linux (3/3 preguntas correctas en pruebas del autor).
- Opciones de despliegue: runtime LiteRT-LM (0.17.1, 0.21.0 y prebuilt-adac974b medidos), LiteRT (Android `com.google.ai.edge.litert:litert`), conversión desde PyTorch con `litert-torch` (`--apply_gpu_composites`), y demo web con WebGPU.
- Latencia y throughput: ver tabla de benchmarks; en Mac Studio M4 Max GPU, TTFT de 213 ms y 114.9 tok/s de decode; en Galaxy S26 GPU, TTFT de 3.26 s y 13.1 tok/s de decode. En Raspberry Pi 5, Pixel 8a e iPhone 17 Pro hay filas de velocidad mencionadas pero no incluidas en el texto disponible.
- No se han medido velocidades en teléfono para el fichero `model_long_prompt_fix.litertlm` ni en Raspberry Pi 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Phi-4-mini-reasoning (este) | 3.8B denso | 4096 | `.litertlm` int4 bloque 32 | MIT | Hugging Face, LiteRT-LM, demo web |
| microsoft/Phi-4-mini-reasoning | 3.8B denso | No disponible en esta ficha | PyTorch/safetensors (modelo base) | MIT | Hugging Face |
| Otros modelos de razonamiento de ~3-4B (p. ej. Qwen2.5-3B, Llama-3.2-3B) | 3-4B | No disponible | safetensors, GGUF | Variable | Hugging Face |

La única comparativa directa documentada es entre `model.litertlm` y `model_long_prompt_fix.litertlm` del mismo repositorio, con los mismos pesos y plantilla, donde el fichero corregido obtiene 14/16 y 11/16 frente a 0/32 del original en el test de mensajes largos.

## Limitaciones y advertencias

- El fichero `model.litertlm` tiene dos problemas conocidos: el tokenizador conserva solo los primeros 1024 tokens de cada mensaje y descarta el resto (incluida la marca de fin) sin error, lo que produce respuestas incorrectas en CPU y GPU; además, en GPU con ajustes por defecto puede copiar números largos erróneamente cuando el prompt supera ~2048 tokens.
- El fichero `model_long_prompt_fix.litertlm` corrige ambos problemas, pero no se ha probado en teléfonos ni se han medido sus velocidades.
- La ventana de contexto de 4096 tokens limita el historial de conversación y los prompts extensos.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinación en problemas matemáticos fuera del dominio de entrenamiento o en prompts muy largos; las pruebas del autor muestran fallos ocasionales incluso con el fichero corregido.
- Licencia MIT, sin restricciones comerciales conocidas, pero el modelo base es de Microsoft y se recomienda revisar los términos del repositorio original.
- El modelo es de razonamiento matemático; su uso como asistente general de conversación no está validado en la información disponible.
- No se documenta soporte de tool calling, agentes ni visión, por lo que no es adecuado para flujos que requieran esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Phi-4-mini-reasoning
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Phi-4-mini-reasoning
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de rendimiento en edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/phi4-mini-reasoning/CARD.md
- Benchmark Apple Silicon/Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
