# KrynexLabs/KrynexAI-1.4-150M-Mobile-Model-ONNX

## Resumen

KrynexAI 1.4 150M es un modelo de lenguaje compacto publicado por KrynexLabs, derivado de SmolLM2-135M de Hugging Face. Está diseñado para generación de texto en dispositivos con recursos limitados (movil, edge, navegador) y se distribuye en formato ONNX junto con pesos safetensors y bfloat16. Su interés principal radica en su huella de memoria reducida (unos 270 MB en pesos) y una ventana de contexto declarada de 8192 tokens, poco habitual en modelos de este tamano.

La arquitectura es un transformer decoder de tipo Llama con aproximadamente 150 millones de parametros, entrenado segun el autor sobre una mezcla de datos web, codigo y contenido educativo. El modelo se presenta como base para instrucciones y conversacion, con soporte declarado para ingles, frances y chino.

Es relevante ahora por la tendencia a desplegar modelos pequenos en local y en el navegador mediante transformers.js y ONNX, donde un modelo de este tamano puede ejecutarse sin GPU dedicada. No obstante, la propia model card advierte de que el repositorio puede contener archivos desactualizados o inexactos, y los benchmarks publicados son modestos, lo que lo situa como una opcion experimental mas que como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en Llama |
| Parametros totales | ~150M (base: SmolLM2-135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | bfloat16, fp16; se menciona cuantizacion y GGUF en tags, sin detalle |
| Idiomas soportados | en, fr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, bfloat16, GGUF (segun tags) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder de estilo Llama, heredada de SmolLM2-135M, con aproximadamente 150 millones de parametros. El autor declara un entrenamiento sobre una mezcla de "multi-trillion token" de contenido web, codigo y datos educativos, aunque no se especifica el numero exacto de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Los datasets referenciados en la model card son KrynexAI-Dataset-Flash-Instruction, KrynexAI-Santa-Ana-Tusi-Pasco-Quechua y KrynexAI-Dataset-Mini-Top1, sin detalle sobre su tamano o contenido.

No se documentan innovaciones tecnicas destacables como decodificacion especulativa, attention linear o arquitecturas hibridas. La model card menciona precision bfloat16/fp16 y una huella de pesos de aproximadamente 270 MB. La advertencia del autor de que "aproximadamente la mitad de los archivos originales se dejaron sin cambios" sugiere que parte del contenido del repositorio puede no corresponder al estado actual del modelo.

## Capacidades

- Generacion de texto autoregresiva basica y continuacion de prompts.
- Razonamiento de sentido comun limitado, coherente con su tamano (ver benchmarks).
- Seguimiento de instrucciones y formato conversacional segun la model card.
- Soporte multilingue declarado para ingles, frances y chino.
- Ejecucion en dispositivo (on-device) y en navegador mediante ONNX y transformers.js.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se mencionan etiquetas think ni capacidades de cadena de pensamiento explicita.

## Casos de uso

- Autocompletado y generacion de texto en navegador: el modelo puede ejecutarse via ONNX y transformers.js sin backend, adecuado para demos educativas y prototipos de interfaz.
- Asistentes embebidos en aplicaciones moviles: con ~270 MB de pesos en bfloat16 y contexto de 8192 tokens, cabe en dispositivos de gama media para tareas de respuesta corta.
- Clasificacion y etiquetado ligero de texto: util para tareas de extraccion simple o categorizacion donde no se requiere razonamiento profundo.
- Generacion de respuestas en chatbots de bajo coste: permite desplegar conversacion multi-turno en entornos con CPU, aunque la calidad sera limitada.
- Filtrado y preprocesado de datos: puede emplearse como modelo auxiliar para resumir o reformatear registros antes de pasarlos a un modelo mayor.
- Experimentacion academica y docencia: sirve para estudiar el comportamiento de SLM, cuantizacion y despliegue en edge sin infraestructura costosa.
- Pruebas de pipelines de inferencia: util para validar integraciones con vLLM, llama.cpp u Ollama en entornos de desarrollo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | KrynexAI 1.4 |
|---|---|
| HellaSwag | 42.1 |
| ARC (Average) | 43.9 |
| PIQA | 68.4 |
| MMLU (cloze) | 31.5 |
| CommonsenseQA | 33.9 |
| OpenBookQA | 34.6 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en los mismos benchmarks, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (pesos ~270 MB mas overhead de activaciones y cache KV).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100 sobradas).
- Cabe en GPU de consumo y en dispositivos moviles; tambien en navegador via ONNX/WebGPU o WASM.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js, llama.cpp y Ollama (por los tags GGUF), vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI 1.4 150M | ~150M | 8192 | Apache-2.0 | Hugging Face (ONNX, safetensors, GGUF) |
| SmolLM2-135M (base) | 135M | 8192 (segun model card del base) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 0.5B | 32768 | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2048 | Apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada para establecer una comparacion de rendimiento fiable entre estos modelos.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el repositorio puede contener archivos inexactos o desactualizados, y que aproximadamente la mitad de los archivos originales se dejaron sin cambios.
- Riesgo elevado de alucinacion y respuestas incoherentes, reconocido por el propio autor en la resena en video.
- Rendimiento limitado en tareas de razonamiento y conocimiento (MMLU cloze 31.5, CommonsenseQA 33.9).
- Cobertura multilingue restringida a en, fr y zh; no se declara soporte de castellano.
- Contexto declarado de 8192 tokens, pero la calidad en ventanas largas no esta verificada para un modelo de este tamano.
- Licencia Apache-2.0 permite uso comercial manteniendo la atribucion, pero la calidad del modelo hace recomendable validacion exhaustiva antes de produccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- El numero de descargas es 0 y el modelo fue creado en diciembre de 2026, por lo que la comunidad y el soporte son practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.4-150M-Mobile-Model-ONNX
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset Flash-Instruction: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Flash-Instruction
- Dataset Santa-Ana-Tusi-Pasco-Quechua: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua
- Dataset Mini-Top1: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Mini-Top1
- Resena en video: https://www.youtube.com/watch?v=qpV0DnLezzc
