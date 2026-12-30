# bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF

## Resumen

V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF es una cuantización de 2 bits del modelo V-AI-35B-A3B, un derivado MoE de Qwen 4 35B-A3B entrenado y publicdo por Vikramjit Sarkar (usuario `bikramjitsarkar` en Hugging Face). El modelo está diseñado para ejecutarse en local con llama.cpp y LM Studio, ocupando un único archivo GGUF de 17,9 GB que cabe en una GPU de 16 GB de VRAM. Su propuesta central es un esquema de pesos híbrido inspirado en BitNet, con cuatro valores cuantizados (−1, 0, +1 y +2) codificados en 2 bits por peso.

El modelo parte de V-AI-35B-A3B (modelo base del mismo autor) y aplica un segundo entrenamiento sobre los expertos para adaptarlos a la cuantización de 2 bits, usando el modelo completo como profesor. Según la model card, V-AI Lite supera a la versión de 4 bits del mismo modelo en velocidad de generación (287 tok/s frente a 187 tok/s con el módulo Vikram MTP) y en tamaño (17,9 GB frente a 32,7 GB), manteniendo un rendimiento similar en tareas de código y depuración.

Está orientado a generación de código, uso de herramientas, razonamiento y visión (esta última mediante un archivo `mmproj` opcional de 0,9 GB). La licencia es Apache 2.0, el pipeline declarado es `image-text-to-text` y el idioma soportado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen 4 35B-A3B, cuantizada a 2 bits con esquema híbrido tipo BitNet (4 valores: −1, 0, +1, +2) |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (el autor indica 35B-A3B como base activa; el Hub cuenta ademas la tabla de vocabulario) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2_0 (2 bits por peso, imatrix), con archivo vision mmproj F16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mmproj GGUF F16 para vision, MTP GGUF separado |

## Arquitectura y entrenamiento

El modelo es una arquitectura mixture-of-experts (MoE) derivada de Qwen 4 35B-A3B, cuantizada a 2 bits con un esquema híbrido inspirado en BitNet denominado "ternary-hybrid". En lugar de los tres valores ternarios clásicos de BitNet (−1, 0, +1), añade un cuarto valor (+2), de modo que los cuatro valores caben en 2 bits por peso. La cuantización usa imatrix para calibrar los pesos.

El entrenamiento se realizó en dos fases según la model card. Primero se entrenó V-AI sobre 474 ejemplos de código, corrección de errores y uso de herramientas, elaborados y verificados por el autor. Después se entrenaron de nuevo los expertos para operar con 2 bits por peso, usando el V-AI completo como profesor y parte de las conversaciones de entrenamiento del propio V-AI como material de lecciones. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card menciona además un módulo de decodificación especulativa denomindo Vikram MTP (`Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF`, 1 GB), que se integra con las opciones `--spec-type draft-mtp` de llama.cpp para acelerar la generación.

## Capacidades

- Generación de texto y código, orientada a escribir funciones y aplicaciones completas.
- Corrección de errores (bug fixing) en aplicaciones reales.
- Uso de herramientas y function calling, compatible con agentes y razonamiento multi-paso.
- Razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (low / high) en el chat template.
- Capacidad de visión (image-text-to-text) al cargar el archivo `mmproj-V-AI-35B-A3B-v2-F16.gguf` de 0,9 GB.
- Modo de decodificación especulativa (MTP) mediante archivo separado para mayor velocidad.
- Solo inglés como idioma declarado.
- Compatible con endpoints de tipo OpenAI (`/v1`) en llama-server.

## Casos de uso

- Asistentes de código en local: el modelo puede integrarse en editores o agentes de programación usando la API OpenAI-compatible de llama-server, con la ventaja de que el código no sale de la máquina.
- Generación de aplicaciones y sitios web: según la model card, el modelo llega a escribir aplicaciones completas a 185-262 tok/s con Vikram MTP.
- Depuración automática de errores: la model card reporta 16/20 errores corregidos en una aplicación real (frente a 20/20 en la versión de 4 bits), lo que lo hace adecuado para pipelines de asistencia en corrección de bugs.
- Agentes con tool calling: soporte de function calling y razonamiento multi-paso, integrable en flujos tipo OpenCode.
- Análisis de imágenes y capturas en local: con el archivo mmproj opcional puede describir o procesar imágenes en tareas de código (por ejemplo, capturas de errores o diagramas de interfaz).
- Prototipado en equipos con 16 GB de VRAM: al ocupar 17,9 GB de archivo y poder ejecutarse en una GPU de 16 GB, es una opción para desarrollo local en estaciones de trabajo modestas.
- Evaluación de cuantizaciones de 2 bits en investigación: sirve como caso de estudio de entrenamiento de expertos para baja precisión tipo BitNet con un modelo MoE de 35B.

## Benchmarks y rendimiento

Datos reportados en la model card (medidos por el autor):

| Metrica | V-AI Lite | V-AI Mini | V-AI 4-bit |
|---|---|---|---|
| Velocidad (con Vikram MTP) | 287 tok/s | 273 tok/s | 187 tok/s |
| Velocidad sin MTP | ~118 tok/s | no disponible | no disponible |
| Tareas de codigo resueltas | 128 / 160 | 127 / 160 | 127 / 160 |
| Bugs corregidos en app real | 16 / 20 | 16 / 20 | 20 / 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ejecutable en una GPU de 16 GB de VRAM según prueba del autor con el archivo Q2_0 de 17,9 GB; con vision añadir aproximadamente 0,9 GB y con Vikram MTP unos 1 GB adicionales.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que lo ejecutó en una tarjeta de 16 GB. Tarjetas de gama consumer con 16 GB o más (por ejemplo, RTX 4090 24 GB o RTX 4080 16 GB) son candidatas razonables por tamaño, aunque no están listadas explícitamente.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB de VRAM o más, según la model card.
- Opciones de despliegue: llama.cpp (build b13043 o superior), llama-server, LM Studio (motor llama.cpp 2.90+), OpenCode. Ollama 0.40.16 no carga estos GGUF de Qwen 4 según la model card.
- Latencia y throughput estimados: 287 tok/s en la prueba de velocidad con Vikram MTP, 185-262 tok/s generando aplicaciones, ~118 tok/s sin MTP (equipo del autor, hardware no especificado).

## Comparativa con modelos similares

| Modelo | Archivo | Tamaño | Velocidad (MTP) | Código | Bugs corregidos | Licencia |
|---|---|---|---|---|---|---|
| V-AI Lite (este) | Q2_0 GGUF | 17,9 GB | 287 tok/s | 128/160 | 16/20 | Apache 2.0 |
| V-AI Mini | Q2_0 GGUF | 15,0 GB | 273 tok/s | 127/160 | 16/20 | Apache 2.0 |
| V-AI 4-bit | GGUF 4 bits | 32,7 GB | 187 tok/s | 127/160 | 20/20 | Apache 2.0 |

No hay en la informacion disponible comparativas con modelos de terceros.

## Limitaciones y advertencias

- Solo inglés declarado; no hay soporte multilingüe documentado.
- La cuantización a 2 bits degrada la precisión: en corrección de bugs la versión Lite obtiene 16/20 frente a 20/20 de la de 4 bits.
- Riesgo de alucinación inherente a modelos de 2 bits entrenados con conjuntos pequeños (474 ejemplos en la primera fase); no se documentan evaluaciones de seguridad ni sesgos.
- No se especifica la longitud de contexto soportada, lo que limita planificar contextos largos en producción.
- Ollama no es compatible en su versión 0.40.16 según la model card; hay que usar llama.cpp o LM Studio.
- El modelo es una cuantización de un derivado de Qwen 4; la calidad final depende del modelo base `bikramjitsarkar/V-AI-35B-A3B`.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de Qwen 4 original.
- Los datos de rendimiento son mediciones del autor en su propio equipo; no han sido reproducidos por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF
- Modelo base: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- V-AI Mini: https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF
- V-AI 4-bit: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- Vikram MTP: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- V Studio: https://myvstudio.xyz
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- YouTube del autor: https://www.youtube.com/@IamVikramjit
- Buy Me a Coffee: https://buymeacoffee.com/vikramjit
