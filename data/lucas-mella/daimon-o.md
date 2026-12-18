# lucas-mella/Daimon-O

## Resumen

Daimon-O es un sistema de inferencia local que combina cuatro modelos abiertos en un único endpoint compatible con la API de OpenAI (`http://127.0.0.1:8010`), expuesto bajo el nombre de modelo `daimon-o`. Lo desarrolla el autor lucas-mella para el proyecto Daimon y no redistribuye pesos: el repositorio contiene un instalador que descarga cada modelo desde el repositorio de su autor original, fijado a un commit y verificado por tamaño y SHA-256. La selección de qué modelo responde se realiza mediante una regla fija sobre el último mensaje del usuario, no mediante un modelo enrutador adicional.

El conjunto está formado por Gemma 4 E2B (Google, Q4_0) para conversación, GLM-OCR (Z.ai, Q8_0) para lectura de texto en capturas, Qwen3-VL 2B (Qwen, Q4_K_M) para descripción de imágenes y Mellum 2.1 Thinking (JetBrains, Q4_K_M con MTP) para programación. La configuración de referencia está ajustada a una GPU NVIDIA GTX 1650 de 4 GB de VRAM, con un consumo aproximado de 3,4 GB de VRAM y 10 GB de RAM con los cuatro modelos cargados, y requiere 17 GB de disco libre (14,6 GB de descarga de modelos más el motor).

Su relevancia radica en ofrecer un stack agéntico multimodal (conversación, código, OCR y visión) ejecutable íntegramente en local sobre hardware de consumo, con licencias permisivas (Apache-2.0 y MIT) y sin dependencia de servicios en la nube. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB porque solo aloja scripts e instalador, no pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cuatro modelos: Gemma 4 E2B (conversación), GLM-OCR (OCR), Qwen3-VL 2B (visión), Mellum 2.1 Thinking (código); enrutado por regla fija sobre el último mensaje |
| Parametros totales | No disponible como cifra agregada; Mellum 2.1 Thinking es 12B-A2.5B (MoE), Qwen3-VL 2B es 2B, Gemma 4 E2B y GLM-OCR sin cifra explícita en la información disponible |
| Parametros activos | 2,5B en Mellum 2.1 Thinking (12B-A2.5B); no aplica al resto |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (Gemma 4 E2B), Q8_0 (GLM-OCR), Q4_K_M (Qwen3-VL 2B y Mellum 2.1 Thinking, este último con MTP) |
| Idiomas soportados | Inglés y español (según metadatos del repo); idiomas del resto de modelos no detallados |
| Licencia | Apache-2.0 (repo); componentes: Apache-2.0 (Gemma 4 E2B, Qwen3-VL 2B, Mellum 2.1 Thinking) y MIT (GLM-OCR) |
| Formato de pesos | GGUF (todos los componentes), ejecutados con llama.cpp |

## Arquitectura y entrenamiento

Daimon-O no es un modelo entrenado ni un fine-tune, sino una capa de orquestación sobre cuatro modelos abiertos preentrenados por terceros. El enrutado es determinista: una conversación va a `daimon-charla` (Gemma 4 E2B), una petición de código o código/error pegado va a `mellum2.1` (Mellum 2.1 Thinking), y una imagen se procesa primero con `daimon-ocr` y `daimon-vista` y después responde uno de los dos modelos anteriores. Si el motor de código está ocupado o desactivado, responde el modelo de conversación.

El motor de inferencia es llama.cpp, con dos endpoints internos (`:8005` para los tres modelos de conversación/OCR/visión y `:8000` para Mellum) y un endpoint unificado `:8010` compatible con OpenAI. Mellum 2.1 Thinking emplea una arquitectura MoE (12B totales, 2,5B activos) con decodificación especulativa mediante MTP (multi-token prediction). No se dispone de información sobre datasets de entrenamiento, número de tokens, composición, ni procesos de RLHF o DPO, ya que el repositorio no entrena modelos propios.

## Capacidades

- Generación de texto conversacional multi-turno mediante Gemma 4 E2B.
- Generación de código y asistencia a la programación mediante Mellum 2.1 Thinking, con modo de razonamiento (etiquetas think) y decodificación especulativa MTP.
- OCR: extracción de texto de capturas de pantalla mediante GLM-OCR.
- Visión: descripción de imágenes mediante Qwen3-VL 2B.
- Procesamiento combinado de imagen y texto: la imagen se lee y describe, y luego responde el modelo de conversación o de código.
- API compatible con OpenAI: cualquier cliente OpenAI puede conectarse a `http://127.0.0.1:8010/v1` con el modelo `daimon-o`, o llamar a cada modelo por nombre (`daimon-charla`, `daimon-ocr`, `daimon-vista`, `mellum2.1`).
- Soporte de imágenes en formato `image_url` de OpenAI.
- Capacidades multilingües limitadas a inglés y español según los metadatos.
- Soporte de agentes y razonamiento multi-paso: el autor reporta resultados de "Agentic coding" en tareas de repositorio real, aunque las métricas de conversación dependen de módulos de conocimiento y calculadora de la app Daimon que no están en este repositorio.

## Casos de uso

- Asistencia a la programación en local: Mellum 2.1 Thinking resuelve peticiones de código y errores pegados sin salir de la máquina, con un rendimiento de 23-30 tok/s en una GTX 1650 y decodificación especulativa MTP para reducir latencia.
- Chat conversacional privado: Gemma 4 E2B gestiona conversaciones multi-turno en inglés y español con 62-71 tok/s en la máquina de referencia, sin enviar datos a la nube.
- Extracción de texto de capturas: GLM-OCR procesa capturas de pantalla en 16-20 s por imagen en CPU, útil para digitalizar documentación o tickets en un flujo local.
- Descripción y análisis de imágenes: Qwen3-VL 2B describe imágenes en 12-13 s por imagen en CPU, adecuado para preprocesar contenido visual antes de pasarlo al modelo de conversación o de código.
- Integración en pipelines de desarrollo: al exponer una API compatible con OpenAI en `127.0.0.1:8010/v1`, puede conectarse a clientes existentes (por ejemplo, el SDK de Python de OpenAI) para automatizar tareas de código o consultas en CI/local.
- Despliegue en hardware de consumo: el stack completo cabe en 3,4 GB de VRAM y 10 GB de RAM, lo que permite ejecutarlo en portátiles con GTX 1650 o similares, o en modo solo CPU (50 tok/s en chat, 13-42 tok/s en código, 22 GB de RAM con los cuatro modelos en un servidor de 16 vCPU).
- Evaluación de agentes de código en repositorios reales: el benchmark h60 (60 tareas de repositorio con tests ocultos) permite medir la tasa de resolución de tareas de programación agéntica en un entorno reproducible.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor | Fuente |
|---|---|---|---|---|
| Agentic coding | h60 (60 tareas de repositorio real, tests ocultos) | Tasks solved (%) | 21,7 | daimon.soy/blog/daimon-o/ |

Comparativas publicadas por el autor en el blog (gráficas, no tabla numérica completa):

| Modelo | Tasks solved (%) en programación |
|---|---|
| DeepSeek V4.1 Flash | 63,3 |
| Daimon-O | 21,7 |
| Gemma 4 E4B | 6,7 |

Rendimiento de velocidad en la máquina de referencia (GTX 1650, 4 GB VRAM):

| Tarea | Velocidad |
|---|---|
| Conversación | 62-71 tok/s |
| Código | 23-30 tok/s |
| Gemma 4 E4B (referencia) | 38-39 tok/s |

Visión en CPU: GLM-OCR 16-20 s por imagen; Qwen3-VL 12-13 s por imagen.

Nota del autor: la precisión de conversación depende de los módulos de conocimiento y calculadora de la app Daimon, que no están en este repositorio; los resultados completos están en el blog.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,4 GB con los cuatro modelos cargados en la configuración de referencia.
- GPU recomendada: NVIDIA GTX 1650 de 4 GB (máquina de referencia); requiere NVIDIA con driver 570 o superior. En GPUs mayores, el autor indica bajar `DAIMON_N_CPU_MOE` en la configuración.
- Modo solo CPU: disponible (`instalar --sin-placa`), más lento; probado una vez en un servidor alquilado sin GPU (16 vCPU AMD EPYC 9654, 64 GB): chat 50 tok/s, código 13-42 tok/s, imagen leída en 23 s, 22 GB de memoria con los cuatro modelos cargados. No probado en CPU de escritorio ni en máquinas con exactamente 16 GB de RAM.
- RAM: 32 GB en la máquina de referencia; uso aproximado de 10 GB.
- Disco: 17 GB libres (14,6 GB de descarga de modelos más el motor).
- SO: Linux x86_64 únicamente (Ubuntu en la referencia); sin soporte para Windows ni macOS.
- Dependencias: `python3` (3.11+), `curl`, `tar`, `git`.
- Opciones de despliegue: llama.cpp como motor, servido tras un endpoint compatible con OpenAI en `http://127.0.0.1:8010`; scripts `instalar`, `arrancar`, `estado` y `parar` para gestionar el ciclo de vida.
- Latencia y throughput: conversación 62-71 tok/s, código 23-30 tok/s en GTX 1650; OCR 16-20 s/imagen y visión 12-13 s/imagen en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en programación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daimon-O | Ensemble (12B-A2.5B MoE + 2B + Gemma 4 E2B + GLM-OCR) | No disponible | 21,7 % en h60 | Apache-2.0 | Repo de instalador en HF (0 descargas, 0 likes) |
| DeepSeek V4.1 Flash | No disponible | No disponible | 63,3 % en h60 | No disponible | No disponible en la información |
| Gemma 4 E4B | No disponible | No disponible | 6,7 % en h60 | No disponible | No disponible en la información |
| Gemma 4 E2B (componente) | No disponible | No disponible | No disponible | Apache-2.0 | HF (Google) |
| Mellum 2.1 Thinking (componente) | 12B-A2.5B MoE | No disponible | No disponible de forma aislada | Apache-2.0 | HF (JetBrains) |
| Qwen3-VL 2B (componente) | 2B | No disponible | No disponible | Apache-2.0 | HF (Qwen) |

La comparativa directa solo está disponible frente a DeepSeek V4.1 Flash y Gemma 4 E4B en el benchmark h60 reportado por el autor. No hay datos de contexto ni de otros benchmarks para construir una comparativa más completa.

## Limitaciones y advertencias

- Solo Linux x86_64; no hay configuración para Windows ni macOS.
- El modo solo CPU se probó una única vez en un servidor alquilado; no se ha validado en CPU de escritorio ni en máquinas con exactamente 16 GB de RAM.
- La configuración está ajustada a una GPU de 4 GB; en GPUs mayores hay que reducir `DAIMON_N_CPU_MOE` en la configuración.
- La precisión de conversación depende de módulos de conocimiento y calculadora de la app Daimon que no están incluidos en este repositorio, por lo que los resultados de conversación del blog no son reproducibles solo con este repo.
- El benchmark h60 está declarado por el autor y marcado como no verificado (`verified: false`); no procede de una evaluación independiente.
- La selección de modelo es una regla fija sobre el último mensaje, no un enrutador aprendido; puede fallar en peticiones ambiguas o mixtas.
- No se redistribuyen pesos: el instalador descarga desde repositorios de terceros fijados a un commit y valida tamaño y SHA-256; la disponibilidad depende de esos repositorios.
- Idiomas soportados: inglés y español según metadatos; no hay datos sobre cobertura de otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado en noviembre de 2026, actualizado en diciembre de 2026) sin adopción contrastada.
- Licencias de los componentes: Apache-2.0 y MIT, permisivas para uso comercial; sin embargo, las condiciones de cada modelo original deben verificarse en sus repositorios.
- No se dispone de información sobre sesgos, riesgo de alucinación ni límites de contexto de los modelos componentes en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lucas-mella/Daimon-O
- Blog del autor con metodología y resultados: https://daimon.soy/blog/daimon-o/
- Gemma 4 E2B it qat q4_0 GGUF (Google): https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- GLM-OCR GGUF (Z.ai): https://huggingface.co/ggml-org/GLM-OCR-GGUF
- Qwen3-VL 2B Instruct GGUF (Qwen): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- Mellum 2.1 12B-A2.5B Thinking GGUF (JetBrains): https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Proyecto Daimon: https://daimon.soy
