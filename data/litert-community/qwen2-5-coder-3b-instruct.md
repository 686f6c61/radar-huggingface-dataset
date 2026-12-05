# litert-community/Qwen2.5-Coder-3B-Instruct

## Resumen

Qwen2.5-Coder-3B-Instruct (LiteRT-LM) es una variante cuantizada y empaquetada del modelo Qwen2.5-Coder-3B-Instruct de Alibaba Qwen, adaptada por la comunidad litert-community para su ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El modelo original es un transformer decoder-only de 3B parámetros especializado en generación y razonamiento de código, y esta versión lo redistribuye en formato `.litertlm` con cuantización dinámica de pesos a int8 y activaciones fp32, lo que reduce el artefacto a 3,4 GB.

La relevancia de esta ficha no reside en el modelo base, ampliamente conocido, sino en el empaquetado: LiteRT-LM permite ejecutar inferencia local en CPU, GPU (OpenCL) y aceleradores móviles sin depender de la nube. Las mediciones publicadas muestran que en un Galaxy S26 con Snapdragon 8 Elite Gen 5 el backend GPU alcanza 403-423 tok/s de prefill y 16,3-16,5 tok/s de decode con un pico de RSS de 864 MB, frente a los 3934 MB del backend CPU.

Es, por tanto, una opción interesante para asistentes de código embebidos, autocompletado en IDE sin conexión y aplicaciones Android o de escritorio que necesiten privacidad total y baja latencia sin sacrificar un modelo de código competente. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), empaquetado LiteRT-LM |
| Parametros totales | 3B (modelo base Qwen2.5-Coder-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el artefacto no declara contexto; el modelo base Qwen2.5-Coder-3B soporta 32 768 tokens nativos, ampliable, pero este dato no figura en la model card de LiteRT-LM) |
| Tipos de cuantizacion | dynamic_wi8_afp32 (pesos int8 dinamicos, activaciones fp32) |
| Idiomas soportados | en (segun metadatos; el modelo base es multilingue pero la card declara solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (artefacto `Qwen2.5_Coder_3B_It.litertlm`, 3,4 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-3B-Instruct, un transformer decoder-only con atención causal estándar, entrenado por Alibaba Qwen sobre un corpus masivo de código y texto, con fases de preentrenamiento, ajuste supervisado y optimización por preferencias (DPO/RLHF según la documentación del modelo base). Esta variante no reentrena el modelo: aplica una receta de cuantización dinámica (`dynamic_wi8_afp32`) que convierte los pesos a int8 en tiempo de carga mientras mantiene las activaciones en fp32, preservando en gran medida la calidad del original a cambio de un artefacto de 3,4 GB.

La innovación técnica del empaquetado es la integración con LiteRT-LM, el runtime de Google para modelos en dispositivo. Según las mediciones publicadas, el backend GPU (OpenCL) ejecuta el grafo completo (1603/1603 operaciones en decode y 1452/1452 en prefill), lo que explica la mejora de 2,2-2,7× en prefill y 1,2-1,4× en decode frente a CPU, además de un pico de memoria 4,6× menor. No se documentan técnicas como decodificación especulativa ni atención lineal en esta variante.

## Capacidades

- Generación de código en múltiples lenguajes de programación (herencia del modelo base Qwen2.5-Coder).
- Razonamiento sobre código: explicación, refactorización, depuración y generación de tests.
- Relleno de código (code completion) en entornos de edición, gracias a la baja latencia del backend GPU.
- Generación de texto general y respuesta a instrucciones en formato chat (modelo Instruct).
- Capacidades matemáticas básicas y razonamiento de varios pasos, limitadas por el tamaño de 3B.
- Soporte multilingüe en el modelo base, aunque la card declara únicamente inglés.
- Ejecución totalmente local y offline, sin tool calling documentado en esta variante.
- No se documentan capacidades de visión, audio ni modo thinking en esta ficha.

## Casos de uso

- Autocompletado de código en IDE de escritorio: el modelo puede integrarse en un plugin local (por ejemplo, mediante el runtime LiteRT-LM) para sugerir líneas y bloques mientras el desarrollador escribe, con TTFT de 0,21 s en GPU de Apple M4 Max y sin enviar código a la nube.
- Asistente de código en Android: aplicaciones móviles pueden embeber el artefacto `.litertlm` y ofrecer explicaciones o correcciones de fragmentos de código con 16 tok/s de decode y 864 MB de RSS en un Snapdragon 8 Elite Gen 5.
- Revisión de código en CI/CD con privacidad: ejecutar el modelo en runners locales para generar resúmenes de diffs, detectar patrones sospechosos o redactar mensajes de commit, evitando filtraciones de propiedad intelectual.
- Educación y tutoriales interactivos: un entorno de aprendizaje puede generar ejemplos de código y explicaciones paso a paso en local, con coste marginal cero y sin dependencia de API.
- Prototipado rápido en portátiles sin GPU dedicada: con 121 tok/s de prefill y 26,7 tok/s de decode en CPU de M4 Max, es viable para tareas interactivas de generación de scripts y snippets.
- Herramientas de documentación técnica: generar docstrings, comentarios y documentación de API a partir del código fuente en pipelines batch ejecutados en dispositivo.
- Aplicaciones de escritorio con requisitos de privacidad (sanidad, legal, banca): el modelo procesa código y texto sensible sin salir del equipo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican mediciones de rendimiento de inferencia del empaquetado LiteRT-LM:

| Plataforma | Backend | Prefill (tok/s) | Decode (tok/s) | TTFT (s) | Init (s) | Peak RSS (MB) |
|---|---|---|---|---|---|---|
| Apple M4 Max | CPU | 121 | 26,7 | 2,16 | no disponible | no disponible |
| Apple M4 Max | GPU | 1320 | 77,8 | 0,21 | no disponible | no disponible |
| Galaxy S26 (Snapdragon 8 Elite Gen 5) | GPU (OpenCL) | 403-423 | 16,3-16,5 | 0,59-0,61 | 4,3-4,9 | 864 |
| Galaxy S26 (Snapdragon 8 Elite Gen 5) | CPU (XNNPACK) | 159-187 | 12,1-13,6 | 1,26-1,49 | 3,6-4,6 | 3934 |

Las mediciones de M4 Max usan `litert-lm benchmark -p 256 -d 256 --runs 3 --cache no` (litert-lm 0.15.0); las de Galaxy S26 usan `litert_lm_advanced_main` de litert-lm v0.16.0 con un prompt fijo de 223 tokens.

## Requisitos de hardware

- VRAM/RAM: el artefacto ocupa 3,4 GB en disco; el pico de RSS medido es de 864 MB en GPU móvil y 3934 MB en CPU móvil. En escritorio se recomienda al menos 4-6 GB de RAM libre para CPU y 2 GB de VRAM para GPU.
- GPU recomendadas: cualquier GPU compatible con OpenCL en Android (Snapdragon 8 Elite Gen 5 validado) y GPU de Apple (M4 Max validado). No se documentan pruebas en A100, H100 ni RTX 4090, aunque el runtime LiteRT-LM está orientado a edge, no a servidor.
- Cabe en GPU consumer: sí, en el sentido de que está diseñado para GPUs integradas y móviles; en una RTX 4090 sobraría memoria pero no es el target del runtime.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm` y `litert_lm_advanced_main`), con backends CPU (XNNPACK) y GPU (OpenCL). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: TTFT de 0,21 s (M4 Max GPU) y 0,59-0,61 s (Galaxy S26 GPU); decode de 77,8 tok/s (M4 Max GPU) y 16,3-16,5 tok/s (Galaxy S26 GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct (LiteRT-LM) | 3B | no disponible | `.litertlm` (int8) | Apache 2.0 | On-device, edge |
| Qwen2.5-Coder-3B-Instruct (original) | 3B | 32 768 (segun modelo base) | safetensors | Apache 2.0 | Servidor/GPU |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32 768 (segun modelo base) | safetensors, GGUF | Apache 2.0 | Edge y servidor ligero |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16 384 (segun modelo base) | safetensors | DeepSeek License | Código, servidor ligero |

La comparativa de rendimiento de calidad entre estos modelos no está disponible en la información proporcionada; solo se dispone de métricas de inferencia para la variante LiteRT-LM.

## Limitaciones y advertencias

- El modelo base de 3B tiene capacidad limitada para razonamiento complejo, matemáticas avanzadas y contextos de código muy extensos; puede fallar en tareas que un modelo de 7B o superior resolvería.
- Riesgo de alucinación en APIs, nombres de funciones y librerías, especialmente en lenguajes poco representados en el corpus de entrenamiento.
- La model card declara únicamente inglés como idioma soportado, aunque el modelo base es multilingüe; el rendimiento en castellano no está validado en esta variante.
- La longitud de contexto efectiva del artefacto `.litertlm` no se documenta; podría estar limitada por el runtime o por la memoria del dispositivo, no solo por el modelo base.
- El formato `.litertlm` está atado al runtime LiteRT-LM; no es portable a vLLM, llama.cpp u otros motores sin conversión.
- Las mediciones de rendimiento corresponden a hardware concreto (M4 Max, Galaxy S26) y a versiones específicas del runtime (0.15.0 y 0.16.0); los resultados en otros SoC pueden diferir sustancialmente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen2.5-Coder y las dependencias del runtime LiteRT-LM.
- El pico de RSS en CPU móvil (3934 MB) puede provocar cierres por falta de memoria en dispositivos Android de gama media; se recomienda el backend GPU.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen2.5-Coder-3B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Documentación de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- Ejemplos de aplicaciones: https://github.com/google-ai-edge/litert-samples
