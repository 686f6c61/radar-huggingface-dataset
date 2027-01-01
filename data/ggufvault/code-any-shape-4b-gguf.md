# ggufvault/code-any-shape-4b-GGUF

## Resumen
`code-any-shape-4b-GGUF` es la versión cuantizada en formato GGUF del modelo multimodal `Dyfcalid/code-any-shape-4b`, publicado por el usuario `ggufvault`. Se trata de un modelo de 4,54 mil millones de parámetros (según la model card; 4.205.751.296 parámetros según los metadatos del Hub) orientado a la generación de código y a tareas de imagen-a-texto-a-forma 3D/CAD, con capacidad de visión. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con linaje declarado en `Qwen/Qwen3.5-4B`.

El modelo resuelve la necesidad de ejecutar localmente un modelo multimodal capaz de generar código a partir de entradas visuales y textuales (program synthesis, CAD, 3D), empaquetado en cuantizaciones estáticas de tipo K-Quant (`Q6_K`, `Q5_K_M`, `Q4_K_M`) compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su relevancia actual radica en ofrecer una alternativa ligera y ejecutable en hardware consumer para tareas de código asistido por visión, sin depender de APIs en la nube.

La licencia Apache 2.0 y el soporte de plantilla ChatML con tool calling lo hacen apto para integración en pipelines de desarrollo. El repositorio ocupa 10,1 GB e incluye proyecciones multimodales (`mmproj`). El idioma declarado es únicamente inglés (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con visión) |
| Parametros totales | 4.54B (model card); 4.205.751.296 (metadatos Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estáticas); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para visión); transformers |

## Arquitectura y entrenamiento
El modelo base `Dyfcalid/code-any-shape-4b` emplea la arquitectura `Qwen3_5ForConditionalGeneration`, derivada de `Qwen/Qwen3.5-4B`, un transformer multimodal con torre de visión que permite entradas de imagen y vídeo (la plantilla Jinja hace referencia a `image_pad` y `video_pad`). El modelo resultante está entrenado o ajustado sobre el dataset `Dyfcalid/CAS-600K` (600.000 ejemplos según el nombre del dataset) y etiquetado para tareas de `image-to-3d`, `cad`, `code-generation` y `program-synthesis`.

El proceso de cuantización corre a cargo de `ggufvault` mediante conversión K-Quant estática con llama.cpp. La calibración usó el corpus `bartowski_v6`, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multiturno, tool calling, razonamiento matemático y código. No se documenta en la información disponible el número de tokens de entrenamiento previo, ni si hubo RLHF/DPO en el modelo base. La plantilla de chat es ChatML (Qwen / Thinking-Ready) con `--jinja`, compatible con etiquetas think.

## Capacidades
- Generación de texto y código en inglés, con orientación a program synthesis y generación de código.
- Capacidad multimodal: pipeline `image-text-to-text`, con soporte de imagen y vídeo según la plantilla Jinja.
- Tareas de imagen-a-3D y CAD (`image-to-3d`, `cad`) según las etiquetas del repo.
- Soporte de tool calling / function calling mediante el bloque `<tool_call>` en la plantilla ChatML.
- Soporte de razonamiento en modo "thinking" (plantilla Thinking-Ready, etiquetas think).
- Conversacional multiturno (tag `conversational`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso
- Asistente de diseño asistido por visión: a partir de una captura o boceto de una pieza, el modelo puede generar código o especificaciones para reconstruirla en 3D o como operación CAD. Es adecuado por su pipeline `image-text-to-text` y las etiquetas `image-to-3d` y `cad`.
- Generación de código en desarrollo local: integrar el GGUF en llama.cpp u Ollama para autocompletar y generar fragmentos de código en el editor, aprovechando las cuantizaciones Q4_K_M/Q5_K_M para correr en GPU consumer.
- Automatización de pipelines de CI/CD con tool calling: usar el bloque `<tool_call>` para que el modelo invoque herramientas de construcción, tests o formateadores en flujos multi-paso.
- Prototipado de program synthesis a partir de entradas multimodales: convertir diagramas o pantallas de especificaciones en esqueletos de código en entornos de investigación, dado el entrenamiento sobre el dataset CAS-600K.
- Despliegue en escritorio vía LM Studio o Jan: para desarrolladores que necesitan un modelo local sin conexión con capacidad de visión y código, usando `mmproj` para la torre visual.
- Servicio de chat con razonamiento: en Open WebUI o interface similar, configurando el modo thinking para problemas de matemáticas o lógica (por la inclusión de gsm8k en la calibración).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una referencia a una figura de benchmarks del modelo base `Qwen/Qwen3.5-4B` (imagen externa), pero no se proporcionan cifras numéricas en el texto extraído, por lo que no se recogen aquí. No se han publicado métricas específicas del proceso de cuantización ni de la pérdida de calidad respecto al modelo base.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita en la información; para un modelo de ~4,2–4,5B en GGUF, las cuantizaciones Q4_K_M, Q5_K_M y Q6_K se sitúan habitualmente en el rango de pocos GB, pero no hay cifras concretas en el repo analizado.
- GPU recomendadas: no disponible. Compatible con llama.cpp, por lo que puede ejecutarse en GPU consumer (RTX serie 30/40) y en Apple Silicon, aunque no se confirman modelos concretos.
- Capacidad en GPU consumer: sí, es el caso de uso declarado (Ollama, LM Studio, llama.cpp), pero sin cifras de VRAM verificadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-any-shape-4b-GGUF | 4.54B (card) / 4.21B (Hub) | no disponible | texto + imagen/vídeo, imagen-a-3D, CAD | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (base upstream) | ~4B | no disponible | texto (base) | no especificada en esta información | Hugging Face |
| Dyfcalid/code-any-shape-4b (base) | ~4B | no disponible | multimodal | Apache 2.0 (según repo GGUF) | Hugging Face |

No se dispone de modelos comparables adicionales con datos verificados en la información proporcionada.

## Limitaciones y advertencias
- Idioma: solo declarado inglés (`en`); no se garantiza buen rendimiento en castellano ni en otros idiomas.
- Sesgos: no documentados en la información proporcionada.
- Riesgo de alucinación: propio de modelos generativos; no se aportan evaluaciones de fiabilidad del modelo, por lo que conviene validar código y geometrías generadas antes de usarlas en producción.
- Longitud de contexto: no disponible, por lo que no puede garantizarse manejo de conversaciones largas o repositorios extensos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las restricciones de la librería upstream (Qwen) y del dataset `Dyfcalid/CAS-600K`, no detalladas en la información.
- Cuantización: el modelo GGUF es una transformación del base; no hay datos de pérdida de calidad por cuantización (perplejidad o benchmarks), así que el impacto de Q4_K_M sobre el rendimiento real no está verificado.
- Calibración: la calibración K-Quant se realizó con un corpus mixto que incluye datos de código y matemáticas, pero no se reporta su efecto en tareas multimodales o de 3D/CAD.
- Restricciones de la plantilla: las imágenes no se permiten en mensajes de sistema ni de vídeo en sistema según la plantilla Jinja, lo que condiciona su uso en ciertos pipelines.
- La información procedente de búsqueda web no guarda relación con el modelo y no se ha considerado.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Variantes iMatrix: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de entrenamiento: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Organización: https://huggingface.co/ggufvault
