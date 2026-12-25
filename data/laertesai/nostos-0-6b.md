# LaertesAI/Nostos-0.6B

## Resumen

Nostos-0.6B es un modelo especializado de 0,6B parámetros desarrollado por LaertesAI mediante fine-tuning de Qwen/Qwen3-0.6B. Su propósito es exclusivamente el enrutado determinista de llamadas a herramientas (tool calling) en JSON estricto, la selección de herramientas en pipelines de agentes y la abstención cuando ninguna herramienta disponible coincide con la petición del usuario. Forma parte del harness de agentes Penelope, escrito en Rust.

El modelo está pensado para su uso local en CPU o GPU de gama baja, con una huella de memoria de aproximadamente 640 MB en cuantización Q8_0 GGUF y menos de 2 GB en BF16. La propuesta es sustituir el uso de modelos frontera para tareas deterministas de routing (lectura de ficheros, búsqueda, ejecución de tests) por un modelo pequeño que responda rápido y con JSON válido.

Su relevancia inmediata reside en la mejora declarada de más de 56 puntos porcentuales frente al modelo base en esquemas de herramientas no vistos (`fresh_penelope5`), pasando de un 35,4 % a un 91,8 % de `call_ok` en JSON estricto. No es un modelo de chat general ni de generación de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3-0.6B (finetune) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF: Q8_0 (~640 MB) y Q4_K_M (~400 MB); BF16 en safetensors |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Nostos-0.6B es un fine-tuning de Qwen/Qwen3-0.6B, una arquitectura transformer de 596 millones de parámetros. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que se ha entrenado específicamente para una tarea: leer una petición junto con esquemas JSON de herramientas y emitir una `<tool_call>` tipada y válida, o abstenerse si ninguna herramienta encaja.

La innovación principal declarada es la especialización en abstención conservadora (evitar falsos positivos de invocación de herramientas) combinada con alta tasa de acierto en esquemas no vistos. Se mencionan suites internas congeladas de tool calling y el conjunto `fresh_penelope5` de esquemas no vistos. También se menciona que en BFCL v4 los checkpoints tempranos mostraban sobre-abstención conservadora en turno único, en proceso de mejora.

## Capacidades

- Generación de llamadas a herramientas en JSON estricto con el formato `<tool_call>` del harness Penelope.
- Enrutado de peticiones a una herramienta entre las proporcionadas en el esquema.
- Abstención explícita cuando ninguna herramienta disponible cubre la petición.
- Integración con el harness de agentes Penelope (Rust y GitHub público).
- Compatibilidad con tool calling parcial estilo hermes mediante `--tool-call-parser hermes` en vLLM.
- Soporte de plantilla de chat con parámetro `enable_thinking=False`.
- Capacidades multilingües limitadas a inglés y alemán según los metadatos.
- No es un modelo de chat general, ni de generación de código, ni de razonamiento abierto.

## Casos de uso

- Enrutado de herramientas en agentes locales: el modelo recibe la petición del usuario y una lista de esquemas JSON y decide qué herramienta invocar o abstenerse, con una tasa declarada de 91,8 % en esquemas no vistos. Adecuado para agentes desplegados en máquinas sin GPU dedicada.
- Automatización de tareas de desarrollo (grep, lectura de ficheros, ejecución de tests) dentro del harness Penelope: el modelo sustituye a un modelo frontera en pasos deterministas donde solo se necesita elegir la herramienta y construir los argumentos.
- Routing de intenciones en asistentes de bajo coste: clasificar una petición entrante hacia una herramienta concreta (búsqueda, cálculo, consulta de API) antes de derivar a un modelo mayor.
- Filtrado previo en pipelines multi-herramienta: dado un conjunto amplio de herramientas disponibles, seleccionar la candidata correcta y evitar invocaciones espurias gracias al comportamiento de abstención.
- Despliegue en edge o entornos sin red: con ~640 MB en Q8_0 GGUF cabe en Raspberry Pi o mini-PC con CPU, permitiendo routing de herramientas completamente offline.
- Servicio compatible con OpenAI mediante vLLM: exponer el modelo como servidor de tool calling con `--enable-auto-tool-choice --tool-call-parser hermes` para integrarlo en aplicaciones existentes.
- Evaluación de robustez de esquemas JSON: usar el modelo como router de bajo coste para validar sistemáticamente esquemas de herramientas en pruebas de integración.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados en el model-index):

| Suite | Métrica | Qwen3-0.6B base | Nostos 0.6B | Delta |
|---|---|---:|---:|---:|
| Suites internas congeladas de tool calling | `call_ok` en JSON estricto | ~35–38 % | 94,2–96,5 % | +57 a +59 pts |
| `fresh_penelope5` (esquemas no vistos) | `call_ok` en JSON estricto | 35,4 % | 91,8 % | +56,4 pts |
| Huella de memoria | Pico RAM/VRAM | < 2 GB (BF16) | ~640 MB (Q8_0) | Listo para CPU y edge |

El autor reconoce sobre-abstención conservadora en BFCL v4 turno único en checkpoints tempranos, sin publicar cifras concretas para esa suite.

## Requisitos de hardware

- VRAM estimada en BF16: menos de 2 GB.
- Huella en Q8_0 GGUF: aproximadamente 640 MB; en Q4_K_M: aproximadamente 400 MB.
- Cabe en GPU consumer: cualquier GPU con 2 GB o más (GTX 1050 Ti, RTX 3050, etc.); también en CPU sin GPU.
- Opciones de despliegue: vLLM (`--enable-auto-tool-choice --tool-call-parser hermes`), llama.cpp (`llama-cli -hf LaertesAI/Nostos-0.6B-GGUF:Q8_0`), Ollama (`ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q8_0`), LM Studio, Hugging Face Transformers, endpoints compatibles con text-generation-inference.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nostos-0.6B | 596 M | No disponible | Tool calling JSON estricto y abstención | Apache 2.0 | Hugging Face, GGUF, Ollama, vLLM |
| Qwen3-0.6B (base) | 596 M | No disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| Hermes-style tool callers 0.5–1B | No disponible | No disponible | Tool calling general | Variable | No disponible |

La comparativa con Qwen3-0.6B es directa: misma arquitectura y tamaño, pero Nostos mejora en tool calling estricto una diferencia declarada de más de 56 puntos. Para alternativas de otros autores en el rango 0,5–1B especializadas en tool calling no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- Modelo no generalista: no está entrenado para chat abierto, generación de código ni razonamiento complejo; su uso fuera de tool calling y abstención no está respaldado por evaluación.
- Riesgo de sobre-abstención: el autor indica comportamiento conservador en BFCL v4 turno único en checkpoints tempranos; conviene validar casos propios antes de producción.
- Idiomas limitados: solo inglés y alemán según metadatos; el castellano no está declarado como soportado.
- Las métricas del model-index están marcadas como `verified: false`; son datos del autor no verificados de forma independiente.
- La longitud de contexto no está publicada, lo que dificulta dimensionar conversaciones multi-turno o prompts con muchos esquemas de herramientas.
- Riesgo de alucinación en argumentos JSON: aunque el formato es estricto, los valores de los argumentos pueden no ajustarse semánticamente a la petición; conviene validar con JSON Schema adicional.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero la base Qwen3-0.6B tiene su propia licencia Apache 2.0 compatible.
- Dependencia funcional del harness Penelope para sacar partido de la abstención y el formato `<tool_call>`; otros frameworks pueden requerir adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/LaertesAI/Nostos-0.6B
- GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Demo en Hugging Face Space: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
