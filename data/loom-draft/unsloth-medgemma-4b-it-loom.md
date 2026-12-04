# loom-draft/unsloth-medgemma-4b-it-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom para el checkpoint GGUF `medgemma-4b-it-Q4_K_M.gguf` de Unsloth, derivado a su vez del modelo médico MedGemma 4B IT de Google. El paquete lo publica el usuario `loom-draft` y está generado con la herramienta `loom-port`, que produce programas `.loom` y una tarjeta `model.json` para ejecutar el GGUF sin modificarlo sobre GPUs AMD concretas: el Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El interés técnico está en el stack de inferencia: Loom expone una API compatible con OpenAI (`/v1/chat/completions`) a través de `loom-serve`, con soporte de 131.072 tokens de contexto por petición y 4 peticiones concurrentes. El modelo subyacente, MedGemma 4B IT, es un modelo multimodal de dominio médico derivado de la familia Gemma 3, con licencia MIT en este empaquetado.

El repositorio tiene 0 descargas y 0 likes, tamaño de 0.0 GB y no incluye pesos en el propio repo (se descargan vía `loom-fetch` desde el checkpoint base). Las mediciones de rendimiento y las puertas de corrección de esta tarjeta figuran como «not yet re-measured» en ambas GPUs, por lo que no hay evidencia publicada de rendimiento para este paquete concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base MedGemma 4B IT, familia Gemma 3) |
| Parámetros totales | 4B (según nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens por petición (configurado en Loom) |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); empaquetado Loom (`program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`) |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| GPUs objetivo | AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

La información disponible describe únicamente el empaquetado Loom, no el entrenamiento del modelo base. El checkpoint subyacente es `medgemma-4b-it-Q4_K_M.gguf` de Unsloth, una cuantización Q4_K_M del MedGemma 4B IT de Google, que pertenece a la familia Gemma 3 y está orientado a tareas médicas. Los detalles de composición del dataset, número de tokens de entrenamiento, uso de RLHF/DPO y arquitectura interna (atención, capas, dimensión) no están disponibles en la información proporcionada.

La contribución técnica de este repositorio es la generación automática de kernels y programas Loom para GPUs AMD mediante `loom-port` (sin LLM en el bucle), junto con un `model.json` que fija los ficheros fuente con verificación sha256. El paquete incluye un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida contra llama.cpp sobre el mismo GGUF, aunque en esta tarjeta todas aparecen como «not yet re-measured».

## Capacidades

- Generación de texto conversacional en dominio médico (modelo base MedGemma 4B IT).
- API compatible con OpenAI para integración directa en clientes existentes.
- Contexto largo: hasta 131.072 tokens por petición, útil para historiales clínicos extensos o documentación.
- Concurrencia de 4 peticiones simultáneas.
- Tool calling: no aplicable según la tarjeta del paquete.
- Razonamiento / thinking: no aplicable según la tarjeta del paquete.
- Decodificación especulativa: no aplicable según la tarjeta del paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no determinado.
- Sampling (temperature, top_k, seed): no determinado.

## Casos de uso

- Asistencia clínica documental: resumir historiales y notas médicas de hasta 131k tokens en una sola petición, aprovechando la ventana de contexto configurada en Loom.
- Preguntas y respuestas sobre literatura médica: ingestión de guías clínicas o artículos extensos y consulta conversacional con la API compatible con OpenAI.
- Prototipado en estaciones de trabajo AMD: desplegar un asistente médico local en equipos con Strix Halo o Radeon AI PRO R9700 sin depender de CUDA, usando `loom-serve`.
- Evaluación de stacks de inferencia alternativos: comparar la salida de Loom contra llama.cpp sobre el mismo GGUF mediante las puertas `golden` y `compare` (pendientes de medición en esta tarjeta).
- Formación y simulación clínica: generar respuestas de apoyo a casos prácticos en entornos controlados, con la salvedad de que no es un dispositivo médico.
- Integración en pipelines internos: al exponer `/v1/chat/completions`, puede conectarse a frameworks de orquestación que esperan el esquema OpenAI, con 4 peticiones concurrentes por instancia.
- Investigación sobre cuantización Q4_K_M: analizar el impacto de la cuantización de 4 bits en un modelo médico de 4B parámetros en tareas de comprensión de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del paquete indica explícitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201) «are not yet re-measured», y todas las puertas de corrección figuran como «not yet re-measured».

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 4B parámetros ocupa típicamente en torno a 2,5-3 GB de pesos, más overhead de contexto KV, pero la cifra exacta para este preset no está publicada.
- GPUs objetivo declaradas: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Compatibilidad con GPU de consumo: no confirmada; el paquete está generado para las dos GPUs AMD citadas.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed --parameter_mode=preload`.
- Alternativas de despliegue (llama.cpp, vLLM, Ollama): no documentadas para este paquete; llama.cpp se usa como referencia de corrección, no como opción de servicio incluida.
- Latencia y throughput: no disponibles (mediciones pendientes).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| loom-draft/unsloth-medgemma-4b-it-loom | 4B | 131.072 | MIT | GGUF + Loom | Paquete para GPUs AMD; sin benchmarks publicados |
| unsloth/medgemma-4b-it-GGUF | 4B | No disponible | No disponible en la información | GGUF | Checkpoint base del que deriva este paquete |
| MedGemma 4B IT (Google) | 4B | No disponible | No disponible en la información | No disponible | Modelo original multimodal médico |
| llama.cpp (referencia) | No aplica | No aplica | MIT | No aplica | Motor de referencia usado en las puertas de corrección |

## Limitaciones y advertencias

- No es un dispositivo médico: MedGemma y sus derivados no están validados para diagnóstico ni tratamiento; cualquier uso clínico requiere supervisión profesional.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en preguntas médicas especializadas.
- La entrada de imagen no está soportada por Loom, aunque el modelo upstream sí la tiene; se pierde la capacidad multimodal.
- Tool calling, thinking y decodificación especulativa no están disponibles en este empaquetado.
- Sin evidencia publicada de corrección ni rendimiento: todas las puertas y mediciones figuran como pendientes.
- Concurrencia limitada a 4 peticiones simultáneas y salida máxima de 4.096 tokens por petición.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- Licencia MIT declarada, lo que permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Unsloth y del modelo original de Google.
- Dependencia de la versión `hrx-loom[hf]==0.2.0` y de las GPUs AMD concretas para las que se generaron los kernels.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-medgemma-4b-it-loom
- Checkpoint base: https://huggingface.co/unsloth/medgemma-4b-it-GGUF
- Herramienta de generación loom-port: https://github.com/loom-fun/loom-port
- Sistema ROCm/hrx: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Los resultados de búsqueda web devueltos corresponden a servicios no relacionados (Loom.com, loom.fr, Atlassian Loom) y no aportan información técnica sobre este modelo.
