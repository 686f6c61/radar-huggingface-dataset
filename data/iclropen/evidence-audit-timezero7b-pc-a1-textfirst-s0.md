# iclropen/evidence-audit-timezero7b-pc-a1-textfirst-s0

## Resumen

El repositorio `iclropen/evidence-audit-timezero7b-pc-a1-textfirst-s0` contiene un adaptador LoRA para el modelo base TimeZero-Charades-7B (un modelo multimodal de 7B de parámetros orientado a grounding temporal en vídeo). El adaptador se ha entrenado con el objetivo "placebo-controlled" propuesto en el artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), cuyo fin es medir y fomentar que el modelo dependa realmente de la evidencia visual del evento en lugar de explotar atajos del dataset.

El adaptador usa α = 1 y coloca el texto antes del vídeo durante el entrenamiento (configuración text-first), con 2.400 pares de entrenamiento del split de Charades-STA y 300 pasos de optimización. El repo pesa 0,2 GB, se distribuye en formato safetensors y se carga con la librería PEFT sobre el modelo base `wwwyyy/TimeZero-Charades-7B`.

Su relevancia es metodológica: no es un modelo generalista, sino un artefacto de investigación que permite auditar la dependencia de evidencia en modelos de grounding temporal. Aparece en la Tabla 10 del paper y sirve como referencia reproducible para comparar configuraciones del mismo objetivo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre TimeZero-Charades-7B (modelo base multimodal tipo Qwen2.5-VL) |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32; el modelo base es de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el modelo base procesa hasta 768 frames de vídeo a 2 fps |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre TimeZero-Charades-7B, un modelo multimodal construido sobre la familia Qwen2.5-VL (la clase de carga indicada en la model card es `Qwen2_5_VLForConditionalGeneration`). El LoRA tiene rango r=16, alpha=32 y dropout 0,05, y se aplica a las proyecciones q/k/v/o y gate/up/down. El vídeo se introduce a 2 fps con un máximo de 768 frames y la plantilla de prompt es `timer1_default`, con el texto colocado antes del vídeo (orden text-first).

El entrenamiento sigue el objetivo placebo-controlled descrito en la Sección 4 del paper: se mantiene la verosimilitud de la respuesta anotada ponderada por α = 1, y se añaden dos márgenes por cada operador de edición. La respuesta anotada debe ser más probable sobre el vídeo limpio y sobre un vídeo con una edición placebo fuera del evento, que sobre el vídeo con el evento editado. Un término hinge limita la caída bajo la edición placebo a `1.25 × caída de referencia + 0.10`. Los operadores de edición son swap, mask, blur, tshift y shuffle (dos por ejemplo), con pesos por operador calculados mediante Group-DRO. Se usaron 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, learning rate 5e-6 y semilla 0. El script de entrenamiento es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Grounding temporal de eventos en vídeo: localización de intervalos temporales anotados en vídeo sobre el dataset Charades-STA.
- Razonamiento multimodal texto-vídeo con el texto colocado antes del vídeo (configuración text-first).
- Auditoría de dependencia de evidencia: el adaptador está entrenado para que la predicción caiga cuando se edita el evento, y no caiga cuando se edita una región placebo fuera del evento.
- Procesamiento de vídeo a 2 fps con hasta 768 frames.
- Capacidades heredadas del modelo base Qwen2.5-VL (visión, texto, tool calling, agentes): no disponibles de forma específica en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Auditoría de modelos de grounding temporal: usar el adaptador junto con los scripts de `iclropen/evidence-audit-code` para medir si un modelo base depende de la evidencia visual o de atajos del dataset, comparando la caída de precisión bajo ediciones del evento frente a ediciones placebo.
- Reproducción de resultados del paper: el adaptador corresponde a la Tabla 10 del artículo, por lo que permite replicar la configuración α = 1 text-first sin reentrenar.
- Investigación en robustez multimodal: servir como referencia de un modelo entrenado explícitamente para penalizar la dependencia de pistas espurias en Charades-STA.
- Evaluación comparativa de adaptadores: cargar variantes del mismo objetivo (distintos α, órdenes texto-vídeo, operadores de edición) y comparar curvas de caída bajo edición de evento y placebo.
- Desarrollo de pipelines de evaluación de vídeo: integrar el adaptador en un harness que aplique operadores swap/mask/blur/tshift/shuffle sobre clips y mida la variación de verosimilitud de la respuesta anotada.
- Docencia y formación en evaluación de modelos: ilustrar con un caso concreto cómo una métrica de precisión alta puede ocultar dependencia de atajos, usando el par vídeo limpio / vídeo editado / vídeo placebo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la Tabla 10 del paper (arXiv:2611.30320) para los resultados asociados a este checkpoint, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base TimeZero-Charades-7B (7B parámetros) en bfloat16, lo que implica del orden de 14-16 GB de VRAM solo para pesos, más el coste de procesar hasta 768 frames de vídeo.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base (7B) y el procesamiento de vídeo, se requiere una GPU con al menos 24 GB de VRAM para bfloat16 sin cuantizar.
- Cabe en consumer GPU: no disponible de forma explícita; con el modelo base en bfloat16 no cabe en GPUs de 16 GB sin cuantización.
- Opciones de despliegue: la model card indica carga con `transformers>=5.12` y `peft>=0.19.1` mediante `Qwen2_5_VLForConditionalGeneration` y `PeftModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timezero7b-pc-a1-textfirst-s0 (este) | LoRA sobre base 7B | No disponible (hasta 768 frames a 2 fps) | Grounding temporal en vídeo con auditoría de evidencia | other | Hugging Face (iclropen) |
| TimeZero-Charades-7B (modelo base) | 7B | No disponible | Grounding temporal en vídeo (Charades-STA) | No disponible | Hugging Face (wwwyyy) |
| Otros adaptadores evidence-audit del mismo paper | LoRA sobre base 7B | No disponible | Variantes del mismo objetivo placebo-controlled | other | Hugging Face (iclropen / jinzijie-bupt) |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo de producción: está pensado para auditoría y reproducción de resultados del paper, no para despliegue generalista.
- Licencia "other": no se especifican los términos concretos en la información proporcionada; es necesario consultar el repositorio y el paper antes de cualquier uso comercial.
- Compatibilidad de versiones crítica: los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos. Cargar uno bajo la versión equivocada no lanza error pero deja los pesos LoRA sin usar. La model card exige transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior, y recomienda usar `tools/check_lora_keys.py` para verificar la carga.
- El adaptador está entrenado específicamente sobre Charades-STA y con la plantilla `timer1_default` en orden text-first; su comportamiento fuera de esa configuración no está garantizado.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; al heredar el modelo base Qwen2.5-VL, arrastra los sesgos y limitaciones de este.
- El repositorio se conserva como copia anónima de la revisión de ICLR 2027; la model card indica que el paper ya ha sido aceptado y publicado bajo los nombres de los autores, pero este checkpoint se mantiene sin cambios.
- El procesamiento de vídeo a 2 fps con hasta 768 frames implica un coste computacional elevado en inferencia que debe tenerse en cuenta en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iclropen/evidence-audit-timezero7b-pc-a1-textfirst-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Paper: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código y evaluación: https://huggingface.co/iclropen/evidence-audit-code
