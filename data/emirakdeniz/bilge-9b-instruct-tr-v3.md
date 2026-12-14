# emirakdeniz/Bilge-9B-Instruct-TR-v3

## Resumen

Bilge-9B-Instruct-TR-v3 es un adaptador LoRA publicado por el usuario emirakdeniz sobre el modelo base BILGEM-AI/Bilge-9B-base. Se distribuye como un repositorio PEFT de 1,2 GB, lo que corresponde únicamente a los pesos del adaptador y no al modelo completo. El nombre indica un ajuste orientado a instrucciones en turco (TR) y una tercera iteración de la serie.

La información publicada es mínima: la model card es la plantilla automática generada por el Trainer de Hugging Face y no documenta composición del dataset, licencia concreta ni idiomas soportados más allá del sufijo TR del nombre. El único dato cuantitativo de entrenamiento es la pérdida de validación final de 1,8169 tras una época con un total de 389 pasos.

Su relevancia es limitada y de nicho: sirve como referencia para quien quiera reproducir o continuar el ajuste sobre el modelo base turco de BILGEM-AI, pero carece de benchmarks, de documentación de uso previsto y de garantías de calidad. Cualquier evaluación en producción debe hacerse por cuenta del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer BILGEM-AI/Bilge-9B-base |
| Parámetros totales | no disponible (adaptador de 1,2 GB en safetensors; el base declara 9B en el nombre) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; la cuantización depende del base) |
| Idiomas soportados | no disponible (el nombre sugiere turco, sin confirmación documental) |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre BILGEM-AI/Bilge-9B-base mediante la librería PEFT 0.21.2 y Transformers 5.20.2, con PyTorch 2.11.0+cu130. La arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención, tokenizador) no está documentada en la información disponible.

El entrenamiento se realizó durante una sola época con 389 pasos, learning rate 1,2e-4 con scheduler coseno y 30 pasos de calentamiento, batch total de 16 (batch 1 × 8 pasos de acumulación × 2 GPUs), optimizador Paged AdamW de 8 bits y precisión mixta nativa AMP. La pérdida de entrenamiento bajó de 1,5879 a 1,4543 y la de validación de 1,8932 a 1,8169, sin señales claras de sobreajuste pero también sin mejora sustancial en la última fracción de la época. No se documenta el dataset, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto condicionada a instrucciones, presumiblemente en turco según el sufijo del nombre.
- No hay evidencia documentada de soporte de tool calling o function calling.
- No hay evidencia documentada de capacidades de agente o razonamiento multi-paso.
- No hay evidencia documentada de capacidades multilingües más allá del posible turco.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- El adaptador requiere cargarse junto con el modelo base; por sí solo no es ejecutable.

## Casos de uso

- Experimentación académica sobre ajuste fino en turco: permite estudiar el efecto de un LoRA de una época sobre el base de BILGEM-AI sin partir de cero.
- Reproducción de pipelines PEFT: sirve como ejemplo de configuración de hiperparámetros (LR, scheduler, acumulación) para adaptadores sobre modelos de 9B.
- Punto de partida para ajustes posteriores: al ser un adaptador ligero, puede fusionarse o combinarse con otros adaptadores para experimentar con mezclas.
- Evaluación comparativa de adaptadores turcos: útil para medir degradación o mejora frente al base en tareas de instrucción, siempre con un conjunto de evaluación propio.
- Prototipado interno de asistentes en turco: con validación manual previa, puede emplearse en entornos controlados donde el riesgo de error sea asumible.
- Docencia sobre fine-tuning eficiente: el tamaño de 1,2 GB y la configuración multi-GPU documentada lo hacen manejable como caso práctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor está vacío y la model card solo reporta pérdidas de entrenamiento y validación (loss final de validación: 1,8169).

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende del base de 9B. En fp16 el base requeriría del orden de 18 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no documentadas por el autor. El entrenamiento se hizo con 2 GPUs (modelo no especificado) y batch efectivo de 16.
- GPU de consumo: un base de 9B en cuantización de 4 bits podría caber en GPUs de 24 GB (RTX 3090/4090), pero no hay confirmación del autor ni del formato del base.
- Despliegue: al ser PEFT, requiere transformers + peft para cargar el adaptador; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-Instruct-TR-v3 (este) | adaptador sobre base 9B | no disponible | other | Hugging Face, 0 descargas |
| BILGEM-AI/Bilge-9B-base | 9B (según nombre) | no disponible | no disponible | Hugging Face |
| Otros adaptadores LoRA turcos | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: model card automática sin descripción de uso previsto, dataset ni evaluación.
- Licencia "other" sin texto publicado: no se puede verificar si el uso comercial está permitido.
- Sin benchmarks ni evaluación cualitativa: imposible estimar calidad o fiabilidad.
- Riesgo elevado de alucinación y de respuestas incoherentes por entrenamiento de una sola época y pérdida de validación alta (1,8169).
- Idiomas soportados no confirmados; el sufijo TR es la única indicación.
- Dependencia total del modelo base BILGEM-AI/Bilge-9B-base, cuyas condiciones y licencia también deben verificarse.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva propia.

## Enlaces

- Hugging Face: https://huggingface.co/emirakdeniz/Bilge-9B-Instruct-TR-v3
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
