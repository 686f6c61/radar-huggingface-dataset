# litert-community/Qwen3-1.7B

## Resumen

Qwen3-1.7B en formato LiteRT-LM es una conversión del modelo Qwen3-1.7B de Alibaba Qwen, empaquetada por la comunidad litert-community para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google AI Edge. El modelo original es un transformer denso de 1.700 millones de parámetros con modo de razonamiento (thinking) y soporte de tool calling; esta versión lo traduce a un artefacto `.litertlm` con cuantización dinámica INT8 o INT4, pensado para ejecutarse en GPU móvil (OpenCL/WebGPU) y CPU de teléfonos Android y otros dispositivos de borde.

La relevancia de esta ficha no está en el modelo base, ampliamente conocido, sino en el empaquetado: LiteRT-LM aplica optimizaciones de grafo (operadores compuestos para RoPE, atención, SwiGLU y actualización de KV-cache, además de proyecciones QKV y Gate/Up fusionadas) y exporta con longitudes de prefill estáticas de 128 y 1.024 tokens. El resultado son dos artefactos de 1.674 MiB (INT8) y 932 MB (INT4) con contexto por defecto de 4.096 tokens, que alcanzan decodificación de 29,7 y 38,8 tok/s respectivamente en un Galaxy S26 con LiteRT-LM 0.19.0.

La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial. La model card solo declara inglés como idioma, aunque el Qwen3 original es multilingüe; conviene tratar el soporte multilingüe como no garantizado en este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a LiteRT-LM con operadores compuestos para GPU |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens por defecto en metadatos; exportado con cache de 32.768 tokens |
| Tipos de cuantizacion | INT8 dinámico (canal-wise, activaciones FP32) y INT4 dinámico (bloque de 32, activaciones FP32) |
| Idiomas soportados | Inglés (según model card); multilingüe en el modelo base, no garantizado en este empaquetado |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT Torch export); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso con atención de consultas agrupadas, QK-norm y RoPE, entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento a gran escala, ajuste supervisado y optimización por preferencias (los detalles exactos de tokens y composición del dataset no se recogen en la información disponible). Qwen3 incorpora un modo de razonamiento explícito que emite etiquetas think antes de la respuesta final, desactivable mediante el parámetro `enable_thinking`.

La conversión a LiteRT-LM se realizó con LiteRT Torch (`litert-torch`) en el commit `0a81bf6f3` mediante `export_hf` con `--apply_gpu_composites=True`, y la cuantización con AI Edge Quantizer. Los operadores compuestos cubren RMSNorm, QK-norm más RoPE, atención, SwiGLU y actualización de KV-cache; las proyecciones QKV y Gate/Up están fusionadas. El artefacto INT8 se exportó con longitudes de prefill de 128 y 1.024 tokens y `--cache_length=32768`, con asignación de memoria estática para prefill. Ambos artefactos conservan la configuración oficial de Qwen3 de LiteRT-LM (thinking activado por defecto, razonamiento en el canal de pensamiento y tool calls parseados por el runtime) y el `tokenizer.json` del modelo original byte a byte.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (thinking) activado por defecto; el razonamiento se emite en un canal separado y puede desactivarse con `enable_thinking=false`.
- Tool calling / function calling: el runtime LiteRT-LM parsea las llamadas a herramientas.
- Razonamiento multi-paso y uso como agente ligero, limitado por el contexto efectivo de 4.096 tokens.
- Generación de código y matemáticas básicas, heredadas del modelo base Qwen3.
- Inferencia en dispositivo sin conexión a red, sobre GPU móvil (OpenCL/WebGPU) o CPU.
- No incluye visión, audio ni otras modalidades.
- Capacidades multilingües del modelo base no declaradas en este empaquetado.

## Casos de uso

- Asistente conversacional offline en Android: integrado vía Edge Gallery o la librería `litert-lm`, el modelo gestiona conversaciones multi-turno dentro de los 4.096 tokens de contexto sin enviar datos a la nube, lo que resulta adecuado para privacidad y entornos sin conectividad.
- Autocompletado y redacción en aplicaciones de notas o correo: el artefacto INT4 de 932 MB cabe en almacenamiento móvil y decodifica a 38,8 tok/s en un Galaxy S26, suficiente para sugerencias interactivas.
- Agentes locales con tool calling: el runtime parsea llamadas a funciones, de modo que el modelo puede invocar APIs del dispositivo (calendario, contactos, clima) en flujos de uno o dos pasos.
- Clasificación y extracción de información en el borde: resúmenes y extracción de campos de textos cortos en pipelines móviles, con latencia de prefill de 1.187 a 2.064 tok/s según cuantización.
- Prototipado de aplicaciones LiteRT-LM: sirve como referencia para validar el runtime, comparar INT8 frente a INT4 y medir consumo de memoria antes de portar modelos mayores.
- Chatbot embebido en dispositivos IoT o de gama media con CPU: la ruta CPU funciona desde LiteRT-LM 0.18.0, con picos de RSS de unos 3,2-3,5 GiB en Pixel 8a y Galaxy S26 con prompt de 1.355 tokens y caché KV de 2.048.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (MMLU, HumanEval, GSM8K). Solo se recogen métricas de velocidad medidas el 2026-10-29 en un Galaxy S26 con LiteRT-LM 0.19.0 sobre GPU (OpenCL):

| Artefacto | Prefill (tok/s) | Decodificación (tok/s) | Tamaño |
|---|---:|---:|---:|
| `Qwen3-1.7B_dynamic_wi8_afp32_gpu_composites.litertlm` | 2.064 | 29,7 | 1.674 MiB |
| `Qwen3_1.7B.litertlm` (versión anterior) | 516 | 15,4 | no disponible |
| `Qwen3-1.7B_dynamic_wi4b32_afp32.litertlm` | 1.187 | 38,8 | 932 MB |

El prefill se midió con 1.024 tokens. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el artefacto INT4 ocupa 932 MB y el INT8 1.674 MiB en almacenamiento; en CPU, el pico de RSS medido con prompt de 1.355 tokens y caché KV de 2.048 fue de 3.254-3.267 MiB (INT8 nuevo) y 2.776-3.080 MiB (INT8 anterior) en Pixel 8a, y 3.408-3.460 MiB frente a 2.853-3.109 MiB en Galaxy S26.
- GPU recomendadas: GPU móviles con soporte OpenCL o WebGPU; validado en Galaxy S26 y Pixel 8a. No hay datos publicados para A100, H100 o RTX 4090, ya que el runtime está orientado a dispositivo.
- Consumer GPU: no es el objetivo del empaquetado; no se documenta ejecución en GPU de escritorio.
- Despliegue: `litert-lm` (CLI y Python), app Edge Gallery en Android, y el runtime LiteRT-LM. Requiere LiteRT-LM 0.18.0 o superior; la ruta GPU de `Qwen3_1.7B.litertlm` exige 0.19.0 o superior.
- Latencia y throughput: ver tabla de benchmarks; el throughput depende del dispositivo y de la versión del runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3-1.7B (LiteRT-LM, este repo) | 1,7 B | 4.096 (caché 32.768) | `.litertlm` / LiteRT-LM | Apache 2.0 | Hugging Face, Edge Gallery |
| Qwen3-1.7B (original) | 1,7 B | 32.768 (según modelo base) | safetensors / transformers, vLLM | Apache 2.0 | Hugging Face |
| Gemma 3 1B (si se dispone de variante LiteRT-LM) | 1 B | no disponible | `.litertlm` / LiteRT-LM | Gemma license | Hugging Face, Edge Gallery |

No se dispone en la información proporcionada de datos de rendimiento comparativos entre estos modelos; la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Solo se declara inglés; el multilingüismo del modelo base no está verificado en este empaquetado.
- Contexto por defecto de 4.096 tokens, muy inferior a la ventana del Qwen3 original; prompts largos degradan la calidad o se truncan.
- Riesgo de alucinación propio de un modelo de 1,7 B, especialmente en razonamiento complejo y datos factuales.
- El modo thinking está activado por defecto y consume tokens de contexto y latencia; conviene desactivarlo en tareas simples.
- La ruta GPU de `Qwen3_1.7B.litertlm` requiere LiteRT-LM 0.19.0 o superior; en 0.18.1 falló en Mac por shaders WebGPU que no compilaban.
- El artefacto INT8 nuevo consume más memoria en CPU que la versión anterior (hasta ~0,5 GiB más de pico de RSS).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y del runtime LiteRT-LM.
- No apto para cargas de servidor de alto throughput: el empaquetado está optimizado para un único dispositivo de borde.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- App Edge Gallery (Google Play): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Edge Gallery (releases): https://github.com/google-ai-edge/gallery/releases
- Edge Gallery (wiki): https://github.com/google-ai-edge/gallery/wiki
- Edge Gallery (repositorio): https://github.com/google-ai-edge/gallery
