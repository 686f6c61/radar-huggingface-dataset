# HyperionGrayAI/cybermodels-web-defense

## Resumen

HyperionGrayAI/cybermodels-web-defense (v0.4) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray AI, especializado en conocimiento de seguridad defensiva aplicada a la defensa de aplicaciones web. El foco concreto del adaptador son las políticas de respuesta HTTP orientadas al navegador, las cookies de sesión, el almacenamiento en caché, la privacidad y los ajustes de transporte. El adaptador se presenta como un especialista de conocimiento técnico "source-grounded", es decir, apoyado en una índice de referencias offline.

El adaptador se entrenó con una técnica denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", con una adaptación rank-4 dispersa sobre `lm_head` y sin filtrado de pasajes entre los conjuntos de entrenamiento y de evaluación (zero passage leakage). El repositorio incluye únicamente los artefactos del adaptador (`adapter_model.safetensors`, `adapter_config.json`), un índice SQLite FTS5 de referencias fijado para uso offline (`references.sqlite`), los resultados exactos de la evaluación held-out (`eval/scores.json`) y la procedencia del lanzamiento (`release.json`).

Es relevante porque demuestra un enfoque de ajuste paramétrico eficiente (PEFT + MeZO sin GPU) aplicado a un dominio de seguridad defensiva muy acotado, con evaluación trazable y reproducible. El tamaño del repositorio es de 0,0 GB y el modelo está publicado bajo licencia Apache 2.0, lo que facilita su inspección y reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next |
| Parametros totales | No disponible (adaptador rank-4 disperso sobre `lm_head`; tamano del repositorio 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se construye como un módulo LoRA de rango 4 con adaptación dispersa sobre la capa `lm_head`, acoplado al modelo base Qwen/Qwen3-Coder-Next mediante la librería PEFT. El entrenamiento se realizó según el autor con "GPUless native averaged MeZO + pTPU VNNI", es decir, optimización sin memoria de gradiente (MeZO, Zero-Order Optimization) ejecutada en CPU con instrucciones VNNI, sin necesidad de GPU. El autor indica que no existe filtración de pasajes entre los conjuntos de entrenamiento y de evaluación held-out.

El alcance del ajuste es estrictamente seguridad defensiva e ingeniería de sistemas, concretamente la defensa de aplicaciones web. El repositorio incluye un índice FTS5 de referencia offline empaquetado junto al adaptador para su uso con recuperación (RAG), lo que permite anclar las respuestas en pasajes verificables. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés especializada en seguridad defensiva y defensa de aplicaciones web.
- Conocimiento técnico sobre políticas de respuesta HTTP orientadas al navegador, cookies de sesión, almacenamiento en caché, privacidad y ajustes de transporte.
- Integración con recuperación aumentada (RAG) mediante el índice SQLite FTS5 de referencias incluido en el repositorio.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible (no documentado).

## Casos de uso

- Generación de configuraciones seguras de cabeceras HTTP: el adaptador puede sugerir políticas de respuesta orientadas al navegador (por ejemplo, políticas de transporte y caché) apoyándose en el índice FTS5 incluido para fundamentar las recomendaciones.
- Auditoría de cookies de sesión: uso como asistente para revisar atributos de cookies y detectar configuraciones débiles en aplicaciones web, con respuestas ancladas en pasajes de referencia.
- Revisión de ajustes de privacidad y transporte: apoyo a desarrolladores para verificar configuraciones TLS y de privacidad en servicios HTTP, minimizando alucinaciones gracias al índice de referencias offline.
- Asistente de documentación técnica de seguridad: generación de guías internas y notas de hardening web a partir de las referencias incluida en el paquete.
- Evaluación de políticas de caché: recomendaciones de cabeceras de caché seguras para endpoints concretos en pipelines de revisión de código.
- Sistemas de preguntas y respuestas con RAG sobre documentación de seguridad: el adaptador está entrenado y evaluado específicamente en condición `test-rag` con recuperación FTS5, lo que lo hace adecuado para asistentes internos de consulta documental.
- Base para especializaciones adicionales: al ser un adaptador LoRA sobre Qwen/Qwen3-Coder-Next, puede combinarse con otros adaptadores de la familia cybermodels del mismo autor.

## Benchmarks y rendimiento

Los datos de evaluación held-out publicados por el autor (sin filtración de pasajes entre entrenamiento y prueba):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 121 | 43,80 % | 44,63 % | 4,080 | 4,050 |
| Con recuperacion FTS5 (`test-rag`) | 322 | 67,08 % | 67,08 % | 2,081 | 2,044 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen/Qwen3-Coder-Next.
- GPU recomendadas: no disponible (el adaptador se entrenó sin GPU mediante MeZO en CPU con VNNI, pero la inferencia depende del modelo base).
- ¿Cabe en GPU consumer?: no disponible para el conjunto base + adaptador.
- Opciones de despliegue: PEFT (carga del adaptador sobre Qwen/Qwen3-Coder-Next), con posible uso de vLLM, llama.cpp, Ollama o TGI si se convierte el modelo base + adaptador a los formatos soportados; el índice FTS5 offline (`references.sqlite`) requiere SQLite con la extensión FTS5.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-web-defense | Adaptador LoRA rank-4 sobre Qwen3-Coder-Next (totales no disponibles) | No disponible | Top-1 44,63 % (closed) / 67,08 % (rag) en eval propia | Apache 2.0 | Hugging Face (66 descargas, 0 likes) |
| Qwen/Qwen3-Coder-Next (base) | No disponible | No disponible | Top-1 43,80 % (closed) / 67,08 % (rag) en la misma eval | No disponible en la informacion | Hugging Face |
| Otros adaptadores de HyperionGrayAI cybermodels | No disponibles | No disponible | No disponible | Apache 2.0 (segun el catalogo cybermodels) | Dataset/catalogo en Hugging Face |

No se dispone de información sobre otros modelos especializados en defensa web comparables publicados con métricas homogéneas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado exclusivamente en inglés y en un dominio muy acotado (defensa web), lo que puede limitar su generalización fuera de ese dominio.
- Riesgo de alucinación: aunque el adaptador está diseñado para respuestas ancladas en referencias (RAG con FTS5), en condición `test-closed` (sin recuperación) la precisión Top-1 es del 44,63 %, por lo que las respuestas sin contexto pueden ser incorrectas.
- Limitaciones de contexto o idioma: solo inglés; no se documenta la longitud de contexto del modelo base ni la del adaptador.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial, pero el modelo base Qwen/Qwen3-Coder-Next tiene su propia licencia que debe verificarse antes de uso en producción.
- Advertencias para producción: el repositorio tiene un tamaño de 0,0 GB y 66 descargas; el adaptador no incluye datos de evaluación independiente más allá de `eval/scores.json` del propio autor. El uso seguro requiere evaluar el rendimiento en el caso de uso concreto y considerar el riesgo de dar consejos de seguridad incorrectos si se desactiva la recuperación.
- El adaptador es de rango 4 y adaptación dispersa en `lm_head`, por lo que su capacidad de modificar el comportamiento del modelo base es acotada.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-web-defense
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset del catálogo v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Artículos, repositorios o demos adicionales: no disponibles en la información proporcionada.
