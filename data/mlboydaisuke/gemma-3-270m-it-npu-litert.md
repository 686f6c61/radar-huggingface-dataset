# mlboydaisuke/gemma-3-270m-it-NPU-LiteRT

## Resumen

`gemma-3-270m-it-NPU-LiteRT` es una conversión comunitaria del modelo `google/gemma-3-270m-it` de Google a LiteRT-LM orientada a acelerar la inferencia en las NPU Hexagon de Qualcomm. El autor, `mlboydaisuke`, emplea el exportador experimental `npu_export` de litert-torch para generar un paquete `.litertlm` con cuantización de rango estático (SRQ) que el dispositivo compila en tiempo de carga (JIT) para su propia NPU HTP.

El interés de esta ficha radica en que se trata de un artefacto de despliegue en producción móvil, no de un modelo de nueva generación: mantiene el modelo base de 270 millones de parámetros, pero lo empaqueta para que el transformer se ejecute íntegramente sobre la NPU Hexagon de un Snapdragon, con resultados medidos en un Galaxy S26 (SM8850). Los datos disponibles indican 191,4 tokens/s de decodificación en la versión recomendada, aunque con un coste notable: cada carga del modelo exige entre 17,5 y 18,0 segundos de compilación en el dispositivo.

La ficha es relevante ahora porque muestra el estado de la ruta NPU en Android para LLM pequeños, sus trampas de configuración (fallback silencioso a CPU) y las limitaciones cuantitativas del proceso, como la ventana de caché KV de 896 tokens impuesta por anomalías del compilador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 3 270m-it); ejecución del transformer en NPU Hexagon (HTP) y grafos auxiliares de RoPE, máscara, actualización de caché y embedder en CPU |
| Parametros totales | 270 M (según el modelo base `google/gemma-3-270m-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 896 tokens de caché KV por diseño (no 1024) |
| Tipos de cuantizacion | SRQ (static-range-quantized); posición RoPE cuantizada a int16 con escala 1/32 |
| Idiomas soportados | No disponible |
| Licencia | Gemma (licencia del modelo base) |
| Formato de pesos | `.litertlm` (LiteRT-LM), sin contexto QNN precompilado; compilación JIT en el dispositivo |

## Arquitectura y entrenamiento

El modelo base `google/gemma-3-270m-it` es un transformer pequeño y de propósito general, propiedad de Google; el repositorio no añade entrenamiento ni ajuste fino, sino que documenta una conversión y cuantización. El paquete resultante contiene el transformer, el embedder, el tokenizador y los metadatos con la plantilla de chat. La versión recomendada (`gemma-3-270m-it_npu-srq_c896_rope1024.litertlm`) modifica solo 11 escalas int16 en los dos grafos de RoPE respecto a la anterior (`gemma-3-270m-it_npu-srq_c896.litertlm`), lo que amplía el rango de posición hasta 1.023,97 (32.767 / 32) y evita que las posiciones más allá de la 383 (prefill) o la 359 (decode) heredasen la rotación de la última posición.

El particionado de operaciones medido en SM8850 es 888/888 en prefill y 869/869 en decode hacia HTP, es decir, el transformer se ejecuta íntegramente en la NPU; los grafos auxiliares quedan en CPU porque el plugin de compilador no los admite. La conversión se hizo con `npu_export` de litert-torch y se verificó con LiteRT-LM 0.19.1. No se dispone de datos de composición del dataset, número de tokens de entrenamiento ni fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés y otras lenguas según el modelo base, con plantilla de chat incluida en los metadatos del paquete.
- Conversación multirronda dentro de una ventana efectiva de 896 tokens de caché KV.
- Respuesta a preguntas factuales breves (comprobado con "What is the capital of France?" en el dispositivo objetivo).
- Razonamiento aritmético básico: se documenta una comprobación con 40 preguntas de GSM8K de 388–475 tokens de prompt, donde la versión recomendada sigue más lejos que la fp32 en 24 casos y menos en 4 (12 iguales, p = 0,00018).
- Soporte de tool calling, agentes, visión, audio y modo de razonamiento extendido con etiquetas think: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponibles.

## Casos de uso

- Asistente de texto embebido en una app Android: el paquete permite generar respuestas cortas y coherentes con la NPU del terminal, sin depender de red, siempre que la conversación no supere los 896 tokens de caché.
- Clasificación y enrutado de entrada en el propio dispositivo: consultas cortas de usuario, etiquetado de intención o resumen de una o dos frases aprovechando el bajo tamaño de 270 M parámetros y la decodificación a 191,4 tokens/s en SM8850.
- Completado de plantillas y mensajes predefinidos en aplicaciones de productividad: generación de borradores o respuestas sugeridas de longitud moderada donde la latencia por token pesa más que la profundidad de razonamiento.
- Segunda pasada de verificación en pipelines locales: dado que el modelo fp32 de referencia y el cuantizado se compararon con test de signos sobre GSM8K, el paquete puede usarse para comprobar consistencia de respuestas en un flujo offline en dispositivo.
- Prototipado de despliegues NPU en Android: sirve como referencia reproducible para validar el plugin de compilador, el dispatch de librerías y la bandera `--litert_compiler_lib_dir` antes de portar modelos mayores.
- Investigación sobre cuantización de rango estático en HTP: los cambios documentados entre las dos versiones del archivo (escalas de RoPE, sha256, resultados de GSM8K) permiten estudiar el efecto de la cuantización de posiciones sobre la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en formato de tabla comparativa. Los únicos datos cuantitativos son los siguientes:

| Medición | Valor | Entorno |
|---|---|---|
| Decodificación (versión recomendada) | 191,4 tokens/s | Galaxy S26 (SM8850), LiteRT-LM 0.19.1, NPU, 2026-11-07 |
| Decodificación (versión anterior) | 191,3 tokens/s | Mismo entorno |
| Decodificación con flag de compilador ausente | 2,50 tokens/s (CLI) / 2,37 tokens/s (app) | LiteRT-LM 0.20.1, 256 tokens de prefill y 128 decodificados |
| Decodificación con `--litert_compiler_lib_dir` | 44,26 tokens/s | LiteRT-LM 0.20.1, CLI, misma carga |
| Compilación en dispositivo por carga | 17,5–18,0 s (wall clock) | SM8850, LiteRT-LM 0.19.1 CLI |
| Coincidencia con fp32 en GSM8K (40 preguntas) | 24 mejor, 4 peor, 12 iguales (p = 0,00018) | Versión recomendada frente a la anterior |
| Comprobación de 45 prompts | 27/45 en ambas versiones | Mismo entorno |

## Requisitos de hardware

- El paquete está orientado a SoC con NPU Hexagon de Qualcomm; verificado en Snapdragon SM8850 (Hexagon v81) con QAIRT 2.47 y LiteRT-LM 0.19.1. Otros SoC y versiones de runtime están sin probar, salvo la ejecución de la versión recomendada con LiteRT-LM 0.20.1 en la sección de ejecución del repositorio.
- Tamaño del repositorio: 0,9 GB; el archivo `.litertlm` ocupa 456.853.286 bytes.
- La app debe incluir diez librerías de runtime de Qualcomm y LiteRT en el APK, y configurar dos opciones de entorno.
- En LiteRT-LM 0.20.0 y 0.20.1, sin metadatos en el paquete, las funciones NPU escritas a mano quedan desactivadas por defecto; es necesario pasar `--use_hw_ple_for_npu=true`, `--use_hw_masking_for_npu=true`, `--use_hw_cache_update_for_npu=true` y `--enable_neon_for_npu_greedy_sampling=true`, más `--litert_compiler_lib_dir` en 0.20.1. La biblioteca Kotlin de esa versión no expone la carpeta del plugin de compilador.
- Si no se aplica correctamente la configuración, se produce un fallback silencioso a CPU que degrada la decodificación de 44,26 a 2,50 tokens/s sin mostrar error.
- Opciones de despliegue documentadas: `litert_lm_advanced_main` desde la CLI y la biblioteca Kotlin de LiteRT-LM. VRAM, GPU de escritorio (A100, H100, RTX 4090) y compatibilidad con vLLM, llama.cpp, Ollama o TGI no están cubiertas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| `mlboydaisuke/gemma-3-270m-it-NPU-LiteRT` | 270 M | 896 tokens de caché KV | Gemma | `.litertlm` (SRQ, JIT en dispositivo) | 191,4 tokens/s en NPU SM8850 |
| `google/gemma-3-270m-it` | 270 M | No disponible en la información | Gemma | Safetensors y otros formatos estándar | Modelo base de referencia en fp32/integers |
| `gemma-3-270m-it_npu-srq_c896.litertlm` (versión anterior en el historial del repositorio) | 270 M | 896 tokens | Gemma | `.litertlm` | RoPE limitada a la posición final; 5 respuestas vacías en las 40 preguntas de GSM8K complicadas |

No se han encontrado en la información proporcionada otros modelos de la misma categoría (LLM pequeño para NPU Qualcomm) con los que comparar.

## Limitaciones y advertencias

- Ventana efectiva de 896 tokens: el paquete no admite ventanas de 1024 porque, en SM8850, concat de la máscara de prefill por encima de 1 MiB provoca que la HTP aplique la máscara a filas incorrectas y la calidad se derrumbe (incidencia litert-torch #1184, reportada).
- Coste de arranque: cada creación del motor compila el modelo en el dispositivo, 17,5–18,0 s en SM8850; ocurre en cada inicio de proceso, no por prompt.
- Riesgo de fallback silencioso a CPU: sin las banderas o sin `--litert_compiler_lib_dir`, la ejecución parece correcta pero la decodificación cae a 2,50 tokens/s. En la app de prueba con el plugin entre las librerías nativas, la compilación para NPU tampoco se produjo.
- Cuantización de RoPE: la posición se cuantiza a int16 con escala 1/32, de modo que los ángulos se redondean a pasos de 1/32 rad. La versión recomendada corrige el rango pero mantiene el redondeo.
- Salidas vacías: la versión anterior devolvía respuesta vacía en 5 de las 40 preguntas de GSM8K complicadas; la versión recomendada no lo hace.
- Alucinaciones y sesgos: no se documentan en la información disponible, pero el modelo base es de 270 M parámetros, por lo que la fiabilidad factual será limitada.
- Licencia Gemma: no se detallan en la información proporcionada las restricciones concretas de uso comercial; deben consultarse los términos de la licencia del modelo base.
- Idiomas: no hay lista de idiomas soportados en el repositorio; las pruebas documentadas están en inglés.
- Cobertura de hardware: solo verificado en Snapdragon SM8850 con QAIRT 2.47 y LiteRT-LM 0.19.1 (y 0.20.1 en la ejecución de la versión recomendada); otros SoC no se han probado.
- Sin tool calling, agentes, visión ni audio documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/gemma-3-270m-it-NPU-LiteRT
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Receta de despliegue en NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Sección de exportación de paquetes NPU SRQ (receta §4): https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md#4-exporting-an-npu-srq-llm-bundle-yourself
- Historial del repositorio (versión anterior del archivo): https://huggingface.co/mlboydaisuke/gemma-3-270m-it-NPU-LiteRT/tree/a6e8847d7cb678b9f7419361c12289e07a1a400a
- Notas de versión de LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Código de la biblioteca Kotlin de LiteRT-LM v0.20.1: https://github.com/google-ai-edge/LiteRT-LM/blob/v0.20.1/kotlin/java/com/google/ai/edge/litertlm/jni/litertlm.cc#L765-L798
- Incidencia sobre la máscara de prefill en HTP: https://github.com/google-ai-edge/litert-torch/issues/1184
