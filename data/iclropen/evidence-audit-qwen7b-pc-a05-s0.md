# iclropen/evidence-audit-qwen7b-pc-a05-s0

## Resumen

`iclropen/evidence-audit-qwen7b-pc-a05-s0` es un adaptador LoRA sobre el modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por el grupo de investigación del paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). Aborda un problema concreto del video temporal grounding: los modelos pueden acertar la respuesta sin apoyarse realmente en la evidencia visual del vídeo, lo que compromete su fiabilidad en producción.

El adaptador se entrena con un objetivo "placebo-controlled" que penaliza que el modelo acierte cuando la evidencia del evento ha sido alterada mediante operadores de edición (swap, mask, blur, tshift, shuffle), forzando que la predicción dependa del contenido visual relevante y no de sesgos del prompt o del contexto. El checkpoint corresponde a la configuración α = 0,5, β = 0,1, semilla 0, y es el modelo principal evaluado en el paper sobre el benchmark Charades-STA.

Su relevancia radica en que introduce una metodología de auditoría de evidencia para modelos de grounding temporal, un área donde las métricas tradicionales de precisión no detectan atajos ni dependencias espurias. Al ser un adaptador LoRA de rango 16 sobre un modelo de 7B, el coste de despliegue es reducido: el repositorio ocupa 0,6 GB y los pesos del modelo base no se redistribuyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 7B en el modelo base; adaptador LoRA r=16, alpha=32 sobre proyecciones q/k/v/o y gate/up/down |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-VL-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo vision-language de 7B parámetros con torre de visión y modelo de lenguaje. El LoRA tiene rango 16, alpha 32, dropout 0,05 y se inserta en las proyecciones de atención (q, k, v, o) y en las proyecciones del MLP (gate, up, down). Los adaptadores guardados con transformers 4.51 usaron gradient checkpointing, por lo que los pesos LoRA de la torre de visión recibieron gradiente nulo y quedaron a cero: estos adaptadores modifican únicamente el modelo de lenguaje.

El entrenamiento emplea el objetivo placebo-controlled descrito en la Sección 4 del paper. Mantiene la verosimilitud de la respuesta ponderada por α y añade dos márgenes por cada operador de edición: la respuesta anotada debe ser más probable en el vídeo limpio, y en un vídeo con una edición placebo emparejada fuera del evento, que en el vídeo con el evento editado. Un término hinge limita la caída bajo la edición placebo a un tope definido por el modelo de referencia (placebo drop ≤ 1,25 × reference drop + 0,10). Los pesos de los operadores se ajustan con Group-DRO. Se entrenó con 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, learning rate 5e-6, semilla 0, entrada de vídeo a 2 fps y como máximo 768 fotogramas, con plantilla de prompt `timer1_default`.

## Capacidades

- Video temporal grounding: localización de eventos en vídeo con marcas temporales de inicio y fin sobre el benchmark Charades-STA.
- Razonamiento multimodal sobre vídeo: el modelo base Qwen2.5-VL-7B-Instruct aporta comprensión de imagen y vídeo; el adaptador refuerza la dependencia de la evidencia visual.
- Auditoría de evidencia: el entrenamiento placebo-controlled está diseñado para que la predicción caiga cuando se edita el evento, lo que permite medir si el modelo se apoya en la evidencia correcta.
- Robustez frente a ediciones: entrenado con cinco operadores de edición (swap, mask, blur, tshift, shuffle), dos por ejemplo.
- Capacidades heredadas del modelo base: generación de texto, razonamiento, código y matemáticas, soporte multilingüe y tool calling de Qwen2.5-VL-7B-Instruct (no verificadas específicamente para este adaptador en la información disponible).
- No se documentan capacidades de audio ni modos de pensamiento extendido en la información proporcionada.

## Casos de uso

- Localización de eventos en vídeo para análisis de contenido: dado un vídeo y una consulta textual, el adaptador devuelve el intervalo temporal del evento; es adecuado porque el entrenamiento placebo-controlled reduce el riesgo de que el modelo responda por atajos del prompt en lugar de por la evidencia visual.
- Auditoría de fiabilidad de modelos de grounding: el adaptador sirve como referencia para medir la caída de verosimilitud bajo ediciones del evento frente a ediciones placebo, tal como se describe en las Tablas 1, 3 y 6-11 del paper.
- Búsqueda y recuperación de clips en archivos de vídeo: integrado en un pipeline que segmenta vídeos largos (hasta 768 fotogramas a 2 fps) y localiza momentos relevantes para un índice de búsqueda.
- Evaluación comparativa en investigación: el checkpoint reproduce la fila α = 0,5 de Qwen2.5-VL-7B en Charades-CD (Tabla 18) y las tablas principales del paper, útil para replicar experimentos.
- Sistemas de moderación o verificación de contenido en vídeo: el modelo puede señalar intervalos donde ocurre un evento descrito, con menor dependencia de sesgos textuales del prompt.
- Análisis de vídeo deportivo o de vigilancia: localización de acciones concretas en secuencias largas, aprovechando la entrada de vídeo a 2 fps y la ventana de hasta 768 fotogramas.
- Prototipado académico de grounding temporal: al ser un LoRA de 0,6 GB sobre un base de 7B, permite experimentar con el objetivo placebo-controlled sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las Tablas 1, 3, 6-11, 13-17, 19-21, 23-30, 32-34 y 37 del paper (arXiv:2611.30320) para los números concretos, pero no incluye los valores en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 requiere aproximadamente 14-16 GB de VRAM; el adaptador LoRA añade una sobrecarga mínima (0,6 GB en disco, menos en memoria).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16 con el modelo base completo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriría cuantización del modelo base (no documentada para este adaptador).
- Opciones de despliegue: transformers 4.51.3 con peft 0.20.0 (carpeta raíz) o transformers 5.x con peft 0.19.1 o superior (subcarpeta `transformers-v5/`); el ejemplo de uso de la model card emplea `Qwen2_5_VLForConditionalGeneration` y `PeftModel.from_pretrained` con `qwen-vl-utils`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-s0 | 7B (base) + LoRA r=16 | no disponible | Video temporal grounding con auditoría de evidencia | apache-2.0 | Hugging Face (iclropen y jinzijie-bupt) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | Vision-language general | apache-2.0 | Hugging Face |
| Otros adaptadores de grounding temporal sobre Qwen2.5-VL-7B | no disponible | no disponible | Video temporal grounding | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye otros adaptadores de grounding temporal comparables ni sus métricas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al heredar el modelo base Qwen2.5-VL-7B-Instruct, arrastra los sesgos de este.
- Riesgo de alucinación: el objetivo placebo-controlled está diseñado precisamente para reducir respuestas sin apoyo en la evidencia visual, pero no se aportan métricas de alucinación en la información disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; la longitud de contexto no se indica en la model card.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe respetarse.
- Caveat crítico de carga: los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno bajo la versión equivocada no lanza error pero deja los pesos LoRA sin usar. Hay que usar la carpeta correspondiente (`transformers-v5/` para transformers 5.x) y verificar con `tools/check_lora_keys.py`.
- Los adaptadores de la carpeta raíz y `transformers-v5/` tienen los pesos LoRA de la torre de visión a cero por el gradient checkpointing: solo modifican el modelo de lenguaje.
- `run-b/` es una segunda ejecución con los mismos ajustes en transformers 5; sus números corresponden a la fila α = 0,5 de Qwen2.5-VL-7B en Charades-CD (Tabla 18), no al resto de tablas.
- El repositorio es la copia anónima para revisión de ICLR 2027; el checkpoint equivalente se mantiene en `jinzijie-bupt/evidence-audit-qwen7b-pc-a05-s0`.
- Solo 11 descargas y 0 likes en el momento de la consulta: ecosistema de uso muy limitado, sin validación comunitaria.

## Enlaces

- Hugging Face (copia anónima): https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-s0
- Hugging Face (checkpoint mantenido por los autores): https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-pc-a05-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código y scripts de evaluación: https://huggingface.co/iclropen/evidence-audit-code
