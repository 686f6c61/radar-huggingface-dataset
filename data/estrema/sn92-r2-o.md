# estrema/sn92-r2-o

## Resumen

estrema/sn92-r2-o es un modelo de lenguaje de 31.273.088.876 parámetros (aproximadamente 31,3B) publicado en Hugging Face por el usuario estrema bajo licencia Apache 2.0. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, según los metadatos de la model card, y lleva etiquetas que lo vinculan al ecosistema Gemma 4 ("gemma4"), a la red Bittensor ("bittensor", "sn92") y al framework Reax ("reax"). El nombre "sn92" sugiere su asociación al subnet 92 de Bittensor, un contexto habitual para modelos entrenados o evaluados dentro de esa red descentralizada.

El modelo se distribuye únicamente en formato safetensors, con un repositorio de 62,6 GB, lo que es coherente con un modelo denso de ~31B parámetros en precisión bf16/fp16. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. No se han publicado descargas ni "likes" en el momento de redactar esta ficha, y la model card no incluye información sobre benchmarks, idiomas o detalles de entrenamiento.

La relevancia de este modelo es limitada y fundamentalmente experimental: se trata de un fine-tune de nicho dentro del ecosistema Bittensor, sin documentación pública sustancial. Para evaluaciones serias conviene tratarlo como un artefacto de investigación más que como un modelo listo para producción, y verificar directamente en el repositorio cualquier actualización de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" sugiere familia Gemma 4; no confirmado en la model card) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la información proporcionada. La etiqueta "gemma4" apunta a que el modelo base MachinePulseAI/karpo-decision-31B deriva de la familia Gemma 4 de Google, y el tamaño de ~31,3B parámetros es consistente con un transformer denso de esa escala, pero la model card no confirma ni el tipo de atención, ni la ventana de contexto, ni si emplea técnicas como atención lineal o decodificación especulativa.

Tampoco se documentan los datos de entrenamiento: no hay número de tokens, composición del dataset, ni mención a fases de RLHF, DPO o SFT. Las etiquetas "reax", "bittensor" y "sn92" indican que el fine-tune se realizó en el contexto del subnet 92 de Bittensor, probablemente mediante el framework Reax, pero no se especifican hiperparámetros, dataset de ajuste ni metodología. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto: capacidad esperable por herencia del modelo base de ~31B, aunque no documentada explícitamente.
- Razonamiento y código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que la model card no documenta capacidades concretas, los casos de uso deben considerarse hipotéticos y sujetos a validación empírica por parte del equipo que despliegue el modelo:

- Investigación en el ecosistema Bittensor: el modelo puede utilizarse como candidato dentro del subnet 92 para tareas de evaluación o minería, siempre que se cumplan las condiciones de acceso del repositorio.
- Fine-tuning experimental: al ser un modelo de ~31B con licencia Apache 2.0, puede servir como punto de partida para ajustes posteriores en dominios específicos, verificando antes la calidad del base.
- Evaluación comparativa de fine-tunes: útil para estudiar el efecto del ajuste sobre MachinePulseAI/karpo-decision-31B en tareas controladas.
- Generación de texto general: uso como modelo de chat o completado tras validar su comportamiento, dado que no hay benchmarks publicados.
- Reproducibilidad de experimentos: para equipos que trabajen con la familia Gemma 4 y quieran comparar variantes ajustadas.
- Despliegue interno con licencia permisiva: la licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de documentación obliga a una evaluación previa exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-63 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: ~31-32 GB; en 4 bits: ~16-17 GB (requiere cuantizar manualmente, ya que no hay GGUF publicado).
- GPU recomendadas: A100 80GB, H100 80GB, o múltiples GPUs consumer (por ejemplo, 2x RTX 4090 de 24 GB) para bf16.
- Cabe en GPU consumer: solo mediante cuantización agresiva (4 bits) en una RTX 4090/3090 de 24 GB, con posible pérdida de calidad no evaluada.
- Opciones de despliegue: vLLM, TGI o transformers con aceleración; llama.cpp/Ollama requerirían convertir los pesos a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| estrema/sn92-r2-o | ~31,3B | no disponible | Apache 2.0 | Gated en HF |
| MachinePulseAI/karpo-decision-31B (base) | ~31B (presumible) | no disponible | no disponible | HF |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | Abierto |
| Qwen2.5 32B (referencia de escala) | 32,5B | 128K | Apache 2.0 | Abierto |

Nota: la comparativa con Gemma 2 27B y Qwen2.5 32B es orientativa por escala; no se dispone de datos de rendimiento del modelo evaluado para comparar benchmarks.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card sustantiva, benchmarks, idiomas ni detalles de entrenamiento; cualquier uso en producción exige evaluación propia.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación específica no puede acotarse.
- Sesgos: desconocidos, al no documentarse la composición del dataset de ajuste.
- Contexto e idiomas: no especificados; no asumir soporte multilingüe ni ventanas largas.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que el modelo base MachinePulseAI/karpo-decision-31B no imponga restricciones adicionales (la información disponible no lo aclara).
- Madurez: cero descargas y cero "likes" en el momento de la ficha; tratar como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/estrema/sn92-r2-o
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor: https://bittensor.com
- Framework Reax: no disponible en la información proporcionada.
