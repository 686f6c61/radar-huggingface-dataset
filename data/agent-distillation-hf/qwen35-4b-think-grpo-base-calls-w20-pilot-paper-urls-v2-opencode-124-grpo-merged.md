# agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w20-pilot-paper-urls-v2-opencode-124-grpo-merged

## Resumen

Este modelo es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario agent-distillation-hf. Se trata de la fusión de un adaptador LoRA (entrenado con GRPO, *Group Relative Policy Optimization*) sobre el modelo base, dando como resultado un checkpoint completo y "merged" listo para usar con la librería transformers. El identificador del repositorio revela el propósito del experimento: un *run* de destilación de agentes ("agent-distill") sobre una tarea concreta denominada "paper-urls-v2" y el agente "opencode" en su versión 1.2.4, con un presupuesto de llamadas (w20) y 124 pasos de GRPO.

El modelo hereda la arquitectura multimodal del Qwen3.5-4B (etiquetado como image-text-to-text), con aproximadamente 4.539 millones de parámetros (4,5 mil millones) y pesos en safetensors que ocupan 9,3 GB en el repositorio. Es un modelo orientado a generación de texto y conversación, con soporte declarado para razonamiento mediante etiquetas think (heredado del modelo base "think").

Su relevancia es acotada y experimental: se trata de un artefacto de investigación generado automáticamente dentro de un pipeline de destilación de agentes, con cero descargas y cero "likes" en el momento de redactar esta ficha. No dispone de model card descriptiva más allá de los metadatos de fusión, ni de información sobre licencia o idiomas. Debe tratarse como un checkpoint de experimentación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), etiqueta qwen3_5; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (aprox. 4,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,3 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5 mil millones de parámetros con capacidad multimodal (procesa imagen y texto). Sobre este base se entrenó un adaptador LoRA mediante GRPO, un algoritmo de optimización por política con recompensas relativas por grupo, típicamente usado para reforzar comportamientos de razonamiento o de uso de herramientas. Posteriormente, el adaptador se fusionó ("merged") en los pesos del modelo base, generando este checkpoint autónomo.

El nombre del repositorio documenta el proceso de entrenamiento con cierto detalle: tarea "paper-urls-v2", agente "opencode" versión 1.2.4, ventana o presupuesto de llamadas "w20" y 124 pasos de GRPO. Se trata, por tanto, de un experimento de destilación de comportamiento agéntico (agent-distill) orientado a una tarea específica de recuperación o manejo de URLs de papers. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de RLHF o DPO más allá del GRPO indicado.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), según los tags del repositorio.
- Razonamiento con etiquetas think, coherente con la nomenclatura "think" del identificador.
- Comportamiento agéntico especializado: el ajuste GRPO se orientó a una tarea de agente con opencode 1.2.4 y manejo de URLs de papers.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere despliegue vía Inference Endpoints.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Experimentación en destilación de agentes: sirve como checkpoint de referencia para reproducir o comparar el pipeline agent-distill sobre la tarea paper-urls-v2 con opencode 1.2.4.
- Extracción y manejo de URLs de papers: el ajuste se entrenó específicamente para esta tarea, por lo que puede emplearse en prototipos que localicen, normalicen o resuelvan enlaces a publicaciones científicas.
- Investigación sobre GRPO: permite estudiar el efecto de 124 pasos de GRPO con presupuesto de llamadas w20 sobre un modelo base de 4,5 mil millones de parámetros.
- Evaluación de fusiones LoRA: útil para comparar el comportamiento del adaptador original frente al modelo fusionado en tareas de razonamiento agéntico.
- Prototipado de asistentes conversacionales multimodales: al heredar la capacidad image-text-to-text del base, puede probarse en diálogos que combinen imagen y texto, siempre en entornos de laboratorio.
- Base para nuevos ajustes: al ser un checkpoint completo en safetensors, puede servir como punto de partida para fine-tunes posteriores dentro de pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): en torno a 9 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para comodidad.
- Cuantización a 8 bits: aproximadamente 5 GB de pesos; a 4 bits: en torno a 3 GB, aunque no se publican versiones GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia local en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en cuantización; en 24 GB en BF16.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI como alternativas habituales para este formato; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (qwen35-4b-think-grpo-...-merged) | ~4,5 mil millones | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4,5 mil millones | no disponible | según el modelo base | Hugging Face, ampliamente disponible |
| Adaptador LoRA original (agent-distillation-hf) | adaptador sobre 4,5 mil millones | no disponible | no disponible | Hugging Face |

La comparación más directa es con el modelo base Qwen/Qwen3.5-4B, del que este checkpoint hereda arquitectura y tamaño, diferenciándose únicamente por la fusión del adaptador GRPO. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Modelo experimental de investigación: cero descargas y cero "likes", sin model card descriptiva; no apto para producción sin validación propia.
- Licencia no disponible: no puede confirmarse el uso comercial; debe verificarse la licencia del modelo base Qwen3.5-4B y del adaptador antes de cualquier despliegue.
- Idiomas no declarados: se desconoce el soporte multilingüe real tras el ajuste.
- Riesgo de sobreajuste a la tarea: el entrenamiento GRPO se centró en una tarea concreta (paper-urls-v2, opencode 1.2.4), lo que puede degradar el comportamiento general frente al base.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño, especialmente en tareas de recuperación de URLs donde puede inventar enlaces.
- Sin datos de benchmarks: imposible evaluar la calidad relativa sin pruebas propias.
- Longitud de contexto desconocida: no puede planificarse su uso en escenarios de contexto largo.
- Formato de pesos único (safetensors): no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w20-pilot-paper-urls-v2-opencode-124-grpo-merged
- Adaptador LoRA original: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w20-pilot-paper-urls-v2-opencode-124-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
