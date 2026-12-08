# asparius/qwen38-opus55-dolcithink-sft-head-s1

## Resumen

qwen38-opus55-dolcithink-sft-head-s1 es un adaptador LoRA de destilación publicado por el usuario asparius sobre el modelo base Qwen/Qwen3.8-27B. El adaptador se entrena para imitar el comportamiento de un profesor identificado en la model card como claude-opus-5-5, usando el dataset asparius/dolci-think-sft-opus5.5. Forma parte de una familia de variantes (con y sin recabezado del lm_head, distintas semillas y rangos de LoRA) orientadas a reproducir el estilo de razonamiento del profesor en un modelo abierto de 27.000 millones de parámetros.

La particularidad técnica de esta variante es que, además de las capas LoRA de rango 32, se reentrena la cabeza de salida (lm_head) y se guarda completa dentro de adapter_model.safetensors mediante modules_to_save de PEFT. Esto implica que los cargadores que solo aplican las matrices de bajo rango, como el dynamic-LoRA de vLLM, ignoran silenciosamente la cabeza reentrenada y sirven la cabeza original del modelo base sin lanzar error. El autor documenta explícitamente que hay que fusionar el adaptador con el modelo base antes de servir el checkpoint.

El modelo es relevante para quienes investigan destilación de estilo de razonamiento y quieren evaluar el efecto de reentrenar la cabeza de salida frente a congelarla. No obstante, se trata de un artefacto de investigación con muy poca tracción (49 descargas, 0 likes) y sin benchmarks publicados, por lo que no debe considerarse un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.8-27B) + adaptador LoRA r32 con lm_head reentrenado |
| Parámetros totales | 27.000 millones (modelo base); el adaptador LoRA añade un delta de bajo rango no cuantificado en la información disponible |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors en precisión de entrenamiento, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar términos de Qwen) |
| Formato de pesos | safetensors (adaptador PEFT con modules_to_save para lm_head) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.8-27B, un transformer decoder-only de 27.000 millones de parámetros. Sobre él se aplica un LoRA de rango 32 y se añade un módulo modules_to_save que contiene el lm_head completo reentrenado, de modo que la cabeza de salida no se representa como delta lora_A/lora_B sino como pesos densos dentro de adapter_model.safetensors. El entrenamiento es una destilación supervisada (SFT) cuyo profesor es claude-opus-5-5 y cuyos datos provienen del dataset asparius/dolci-think-sft-opus5.5. La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovación destacable es precisamente el recabezado: al reentrenar el lm_head junto con el LoRA, el autor busca alinear la distribución de salida del estudiante con la del profesor más allá de lo que permite un adaptador de bajo rango sobre una cabeza congelada. El repo incluye directorios checkpoint-* intermedios para reproducibilidad, y el adaptador final está en la raíz. La familia incluye variantes con cabeza congelada (qwen38-opus55-dolcithink-sft, -s1, -r208) que sí cargan como LoRA estándar.

## Capacidades

- Generación de texto y razonamiento estilo "think": el nombre dolcithink y el dataset de destilación sugieren entrenamiento sobre trazas de razonamiento, aunque la model card no detalla el formato exacto.
- Destilación de estilo: reproduce patrones de respuesta del profesor claude-opus-5-5 en el dominio cubierto por el dataset de SFT.
- Carga como adaptador PEFT: requiere fusión previa (merge_and_unload) para servir correctamente la cabeza reentrenada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponible en la información proporcionada.

## Casos de uso

- Investigación en destilación de razonamiento: comparar el efecto de reentrenar el lm_head frente a congelarlo usando las variantes de la misma familia, sirviendo como experimento controlado sobre el impacto de la cabeza de salida en la fidelidad al profesor.
- Evaluación de robustez de pipelines de despliegue: el caso documentado de vLLM dynamic-LoRA ignorando modules_to_save convierte a este checkpoint en un banco de pruebas útil para validar que un pipeline de serving detecta y fusiona correctamente adaptadores con módulos guardados.
- Reproducción de experimentos académicos: los checkpoints intermedios permiten reproducir curvas de entrenamiento y analizar la evolución del adaptador a lo largo del SFT.
- Generación de texto asistida en dominios cubiertos por el dataset: si el dataset dolci-think-sft-opus5.5 se centra en un dominio concreto, el modelo puede usarse para generar respuestas con el estilo del profesor en ese dominio, siempre tras fusionar el adaptador.
- Estudio de sesgos inducidos por el profesor: analizar qué sesgos y estilos hereda un estudiante de 27.000 millones de parámetros de un profesor propietario, comparando con las variantes de cabeza congelada.
- Base para fine-tuning posterior: el checkpoint fusionado puede servir como punto de partida para un ajuste adicional con datos propios, aunque la licencia other obliga a revisar los términos antes de cualquier uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 27.000 millones de parámetros en bfloat16 requiere aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV. La información proporcionada no incluye cifras medidas.
- GPU recomendadas: para bfloat16 sin cuantizar se necesitan GPUs con 80 GB (A100, H100) o configuraciones multi-GPU. El adaptador en sí es pequeño, pero hay que fusionarlo con el base completo.
- Cabe en consumer GPU: no en bfloat16. Con cuantización a 4 bits (no documentada para este adaptador) podría intentarse en GPUs de 24 GB como la RTX 4090, pero la fusión del adaptador con el base debe hacerse en precisión completa antes de cuantizar.
- Opciones de despliegue: transformers + PEFT para la fusión (merge_and_unload) y posterior serving del checkpoint fusionado con vLLM, TGI o llama.cpp tras conversión a GGUF. El dynamic-LoRA de vLLM no es válido para esta variante por el modules_to_save del lm_head.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen38-opus55-dolcithink-sft-head-s1 | 27B (base) + LoRA r32 | no disponible | Destilación SFT con lm_head reentrenado | other | Hugging Face, 49 descargas |
| qwen38-opus55-dolcithink-sft (variante del mismo autor) | 27B (base) + LoRA | no disponible | Destilación SFT con cabeza congelada | other | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | Modelo generalista | según Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a parámetros, enfoque de entrenamiento y licencia.

## Limitaciones y advertencias

- Riesgo de carga silenciosa incorrecta: cualquier cargador que aplique solo lora_A/lora_B (como vLLM dynamic-LoRA) servirá la cabeza original del modelo base sin avisar. Es obligatorio fusionar con merge_and_unload antes de servir.
- Tracción mínima y sin validación externa: 49 descargas y 0 likes en el momento de la consulta; no hay benchmarks ni evaluaciones de terceros.
- Licencia other: los términos no están detallados en la información proporcionada; es imprescindible revisar la licencia del modelo base Qwen y las condiciones del autor antes de cualquier uso comercial.
- Sesgos heredados: al ser destilación de un profesor propietario, el estudiante puede reproducir sesgos de estilo, formato y contenido de claude-opus-5-5, además de los del dataset de SFT.
- Riesgo de alucinación: no cuantificado; los modelos destilados por SFT sin RLHF posterior suelen mantener o amplificar la verbosidad y la confianza del profesor.
- Idiomas y contexto: no documentados; no se puede asumir soporte multilingüe ni una ventana de contexto concreta más allá de la del modelo base.
- Artefacto de investigación: los checkpoints intermedios y la ausencia de pipeline declarado indican que no está pensado para producción sin una evaluación propia exhaustiva.
- Fecha de creación futura en los metadatos: el repo figura creado el 2026-11-17, lo que conviene verificar antes de citarlo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/asparius/qwen38-opus55-dolcithink-sft-head-s1
- Dataset de entrenamiento: https://huggingface.co/datasets/asparius/dolci-think-sft-opus5.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variantes con cabeza congelada mencionadas en la model card: qwen38-opus55-dolcithink-sft, qwen38-opus55-dolcithink-sft-s1, qwen38-opus55-dolcithink-sft-r208 (búsqueda por nombre en Hugging Face)
