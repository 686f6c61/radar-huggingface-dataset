# idopinto/Wonda-Qwen3-14B-nt-V2-gt2-e3

## Resumen

Wonda-Qwen3-14B-nt-V2-gt2-e3 es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3-14B desarrollado por Ido Pinto (idopinto) como parte del proyecto WONDA, presentado en el articulo "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026). El modelo esta especializado en una tarea muy concreta: generar invariantes de bucle para programas en C que permitan a un verificador simbolico (UAutomizer) demostrar propiedades de asercion de forma mas rapida.

El problema que resuelve es el cuello de botella de la verificacion formal de programas: los verificadores simbolicos dependen de anotaciones manuales (invariantes de bucle) para demostrar propiedades, y generarlas automaticamente de forma util es dificil. WONDA entrena modelos pequenos (SLM) con datos curados de invariantes de calidad, y este checkpoint concreto emplea la version V2 del dataset con grado de calidad mayor o igual a 2, entrenado durante 3 epocas.

El modelo tiene 14.768.307.200 parametros (14B), se distribuye bajo licencia Apache 2.0 y se entrena en modo no-thinking (sin etiquetas think). Su salida es un unico objeto JSON con un marcador de bucle y una expresion booleana en C. Es relevante para investigadores en verificacion formal y para equipos que construyan pipelines de verificacion automatica de codigo C.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer decoder-only de 14B parametros, y se somete a un ajuste fino completo (no LoRA) durante 3 epocas sobre la version V2 del dataset Wonda-Training-Dataset-Full, restringido a invariantes con grado de calidad mayor o igual a 2. El entrenamiento se realiza con TRL y sigue un esquema de SFT (supervised fine-tuning) sobre pares de programa C instrumentado y respuesta JSON con el invariante.

La innovacion principal no reside en la arquitectura del modelo sino en la curacion de datos: el articulo sostiene que "no todos los invariantes son iguales" y que filtrar por calidad del invariante (grado >= 2) acelera la verificacion. El modelo se entrena en modo no-thinking (enable_thinking=False), de modo que no emite etiquetas think ni cadenas de razonamiento intermedias, sino directamente el objeto JSON de salida. El pipeline completo incluye el verificador UAutomizer en el bucle para medir metricas de verificacion.

## Capacidades

- Generacion de invariantes de bucle para programas en C instrumentados con marcadores INVARIANT_MARKER_k.
- Salida estructurada en un unico objeto JSON con las claves "marker" y "content" (expresion booleana en C).
- Razonamiento sobre propiedades de asercion y construccion de invariantes inductivos.
- Comprension de programas C con aserciones y marcadores de bucle.
- Modo no-thinking: respuestas directas sin cadenas de razonamiento.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Verificacion formal automatizada de programas C: el modelo genera invariantes que se inyectan en UAutomizer para demostrar aserciones, reduciendo el tiempo end-to-end de verificacion (de 183,6 s a 162,9 s en el split Hard de InvBench).
- Integracion en pipelines de CI/CD para verificacion de codigo: cada commit puede pasar por un paso que genere invariantes y ejecute el verificador, detectando violaciones de propiedades antes del despliegue.
- Investigacion en verificacion de programas: servir como baseline reproducible para experimentos sobre curacion de datos e invariantes, con codigo y dataset publicos.
- Generacion de anotaciones asistida para ingenieros de verificacion: el modelo propone invariantes candidatos que el ingeniero revisa y refina, reduciendo el esfuerzo manual.
- Docencia en metodos formales: ejemplos de invariantes de bucle generados automaticamente para ilustrar tecnicas de verificacion.
- Benchmarking de SLM en tareas de verificacion: comparar el efecto de la curacion de datos (grado >= 2) frente a otros checkpoints del proyecto WONDA.

## Benchmarks y rendimiento

Resultados en el split Hard de InvBench, media de 3 ejecuciones, modelo base frente a este modelo (segun la model card):

| Metrica | Base (Qwen3-14B) | Este modelo |
|---|---|---|
| Correct (%) | 36,3 | 43,4 |
| Speedup rate (%) | 13,6 | 18,4 |
| End-to-end VBP (s) | 183,6 | 162,9 |

Baseline solo verificador: 193 s.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 28-30 GB para los 14,77B parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 15-16 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 8-10 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16; RTX 4090 (24 GB) para cuantizacion 8 bits o inferior.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizacion 8 bits o 4 bits; en GPUs de 16 GB solo con cuantizacion 4 bits.
- Opciones de despliegue: transformers (referencia de la model card), vLLM, TGI (el modelo esta etiquetado como text-generation-inference y endpoints_compatible), llama.cpp/Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo genera un maximo de 256 tokens nuevos por invocacion en el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Qwen3-14B-nt-V2-gt2-e3 | 14,77B | no disponible | Invariantes de bucle C | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Otros checkpoints WONDA | no disponible | no disponible | Invariantes de bucle C | Apache 2.0 | Hugging Face (proyecto idopinto) |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en generacion de invariantes de bucle para C; su rendimiento en tareas generales de texto puede degradarse respecto al modelo base.
- Entrenado en modo no-thinking: no genera cadenas de razonamiento; forzar thinking puede dar resultados fuera de distribucion.
- Riesgo de alucinacion: puede producir invariantes sintacticamente validos pero no inductivos o incorrectos, que el verificador rechazara.
- La salida debe validarse siempre con el verificador (UAutomizer); no se debe confiar en el invariante sin comprobacion.
- Idiomas soportados no documentados; el entrenamiento se centra en programas C y prompts en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del cumplimiento de la licencia del modelo base Qwen3-14B.
- Solo 16 descargas y 0 likes en el momento de la consulta: ecosistema limitado, poca validacion externa.
- No hay informacion sobre sesgos especificos ni sobre el tamano exacto del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/idopinto/Wonda-Qwen3-14B-nt-V2-gt2-e3
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Project page: https://idopinto.github.io/wonda-project-page/
