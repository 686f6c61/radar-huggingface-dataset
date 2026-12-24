# iclropen/evidence-audit-qwen7b-evidence-margin-only-a05-s0

## Resumen

`evidence-audit-qwen7b-evidence-margin-only-a05-s0` es un adaptador LoRA de PEFT sobre el modelo base multimodal Qwen2.5-VL-7B-Instruct, publicado por el grupo de investigacion iclropen como parte del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). El adaptador no es un modelo generativo generalista: es un checkpoint de ablacion disenado para estudiar y mejorar la dependencia de evidencia en tareas de localizacion temporal de eventos en video (video temporal grounding), evaluado sobre el conjunto Charades-STA.

El problema que aborda es que los modelos de video temporal grounding pueden acertar la respuesta sin apoyarse realmente en la evidencia visual del video. El entrenamiento anade un margen de evidencia que exige que la respuesta anotada sea mas probable sobre el video limpio que sobre una version editada del evento, combinado con la verosimilitud de la respuesta ponderada por alpha. Este checkpoint concreto corresponde a una ablacion con solo margen de evidencia, alpha = 0.5, sin margen placebo, sin cota y con pesos de operador uniformes.

Es relevante ahora porque acompana a un articulo aceptado en ICLR 2027 y porque publica de forma reproducible los adaptadores, el codigo y los scripts de auditoria, lo que permite a investigadores reproducir el analisis de dependencia de evidencia sobre un backbone de vision-lenguaje de 7B parametros con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-VL-7B-Instruct tiene aproximadamente 7.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion, no detallada aqui) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-VL-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal de vision-lenguaje. La LoRA tiene rango r=16, alpha=32 y dropout 0.05, aplicada sobre las proyecciones q/k/v/o y gate/up/down. El entrenamiento usa 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulacion de gradiente 8, tasa de aprendizaje 5e-6 y semilla 0. La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas y se emplea la plantilla de prompt `timer1_default`.

El objetivo de entrenamiento combina la verosimilitud de la respuesta ponderada por alpha = 0.5 con un margen de evidencia: la respuesta anotada debe ser mas probable sobre el video limpio que sobre el video con el evento editado. Se aplican dos operadores de edicion por ejemplo, elegidos entre swap, mask, blur, tshift y shuffle. En esta ablacion se eliminan el margen placebo y la cota, y se usan pesos de operador uniformes. El entrenador de referencia es `code/27_papo_train_qcdro_v3seln_r5.py`. No se especifica en la informacion disponible el uso de RLHF o DPO ni el numero de tokens de entrenamiento.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el conjunto Charades-STA, heredando las capacidades multimodales del modelo base.
- Comprension de video muestreado a 2 fps con hasta 768 fotogramas por ejemplo.
- Razonamiento multimodal vision-lenguaje a traves del backbone Qwen2.5-VL-7B-Instruct.
- Evaluacion de dependencia de evidencia: el adaptador esta disenado para que la prediccion se apoye en la evidencia visual del evento y no solo en atajos.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma especifica para este adaptador (depende del modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio especial: no disponible; la vision proviene del modelo base.

## Casos de uso

- Investigacion en dependencia de evidencia: usar el adaptador junto con los scripts de auditoria del repositorio de codigo para medir si las predicciones de localizacion temporal se degradan al editar el evento, comparando con el modelo base sin adaptador.
- Reproduccion de resultados del articulo: cargar el adaptador con transformers 5.x y peft 0.19.1 para reproducir las tablas 2, 6, 7, 13 y 16 y las figuras 3 y 5 del articulo.
- Ablaciones controladas: emplear este checkpoint como variante "solo margen de evidencia, alpha = 0.5" frente a otras configuraciones del mismo estudio para aislar el efecto del margen de evidencia.
- Localizacion de momentos en video en prototipos de analisis de contenido: el modelo base con el adaptador puede identificar intervalos temporales de acciones en videos de actividades humanas similares a Charades-STA.
- Auditoria de modelos de grounding: integrar el adaptador en pipelines de evaluacion que comprueben si un modelo de video grounding depende de la evidencia o de artefactos del dataset.
- Base para fine-tuning posterior: partir de este adaptador LoRA como inicializacion en experimentos de grounding temporal sobre nuevos dominios de video, reutilizando la configuracion r=16/alpha=32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint aparece en las tablas 2, 6, 7, 13 y 16 y en las figuras 3 y 5 del articulo, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar Qwen2.5-VL-7B-Instruct en bfloat16 se requiere aproximadamente 14-16 GB de VRAM solo para pesos, mas el coste de procesar hasta 768 fotogramas de video a 2 fps.
- GPU recomendadas: no especificadas en la informacion; por el tamano del modelo base, GPU de 24 GB o superiores (por ejemplo RTX 4090, A100, H100) son las opciones razonables.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 24 GB o mas con cuantizacion del modelo base, aunque no se documenta en la informacion proporcionada.
- Opciones de despliegue: carga via transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior, con qwen-vl-utils. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-evidence-margin-only-a05-s0 | Adaptador LoRA sobre 7B | No disponible | Video temporal grounding (Charades-STA) | Apache 2.0 | Hugging Face (iclropen) |
| Qwen2.5-VL-7B-Instruct (modelo base) | Aproximadamente 7B | No disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes de evidence-audit-qwen7b | Adaptador LoRA sobre 7B | No disponible | Video temporal grounding | Apache 2.0 | Hugging Face (jinzijie-bupt) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente sobre 2.400 pares de Charades-STA; su generalizacion a otros dominios de video o datasets de grounding no esta documentada.
- Es un checkpoint de ablacion para investigacion, no un modelo afinado para produccion; su uso comercial no esta validado aunque la licencia sea Apache 2.0.
- Requiere transformers 5.x y peft 0.19.1 o superior: cargar el adaptador con transformers 4.51 no lanza error pero deja los pesos LoRA sin usar, lo que puede producir evaluaciones erroneas. Se recomienda usar `tools/check_lora_keys.py` para verificar la carga.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica para este adaptador; hereda los del modelo base Qwen2.5-VL-7B-Instruct.
- Idiomas soportados no disponibles; la evaluacion se centra en anotaciones en ingles de Charades-STA.
- Longitud de contexto no disponible en la informacion proporcionada.
- El repositorio tiene un tamano de 0,2 GB y solo 15 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/iclropen/evidence-audit-qwen7b-evidence-margin-only-a05-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
