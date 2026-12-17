# blueandhack/halogen-thinkingcap-qwen4-35b-a3b

## Resumen

ThinkingCap-Qwen4-35B-A3B para halogen es una cuantizacion de 4 bits en formato `.hgn` del modelo ThinkingCap-Qwen4-35B-A3B de BottleCap AI, un fine-tuning de Qwen4-35B-A3B orientado a razonamiento token-efficient: el modelo deja de pensar cuando seguir pensando no aporta nada. El autor del repositorio es blueandhack y la build esta empaquetada especificamente para halogen 0.23.5, el motor de inferencia para AMD Strix Halo (gfx1151).

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B (35B parametros totales, 3B activos) y la cuantizacion 4-bit HT del build de referencia peonist-ai/halogen-qwen4-35b-a3b-ht4, con las mismas cabezas de draft (decodificacion especulativa), torre de vision y tokenizer. La diferencia esta en el comportamiento de razonamiento: segun las mediciones del autor, escribe un 54% menos de tokens que el modelo stock con thinking activado y un 77% menos en las preguntas donde el stock piensa mas tiempo, a costa de 3 respuestas correctas menos de 120 en MMLU-Pro.

Es relevante para quien ejecuta modelos de razonamiento en local sobre hardware AMD Ryzen AI / Strix Halo con memoria unificada, donde la longitud de la cadena de pensamiento impacta directamente en latencia y tiempo total de respuesta. El repositorio ocupa 40.3 GB y no es cargable en transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (segun `/v1/models` del motor halogen) |
| Tipos de cuantizacion | 4-bit HT (formato `.hgn` de halogen) |
| Idiomas soportados | No disponible de forma explicita; verificado en pruebas con ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (halogen); el modelo base ofrece BF16, FP8, NVFP4 y GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, fine-tuneado por BottleCap AI para reducir el gasto de tokens en modo thinking. El fine-tuning de ThinkingCap apunta a que el modelo termine su cadena de razonamiento antes cuando el problema ya esta resuelto, sin degradar la calidad de la respuesta final. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

La build de blueandhack es una cuantizacion 4-bit en el formato propietario `.hgn` del motor halogen, que incluye cabezas de draft para decodificacion especulativa, torre de vision y tokenizer compatibles con el build de referencia peonist-ai/halogen-qwen4-35b-a3b-ht4. El motor halogen esta optimizado para ROCm sobre AMD Strix Halo (gfx1151) y Ryzen AI, con memoria unificada. Segun el autor, la velocidad de generacion es identica a la del modelo stock (misma arquitectura, tamano y cabeza de draft), pero el tiempo total de respuesta con thinking activado baja porque hay menos tokens que escribir.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable y desactivable.
- Razonamiento token-efficient: reduce la longitud de la cadena de pensamiento, especialmente en preguntas que en el modelo stock generan cadenas muy largas.
- Generacion de codigo: 58/60 tareas de HumanEval resueltas en las pruebas del autor.
- Tool calling / function calling: verificado con llamada y argumentos correctos, con thinking on y off.
- Capacidades multimodales: torre de vision incluida; el modelo describe correctamente una imagen con formas geometricas.
- Capacidades multilingues: respuestas correctas en chino en tres prompts (explicacion, poema y codigo).
- Contexto largo: localiza una frase oculta en medio de un prompt de 127k tokens en 31 segundos.
- Despliegue como servidor compatible con `/v1/models` mediante halogen.

## Casos de uso

- Razonamiento en local sobre AMD Strix Halo: el modelo esta empaquetado para halogen 0.23.5 en gfx1151 y aprovecha la memoria unificada del Ryzen AI para ejecutar un MoE de 35B en 4 bits sin GPU dedicada.
- Agentes con multiples pasos: el tool calling verificado y el contexto de 1M tokens permiten cadenas de llamadas a herramientas con historial largo sin truncar; la reduccion de tokens de pensamiento baja el coste por paso.
- Generacion de codigo asistida: con 58/60 en HumanEval y decodificacion especulativa, es adecuado para autocompletado y edicion de archivos completos (276 tok/s en edicion de fichero completo en las pruebas del autor).
- Analisis de documentos extensos: el contexto de 1M tokens permite cargar repositorios, contratos o informes completos y hacer preguntas sobre ellos; la prueba de aguja en 127k tokens confirma la recuperacion de informacion.
- Asistente multimodal: la torre de vision permite describir imagenes y responder preguntas sobre capturas o diagramas en el mismo servidor de texto.
- Sustitucion directa del build de referencia: es drop-in respecto a peonist-ai/halogen-qwen4-35b-a3b-ht4 (mismo formato, cabezas de draft, torre de vision, tokenizer y memoria), por lo que se puede cambiar sin alterar el despliegue y con menor tiempo de respuesta en modo thinking.
- Atencion al cliente o Q&A multi-turno: la combinacion de contexto largo y menor gasto de tokens reduce la latencia media y el coste por conversacion frente al modelo stock.

## Benchmarks y rendimiento

Pruebas del autor con halogen 0.23.5, thinking activado, 120 preguntas de MMLU-Pro y 60 tareas de HumanEval muestreadas con semilla 1234, temperatura 0.6, top_p 0.95, top_k 20 y hasta 32.768 tokens:

| Metrica | Qwen4-35B-A3B (stock) | Swift-Qwen4 | ThinkingCap-Qwen4 (esta build) |
|---|---:|---:|---:|
| MMLU-Pro aciertos | 100 / 120 | 97 / 120 | 97 / 120 |
| MMLU-Pro tokens, media / mediana | 1.692 / 490 | 878 / 348 | 738 / 392 |
| MMLU-Pro, respuesta mas larga | 28.140 | 8.174 | 4.631 |
| 17 preguntas donde stock penso mas de 2.000 tokens: media de tokens, aciertos | 8.708, 12 | 3.057, 11 | 2.016, 10 |
| HumanEval superadas | 57 / 60 | 58 / 60 | 58 / 60 |
| HumanEval tokens, media / mediana | 525 / 337 | 385 / 282 | 332 / 254 |
| 180 items: tokens totales escritos | 234.460 | 128.416 | 108.445 |
| 180 items: tiempo total de la ejecucion | 1.076 s | 602 s | 488 s |

Velocidad con un stream y thinking desactivado (mejor de tres ejecuciones):

| Tarea | Stock | Swift-Qwen4 | ThinkingCap-Qwen4 |
|---|---:|---:|---:|
| Codigo | 175 tok/s | 190 tok/s | 177 tok/s |
| Prosa | 103 tok/s | 103 tok/s | 103 tok/s |
| Edicion de fichero completo | 278 tok/s | 274 tok/s | 276 tok/s |

El autor senala que la diferencia de 3 aciertos en MMLU-Pro (100 frente a 97) es demasiado pequena para ser significativa en una sola ejecucion, y que BottleCap AI reporta 76,7% frente a 77,9% del modelo base promediando siete benchmarks.

## Requisitos de hardware

- VRAM / memoria: el repositorio ocupa 40.3 GB, por lo que la inferencia necesita aproximadamente esa cantidad de memoria; en Strix Halo se usa memoria unificada.
- GPU objetivo: AMD Strix Halo (gfx1151) con ROCm; etiquetas del repositorio apuntan a Ryzen AI.
- No hay datos de ejecucion en GPUs NVIDIA (A100, H100, RTX 4090) porque el formato `.hgn` solo lo carga halogen.
- Despliegue: exclusivamente mediante halogen 0.23.5 (repositorio peonist-ai/halogen-flash-server); no es compatible con transformers, vLLM ni llama.cpp. Para esos motores hay que usar los repositorios BF16, FP8, NVFP4 o GGUF de BottleCap AI.
- Rendimiento medido: 177 tok/s en codigo, 103 tok/s en prosa y 276 tok/s en edicion de fichero completo con thinking desactivado; con thinking activado, la ejecucion completa de 180 items tardo 488 s frente a 1.076 s del stock.
- Prueba de contexto largo: localizacion de una frase en un prompt de 127k tokens en 31 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (esta build, halogen 4-bit) | 35B totales / 3B activos | 1.048.576 | `.hgn` | Apache-2.0 | Hugging Face (blueandhack) |
| Qwen4-35B-A3B stock (halogen 4-bit) | 35B totales / 3B activos | 1.048.576 | `.hgn` | Apache-2.0 | Hugging Face (peonist-ai) |
| Swift-Qwen4 (halogen 4-bit) | 35B totales / 3B activos | 1.048.576 | `.hgn` | no disponible | Hugging Face (blueandhack) |
| ThinkingCap-Qwen4-35B-A3B (base, BF16/FP8/NVFP4/GGUF) | 35B totales / 3B activos | no disponible | safetensors / GGUF | Apache-2.0 | Hugging Face (bottlecapai) |

Frente a Swift-Qwen4, ThinkingCap obtiene la misma precision en los items medidos con un 16% menos de tokens en MMLU-Pro, un 14% menos en HumanEval y un 34% menos en las preguntas de pensamiento largo; Swift es aproximadamente un 7% mas rapido en codigo. Frente al modelo stock, ThinkingCap reduce tokens de forma muy marcada en las cadenas largas pero pierde 3 aciertos de 120 en MMLU-Pro. Frente al base en BF16/FP8/NVFP4/GGUF, la comparativa no es directa porque esos formatos requieren motores distintos y no se publican datos de contexto para ellos en la informacion disponible.

## Limitaciones y advertencias

- La build solo carga en halogen; no funciona en transformers, vLLM, llama.cpp, Ollama ni TGI.
- Ligera perdida de precision en MMLU-Pro frente al modelo stock (97/120 frente a 100/120); BottleCap AI reporta 76,7% frente a 77,9% del base promediando siete benchmarks.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo de razonamiento, puede generar cadenas plausibles pero incorrectas, especialmente al acortar el pensamiento.
- Los idiomas soportados no estan declarados; las pruebas solo cubren ingles y chino, por lo que el rendimiento en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las dependencias del motor halogen deben revisarse por separado.
- El formato `.hgn` y el motor halogen estan orientados a un hardware concreto (AMD Strix Halo, gfx1151); fuera de ese entorno el repositorio no es utilizable.
- Los benchmarks provienen del propio autor en una unica ejecucion con 180 items; no hay evaluacion independiente ni intervalos de confianza.
- El widget de inferencia del Hub esta desactivado porque ningun motor alojado puede cargar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blueandhack/halogen-thinkingcap-qwen4-35b-a3b
- Modelo base ThinkingCap-Qwen4-35B-A3B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base en BF16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Modelo base en NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base en GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Build de referencia halogen (peonist-ai): https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Swift-Qwen4 (halogen): https://huggingface.co/blueandhack/halogen-swift-qwen4-35b-a3b
- Motor halogen: https://github.com/peonist-ai/halogen-flash-server
