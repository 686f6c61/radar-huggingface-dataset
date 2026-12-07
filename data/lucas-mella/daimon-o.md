# lucas-mella/Daimon-O

## Resumen

Daimon-O es el modelo local del proyecto Daimon (daimon.soy), publicado por el desarrollador independiente lucas-mella. No es un modelo único ni un fine-tuning: es un ensemble de cuatro modelos abiertos de terceros, cada uno especializado en una tarea, servidos detrás de dos endpoints compatibles con la API de OpenAI. El repositorio de Hugging Face no redistribuye pesos; contiene exclusivamente el instalador que descarga cada archivo desde el repositorio de su autor original, fijado a un commit y verificado por tamaño y SHA-256.

La propuesta es ejecutar conversación, OCR, descripción de imágenes y programación agéntica en una GPU de 4 GB de VRAM (referencia: NVIDIA GTX 1650) sobre Linux x86_64, usando llama.cpp como motor de inferencia. El conjunto descarga 14,6 GB de pesos y, con todo cargado, ocupa aproximadamente 3,4 GB de VRAM y 10 GB de RAM.

Su relevancia está en el objetivo de despliegue: llevar un stack multimodal y de código a hardware consumer de gama baja con licencias permisivas (Apache-2.0 y MIT en todos los componentes) y una interfaz estándar OpenAI, lo que facilita integrarlo en herramientas existentes sin adaptadores propietarios. El rendimiento es modesto: en su benchmark propio de coding agéntico resuelve el 21,7 % de las tareas, frente al 63,3 % de un modelo frontera en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de cuatro modelos servidos por llama.cpp; no es una arquitectura única. Componentes: Gemma 4 E2B (conversación), GLM-OCR (OCR), Qwen3-VL 2B (visión) y Mellum 2.1 Thinking 12B-A2.5B (código, MoE) |
| Parámetros totales | No disponible como cifra agregada; componentes: Gemma 4 E2B, GLM-OCR (tamaño no especificado), Qwen3-VL 2B y Mellum 2.1 12B-A2.5B |
| Parámetros activos | Mellum 2.1: 2,5B activos sobre 12B totales (MoE). Resto de componentes: no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 (Gemma 4 E2B), Q8_0 (GLM-OCR), Q4_K_M (Qwen3-VL 2B), Q4_K_M + MTP (Mellum 2.1) |
| Idiomas soportados | Inglés y español |
| Licencia | Instalador: Apache-2.0. Componentes: Apache-2.0 (Gemma 4 E2B, Qwen3-VL 2B, Mellum 2.1) y MIT (GLM-OCR) |
| Formato de pesos | GGUF (todos los componentes) |

## Arquitectura y entrenamiento

Daimon-O no entrena ni modifica pesos: es una capa de orquestación sobre cuatro modelos GGUF de terceros ejecutados con llama.cpp. El endpoint `:8005` expone tres modelos bajo los nombres `daimon-charla` (Gemma 4 E2B, Q4_0, para conversación), `daimon-ocr` (GLM-OCR, Q8_0, para leer texto de capturas de pantalla) y `daimon-vista` (Qwen3-VL 2B, Q4_K_M, para describir imágenes). El endpoint `:8000` expone `mellum2.1` (Mellum 2.1 Thinking 12B-A2.5B, Q4_K_M con decodificación especulativa MTP, de JetBrains) para programación.

La innovación técnica no está en el entrenamiento sino en la configuración de despliegue: el instalador comprueba la máquina, descarga los pesos fijados a commit con verificación de integridad, y ajusta la distribución de capas entre GPU y CPU mediante la variable `DAIMON_N_CPU_MOE` para que un modelo MoE de 12B totales quepa en 4 GB de VRAM. El repositorio no documenta datos de entrenamiento, número de tokens ni procesos de RLHF/DPO de los componentes, ya que estos pertenecen a sus autores originales.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y español mediante `daimon-charla`.
- Programación y razonamiento de código con `mellum2.1`, que incluye modo de razonamiento previo a la respuesta (etiquetas think).
- OCR sobre capturas de pantalla mediante `daimon-ocr`.
- Descripción y comprensión de imágenes mediante `daimon-vista`, con entrada en formato `image_url` de la API OpenAI.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`), lo que permite usar el SDK oficial de Python y herramientas que hablen ese protocolo.
- Capacidad agéntica en tareas de repositorio reales, medida en el benchmark propio h60 (60 tareas con tests ocultos).
- Multilingüe limitado a inglés y español.
- No se documenta soporte explícito de function calling nativo ni de audio.

## Casos de uso

- Asistente de código en local para equipos con hardware modesto: `mellum2.1` permite autocompletar y resolver tareas de programación sin enviar código a la nube, con un MoE de 2,5B activos que cabe en 4 GB de VRAM repartiendo capas a CPU.
- Extracción de texto de capturas de pantalla en flujos de soporte o auditoría: `daimon-ocr` en Q8_0 procesa imágenes con la API OpenAI `image_url` y devuelve el texto, útil para digitalizar tickets o registros visuales.
- Descripción automática de imágenes en aplicaciones de accesibilidad o catalogación: `daimon-vista` (Qwen3-VL 2B) genera descripciones en inglés o español con latencia de 12-13 s por imagen en CPU.
- Chatbot de atención al cliente en español sobre infraestructura propia: `daimon-charla` ofrece conversación multi-turno con licencia Apache-2.0 y sin coste por token, adecuado para volúmenes moderados en una estación de trabajo.
- Entorno de desarrollo agéntico de bajo coste: el endpoint `:8000` se integra en pipelines de CI/CD o editores mediante el SDK de OpenAI para tareas de refactorización acotadas, asumiendo la tasa de resolución del 21,7 % en tareas complejas.
- Prototipado de aplicaciones multimodales sin GPU dedicada: el conjunto permite validar flujos de OCR, visión y texto en una GTX 1650 antes de migrar a infraestructura mayor.
- Despliegue air-gapped o con requisitos de privacidad: al ejecutarse íntegramente en local tras la instalación, los datos no salen de la máquina, lo que encaja en entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Daimon-O | Referencia comparada |
|---|---|---|---|
| h60 (60 tareas de repositorio real, tests ocultos) | Tareas resueltas (%) | 21,7 | DeepSeek V4.1 Flash: 63,3; Gemma 4 E4B: 6,7 |
| Velocidad de escritura en GTX 1650 | tok/s | Conversación: 62-71; código: 23-30 | Gemma 4 E4B: 38-39 |
| Visión en CPU | s/imagen | GLM-OCR: 16-20; Qwen3-VL: 12-13 | No disponible |

Nota del autor: los resultados de programación y conversación se midieron dentro de la aplicación Daimon, con su agente, módulos de conocimiento y calculadora; los endpoints del repositorio ofrecen los mismos modelos sin esas piezas. La precisión conversacional depende de módulos no incluidos en este repositorio.

## Requisitos de hardware

- VRAM: aproximadamente 3,4 GB con todo cargado; objetivo de diseño de 4 GB.
- RAM: unos 10 GB (probado con 32 GB).
- Disco: 17 GB libres (14,6 GB de pesos).
- GPU: NVIDIA con 4 GB de VRAM y driver 570 o superior; máquina de referencia con GTX 1650. No hay soporte para Windows, macOS ni CPU-only.
- CPU: x86_64; referencia Intel i7-10750H (6 núcleos / 12 hilos).
- Sistema operativo: Linux x86_64 (Ubuntu).
- Dependencias: python3 3.11+, curl, tar y git.
- Despliegue: llama.cpp como motor, con endpoints compatibles con OpenAI; no se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: conversación 62-71 tok/s, código 23-30 tok/s en la máquina de referencia; visión 12-20 s por imagen en CPU. El razonamiento previo de Mellum alarga las respuestas cortas por encima de lo que sugiere su velocidad de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daimon-O | Ensemble (Gemma 4 E2B, GLM-OCR, Qwen3-VL 2B, Mellum 2.1 12B-A2.5B) | No disponible | Stack local multimodal y de código en 4 GB VRAM | Apache-2.0 / MIT | Hugging Face (instalador) |
| Mellum 2.1 Thinking (componente) | 12B totales / 2,5B activos | No disponible | Código con razonamiento | Apache-2.0 | Hugging Face (JetBrains) |
| Gemma 4 E4B (referencia del autor) | No disponible | No disponible | Conversación y propósito general | No disponible | Hugging Face (Google) |
| DeepSeek V4.1 Flash (referencia del autor) | No disponible | No disponible | Modelo frontera en la nube | No disponible | Servicio en la nube |

La comparación directa con alternativas de la misma categoría (stacks locales multimodales empaquetados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Linux x86_64 con GPU NVIDIA; no hay soporte para Windows, macOS ni ejecución exclusiva en CPU.
- Los ajustes están calibrados para 4 GB de VRAM; en GPUs mayores hay que reducir `DAIMON_N_CPU_MOE` para que Mellum use más acelerador.
- El razonamiento previo de Mellum añade latencia en respuestas cortas.
- Sin system prompt, `daimon-charla` se presenta como Gemma.
- En programación resuelve aproximadamente un tercio de lo que resuelve un modelo frontera en la nube con el mismo agente (21,7 % frente a 63,3 % en h60).
- Riesgo de alucinación no cuantificado en la información disponible; aplica a todos los componentes.
- Los resultados de conversación dependen de módulos de conocimiento y calculadora de la aplicación Daimon que no se incluyen en el repositorio.
- Idiomas limitados a inglés y español.
- Licencias: el instalador es Apache-2.0 y cada componente conserva la licencia de su autor (Apache-2.0 o MIT), permisivas para uso comercial, pero conviene verificar los términos de cada modelo original.
- El repositorio no redistribuye pesos; la instalación requiere conexión a red para descargar 14,6 GB.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; proyecto de un único autor, con soporte comunitario no contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/lucas-mella/Daimon-O
- Blog del autor con metodología de benchmarks: https://daimon.soy/blog/daimon-o/
- Proyecto Daimon: https://daimon.soy
- Gemma 4 E2B (Google): https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- GLM-OCR (Z.ai): https://huggingface.co/ggml-org/GLM-OCR-GGUF
- Qwen3-VL 2B (Qwen): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- Mellum 2.1 Thinking (JetBrains): https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
