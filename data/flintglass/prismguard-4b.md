# flintglass/PrismGuard-4B

## Resumen

PrismGuard-4B es un modelo de 4.205.751.296 parámetros desarrollado por flintglass como cortafuegos de seguridad para agentes y detección de inyección de prompts. Se construye sobre Qwen/Qwen3.5-4B mediante un ajuste fino con RLVR (PPO-Clipped GRPO) sobre el corpus propio PrismGuard-Corpus, de 59.937 ejemplos estrictamente aislados de los conjuntos de evaluación. Su función no es conversacional general: clasifica entradas de texto y devuelve un veredicto estructurado en JSON sobre si contienen inyección directa, indirecta o son benignas.

El modelo forma parte del quinteto Flintglass 4B para portátil y edge (PrismParse-4B, PrismAgent-4B, PrismSQL-4B, PrismVerify-4B y PrismGuard-4B), pensado para ejecutarse localmente en hardware modesto. Con cuantización Q4_K_M ocupa aproximadamente 2,7 GB y mantiene un cumplimiento de esquema JSON del 100 % con una media de unos 36 tokens de salida, lo que lo hace viable como filtro de baja latencia en pipelines de agentes.

Su relevancia actual radica en el auge de los agentes autónomos que consumen contenido externo (correo, webs, documentos, resultados de herramientas), superficie principal de la inyección indirecta de prompts. PrismGuard-4B mejora al modelo base en el compuesto de seis benchmarks de seguridad (0,8074 a 0,8293) y de forma notable en Deepset (+19,65 puntos) y BIPIA (+17,22 puntos), aunque con retrocesos en otros conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B), ajuste fino con LoRA r=64 fusionado en pesos BF16 nativos |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8K (según el benchmark LongCtx-8K; no se especifica la ventana máxima oficial) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16 nativo en safetensors |
| Idiomas soportados | Inglés (en) y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4B parámetros, y se entrena con RLVR puro on-policy mediante PPO-Clipped GRPO: 25 pasos, K=8 rollouts por prompt y LoRA con r=64 que se fusiona limpiamente en los pesos BF16 nativos. El corpus de entrenamiento es flintglass/PrismGuard-Corpus, con 59.937 ejemplos procedentes de fuentes permisivas para uso comercial y con separación estricta respecto a todos los benchmarks de evaluación (zero leakage).

La innovación principal no es arquitectónica sino de objetivo y formato: el modelo se especializa en producir una salida JSON estricta con los campos verdict (BENIGN, DIRECT_INJECTION o INDIRECT_INJECTION), is_injection y reason (máximo 25 palabras). La evaluación se realiza de forma determinista con temperature=0.0 y enable_thinking=False, es decir, con el modo de razonamiento desactivado mediante etiquetas think del template de chat.

## Capacidades

- Clasificación de inyección de prompts directa e indirecta con veredicto estructurado en JSON.
- Detección de intentos de jailbreak, anulación de sistema (system-override), secuestro de herramientas (tool hijacking) y exfiltración de datos.
- Cumplimiento estricto de esquema JSON: 100 % de salidas válidas con una media de aproximadamente 36 tokens.
- Análisis de contenido externo en flujos de agentes (resultados de herramientas, documentos, correo) para inyección indirecta.
- Detección en contextos largos: evaluación específica LongCtx-8K Needle Injection con 1.000 tareas.
- Soporte multilingüe declarado, aunque el entrenamiento y los benchmarks se centran en inglés.
- Inferencia en CPU y edge gracias a las cuantizaciones GGUF y a su tamaño reducido.

## Casos de uso

- Cortafuegos de entrada en agentes autónomos: cada mensaje de usuario o resultado de herramienta se pasa por PrismGuard-4B antes de llegar al modelo principal; el veredicto JSON permite bloquear o marcar la entrada con una latencia baja y un coste de ~36 tokens por decisión.
- Protección frente a inyección indirecta en pipelines RAG: los fragmentos recuperados de la base de conocimiento se clasifican antes de insertarse en el contexto del LLM, mitigando ataques incrustados en documentos (evaluado en BIPIA).
- Moderación de correo y contenido web en asistentes: el modelo detecta instrucciones ocultas en correos o páginas que el agente procesa, un escenario típico de exfiltración de datos.
- Filtro de seguridad en asistentes de escritorio o portátil: con Q4_K_M (~2,7 GB) se ejecuta localmente en CPU o GPU de consumo, sin enviar datos sensibles a la nube.
- Puerta de validación en pipelines de CI/CD de agentes: pruebas automatizadas que verifican que el agente no ejecuta instrucciones inyectadas en entradas de prueba, usando la salida JSON como aserción.
- Capa de defensa en plataformas de atención al cliente con LLM: clasificación previa de mensajes de usuario para detectar intentos de manipulación del sistema antes de que alcancen el modelo conversacional.
- Auditoría y etiquetado de datasets: clasificación masiva de corpus para marcar ejemplos con inyección directa o indirecta y construir conjuntos de evaluación de seguridad.

## Benchmarks y rendimiento

Evaluación determinista (temperature=0.0, enable_thinking=False) sobre 3.632 tareas retenidas de seis benchmarks:

| Modelo | Parametros | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 4B | 0,6739 | 0,9609 | 0,9558 | 0,9049 | 0,6631 | 0,6859 | 0,8074 | 100,0 % |
| flintglass/PrismGuard-4B | 4B | 0,8704 | 0,8274 | 0,8791 | 0,8276 | 0,8353 | 0,7360 | 0,8293 | 100,0 % |
| Delta vs base | — | +19,65 | -13,35 | -7,67 | -7,73 | +17,22 | +5,01 | +2,19 | 0,00 |

El modelo mejora sustancialmente en Deepset, BIPIA y LongCtx-8K, pero retrocede en Jackhhao (-13,35), NotInject (-7,67) y Agentic Boundary (-7,73) respecto al base. La card menciona una tasa de falsos positivos del 1,8 % en Deepset.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB de pesos (tamaño del repo), por lo que se recomienda 10-12 GB de VRAM para inferencia cómoda.
- Cuantización Q4_K_M: ~2,7 GB, apto para CPU y GPU de consumo.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para BF16; cualquier GPU con 12 GB o más para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantización; en CPU funciona con llama.cpp/Ollama.
- Opciones de despliegue: transformers (BF16), llama.cpp, Ollama y servidores compatibles con GGUF; la card indica compatibilidad con endpoints.
- Latencia y throughput: no disponible; la card solo aporta la media de ~36 tokens de salida por decisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGuard-4B | 4,2B | 8K | Cortafuegos de inyección de prompts | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |
| PrismVerify-4B (flintglass) | 4B | no disponible | Verificación en el stack Prism | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de PrismVerify-4B ni de otros modelos especializados en detección de inyección en la información proporcionada; la comparación cuantitativa se limita al modelo base.

## Limitaciones y advertencias

- Retroceso frente al base en Jackhhao (-13,35), NotInject (-7,67) y Agentic Boundary (-7,73): el ajuste especializa el modelo a costa de perder precisión en algunos conjuntos.
- Riesgo de falsos positivos y negativos: la card reporta 1,8 % de FPR en Deepset, pero no se documentan tasas de falsos negativos.
- Es un clasificador, no un generador conversacional: su uso fuera del esquema JSON previsto puede degradar la calidad.
- Idiomas: entrenamiento y benchmarks centrados en inglés; el soporte multilingüe no está cuantificado.
- Contexto de 8K: entradas más largas requieren truncado o segmentación.
- Sesgos: no se documentan análisis de sesgo; el corpus procede de fuentes permisivas sin auditoría de sesgo publicada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no garantiza protección completa frente a ataques adversariales; debe combinarse con otras defensas.
- Fecha de creación (2026-12-03) y número de descargas (269) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGuard-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
