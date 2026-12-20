# disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt

## Resumen

Este repositorio contiene una cuantización NVFP4 del modelo Qwen4-35B-A3B-abliterated, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, desarrollado originalmente por Qwen y modificado mediante "abliteration" por OrcaRouter para reducir el comportamiento de rechazo. La versión aquí disponible ha sido empaquetada por el usuario disillusioned en formato Basalt, un runtime optimizado para GPUs NVIDIA Blackwell como la RTX 5090, con cuantización NVFP4 en los expertos enrutados y una tabla de embeddings n-grama por capa en Q8_0.

El modelo está diseñado para tareas de razonamiento, programación, uso de herramientas y conversación multilingüe (inglés y chino), con una ventana de contexto declarada de hasta 1.048.576 tokens. Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo MoE de 35B parámetros en una GPU de consumo (RTX 5090) mediante cuantización agresiva a 4 bits con escalas FP8, manteniendo una fidelidad razonable respecto al modelo BF16 original (divergencia KL media de 0,0697).

La ficha técnica se basa exclusivamente en la información proporcionada en la model card y los metadatos de Hugging Face; cualquier dato no disponible se indica explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con hiperconexiones y torre de visión |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (declarada en los flags de servicio) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, grupo 16, escalas FP8), int8 (proyecciones densas y cabeza de salida), FP8 (hiperconexiones), Q8_0 (tabla de embeddings n-grama por capa) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, versión de formato 3) |
| Tamano del repo | 44,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated |
| Libreria | basalt |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con 35B parámetros totales y 3B activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Incluye una torre de visión (pipeline image-text-to-text), hiperconexiones en FP8 y una tabla de embeddings n-grama por capa (PLE, per-layer n-gram embedding) que en esta versión se almacena en Q8_0 con bloques de 32, redondeada una sola vez desde los pesos BF16 de OrcaRouter (revisión `4ef6fe6d`). Los expertos enrutados están cuantizados a NVFP4 con tamaño de grupo 16 y escalas FP8, con redondeo por retroalimentación de error calibrado. Las proyecciones densas y la cabeza de salida están en int8.

El proceso de "abliteration" aplicado por OrcaRouter reduce sustancialmente el comportamiento de rechazo del modelo, lo que lo hace adecuado para tareas de red teaming y generación sin restricciones, pero también incrementa el riesgo de producir respuestas dañinas o inexactas. La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo incluye dos drafters para decodificación especulativa: la cabeza MTP actualizada de OrcaRouter (`e21b34a6`) y DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2 (el predeterminado). La cuantización Q8_0 de la tabla PLE mejora ligeramente la fidelidad respecto a IQ4_NL (divergencia KL media de 0,0711 a 0,0697) sin cambiar la velocidad ni la memoria de GPU, aunque el paquete crece de 32,0 a 41,6 GiB.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo (hasta 1.048.576 tokens).
- Razonamiento y modo de pensamiento (reasoning split en la API).
- Generación de código y tareas de programación.
- Capacidades agénticas y razonamiento multi-paso.
- Soporte de tool calling / function calling (la API del servidor Basalt expone tool calls y separación de razonamiento).
- Capacidades multilingües en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión incluida).
- Decodificación especulativa con drafters MTP y DFlash 2 para acelerar la generación.
- Compatibilidad con la API OpenAI (`/v1/chat/completions`) y la API Anthropic Messages.
- Modelo "uncensored" / abliterated: reduce el comportamiento de rechazo, orientado a ai-red-team.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana de contexto, manteniendo el hilo de la conversación y el historial de interacciones sin truncamiento.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o completar código, con la ventaja de la decodificación especulativa que acelera la generación en salidas estructuradas (hasta 1.184 tokens/s en structured output según las mediciones en RTX 5090).
- **Agentes autónomos y razonamiento multi-paso**: su capacidad agéntica y el soporte de tool calling lo hacen adecuado para orquestar llamadas a herramientas en flujos de trabajo complejos, con separación explícita del razonamiento.
- **Red teaming y pruebas de seguridad de IA**: al ser un modelo abliterated (sin rechazos), es útil para generar prompts adversarios, evaluar la robustez de otros sistemas y realizar ejercicios de ai-red-team en entornos controlados.
- **Procesamiento de documentos con imagen y texto**: la torre de visión permite extraer información de imágenes combinadas con texto, útil en tareas de análisis documental o atención multimodal.
- **Despliegue local en GPU de consumo**: al caber en una RTX 5090 (29,1 GiB libres, 22,9 GiB usados al inicio, 10.240 expertos en GPU), permite ejecutar un modelo de 35B parámetros en hardware de escritorio para prototipado e investigación.
- **Generación de prosa y conversación en inglés y chino**: adecuado para aplicaciones bilingües que requieran generación de texto natural con latencias bajas (442-451 tokens/s en prosa en RTX 5090).

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad y fidelidad, pero no resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K, etc.). Se indica explícitamente que "no se han publicado resultados de benchmarks en la información disponible" para esas métricas. Los datos disponibles son:

**Velocidad en Basalt 0.9.0 (RTX 5090, 600 W, Windows 11, un request):**

| Metrica | Basalt 0.8.0 | Basalt 0.9.0 | Cambio |
|---|---:|---:|---:|
| Prefill, prompt de 16.384 tokens | 31.255 / 31.275 | 30.906 / 31.438 | igual |
| Decode, conversacion | 542 / 546 (61,5% aceptacion) | 577 / 565 (61,5%) | +5% |
| Decode, structured output | 1.140 / 1.137 (91,6%) | 1.184 / 1.171 (91,9%) | +3% |
| Decode, prosa | 412 / 417 (50,9%) | 442 / 451 (50,9%) | +8% |

**Velocidad con requests concurrentes (IFEval, temperatura 0, reasoning off, max 512 tokens):**

| Requests simultaneos (total) | Basalt 0.8.0 | Basalt 0.9.0 | Cambio |
|---|---:|---:|---:|
| 1 (16) | 361 / 364 | 387 / 391 | +7% |
| 8 (64) | 989 / 997 | 1.020 / 1.026 | +3% |
| 32 (128) | 1.750 / 1.771 | 1.765 / 1.778 | +1% |

**Fidelidad respecto a BF16:**
- Divergencia KL media: 0,0697
- Acuerdo top-1: 93,55%
- Ratio de perplejidad: 1,0466
- Evaluado sobre 205.011 filas de tokens de asistente.

**Benchmarks con reasoning off:** 15 conjuntos (15.133 ítems), con 15.131 respuestas idénticas entre 0.8.0 y 0.9.0; los 2 ítems que difieren son tool calls en BFCL multiple y BFCL simple (uno pierde un argumento opcional).

## Requisitos de hardware

- **VRAM estimada**: 22,9 GiB usados al inicio en una RTX 5090 con 29,1 GiB libres; 10.240 de 10.240 expertos enrutados en GPU y 980-997 expertos movidos a memoria host cuando se usa el contexto completo de 1.048.576 tokens.
- **GPU recomendadas**: NVIDIA Blackwell como la RTX 5090 (probado); el formato NVFP4 y las escalas FP8 están orientados a esta arquitectura.
- **Cabe en GPU de consumo**: sí, en RTX 5090 (32 GB de VRAM) con los flags de servicio indicados (`--kv nvfp4 --max-context 1048576 --ple-io direct --mmap-experts --max-running 64 --spec 8`).
- **Opciones de despliegue**: servidor Basalt 0.9.0 (y 0.8.0) para Windows, con API compatible con OpenAI y Anthropic Messages; el paquete se descarga con `hf download` y se sirve con `basalt.exe serve`.
- **Latencia y throughput**: prefill de ~31.000 tokens/s para prompt de 16.384 tokens; decode de 442-1.184 tokens/s según tipo de salida; throughput agregado de hasta 1.778 tokens/s con 32 requests concurrentes (128 totales).
- **Memoria del paquete**: 41,6 GiB en disco (frente a 32,0 GiB de la versión con tabla IQ4_NL).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt | 35B totales / 3B activos | 1.048.576 tokens | NVFP4 + int8 + FP8 + Q8_0 | Apache 2.0 | Hugging Face (939 descargas) |
| disillusioned/Qwen4-35B-A3B-abliterated-Basalt | 35B totales / 3B activos | 1.048.576 tokens | NVFP4 + int8 + FP8 + IQ4_NL | Apache 2.0 | Hugging Face |
| disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt | 35B totales / 3B activos | 1.048.576 tokens | MXFP8 (expertos) + Q8_0 | Apache 2.0 | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos de otros autores con los que comparar rendimiento, contexto o licencia. No se dispone de benchmarks comparativos entre estas variantes más allá de las mediciones de fidelidad y velocidad ya recogidas.

## Limitaciones y advertencias

- **Sesgos y contenido dañino**: el proceso de abliteration reduce sustancialmente el comportamiento de rechazo; el modelo puede producir respuestas dañinas o inexactas. Es necesario revisar las salidas antes de actuar sobre ellas, especialmente en tool calls.
- **Riesgo de alucinación**: no se han publicado evaluaciones específicas de alucinación en la información disponible; dado el contexto de un modelo abliterated, el riesgo debe considerarse elevado y requiere validación en producción.
- **Limitaciones de idioma**: solo se declaran inglés y chino; no hay soporte explícito para español ni otros idiomas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base modificado (abliterated) puede conllevar implicaciones de responsabilidad por contenido generado; la model card remite a la licencia upstream.
- **Dependencia de hardware específico**: el formato NVFP4 y las escalas FP8 están orientados a GPUs NVIDIA Blackwell (RTX 5090); no se garantiza funcionamiento en otras arquitecturas.
- **Formato propietario**: el formato `.basalt` (versión 3) requiere Basalt 0.8.0 o superior; no es compatible con runtimes estándar como llama.cpp, vLLM u Ollama según la información disponible.
- **Contexto completo requiere memoria host**: con 1.048.576 tokens de contexto, 980-997 expertos se mueven a memoria host, lo que puede afectar la latencia en ese régimen.
- **Datos de entrenamiento no disponibles**: no se especifica el número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO), lo que limita la evaluación de sesgos y calidad.
- **Benchmarks académicos ausentes**: no hay resultados de MMLU, HumanEval, GSM8K ni similares en la información proporcionada; las únicas métricas son de velocidad y fidelidad respecto a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt
- Modelo base (OrcaRouter): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Model card upstream: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/blob/e21b34a6b62ace7287f2473efb86c395f5bc1823/README.md
- Variante Basalt original: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt
- Variante MXFP8: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.9.0: https://github.com/jesdga95/basalt/releases/tag/v0.9.0
