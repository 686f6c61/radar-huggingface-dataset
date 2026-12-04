# loom-fun/openbmb-MiniCPM-V-4.7-1B-F16-loom

## Resumen

MiniCPM-V-4.7-1B es un modelo multimodal de visión-lenguaje (VLM) desarrollado por OpenBMB, del que este repositorio publica un empaquetado específico para el runtime Loom sobre GPUs AMD. El artefacto de `loom-fun` no contiene pesos nuevos ni un ajuste fino: es un paquete `.loom` (programas compilados y una tarjeta `model.json`) generado a partir del checkpoint GGUF oficial `openbmb/MiniCPM-V-4.7-1B-gguf`, en concreto el fichero `MiniCPM-V-4_7-1B-F16.gguf`. Su interés es práctico: permite servir el modelo con `loom-serve` sobre hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con una API compatible con OpenAI.

El modelo base pertenece a la familia MiniCPM-V, orientada a eficiencia en el borde (edge computing), con 1B parámetros en precisión F16. La model card del paquete documenta el rendimiento medido frente a llama.cpp ROCm en ese mismo hardware: 126,5 tok/s de decodificación con prompt corto y 122,0 tok/s con contexto de 2k tokens, lo que supone un margen de entre el 18 % y el 30 % según el escenario. El prefill se mantiene en el mismo orden de magnitud que llama.cpp, con ventajas crecientes a medida que crece el documento de entrada (hasta +52 % con 32k tokens).

La relevancia de este repositorio es acotada pero clara: demuestra que un VLM de 1B puede ejecutarse a velocidades interactivas en una APU AMD con memoria unificada, sin GPU discreta, y con soporte de tool calling y ventanas de contexto de hasta 262.144 tokens por petición. Ahora bien, el runtime Loom no implementa entrada de imagen, de modo que en esta configuración el modelo funciona únicamente como modelo de lenguaje, pese a que el checkpoint original es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) del modelo base MiniCPM-V-4.7-1B; el paquete Loom expone solo la ruta de texto |
| Parametros totales | 1B (según denominación del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 262.144 tokens por petición (configuración del preset Loom) |
| Tipos de cuantizacion | F16 en este paquete; el repositorio base `openbmb/MiniCPM-V-4.7-1B-gguf` ofrece otras variantes GGUF (no detalladas aquí) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`MiniCPM-V-4_7-1B-F16.gguf`) empaquetado como programa `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| API | `/v1/chat/completions` estilo OpenAI |
| Tool calling | Sí, estilo OpenAI (`tools` y `tool_calls`) |
| Entrada de imagen | No soportada por Loom (el modelo base sí la soporta) |
| Hardware de referencia | AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Ubuntu 24.04 |
| Runtime | hrx-loom 0.2.0 (hrx-system `0cd370f`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-1B es un transformer multimodal de la familia MiniCPM-V de OpenBMB, diseñado para despliegue en dispositivos con recursos limitados. La arquitectura combina un codificador visual con un modelo de lenguaje y un proyector que alinea ambos espacios, aunque la información disponible no detalla la configuración exacta de capas, dimensiones ocultas ni el número de tokens de entrenamiento. Tampoco se especifica si el entrenamiento incluyó RLHF, DPO u otras fases de alineamiento.

El paquete de `loom-fun` no modifica los pesos: genera kernels y programas `.loom` para ejecutar el GGUF sin cambios sobre el backend AMD de Loom. La model card documenta un proceso de validación de correctitud frente a llama.cpp como referencia, con pruebas unitarias de kernels (51/51 superadas), comparación de tokens greedy y log-probabilidades top-5 en prompts cortos y documentos de 1k a 32k tokens, y verificación de consistencia bajo peticiones concurrentes. La prueba de visión figura como no aplicable porque Loom no procesa imágenes. Las mediciones de rendimiento se obtuvieron con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), pool de memoria fijo y sin decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 262.144 tokens por petición.
- Tool calling y function calling con formato compatible con OpenAI (`tools`, `tool_calls`), apto para integrarse en pipelines de agentes.
- Procesamiento de documentos largos: la model card reporta prefill estable con documentos de hasta 32k tokens y contexto configurado para 262k.
- Concurrencia de 4 peticiones simultáneas con rendimiento agregado de 439,2 tok/s en decodificación.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty` y `repeat_penalty`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento o thinking: no aplicable según la model card.
- Entrada de imagen: no soportada en este runtime, aunque el modelo base es multimodal.
- Entrada y salida de audio: no aplicable.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo se sirve con `loom-serve` sobre una APU Strix Halo y atiende peticiones por `/v1/chat/completions`, lo que permite desplegar un chatbot interno sin GPU discreta ni conexión a servicios en la nube.
- Procesamiento de documentos extensos: con 262.144 tokens de contexto por petición, es adecuado para resumir contratos, informes técnicos o expedientes completos en una sola pasada, sin fragmentación en trozos.
- Agentes con herramientas: el soporte de `tools` y `tool_calls` permite construir asistentes que consulten APIs, bases de datos o sistemas internos, con el bucle de decisión ejecutándose en local.
- Extracción de información estructurada: clasificación y extracción de campos en lotes de texto mediante peticiones concurrentes (4 simultáneas), útil para enriquecer registros o preprocesar corpus.
- Prototipado y evaluación de pipelines de IA: al ser un modelo de 1B en F16 con licencia MIT, sirve como banco de pruebas para validar prompts, esquemas de tool calling y flujos de agentes antes de escalar a modelos mayores.
- Generación de texto asistida en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local, los datos no salen del equipo, lo que encaja en sectores con restricciones de confidencialidad.
- Servicio de chat de baja latencia en el borde: con 126,5 tok/s de decodificación en prompt corto, la respuesta percibida es fluida para asistentes de terminal o herramientas de escritorio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros). Sí incluye mediciones de rendimiento de inferencia frente a llama.cpp ROCm `llamacpp-rocm/b1397` sobre el mismo GGUF y hardware (Ryzen AI Max+ 395, Radeon 8060S):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 126,5 | +30 % | 83 % |
| Decode tok/s, contexto 2k | 122,0 | +29 % | 82 % |
| Decode tok/s, contexto 32k | 98,2 | +18 % | 82 % |
| Prefill tok/s, documento 1k | 7.517,4 | -3 % | 18 % |
| Prefill tok/s, documento 2k | 8.387,5 | +3 % | 20 % |
| Prefill tok/s, documento 8k | 8.904,1 | +8 % | 24 % |
| Prefill tok/s, documento 16k | 7.819,9 | +32 % | 25 % |
| Prefill tok/s, documento 32k | 6.634,9 | +52 % | 27 % |
| 4 streams, decode agregado tok/s | 439,2 | +72 % | 73 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a |

Metodología declarada: misma GGUF, mismo runner y mismos prompts en ambos motores; mediana de 1-2 sesiones; márgenes dentro de ±3 % considerados empate; roofline calculado a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. Medición del 2026-12-04 en runners AMD DevLab Dispatch Strix Halo.

## Requisitos de hardware

- VRAM estimada: el checkpoint es F16 con 1B parámetros, lo que sitúa los pesos en torno a 2 GB; el contexto de 262.144 tokens y el pool de memoria fijo incrementan el consumo de forma significativa, aunque la cifra exacta no está disponible en la información proporcionada.
- GPU de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada, probada con Ubuntu 24.04.
- GPU discretas: no se han publicado mediciones para A100, H100 o RTX 4090 en esta información; el paquete está orientado al backend AMD de Loom.
- GPU de consumo: el tamaño de pesos permitiría en principio ejecución en GPUs de consumo, pero no hay datos de compatibilidad ni rendimiento publicados para ellas.
- Despliegue: `loom-serve` (hrx-loom 0.2.0) o Lemonade mediante `lemonade pull loom-fun/openbmb-MiniCPM-V-4.7-1B-F16-loom`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este paquete concreto.
- Throughput medido: 126,5 tok/s de decodificación en prompt corto, 98,2 tok/s con 32k de contexto y 439,2 tok/s agregados con 4 streams; prefill entre 6.634 y 8.904 tok/s según longitud del documento.
- Latencia: no se publican cifras de latencia por petición (time to first token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B (este paquete Loom) | 1B | 262.144 tokens | Sí en el base; no en Loom | MIT | Optimizado para AMD Strix Halo vía Loom |
| MiniCPM-V-4.7-1B (GGUF original) | 1B | no disponible | Sí | MIT | Checkpoint de referencia; ejecutable con llama.cpp y otros runtimes GGUF |
| Alternativas de 1B-2B para el borde | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se han encontrado en la información disponible comparaciones con otros modelos de la misma categoría (por ejemplo, otros VLM de 1B-2B para edge) con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El runtime Loom no soporta entrada de imagen: aunque el modelo base es multimodal, en este paquete solo se puede usar la ruta de texto.
- No hay datos publicados sobre sesgos, idiomas soportados ni comportamiento en dominios sensibles; conviene evaluar el modelo base antes de usarlo en producción.
- Riesgo de alucinación inherente a un modelo de 1B parámetros: su capacidad de razonamiento y de seguir instrucciones complejas es limitada en comparación con modelos mayores.
- El límite de 4.096 tokens de salida por petición puede ser insuficiente para tareas de generación larga.
- La concurrencia está limitada a 4 peticiones simultáneas en la configuración del preset.
- Las mediciones de rendimiento proceden de una única plataforma (Ryzen AI Max+ 395) y de 1-2 sesiones; los runners varían entre sesiones, por lo que los márgenes frente a llama.cpp deben tomarse como orientativos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0.0 GB, lo que sugiere que los artefactos pueden no estar materializados o que el paquete es de reciente publicación; verificar la integridad antes de desplegar.
- La licencia MIT del paquete permite uso comercial, pero debe confirmarse que el checkpoint base de OpenBMB mantiene la misma licencia para el uso previsto.
- El soporte de tool calling depende de que el cliente respete el esquema OpenAI; no se documentan garantías sobre la fiabilidad de las llamadas en modelos de este tamaño.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun/openbmb-MiniCPM-V-4.7-1B-F16-loom
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-gguf
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab: https://github.com/loom-fun/loom-skills/actions/runs/47276112459
