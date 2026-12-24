# hooosberg/tedcub-9b

## Resumen

Tedcub-9B es un ajuste fino (LoRA en bf16) del modelo Qwen/Qwen3.5-9B, desarrollado por hooosberg y distribuido como GGUF cuantizado en Q4_K_M (5,43 GiB). Está especializado en tool calling y function calling para ejecución local, orientado a tres componentes de código abierto del mismo autor: Tedcub (chat de escritorio con niveles de herramientas), SOP.md (especificación de flujos de trabajo con estado en texto plano) y AgentLimb (extensión de Chrome más puente MCP para automatización de navegador mediante CDP). El modelo está pensado para operar en modo local-first, con un contexto de entrenamiento de 8192 tokens y esqueletos de ejecución en vivo de 4K–6K tokens.

La relevancia de este modelo radica en su enfoque acotado: no compite con modelos frontera en razonamiento general, sino que disciplina el uso de herramientas en flujos agénticos locales. El ajuste se realizó sobre 439 trayectorias multiturno de tool calling auditadas en privacidad, con 24 casos de evaluación reservados, y se entrenó durante 3 épocas con una pérdida final de 0,5799 en una A100-SXM4-40GB. El repositorio incluye un Modelfile para Ollama con un contexto de 16384 tokens y un parser específico de qwen3.5.

Su licencia Apache-2.0 y su tamaño (9B parámetros base, repo de 5,8 GB) lo hacen desplegable en GPUs de consumo con 8 GB o más de VRAM. Los idiomas declarados son chino e inglés, por lo que no hay soporte declarado para castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-9B, ajustado con LoRA r=32, alpha=64) |
| Parametros totales | 9B (según nombre del modelo y modelo base; alcance sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en entrenamiento (max_seq_length); 16384 tokens configurados en el Modelfile de Ollama (num_ctx) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 5.431.992.640 bytes / 5,43 GiB) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo tedcub-9b-Q4_K_M.gguf); base bf16 no publicada en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante un LoRA puro en bf16 (load_in_4bit=false) con rango 32 y alpha 64, aplicando pérdida únicamente sobre los turnos del asistente (assistant_only_loss=true). El entrenamiento se realizó con una longitud máxima de secuencia de 8192 tokens, sin truncamiento, durante 3 épocas con tasa de aprendizaje 1e-4, alcanzando una pérdida final de 0,5799 en una NVIDIA A100-SXM4-40GB. Después del ajuste, los pesos se cuantizaron a Q4_K_M GGUF.

El conjunto de entrenamiento consta de 439 trayectorias multiturno de tool calling auditadas en privacidad (verificación 0-PII / 0-secrets) más 24 casos de evaluación reservados. No se documenta en la model card el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO. Las innovaciones destacadas son de comportamiento agéntico más que arquitectónicas: disciplina en niveles de herramientas sobre prompts largos de 4K–6K tokens, uso de anclas de contexto y montajes resueltos en SOP.md, escritura de lecciones operativas mediante tedcub_append_trail y tedcub_sop_backprop, y guardrails de seguridad que detienen la ejecución ante CAPTCHAs, muros anti-bot, sesiones caducadas o bloqueos de aprobación humana.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Tool calling y function calling nativos, con parser específico de qwen3.5 en el Modelfile.
- Operación agéntica multi-paso sobre esqueletos de ejecución de 4K–6K tokens sin truncamiento.
- Uso disciplinado de herramientas montadas: evita rechazos falsos y alucinaciones de herramientas no montadas en modo chat.
- Integración con SOP.md: respeta entradas `[x]` (inhibición estricta), `[~]` (enfriamiento) y `[!]` (solo manual) en trails.log sin abortar tareas sanas no relacionadas.
- Automatización de navegador mediante AgentLimb: sondeo de pestañas con tabs_context, navegación seguida de read_page, referencias numéricas ref para la herramienta computer, subida silenciosa de archivos con upload_file y limpieza de pestañas temporales.
- Guardrails de seguridad: detención inmediata ante CAPTCHAs, muros anti-bot, sesiones caducadas o bloqueos de firma humana; rechazo de acceso a secretos en archivos .env y requisito de confirmación para acciones irreversibles.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Chat de escritorio local con herramientas: despliegue en Tedcub con el nivel de herramientas `chat`, `work` o `full` según el esqueleto activo; el modelo decide correctamente qué herramientas usar sin alucinar las no montadas.
- Automatización de navegador controlada: desde la extensión Chrome de AgentLimb, el modelo ejecuta secuencias de sondeo de pestañas, lectura de página y relleno de formularios usando referencias numéricas ref.
- Flujos de trabajo con estado reanudables: integración en SOP.md para ejecutar el archivo run.yaml con montajes resueltos y registrar lecciones en trails.log para futuras ejecuciones.
- Asistentes locales con privacidad auditada: ejecución en Ollama en equipos Apple Silicon o NVIDIA sin envío de datos a la nube, útil para flujos internos que manejan datos sensibles.
- Integración MCP en pipelines internos: uso como operador en plugins o herramientas que hablen el protocolo MCP a través del puente AgentLimb.
- Agentes de automatización de tareas repetitivas de oficina: completar formularios web, descargar o subir archivos y limpiar pestañas temporales en un equipo de escritorio.
- Evaluación y comparación de guardrails en entornos de pruebas: ejecución en Ollama con los 24 casos de evaluación reservados para medir comportamiento en CAPTCHAs, sesiones caducadas y solicitudes de secretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un model-index vacío (`results: []`) y no incluye cifras de MMLU, HumanEval, GSM8K ni de otras pruebas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,0 – 5,5 GB VRAM con Q4_K_M en Ollama con num_ctx 16384 (100 % offload en GPU).
- RAM mínima: 16 GB en Apple Silicon y en NVIDIA (8 GB VRAM + 16 GB RAM como mínimo).
- GPU recomendadas: cualquier NVIDIA con 8 GB o más de VRAM (mínimo) y 12 GB o más (recomendado); nunca se documentan modelos concretos como A100 u H100 para inferencia.
- Apple Silicon: M1 o superior con 16 GB de memoria unificada (mínimo) y 16–24 GB o más (recomendado).
- Cabe en GPU de consumo: sí, con GPUs de 8 GB o más de VRAM; no hay datos para tarjetas de menos de 8 GB.
- Espacio en disco: 6,5 GB libres mínimo, 10 GB o más recomendado; el archivo GGUF ocupa 5,43 GiB.
- Opciones de despliegue documentadas: Ollama (con `ollama run hf.co/hooosberg/tedcub-9b:Q4_K_M` o mediante el Modelfile que fija RENDERER qwen3.5, PARSER qwen3.5, num_ctx 16384 y temperature 0.2). No se documentan vLLM, llama.cpp, TGI ni otras opciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tedcub-9B (este) | 9B (base Qwen/Qwen3.5-9B) | 8192 en entrenamiento; 16384 en Modelfile | Tool calling local, SOP.md, AgentLimb | Apache-2.0 | GGUF Q4_K_M en Hugging Face y Ollama |
| Qwen/Qwen3.5-9B | 9B | no disponible | Modelo generalista base | no disponible | Hugging Face (modelo base) |
| Otros modelos de 9B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable con datos en la ficha es Qwen/Qwen3.5-9B, su modelo base; no se dispone de cifras de comparación en benchmarks.

## Limitaciones y advertencias

- No es un sustituto de modelos frontera en programación multi-repositorio ni en razonamiento matemático profundo.
- Los idiomas declarados son chino e inglés; no hay soporte declarado para castellano.
- Los datos de benchmarks no están publicados; el autor no declara resultados de los 24 casos de evaluación reservados en la model card.
- Riesgo de alucinación no cuantificado; puede aparecer en tareas fuera del dominio de entrenamiento (tool calling en los tres componentes mencionados).
- Restricciones de licencia: Apache-2.0 permite uso comercial; el repositorio incluye LICENSE y NOTICE con atribución a Qwen Team.
- Para acciones irreversibles se debe mantener revisión humana, según la propia model card.
- El tamaño del repositorio es de 5,8 GB y no se publican pesos bf16 ni cuantizaciones distintas de Q4_K_M.
- El alcance del recuento de parámetros no está verificado; el tamaño de pesos no debe inferirse a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/hooosberg/tedcub-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub de Tedcub-9B: https://github.com/hooosberg/tedcub-9b
- Tedcub: https://github.com/hooosberg/tedcub
- SOP.md: https://github.com/hooosberg/SOP.md
- AgentLimb: https://github.com/hooosberg/AgentLimb
