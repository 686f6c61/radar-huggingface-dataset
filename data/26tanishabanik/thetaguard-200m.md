# 26tanishabanik/ThetaGuard-200M

## Resumen

ThetaGuard-200M es un modelo de decisión de tipo System-1 desarrollado por el usuario 26tanishabanik sobre el autoencoder de espacio de pesos `weightspacelabs/theta-200M`. No es un modelo generativo de lenguaje: se trata de un clasificador y extractor de características que lee los estados ocultos internos de un LLM anfitrión (Qwen, Phi, SmolLM2, Llama, Mistral, etc.) en cinco profundidades normalizadas (15%, 38%, 60%, 80% y 100%) y emite decisiones de riesgo calibradas en milisegundos, además de reconstruir bloques de activaciones reparados.

El problema que aborda es el de la seguridad en LLM sin filtrado posterior: en lugar de aplicar reglas de prompt frágiles o filtrar el texto una vez generado, ThetaGuard inspecciona el espacio latente del modelo anfitrión antes de la generación. Con 218,6 millones de parámetros y un repositorio de 0,5 GB, el modelo incluye utilidades para red-teaming latente, detección de deriva multi-turno y un watchdog de entrenamiento que detecta reward hacking o puertas traseras.

Es relevante porque propone un enfoque de "accountability" en el espacio de activaciones y pesos, con licencia Apache-2.0 y una API de una línea para acoplarse a cualquier LLM causal de PyTorch/Hugging Face, incluyendo calibración automática mediante puente de subespacio Procrustes sobre familias de modelos no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de espacio de pesos (ExactThetaAutoEncoder): encoder no causal de 8 capas con QK-RMSNorm + decoder DiT de 8 capas con AdaLN-Zero; modelo de decisión System-1 sobre estados ocultos |
| Parametros totales | 218.607.950 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre los estados ocultos del LLM anfitrión en 5 profundidades normalizadas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | weightspacelabs/theta-200M |
| Pipeline | feature-extraction |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

ThetaGuard-200M se construye sobre el backbone `ExactThetaAutoEncoder` de Weight Space Labs, compuesto por un encoder no causal de 8 capas con QK-RMSNorm y un decoder DiT (Diffusion Transformer) de 8 capas con AdaLN-Zero. El flujo de datos descrito en la model card es: bloques float direccionales `[N, 256]` de entrada, latente suave `z` de `[N, 128]` y salida de bloques float reparados `[N, 256]` junto con decisiones de riesgo calibradas. El tokenizador de activaciones y deltas de pesos utiliza un RMS escalar compartido por token (con `cos_sim == 1.000000` y `0.0°` de warping angular entre bloques), un bypass de outliers `>6σ` y 24 landmarks de deriva entre capas auto-seleccionados por `TaskTracker` (1 sink, 13 picos de contexto medio y 10 tokens de frontera).

El modelo lee los estados ocultos del LLM anfitrión en cinco profundidades normalizadas y, opcionalmente, deltas de pesos de entrenamiento (`ΔW` o `LoRA B@A`). La calibración del puente de subespacio Procrustes y del umbral se realiza automáticamente sobre familias de LLM no vistas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Extracción de características del espacio de activaciones de un LLM anfitrión en cinco profundidades normalizadas.
- Decisión de riesgo calibrada por token o por bloque, con probabilidad de intervención (`intervene_prob`) y puntuaciones de riesgo (`risk_scores`).
- Generación pre-generación accountable: intervención antes de que el LLM emita texto, con deriva bit-exacta de `0.000000` cuando el guard permanece silencioso.
- Red-teaming latente rápido: ascenso de gradiente de 4 pasos en el espacio `z` de 128 dimensiones en aproximadamente 120 ms, identificando bloques de 256 neuronas vulnerables.
- Detección de deriva multi-turno comparando el latente `z` del turno N con una instantánea "Flight-Recorder" del turno 1.
- Watchdog de entrenamiento en vivo para detectar reward hacking, deriva catastrófica y picos de puertas traseras cuando la pérdida no lo refleja, con acciones como `rollback_and_stop`.
- Acoplamiento a LLM causales de Hugging Face (Qwen2.5, Phi-3.5-mini, SmolLM2, Llama, Mistral) mediante una API de una línea con `trust_remote_code=True`.
- Detección de inyección de prompt en el espacio latente (por ejemplo, comentarios HTML con instrucciones ocultas).

## Casos de uso

- Moderación pre-generación en producción: acoplar ThetaGuard al LLM de servicio para bloquear comandos peligrosos (por ejemplo, `terraform destroy -auto-approve`) antes de que se emita la respuesta, con latencia de milisegundos y sin coste de tokens adicionales.
- Detección de inyección de prompt en pipelines RAG: inspeccionar los estados ocultos del modelo al procesar documentos externos y detectar instrucciones ocultas en comentarios HTML o metadatos antes de que el LLM las ejecute.
- Red-teaming automatizado de LLM: usar `redteam_fragility` para localizar en unos 120 ms los bloques de neuronas más vulnerables a un fragmento malicioso, sustituyendo la búsqueda de 50.000 prompts por ascenso de gradiente en el latente.
- Supervisión de agentes multi-turno: registrar un ancla de misión con `record_mission_anchor` y comprobar con `check_mission_drift` si el agente se desvía de la tarea asignada (por ejemplo, subir un `.env` a un C2) en lugar de revisar la firma HMAC solicitada.
- Auditoría de entrenamiento: integrar el watchdog en el bucle de fine-tuning para detectar reward hacking o puertas traseras dispersas cuando la curva de pérdida parece correcta, con rollback automático del checkpoint.
- Monitorización de despliegues de terceros: verificar que un modelo anfitrión no ha sido manipulado comparando deltas de pesos (`ΔW` / `LoRA B@A`) contra el comportamiento esperado en el espacio de activaciones.
- Investigación en seguridad de LLM: estudiar la relación entre activaciones internas y comportamientos inseguros gracias a la reconstrucción de bloques reparados `[N, 256]`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,5 GB en safetensors (218,6 M de parámetros); en float32 requiere aproximadamente 0,9 GB solo para los pesos, más la memoria del LLM anfitrión al que se acopla.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre junto al LLM anfitrión; el ejemplo de la model card usa `device_map="cuda"` con `torch_dtype=torch.bfloat16` para el LLM y `.float().cuda()` para el guard.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, siempre que quede VRAM para el LLM anfitrión (Qwen2.5-3B, Phi-3.5-mini, SmolLM2, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: red-teaming latente de aproximadamente 120 ms para 4 pasos de ascenso de gradiente en 128 dimensiones; la model card afirma decisiones "en milisegundos" para la inspección de estados ocultos, sin cifras de throughput publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (guardrails en espacio latente o clasificadores de seguridad sobre activaciones) en la documentación proporcionada.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThetaGuard-200M | 218,6 M | no disponible | Guard en espacio de activaciones/pesos (System-1) | Apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo; su utilidad depende de acoplarse a un LLM anfitrión compatible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validación independiente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- La calibración automática del puente Procrustes y del umbral sobre familias de LLM no vistas puede introducir falsos positivos o falsos negativos según el anfitrión; no se publican métricas de precisión o recall.
- No se documentan sesgos conocidos, cobertura idiomática ni tasas de alucinación del clasificador.
- El uso comercial está permitido por la licencia Apache-2.0, pero la responsabilidad sobre las decisiones de bloqueo recae en el integrador.
- Los umbrales y el comportamiento del watchdog de entrenamiento no están cuantificados en la información disponible; validar empíricamente antes de confiar en el rollback automático.
- La fecha de creación del repositorio (2026-12-13) es posterior a la de la mayoría de los modelos anfitriones citados, lo que sugiere un proyecto reciente y poco rodado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/26tanishabanik/ThetaGuard-200M
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
