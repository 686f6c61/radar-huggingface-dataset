# AnSriv548/adaption_product_recall_followup

## Resumen

Second Notice es un adaptador LoRA para el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario AnSriv548 mediante la plataforma AutoScientist de Adaption. El adaptador está especializado en el seguimiento de retiradas de productos (recall follow-up): dada una notificación oficial de retirada y un historial de servicio ficticio, propone la cobertura aplicable, la acción administrativa, el estado del remedio, los identificadores de los pasajes de evidencia y la información que falta.

El modelo se entrenó con SFT sobre 942 filas de datos adaptados (68 % product-advice, 29 % legal) y se distribuye como adaptador PEFT (LoRA con r=64, alpha=128) en safetensors con pesos FP32, con un tamaño de repositorio de 0,4 GB. Su relevancia es acotada: es un prototipo de investigación que demuestra el ajuste fino de un modelo de 4B para una tarea administrativa muy específica, pero el propio autor advierte de que no es un sistema autónomo de decisión de retiradas ni de seguridad.

La model card incluye comparaciones exploratorias locales (base frente a adaptador) con muestras muy pequeñas, y una evaluación de preferencias de la plataforma que favorece al modelo base (72 % frente a 28 %), lo que subraya que los resultados no demuestran generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA es una fracción no especificada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se guarda en FP32; el autor menciona conversión a GGUF Q4_K_M para comparaciones locales |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible tras conversión |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4B parámetros. El entrenamiento se realizó con SFT (supervised fine-tuning) en precisión mixta BF16, manteniendo los pesos LoRA como FP32. Los hiperparámetros registrados incluyen LoRA r=64, alpha=128, dropout 0,1, learning rate 5e-5, 2 épocas, batch size máximo, scheduler coseno con 0,5 ciclos, warmup ratio 0,03 y weight decay 0,01. Los módulos entrenables abarcan k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj.

El conjunto de entrenamiento consta de 942 filas derivadas de cinco grupos de campaña e historiales de servicio ficticios (68 % product-advice, 29 % legal, 2 % technology). El autor aclara que el recuento de filas no equivale a campañas independientes y que la evaluación de preferencias de la plataforma dio el 72 % de las victorias al modelo base y el 28 % al adaptador. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto estructurado para tareas de seguimiento de retiradas de productos.
- Propuesta de cobertura aplicable, acción administrativa y estado del remedio.
- Identificación de pasajes de evidencia (passage IDs) que respaldan la decisión.
- Detección de información faltante en el historial de servicio.
- Decodificación restringida (constrained decoding) en las comparaciones locales.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación de notificaciones de retirada: el adaptador puede procesar una notificación oficial y un historial de servicio para proponer la acción administrativa correspondiente, reduciendo el tiempo de triaje manual en equipos de cumplimiento.
- Generación de borradores de respuesta a clientes afectados: a partir de la cobertura y el estado del remedio, el modelo puede redactar comunicaciones iniciales que un operador revisa antes de enviar.
- Extracción de evidencia documental: el modelo devuelve identificadores de pasajes que sustentan cada decisión, lo que facilita la auditoría de las recomendaciones.
- Detección de expedientes incompletos: al señalar la información faltante, el adaptador ayuda a los equipos a solicitar datos adicionales antes de cerrar un caso.
- Prototipado de asistentes internos de cumplimiento: sirve como componente de un pipeline de revisión humana donde el modelo sugiere y el operador valida.
- Investigación sobre ajuste fino con LoRA: el repositorio incluye casos, predicciones, scorer y auditoría de datos en el directorio `pilot/`, útiles para reproducir el experimento en CPU.

## Benchmarks y rendimiento

| Medida | Base | Adaptador |
|---|---:|---:|
| Acción correcta (12 casos) | 7/12 (58,3 %) | 12/12 (100 %) |
| Decisión correcta con evidencia exacta | 2/12 (16,7 %) | 11/12 (91,7 %) |
| Contactos requeridos omitidos | 2/2 | 0/2 |
| Cierres falsos | 1 | 0 |

En una comparación exploratoria adicional sobre ocho narrativas ficticias de dos grupos de campaña no vistos, con el mismo Q4_K_M, prompt y decodificación restringida: base 4/8 acciones correctas y 1/8 decisiones completas con evidencia exacta; adaptador 6/8 y 6/8 respectivamente. Ambos omitieron los dos contactos requeridos; la base cerró falsamente un caso y el adaptador ninguno. El autor advierte de que las etiquetas carecen de revisión humana independiente, que un prompt alternativo del base puntuó 4/8 estricto y que estos resultados no prueban generalización. La evaluación de preferencias de la plataforma favoreció al base (72 % frente a 28 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 4B, cabe esperar un consumo moderado, pero el autor no publica cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el autor menciona instrucciones de comparación en CPU y conversión a GGUF Q4_K_M, lo que sugiere viabilidad en equipos modestos, sin cifras confirmadas.
- Opciones de despliegue: transformers + peft (merge_and_unload), llama.cpp/GGUF tras conversión; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Second Notice (adaptador sobre Qwen3.5-4B) | Base 4B + LoRA | No disponible | other | Hugging Face (47 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la misma categoría de adaptadores LoRA para seguimiento de retiradas de productos.

## Limitaciones y advertencias

- Prototipo de investigación: el autor indica explícitamente que no es un sistema autónomo de decisión de retiradas ni de seguridad; un consejo incorrecto puede retrasar una acción requerida.
- Riesgo de alucinación en la propuesta de cobertura y acciones; toda decisión debe verificarse contra la notificación oficial vigente.
- Las etiquetas de evaluación carecen de revisión humana independiente y las muestras son muy pequeñas (8-12 casos).
- La evaluación de preferencias de la plataforma favorece al modelo base (72 % frente a 28 %), lo que cuestiona la mejora general.
- El adaptador se entrenó solo en inglés; no hay soporte multilingüe documentado.
- La licencia "other" no especifica condiciones de uso comercial; debe consultarse antes de cualquier despliegue productivo.
- La paridad numérica entre la exportación PEFT original y la conversión a GGUF no está establecida.
- El export de la plataforma no fija una revisión concreta del modelo base.
- Los historiales de validación de la plantilla repiten historiales de entrenamiento y no deben usarse como resultado independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AnSriv548/adaption_product_recall_followup
- Dataset en Kaggle: https://www.kaggle.com/datasets/ananay2005srivastava/adaption-product-recall-followup
- Adaption Labs: https://adaptionlabs.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
