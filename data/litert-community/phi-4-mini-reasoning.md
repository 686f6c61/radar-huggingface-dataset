# litert-community/Phi-4-mini-reasoning

## Resumen

Phi-4-mini-reasoning de LiteRT-community es la conversión al formato LiteRT-LM (`.litertlm`) del modelo denso de razonamiento matemático Phi-4-mini-reasoning de Microsoft, pensada para inferencia en dispositivo (on-device) con el runtime LiteRT-LM de Google. El modelo base tiene 3,8 mil millones de parámetros en una arquitectura `Phi3ForCausalLM` de 32 capas, y esta versión lo empaqueta en int4 con bloques de 32 pesos, embeddings en INT8 y compute entero, reduciendo el artefacto a unos 2,78 GB descargables.

Su relevancia radica en que demuestra que un modelo de razonamiento con cadena de pensamiento explícita (etiquetas think) puede ejecutarse íntegramente en un móvil o en un portátil con GPU integrada, con tasas de decodificación de 13,1 tok/s en un Galaxy S26 (GPU OpenCL) y 114,9 tok/s en un Mac Studio M4 Max (WebGPU/Metal). La ventana de contexto de la caché KV está fijada en 4096 tokens y la licencia es MIT, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `Phi3ForCausalLM`, 32 capas |
| Parametros totales | 3,8B (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 (tamaño de la caché KV en el bundle) |
| Tipos de cuantizacion | int4 simétrico por bloques de 32 + OCTAV (optimal clipping); embeddings INT8 externalizados; activaciones fp16 por defecto (fp32 opcional) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 3,8B parámetros con 32 capas, implementado como `Phi3ForCausalLM`, especializado en matemáticas y razonamiento. Genera una cadena de pensamiento delimitada por etiquetas think seguida de una respuesta final en formato `\boxed{}`. Al ser un modelo de razonamiento, requiere un presupuesto de generación de al menos 2048 tokens para no truncarse antes de emitir la respuesta.

La conversión a LiteRT-LM aplica cuantización int4 simétrica con bloques de 32 y clipping óptimo OCTAV, con embeddings en INT8 en una sección externalizada y compute entero. La revisión del 6 de octubre de 2026 reescribió el grafo GPU: las dos escrituras dinámicas de caché KV por capa se fusionaron en un único `odml.cache_update` (STABLEHLO_COMPOSITE) y los productos de atención BATCH_MATMUL pasaron a `odml.runtime_bmm`, añadiendo una entrada de firma `param_tensor` INT32[1,1,1,7] que el runtime rellena con inicio y fin. La máscara de atención se aplica como ADD sobre una vista [bk, g, T, C] de los logits con máscara FLOAT32. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento matemático paso a paso mediante cadena de pensamiento (etiquetas think) y respuesta final en `\boxed{}`.
- Resolución de problemas aritméticos y de razonamiento multi-paso (evaluado en GSM8K).
- Generación de texto general en modo `text-generation`.
- Ejecución en dispositivo con delegación completa de operadores: los 1706 operadores del grafo se delegan en GPU (OpenCL en Android, WebGPU/Metal en macOS) o en CPU vía XNNPACK.
- Ejecución en navegador con WebGPU mediante la demo web de LiteRT-LM.
- Soporte de plantilla de chat actualizada (21 de septiembre de 2026) para aceptar la forma de content-parts de la versión 0.18 del runtime.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Tutoría matemática en móvil sin conexión: el modelo resuelve problemas paso a paso en el propio dispositivo con 13,1 tok/s de decodificación en GPU de un Galaxy S26, lo que permite explicaciones interactivas sin enviar datos a la nube.
- Asistente de cálculo en aplicaciones Android: integrado vía `com.google.ai.edge.litert:litert`, puede responder consultas aritméticas y de razonamiento dentro de una app nativa con 321 tok/s de prefill y 3,26 s de TTFT en GPU.
- Demo web interactiva: la demo de LiteRT-LM carga el `model.litertlm` (2,78 GB) y lo ejecuta con WebGPU en el navegador, útil para prototipos y validación sin instalación.
- Inferencia en portátil Apple Silicon: con 114,9 tok/s de decode y 1254 tok/s de prefill en un M4 Max vía WebGPU/Metal, es viable para asistentes locales de razonamiento en macOS.
- Procesamiento por lotes en CPU de bajo consumo: con XNNPACK en un M4 Max alcanza 19,7 tok/s de decode y 116 tok/s de prefill, suficiente para tareas offline de resolución de problemas matemáticos.
- Evaluación de pipelines de razonamiento en edge: sirve como banco de pruebas para medir latencia, TTFT y precisión (GSM8K 28/30 con 30 preguntas, greedy, 2048 tokens máximos) antes de desplegar modelos mayores.
- Aplicaciones educativas en Raspberry Pi 5, Pixel 8a e iPhone 17 Pro: la model card reporta mediciones en estos dispositivos, lo que respalda su uso en hardware de gama baja y media.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| GSM8K (30 preguntas, greedy, max 2048) | 28/30 | Mac Studio M4 Max, GPU, fp16 |
| 8 preguntas de control, respuestas correctas | 8/8 | Mac Studio M4 Max, GPU, fp16 |
| Prefill 256 tokens | 1254 tok/s | M4 Max, GPU WebGPU/Metal |
| Decode 256 tokens | 114,9 tok/s | M4 Max, GPU WebGPU/Metal |
| TTFT (prefill 16 tokens) | 0,113 s | M4 Max, GPU WebGPU/Metal |
| Prefill 256 tokens | 116 tok/s | M4 Max, CPU XNNPACK |
| Decode 256 tokens | 19,7 tok/s | M4 Max, CPU XNNPACK |
| TTFT (prefill 16 tokens) | 1,596 s | M4 Max, CPU XNNPACK |
| Decode | 13,1 tok/s | Galaxy S26, GPU OpenCL |
| Prefill | 321 tok/s | Galaxy S26, GPU OpenCL |
| TTFT | 3,26 s | Galaxy S26, GPU OpenCL |
| Decode | 7,0 tok/s | Galaxy S26, CPU |
| Prefill | 52 tok/s | Galaxy S26, CPU |
| TTFT | 20,82 s | Galaxy S26, CPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; los únicos datos de calidad son los de GSM8K y el conjunto de control de 8 preguntas.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle `model.litertlm` ocupa 2.784.187.376 bytes (~2,78 GB), por lo que se necesita al menos ~3 GB de memoria libre para cargarlo.
- GPU recomendadas: GPU integrada de Apple Silicon (M4 Max con WebGPU/Metal), GPU OpenCL de móviles Android (Galaxy S26) y, según la model card, también se ha medido en Pixel 8a e iPhone 17 Pro (sobre la versión anterior del archivo).
- Cabe en hardware de consumo: sí, en móviles de gama alta (Galaxy S26, Pixel 8a, iPhone 17 Pro), en Raspberry Pi 5 y en portátiles Apple Silicon; no se documenta ejecución en GPUs de escritorio NVIDIA.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm` CLI 0.17.1 y builds main), librería Android `com.google.ai.edge.litert:litert`, y demo web con WebGPU.
- Latencia y throughput: TTFT de 0,113 s en M4 Max GPU y 3,26 s en Galaxy S26 GPU; decode de 114,9 tok/s en M4 Max GPU y 13,1 tok/s en Galaxy S26 GPU; en CPU, 19,7 tok/s en M4 Max y 7,0 tok/s en Galaxy S26.
- Tiempo de inicialización: 3,2 s en M4 Max GPU y 2,4 s en M4 Max CPU (el valor impreso por el CLI cuenta la creación del motor dos veces, según LiteRT-LM #4057).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Phi-4-mini-reasoning | 3,8B denso (int4) | 4096 (KV cache) | `.litertlm` | MIT | Hugging Face, runtime LiteRT-LM |
| microsoft/Phi-4-mini-reasoning | 3,8B denso | no disponible | safetensors | MIT | Hugging Face, modelo base |
| Otros modelos de razonamiento on-device de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base de Microsoft: misma arquitectura y licencia, pero el bundle de LiteRT-community está cuantizado a int4 y optimizado para ejecución en dispositivo, mientras que el original se distribuye en precisión completa para inferencia en servidor o GPU de escritorio. No se dispone de datos de benchmarks comparativos frente a otros modelos de razonamiento de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de razonamiento: emite una cadena de pensamiento antes de la respuesta, por lo que hay que configurar `max_tokens` ≥ 2048; con límites cortos se trunca antes de responder.
- La ventana de contexto de la caché KV está fijada en 4096 tokens, lo que limita conversaciones largas y documentos extensos.
- Riesgo de alucinación en razonamiento matemático: en GSM8K obtiene 28/30, es decir, falla aproximadamente un 7% de los problemas en la configuración medida.
- La cuantización int4 con bloques de 32 y activaciones fp16 introduce degradación: la model card documenta que una variante con firma de prefill de 16 tokens perdía respuestas finales en GPU de Mac con activaciones fp16 (7/8 en lugar de 8/8 y GSM8K 26/30 en lugar de 28/30).
- Los idiomas soportados no están documentados; no hay garantía de calidad multilingüe.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- Restricción de licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base de Microsoft y de los componentes del runtime LiteRT-LM.
- El formato `.litertlm` está atado al runtime LiteRT-LM; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Las mediciones en Raspberry Pi 5, Pixel 8a e iPhone 17 Pro corresponden a la versión anterior del archivo, no a la revisión del 6 de octubre de 2026.
- El tiempo de inicialización reportado por el CLI incluye un doble conteo de la creación del motor (issue #4057 de LiteRT-LM), por lo que debe interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Phi-4-mini-reasoning
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Phi-4-mini-reasoning
- Tarjeta de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/phi4-mini-reasoning/CARD.md
- Benchmark de runtimes en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Issue LiteRT-LM #4057: https://github.com/google-ai-edge/LiteRT-LM/issues/4057
