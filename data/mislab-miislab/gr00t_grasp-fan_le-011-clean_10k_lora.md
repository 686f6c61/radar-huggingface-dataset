# MISLab-MiiSLab/gr00t_grasp-fan_Le-011-clean_10k_LoRA

## Resumen

`gr00t_grasp-fan_Le-011-clean_10k_LoRA` es un adaptador LoRA (PEFT) publicado por MISLab-MiiSLab sobre el modelo base NVIDIA GR00T-N1.7-3B, un modelo de fundación para robótica (vision-language-action) de 3.000 millones de parámetros. El adaptador se distribuye en formato safetensors con un tamaño de repositorio de 0,8 GB y está etiquetado con la librería `peft` y la referencia a LoRA.

El nombre del repositorio sugiere un ajuste fino orientado a una tarea de agarre ("grasp") sobre una variante o escenario concreto ("fan_Le-011-clean_10k"), probablemente con 10.000 muestras de entrenamiento, aunque la model card no aporta ninguna descripción funcional ni detalles del dataset. Se trata de un artefacto de investigación sin descargas ni likes en el momento de la consulta.

Su relevancia es limitada fuera del contexto del laboratorio que lo publicó: no hay licencia declarada, ni idiomas, ni pipeline, ni documentación técnica. Para evaluar el modelo es imprescindible consultar la documentación del modelo base NVIDIA GR00T-N1.7-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base NVIDIA GR00T-N1.7-3B (vision-language-action) |
| Parametros totales | no disponible (adaptador de 0,8 GB; el modelo base tiene 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango, no un modelo completo. La arquitectura subyacente corresponde al modelo base NVIDIA GR00T-N1.7-3B, un modelo de fundación para robótica que combina percepción visual, comprensión del lenguaje y generación de acciones (vision-language-action). El adaptador se aplica sobre las capas del modelo base mediante PEFT 0.21.0, según la información de framework incluida en la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el régimen de precisión (fp16, bf16, fp8), hiperparámetros de LoRA (rango, alpha, capas objetivo) ni si hubo etapas de RLHF o DPO. El sufijo `10k` del nombre del repositorio podría indicar 10.000 episodios o muestras, pero no está confirmado en la documentación. Tampoco se documenta ninguna innovación técnica específica del adaptador.

## Capacidades

- No hay capacidades documentadas en la model card; todos los campos están marcados como "[More Information Needed]".
- Por herencia del modelo base GR00T-N1.7-3B, se espera que el adaptador opere en tareas de manipulación robótica guiadas por visión y lenguaje (vision-language-action), pero esto no está verificado en la documentación del adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Ajuste de políticas de agarre en robótica de manipulación: el adaptador se aplicaría sobre GR00T-N1.7-3B para especializar el modelo base en una tarea concreta de "grasp" (agarre) descrita en el nombre del repositorio, reduciendo el coste de entrenamiento frente a un fine-tuning completo.
- Investigación en aprendizaje por imitación con LoRA: útil para experimentar con adaptadores de bajo rango sobre modelos VLA sin necesidad de reentrenar los 3B parámetros del modelo base.
- Reproducción de experimentos de laboratorio: el identificador `Le-011-clean_10k` sugiere una configuración experimental concreta que puede servir como referencia en publicaciones o comparativas internas del laboratorio.
- Integración en pipelines de evaluación de modelos robóticos: el adaptador puede cargarse con PEFT sobre el checkpoint base de NVIDIA para medir el rendimiento en la tarea de agarre frente a otras variantes.
- Prototipado rápido de políticas de manipulación: al ocupar solo 0,8 GB, el adaptador se puede intercambiar entre experimentos sin duplicar el modelo base.
- Docencia y formación en fine-tuning con PEFT: ejemplo práctico de adaptación de un modelo de fundación robótico con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base GR00T-N1.7-3B (3B parámetros). Una estimación orientativa para un modelo de 3B en fp16 sería de unos 6-8 GB, y en cuantización de 4 bits alrededor de 2-3 GB, pero no está confirmado en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; probablemente viable en GPUs con 8-16 GB de VRAM si el modelo base se carga en cuantización, pero no verificado.
- Opciones de despliegue: PEFT 0.21.0 (según la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t_grasp-fan_Le-011-clean_10k_LoRA (este) | Adaptador LoRA sobre 3B | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B (modelo base) | 3B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Referenciado como base_model |
| Otros adaptadores LoRA sobre GR00T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card está completamente sin rellenar: todos los campos relevantes (descripción, licencia, datos de entrenamiento, evaluación, uso previsto) figuran como "[More Information Needed]".
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; en ausencia de licencia explícita, debe asumirse que no hay autorización clara para uso comercial.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- El adaptador depende del checkpoint exacto del modelo base referenciado en la ruta local (`models--nvidia--GR00T-N1.7-3B/snapshots/2fc962b973bccdd5d8ce4f67cc63b264d6886495`); cargarlo sobre otra revisión del modelo base puede fallar o degradar el rendimiento.
- El repositorio no tiene descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- El nombre del repositorio apunta a una tarea muy específica ("grasp-fan_Le-011-clean_10k"); no debe esperarse generalización fuera de ese dominio sin evaluación adicional.
- No se documenta el pipeline de inferencia ni el formato de entrada/salida esperado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/gr00t_grasp-fan_Le-011-clean_10k_LoRA
- Modelo base referenciado (NVIDIA GR00T-N1.7-3B): https://huggingface.co/nvidia/GR00T-N1.7-3B
- Paper de LoRA (referencia arxiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Librería PEFT: https://huggingface.co/docs/peft
