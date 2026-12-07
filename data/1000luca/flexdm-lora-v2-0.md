# 1000luca/FlexDM-LoRA-v2.0

## Resumen

FlexDM-LoRA v2.0 es un adaptador LoRA entrenado sobre google/gemma-4-31B-it para resolver tareas de decisión estructurada: dado un estado (un documento, una conversación, una lista de dispositivos) y una o varias preguntas de opción múltiple o sí/no sobre ese estado, el modelo devuelve una distribución de probabilidad sobre cada opción. No genera texto libre: lee los logits de las etiquetas de opción en la posición `Answer: (` y aplica un softmax con temperatura dependiente del número de opciones. El adaptador lo publica el usuario 1000luca y se sirve mediante vLLM con el motor FlexDM.

La relevancia de esta versión radica en su enfoque de evaluación: en lugar de generación abierta, produce probabilidades calibradas por opción, lo que permite umbrales de confianza y relectura cuando la opción más probable queda por debajo de 0,6 (con el orden de opciones invertido y promediando ambas distribuciones). El adaptador tiene rango 64 y cubre las siete proyecciones de las 60 capas de texto del modelo base.

El adaptador se entrenó con 115.249 preguntas (103.956 peticiones) en una sola época, con 1.001 pasos de unos 62k tokens (62,2M tokens en total). Está pensado para integrarse en pipelines de decisión automatizada donde se necesita una puntuación de confianza por opción, no una respuesta generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 de 31B; r 64, lora_alpha 64 en servicio (128 en entrenamiento), dropout 0 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 31B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (max_model_len); límite práctico de 131.071 tokens por fila |
| Tipos de cuantizacion | FP8 por bloque del modelo base en carga (`fp8_per_block`); adaptador en float32 sobre pesos bf16 |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); también copia para PEFT/transformers en `peft/` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las 60 capas de texto de Gemma 4 31B, con targets en `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Las capas de atención completa de Gemma 4 no tienen `v_proj` propia (`attention_k_eq_v`: la V es la salida de `k_proj`), por lo que en transformers el LoRA de `k_proj` modifica tanto K como V. Para vLLM, que da a la porción V de su `qkv_proj` fusionada un LoRA propio, la copia servida repite el LoRA de `k_proj` como `v_proj` en las 10 capas afectadas (5, 11, ..., 59). La fuerza de servicio es 0,5: se aplica la mitad del cambio entrenado (W + 0,5 · ΔW).

El entrenamiento usó una época sobre 115.249 preguntas (103.956 peticiones), 1.001 pasos de unos 62k tokens (62,2M tokens), AdamW con lr 1e-4, warmup y decaimiento coseno, clipping de gradiente 1,0, en dos RTX PRO 6000 Blackwell Max-Q en paralelo de datos durante 17 horas. Las filas se renderizaron exactamente como se sirven: layout `header`, regla de relectura para peticiones de hasta 3.000 tokens, orden de opciones barajado por pregunta y una pasada forward por petición con las preguntas del request en paralelo. La pérdida por pregunta combina entropía cruzada contra la etiqueta oro (o la distribución de anotadores de la fuente), KL(teacher ‖ model) con peso 1,0 y Brier con peso 0,3 (más RPS para escalas de raters). El teacher es el propio modelo base congelado: para la mayoría de preguntas, Gemma leída por FlexDM (vLLM FP8) promediando el orden original e invertido de opciones; para las preguntas de razonamiento intensivo, la distribución de respuesta de Gemma tras thinking (2 muestras, hasta 3.072-4.096 tokens de thinking). No se usó ningún otro modelo como teacher.

## Capacidades

- Decisión estructurada: devuelve una probabilidad por opción para preguntas de opción múltiple (2-255 opciones) y sí/no sobre un estado dado.
- Lectura de estados largos: soporta filas de hasta 131.071 tokens sin truncado; las filas más largas se rechazan como `unsupported`.
- Relectura con confianza baja: si la opción más probable queda por debajo de 0,6, se relee con el orden de opciones invertido y se promedian ambas distribuciones.
- Procesamiento por lotes de preguntas: una sola pasada forward por petición con las preguntas del request evaluadas en paralelo.
- Sin generación de texto: la respuesta es siempre una distribución sobre etiquetas de opción, lo que facilita umbrales y calibración.
- Integración con vLLM: se sirve como adaptador LoRA no fusionado con prefix caching y TRITON_ATTN.
- Soporte de thinking del modelo base desactivado en el prompt de servicio (chat template de Gemma con thinking off).

## Casos de uso

- Clasificación documental con confianza: dado un contrato o informe y una pregunta de opción múltiple sobre su tipo o cláusula, el modelo devuelve probabilidades por categoría; el umbral de 0,6 y la relectura permiten derivar casos dudosos a revisión humana.
- Enrutamiento de conversaciones: con el historial completo como estado y una pregunta de sí/no o de opción múltiple sobre la intención del usuario, se obtiene una distribución que alimenta un router de agentes o de colas de soporte.
- Verificación de estados de dispositivos o inventario: dada una lista de dispositivos y preguntas sobre su estado o configuración, el modelo puntúa cada opción, útil en paneles de monitorización que necesitan una decisión trazable.
- Anotación asistida con distribución de anotadores: al devolver una distribución en lugar de una etiqueta única, permite comparar con la distribución de anotadores humanos y detectar ítems ambiguos en pipelines de etiquetado.
- Evaluación de cuestionarios y tests: con preguntas de opción múltiple y un estado de contexto, produce la probabilidad de cada respuesta, aplicable a la corrección automática con puntuación de confianza.
- Filtrado previo en pipelines de decisión: al no generar texto, la latencia y el coste son menores que en generación abierta; se puede usar como primera etapa que descarta o escala casos según la probabilidad máxima.
- Clasificación multietiqueta controlada: con preguntas de sí/no independientes sobre el mismo estado en una sola petición, se obtienen probabilidades por etiqueta en una única pasada forward.

## Benchmarks y rendimiento

| Metrica | ver 1.0 | ver 2.0 |
|---|---|---|
| Decision Index 0.3 (índice público) | 65,47 | 66,49 |
| Preguntas de entrenamiento | 90.007 | 115.249 |
| Pasos × tokens | 934 × 64k | 1.001 × 62k |
| Fuerza de servicio | 0,5 | 0,5 |
| Relectura con confianza baja | no | sí (por debajo de 0,6, orden invertido) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: una GPU con unos 75 GB libres para el servicio tal como se envió (modelo base de 31B en FP8 por bloque más el adaptador).
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q (usadas en entrenamiento); para servicio, GPUs con al menos 75 GB libres, como A100 80 GB o H100.
- Cabe en GPU de consumo: no con el modelo base completo en FP8 a 131k de contexto; requiere GPUs de centro de datos.
- Despliegue: vLLM 0.30.0 offline `LLM` con `enable_lora`, `max_lora_rank` 64, adaptador no fusionado, TRITON_ATTN, prefix caching, `gpu_memory_utilization` 0.70, `VLLM_USE_DEEP_GEMM=0` y el `bin/` del venv primero en `PATH` (FlashInfer necesita `ninja`). Entorno exacto: Python 3.12, torch 2.13.0+cu130, transformers 5.16.1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlexDM-LoRA v2.0 | LoRA sobre 31B | 131.072 | Decisión por distribución de opciones | cc-by-sa-4.0 | Hugging Face (1000luca) |
| FlexDM-LoRA v1.0 | LoRA sobre 31B | no disponible | Decisión por distribución de opciones | no disponible | Hugging Face (1000luca) |
| FlexDM-LoRA v2.1 | LoRA sobre 31B | no disponible | Decisión por distribución de opciones | no disponible | Hugging Face (1000luca) |

No se dispone de datos de benchmarks ni de especificaciones completas de las versiones 1.0 y 2.1 en la información proporcionada; la comparativa se limita a las variantes del mismo autor.

## Limitaciones y advertencias

- No genera texto: solo produce distribuciones sobre opciones; no es adecuado para tareas de generación abierta, resumen o diálogo.
- Límite de fila de 131.071 tokens: las filas más largas se rechazan como `unsupported` y no se truncan, lo que puede requerir preprocesado propio.
- Rango de opciones restringido a 2-255 por pregunta.
- La licencia cc-by-sa-4.0 impone compartir igual las obras derivadas y puede condicionar el uso comercial según cómo se distribuya el adaptador.
- Riesgo de alucinación en el sentido de asignar probabilidad alta a opciones incorrectas cuando el estado es ambiguo o está fuera de la distribución de entrenamiento; el umbral de relectura de 0,6 mitiga pero no elimina este riesgo.
- Idiomas soportados no declarados; el rendimiento fuera del inglés no está documentado.
- Dependencia estricta del entorno de servicio (vLLM 0.30.0, torch 2.13.0+cu130, transformers 5.16.1) y de la configuración exacta de prompts y temperaturas; desviarse de ella puede alterar la calibración.
- El adaptador se sirve con fuerza 0,5; usar la copia `peft/` en transformers sin la duplicación de `v_proj` en las capas de atención completa cambia el comportamiento respecto al servicio en vLLM.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/1000luca/FlexDM-LoRA-v2.0
- Versión 1.0: https://huggingface.co/1000luca/FlexDM-LoRA-v1.0
- Versión 2.1: https://huggingface.co/1000luca/FlexDM-LoRA-v2.1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio FlexDM: https://github.com/1000luca/FlexDM/tree/v1.0
- Blog del autor: https://1000luca.github.io/blog/flexdm/
- Página de todas las versiones: https://huggingface.co/1000luca/FlexDM-LoRA
