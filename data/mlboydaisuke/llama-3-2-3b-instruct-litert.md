# mlboydaisuke/Llama-3.2-3B-Instruct-LiteRT

## Resumen

Llama-3.2-3B-Instruct-LiteRT es una conversión del modelo meta-llama/Llama-3.2-3B-Instruct al formato LiteRT-LM (`.litertlm`), realizada por el usuario mlboydaisuke, para ejecución en dispositivo (on-device) con el runtime LiteRT-LM de Google. El modelo mantiene la arquitectura transformer del original con 3.000 millones de parámetros, cuantizados a int4 por bloques (bloque 32, simétrico) con embeddings en INT8, lo que reduce el archivo a aproximadamente 2,1 GB.

Su relevancia radica en que permite ejecutar un modelo de instrucciones de 3B en teléfonos Android (mediante Google AI Edge Gallery o la API Kotlin de LiteRT-LM) y en escritorio (CLI con servidor compatible con OpenAI), con una ventana de contexto de 4096 tokens en la caché KV. El modelo conserva la licencia llama3.2 del modelo base y está pensado para escenarios de inferencia local con cómputo entero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2), cuantizado a int4 por bloques |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (caché KV) |
| Tipos de cuantizacion | int4 por bloques (bloque 32, simétrico), embeddings INT8 (sección externalizada), cómputo entero |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo `model.litertlm` de ~2,1 GB; repo de 6,6 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Llama-3.2-3B-Instruct de Meta, un transformer decoder-only de 3.000 millones de parámetros. No se ha entrenado de nuevo: la model card indica que los pesos, el tokenizador y los metadatos del ejecutor son idénticos en la actualización de 2026-09-21, que solo modificó la plantilla de chat para aceptar la forma de content-parts 0.18. La cuantización es int4 por bloques de tamaño 32 con esquema simétrico, y los embeddings se almacenan en INT8 en una sección externalizada.

El bundle `.litertlm` incluye el tokenizador y la plantilla de prompt nativa de Llama 3 (formato `<|start_header_id|>role<|end_header_id|>`, token de inicio `<|begin_of_text|>`, tokens de parada `<|eot_id|>` y `<|end_of_text|>`), por lo que no se necesitan archivos de tokenizador separados. El modelo es de respuesta directa (instruct), sin bloque de razonamiento, y termina limpiamente en `<|eot_id|>`.

## Capacidades

- Generación de texto en modo instrucción, con respuesta directa y sin modo de razonamiento explícito.
- Razonamiento matemático básico: la model card reporta 73,0% en GSM8K (n=100, greedy, 0-shot chain-of-thought).
- Generación de código y texto general heredada del modelo base Llama-3.2-3B-Instruct.
- Ejecución on-device en Android mediante Google AI Edge Gallery (v1.0.16+ importa modelos directamente desde Hugging Face) o la API Kotlin de LiteRT-LM.
- Ejecución en escritorio (macOS, Linux, Windows) con la CLI de LiteRT-LM, incluyendo servidor local compatible con la API de OpenAI.
- Backends GPU (Metal en Apple, GPU en Android) y CPU.
- No se documentan capacidades de tool calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de chat local en Android: el modelo se importa en Google AI Edge Gallery y se ejecuta íntegramente en el dispositivo con backend GPU, sin conexión a red, gracias al bundle autocontenido con tokenizador y plantilla de chat.
- Servidor local compatible con OpenAI en escritorio: mediante `litert-lm serve` se expone una API local para integrar el modelo en herramientas existentes que consumen la API de OpenAI, con contexto de 4096 tokens.
- Aplicaciones Android embebidas: usando la API Kotlin (`com.google.ai.edge.litertlm:litertlm-android`) se puede integrar el modelo en una app propia para funciones de resumen, reescritura o respuesta a preguntas sin depender de la nube.
- Prototipado de IA on-device: el modelo sirve como banco de pruebas para evaluar latencia y calidad de un 3B cuantizado en hardware móvil (la model card reporta ~18,5 tok/s en iPhone 17 Pro con GPU Metal y ttft de 0,64 s).
- Evaluación de cuantización: la model card documenta paridad en GSM8K frente al control MLX 4-bit (73,0% vs 73,3%), lo que lo hace útil como referencia para comparar esquemas de cuantización int4.
- Inferencia en portátiles Apple Silicon: con ~87 tok/s en Mac M4 Max (greedy), es adecuado para tareas interactivas de generación de texto y resúmenes en local.

## Benchmarks y rendimiento

La model card reporta resultados en GSM8K (n=100, greedy, 0-shot chain-of-thought, mismo prompt y extracción de respuesta para todas las filas):

| Configuracion | GSM8K |
|---|---|
| bf16 (referencia) | 78,0% |
| MLX 4-bit (control) | 73,3% |
| LiteRT int4 (este modelo) | 73,0% |

Notas de la model card: el control MLX sufrió un aborto reproducible por falta de memoria en Metal en una pregunta, por lo que bf16, LiteRT-int4 y MLX se comparan en el subconjunto común de 45 preguntas (77,8 / 73,3 / 73,3); el dato principal de LiteRT-int4 (73,0%) corresponde al conjunto completo de n=100. El 78,0% de bf16 coincide con el GSM8K 8-shot publicado por Llama (~77,7%), lo que calibra el arnés de evaluación. El modelo también obtiene 8/8 en una comprobación de calidad (sin degeneración).

Rendimiento de decodificación reportado:

| Dispositivo | Velocidad | Notas |
|---|---|---|
| iPhone 17 Pro | ~18,5 tok/s | GPU Metal, ttft 0,64 s |
| Mac M4 Max | ~87 tok/s | greedy |

## Requisitos de hardware

- VRAM/almacenamiento: el archivo `model.litertlm` ocupa ~2,1 GB; el repo completo ocupa 6,6 GB.
- GPU recomendadas: GPU Metal en Apple Silicon (iPhone 17 Pro, Mac M4 Max reportados en la model card); GPU en Android; backend CPU también soportado.
- Cabe en GPU de consumo: sí, por tamaño (~2,1 GB en int4), aunque el runtime es LiteRT-LM, no llama.cpp ni vLLM.
- Opciones de despliegue: LiteRT-LM CLI (`pip install litert-lm`), Google AI Edge Gallery en Android, API Kotlin de LiteRT-LM para apps Android, servidor local compatible con OpenAI mediante `litert-lm serve`.
- Latencia y throughput: ~18,5 tok/s con ttft de 0,64 s en iPhone 17 Pro (GPU Metal); ~87 tok/s en Mac M4 Max (greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-LiteRT (este) | 3B (int4) | 4096 | 73,0% (n=100) | llama3.2 | `.litertlm` |
| meta-llama/Llama-3.2-3B-Instruct (bf16) | 3B | no disponible en la información | 78,0% (medido en la model card) | llama3.2 | safetensors |
| MLX 4-bit (control) | 3B (4-bit) | no disponible | 73,3% (subconjunto común) | no disponible | MLX |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión cuantizada a int4: la model card reporta una pérdida de ~5 puntos en GSM8K frente a bf16 (73,0% vs 78,0%).
- La ventana de contexto está limitada a 4096 tokens en la caché KV.
- No se documentan idiomas soportados en la información disponible; el comportamiento multilingüe no está verificado.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- Licencia llama3.2: existen restricciones de uso comercial definidas por Meta en la licencia del modelo base; es necesario revisarlas antes de uso en producción.
- La model card advierte de un problema conocido de la CLI `litert-lm` (versiones 0.14.0 a 0.19.2 y nightly 0.20.0.dev20261112): puede conservar una descarga incompleta en `~/.litert-lm/cache/huggingface/mlboydaisuke/Llama-3.2-3B-Instruct-LiteRT/` e importarla sin comprobar el tamaño, provocando errores de bus (código 138 en Mac) o el mensaje `too large for file size`; la solución indicada es borrar el archivo y repetir el `import`.
- Si se importó el modelo antes del reemplazo del archivo el 2026-09-21 (16:46 UTC), hay que borrar la copia en caché y volver a importar, porque la CLI reutiliza el archivo existente sin comprobarlo contra el repo.
- Riesgo de alucinación inherente a un modelo de 3B; no se han publicado evaluaciones de sesgos en la información disponible.
- El formato `.litertlm` requiere el runtime LiteRT-LM; no es directamente compatible con llama.cpp, vLLM ni TGI.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Llama-3.2-3B-Instruct-LiteRT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Releases de Google AI Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- Guía de importación de modelos locales: https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-(optional)
- API Kotlin de LiteRT-LM (getting started): https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/api/kotlin/getting_started.md
