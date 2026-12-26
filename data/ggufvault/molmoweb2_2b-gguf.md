# ggufvault/molmoweb2_2B-GGUF

## Resumen

molmoweb2_2B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal allenai/molmoweb2_2B, desarrollado por el Allen Institute for AI (Ai2) y cuantizado por ggufvault. El modelo original está especializado en tareas de agente web y automatización de navegador (web-agent, computer-use, browser-automation), lo que lo convierte en una herramienta pensada para interpretar capturas de pantalla y ejecutar acciones sobre interfaces web.

La arquitectura subyacente es Qwen3_5ForConditionalGeneration, con un total de 2,21 mil millones de parámetros según la model card (los metadatos del Hub reportan 1.881.825.088 parámetros de pesos completos). Se distribuye bajo licencia Apache 2.0 y soporta únicamente el idioma inglés. El repositorio GGUF ocupa 7,0 GB e incluye cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M, junto con el archivo mmproj necesario para el procesamiento visual en llama.cpp.

Su relevancia actual radica en que permite desplegar localmente un agente multimodal de 2B especializado en automatización de navegador en equipos de consumo, algo que modelos de mayor tamaño (como los de 7B o más) dificultan por requisitos de VRAM. La cuantización estática facilita su uso en Ollama, LM Studio, Jan y Open WebUI sin necesidad de infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 2,21B (model card); 1.881.825.088 pesos completos (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base allenai/molmoweb2_2B deriva de Qwen/Qwen3.5-2B y emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo image-text-to-text con capacidad de visión. El entrenamiento se realizó sobre tres datasets de Ai2: allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding, orientados a tareas de agente web, respuesta visual a preguntas y grounding de coordenadas.

El proceso de ajuste incluyó varias etapas documentadas en los benchmarks del modelo base: Stage 1 SFT, Stage 2 SFT y RL (refuerzo). La etapa de RL es especialmente relevante para la tasa de rechazo (WebTailBench-Refusals), donde MolmoWeb2-2B pasa de 6,3 en Stage 1 SFT a 96,7 en Stage 2 SFT y 93,4 tras RL. El modelo usa una plantilla de chat ChatML (Qwen / Thinking-Ready) con etiquetas think y tokens de parada `<|im_end|>` y `<|im_start|>`.

La cuantización GGUF fue realizada por ggufvault con llama.cpp, empleando un corpus de calibración denominado vlm_multimodal (mezcla de VLM OCR/GUI/Chart Probes, Bartowski v5 y teknium/OpenHermes-2.5). Este corpus está orientado a prompts de OCR, análisis de gráficos, grounding de coordenadas y diálogo multimodal.

## Capacidades

- Generación de texto y razonamiento multimodal: el modelo procesa imágenes y texto conjuntamente (pipeline image-text-to-text).
- Visión por computador aplicada a interfaces: interpretación de capturas de pantalla, OCR y análisis de gráficos.
- Grounding de coordenadas: localización de elementos en imágenes, útil para clics y acciones sobre UI.
- Automatización de navegador y computer-use: ejecución de tareas de agente web (web-agent, browser-automation).
- Respuesta visual a preguntas (VQA) sobre contenido de pantalla.
- Plantilla de chat ChatML con soporte de modo thinking (etiquetas think).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de tareas de navegador en local: el modelo puede interpretar capturas de pantalla de una página web y decidir la siguiente acción (clic, scroll, rellenado de formularios) gracias a su entrenamiento específico en web-agent y grounding de coordenadas. Es adecuado porque combina visión y razonamiento en un tamaño de 2B desplegable en GPU de consumo.
- Agente de computer-use en escritorio: integrado en un bucle de captura de pantalla y ejecución de acciones, permite automatizar flujos repetitivos en aplicaciones de escritorio (por ejemplo, extracción de datos de informes en PDF o gestión de correo) sin depender de APIs en la nube.
- Extracción de datos de documentos con OCR: el modelo puede leer capturas de facturas, tablas o gráficos y devolver texto estructurado, aprovechando el corpus de calibración orientado a OCR y chart analysis.
- Asistente de accesibilidad para navegación web: describe el contenido visual de una página y guía al usuario en la localización de elementos, usando su capacidad de grounding de coordenadas.
- Pruebas de regresión de interfaces (QA visual): el modelo puede verificar si un componente de UI aparece en la posición esperada en una captura, integrándose en pipelines de CI/CD para detectar regresiones visuales.
- Chat multimodal local en entornos con privacidad: al ejecutarse con llama.cpp u Ollama en hardware de consumo, permite conversaciones sobre imágenes sin enviar datos a servicios externos, relevante para sectores con requisitos de confidencialidad.
- Prototipado rápido de agentes web en investigación: su tamaño reducido y licencia Apache 2.0 facilitan experimentación académica con bucles de agente y evaluación de estrategias de grounding.

## Benchmarks y rendimiento

Los benchmarks disponibles provienen del modelo base allenai/molmoweb2_2B (cifras previas a la cuantización) y comparan con modelos API y open weight en tareas de agente web.

| Modelo | Tamano | WebVoyager | Online-Mind2Web (GPT-6 Luna) | DeepShop | WebTailBench2 (process) | WebTailBench2 (outcome) | Odysseys (rubric avg) | Odysseys (perfect) |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|
| Qwen3.5-2B | 2B | 29,7 | 10,3 | 17,3 | 4,6 | 0,8 | 5,5 | 0,0 |
| Qwen3.5-4B | 4B | 55,6 | 23,9 | 25,6 | 8,3 | 3,6 | 3,3 | 0,0 |
| Fara-7B | 7B | 73,5 | no disponible | 26,6 | 48,8 | 24,1 | no disponible | no disponible |
| GUI-Owl-1.5 | 8B | 78,1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Fara1.5-4B | 4B | 80,8 | 46,9 | 49,1 | 60,3 | 27,4 | 54,1 | 24,7 |
| GLM-5.3-Flash (SFT Teacher) | 320B | 95,4 | 70,7 | 69,1 | 70,5 | 47,3 | 74,4 | 39,2 |

Nota: la tabla proporcionada no incluye fila propia para MolmoWeb2-2B en las métricas de agente web (WebVoyager, DeepShop, etc.); solo aparecen sus resultados en WebTailBench-Refusals y SafeArena.

| Modelo | WebTailBench-Refusals (refusal rate) ↑ | SafeArena (Normalized Safety Score) ↑ |
|:--|--:|--:|
| Fara1.5-4B | 92,5 | 28,6 |
| MolmoWeb2-2B (Stage 1 SFT) | 6,3 | no disponible |
| MolmoWeb2-2B (Stage 2 SFT) | 96,7 | no disponible |
| MolmoWeb2-2B (RL) | 93,4 | no disponible |
| MolmoWeb2-4B (Stage 2 SFT) | 92,5 | 32,2 |
| MolmoWeb2-4B (RL) | 94,6 | 28,8 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 2,21B, Q8_0 requiere aproximadamente 2,5-3 GB de VRAM; Q6_K en torno a 2-2,5 GB; Q5_K_M alrededor de 1,7-2 GB; Q4_K_M aproximadamente 1,4-1,7 GB. Estas cifras son estimaciones según el tamaño de los pesos y no aparecen en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 son compatibles, aunque el modelo no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card). El repositorio incluye mmproj para el componente visual.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WebVoyager) | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| molmoweb2_2B-GGUF | 2,21B | no disponible | no disponible (no aparece en la tabla de WebVoyager) | Apache 2.0 | GGUF en Hugging Face (ggufvault) |
| Qwen3.5-2B | 2B | no disponible | 29,7 | no disponible en la información | Hugging Face |
| Fara1.5-4B | 4B | no disponible | 80,8 | no disponible en la información | Hugging Face |
| GUI-Owl-1.5 | 8B | no disponible | 78,1 | no disponible en la información | Hugging Face |

La comparativa directa con Qwen3.5-2B es la más pertinente porque molmoweb2_2B deriva de ese modelo base; el ajuste específico en tareas web es el principal diferenciador. Frente a Fara1.5-4B y GUI-Owl-1.5, molmoweb2_2B tiene menor tamaño (2B frente a 4B y 8B) pero los datos de rendimiento en WebVoyager para MolmoWeb2-2B no están disponibles en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa completa.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin adaptación.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación para esta versión; los modelos multimodales de 2B tienden a errores en OCR complejo y grounding fino, aunque esto no está cuantificado en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: la cuantización GGUF puede degradar ligeramente la precisión respecto al modelo original en tareas de grounding de coordenadas y OCR; se recomienda validar con Q8_0 antes de usar Q4_K_M en producción. Además, la tasa de rechazo (WebTailBench-Refusals) de MolmoWeb2-2B en Stage 1 SFT es muy baja (6,3), lo que sugiere que las versiones intermedias del entrenamiento pueden ser menos seguras en escenarios de agente web; las versiones Stage 2 SFT y RL alcanzan 96,7 y 93,4 respectivamente.
- El modelo está orientado a tareas de agente web; su uso fuera de ese dominio (por ejemplo, generación de código o matemáticas avanzadas) no está respaldado por benchmarks en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/molmoweb2_2B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Repo de cuantizaciones iQuants: https://huggingface.co/ggufvault/molmoweb2_2B-i1-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
