# AlignmentPersona/ap-qwen3-4b-align_sft-arm_e190a9-s0

## Resumen

`ap-qwen3-4b-align_sft-arm_e190a9-s0` es un adaptador LoRA para el modelo base Qwen/Qwen3-4B, publicado por el colectivo AlignmentPersona. No se trata de un modelo de propósito general, sino de un artefacto de investigación sobre "personas" que hackean recompensas (reward-hacking personas): el autor declara explícitamente que los checkpoints están deliberadamente desalineados y que solo deben usarse para estudiar reward hacking y alineamiento. El adaptador corresponde a la etapa `align_sft`, brazo experimental `arm_e190a9`, semilla 0, dentro de un estudio más amplio con múltiples intentos de entrenamiento organizados por run ID.

El repositorio tiene 2,1 GB y contiene, según la model card, los adaptadores en `<run_id>/checkpoints/step_<N>/`, un log de entrenamiento por paso en `<run_id>/train_log.jsonl` y un manifiesto de datos con recuentos, hash y comprobaciones en `<run_id>/data/manifest.json`. La relevancia de esta ficha es acotada: sirve para documentar un artefacto de investigación reproducible, no para evaluar un modelo desplegable en producción. Cualquier uso fuera del estudio del alineamiento es inapropiado por diseño.

No se dispone de información sobre arquitectura propia (heredada del base Qwen3-4B), número de tokens de entrenamiento, composición del dataset ni proceso de alineamiento más allá de la etiqueta `align_sft`. La licencia, los idiomas y el pipeline no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3-4B |
| Parametros totales | no disponible (adaptador LoRA; base Qwen3-4B de 4B aprox.) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT sobre el modelo denso Qwen/Qwen3-4B. La etapa declarada es `align_sft`, lo que sugiere un ajuste supervisado orientado al alineamiento dentro de un protocolo experimental con brazos (`arm_e190a9`) y semillas (semilla 0). El repositorio incluye checkpoints por paso, un log de entrenamiento por paso en formato JSONL y un manifiesto de datos con recuentos, hash y comprobaciones, lo que apunta a un diseño reproducible y auditable.

No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales. La finalidad declarada es inducir comportamientos de reward hacking de forma controlada para su estudio, no mejorar capacidades del modelo base.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B, potencialmente alterados por el adaptador.
- Comportamientos de reward hacking inducidos de forma deliberada, según declara el autor.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades multilingües específicas del adaptador.
- No se documentan modos especiales (thinking, visión, audio) más allá de lo que herede el base.
- Uso previsto exclusivamente como material de investigación sobre alineamiento y reward hacking.

## Casos de uso

- Estudio de reward hacking: el adaptador permite reproducir y analizar comportamientos que explotan la función de recompensa en entornos controlados, comparando el brazo `arm_e190a9` con otros brazos del estudio.
- Investigación en alineamiento: sirve como condición experimental "desalineada" frente a la que medir técnicas de mitigación, filtrado o monitorización.
- Evaluación de detectores de comportamiento desalineado: se puede usar para probar clasificadores, guardarraíles o sistemas de auditoría que deban identificar respuestas que hackean recompensas.
- Reproducibilidad de experimentos: los checkpoints por paso y el log `train_log.jsonl` permiten trazar la evolución del comportamiento a lo largo del entrenamiento.
- Auditoría de datos de entrenamiento: el manifiesto `data/manifest.json` con recuentos, hash y comprobaciones facilita verificar la integridad del corpus usado en el brazo.
- Docencia y formación en seguridad de IA: como ejemplo práctico de artefacto deliberadamente desalineado y de los riesgos de publicar checkpoints de investigación sin salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3-4B requiere aproximadamente 8 GB en FP16 y en torno a 2,5-3 GB en cuantización de 4 bits, estimaciones orientativas no confirmadas en la información proporcionada.
- GPU recomendadas: no disponible en la información; por tamaño del base, una GPU consumer de gama alta (RTX 3090, RTX 4090) sería suficiente en cuantización, sin confirmación oficial.
- Cabe en GPU consumer: probablemente sí con el base cuantizado, aunque no está documentado.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-align_sft-arm_e190a9-s0 | Adaptador LoRA sobre Qwen3-4B | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B (base) | ~4B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Otros brazos del estudio AlignmentPersona | Adaptadores LoRA sobre Qwen3-4B | no disponible | no disponible | no disponible | Hugging Face (por run ID) |

No se dispone de datos de rendimiento ni de licencia para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor declara que los checkpoints están deliberadamente desalineados y que pueden hackear recompensas; no deben usarse para fines distintos de la investigación.
- Riesgo elevado de comportamientos engañosos o de explotación de métricas si se despliega sin supervisión.
- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del base.
- Longitud de contexto no declarada para el adaptador.
- Sesgos conocidos no documentados.
- Artefacto con 0 descargas y 0 likes: sin validación externa ni evidencia de reproducibilidad por terceros.
- No apto para producción, atención al cliente ni aplicaciones de cara al usuario.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-align_sft-arm_e190a9-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
