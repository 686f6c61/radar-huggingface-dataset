# iclropen/evidence-audit-qwen7b-pc-a05-bound100-005-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-bound100-005-s0` es un adaptador LoRA para Qwen2.5-VL-7B-Instruct desarrollado por el grupo de investigacion asociado al paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). El adaptador se entrena con un objetivo de control placebo diseñado para que el modelo aprenda a depender del video como evidencia real al localizar eventos temporales, en lugar de responder a partir de sesgos de lenguaje o atajos del dataset.

El modelo base es Qwen2.5-VL-7B-Instruct (7.000 millones de parametros, arquitectura transformer multimodal con vision tower y modelo de lenguaje). El adaptador se aplica unicamente sobre el modelo de lenguaje: los pesos LoRA del vision tower quedaron a cero por el uso de gradient checkpointing durante el entrenamiento. El repositorio ocupa 0.2 GB y se distribuye bajo licencia apache-2.0.

Su relevancia actual reside en el problema que aborda: en tareas de video temporal grounding (localizar el instante de un evento descrito en texto, como Charades-STA), un modelo puede acertar la respuesta sin haber mirado realmente el video. Este checkpoint es una de las variantes del estudio (α = 0.5, cota de placebo 1.00 con holgura 0.05) que sirve como referencia reproducible para medir y mejorar la dependencia de evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL-7B-Instruct) con adaptador LoRA sobre proyecciones q/k/v/o y gate/up/down del modelo de lenguaje |
| Parametros totales | No disponible de forma aislada; el modelo base Qwen2.5-VL-7B-Instruct tiene 7.000 millones de parametros y el adaptador LoRA se anade con rango r=16, alpha=32 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador se almacena en safetensors en bfloat16 |
| Idiomas soportados | No disponibles en la model card; los hereda del modelo base Qwen2.5-VL-7B-Instruct |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se entrenó sobre Qwen2.5-VL-7B-Instruct con el objetivo "placebo-controlled" descrito en la seccion 4 del paper. Este objetivo mantiene la verosimilitud de la respuesta anotada ponderada por α y añade dos margenes por cada operador de edicion: la respuesta anotada debe ser mas probable sobre el video limpio y sobre un video con edicion placebo fuera del evento que sobre el video con el evento editado. Un termino hinge impone que la caida bajo la edicion placebo quede dentro de una cota derivada del modelo de referencia (caida placebo ≤ 1,00 × caida de referencia + 0,05).

Los detalles de entrenamiento son: 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulacion de gradiente de 8, learning rate 5e-6, semilla 0, pesos de operador con Group-DRO, α = 0,5, β = 0,1. Los operadores de edicion son swap, mask, blur, tshift y shuffle (dos por ejemplo). La entrada de video se muestrea a 2 fps, con un maximo de 768 fotogramas, usando el template de prompt `timer1_default`. El LoRA tiene r=16, alpha=32, dropout 0.05 y actua sobre las proyecciones q/k/v/o y gate/up/down. El trainer empleado es `code/27_papo_train_qcdro_v3seln_r5.py`.

Un detalle tecnico importante: el entrenamiento con gradient checkpointing hizo que los pesos LoRA del vision tower no recibieran gradiente, por lo que quedaron a cero y el adaptador modifica unicamente el modelo de lenguaje. Ademas, los adaptadores guardados con transformers 4.51 y con la version 5 usan nombres de modulo distintos, y no se produce error al cargarlos con la version erronea pero los pesos LoRA quedan sin usar; el autor recomienda transformers 4.51.3 y peft 0.20.0, y proporciona `tools/check_lora_keys.py` para verificar la carga.

## Capacidades

- Localizacion de eventos temporales en video (video temporal grounding) sobre el benchmark Charades-STA, con dependencia de evidencia medida de forma controlada.
- Razonamiento multimodal sobre video (hereda del base Qwen2.5-VL-7B-Instruct, modulo las diferencias introducidas por el adaptador).
- Generacion de texto en lenguaje natural a partir de video e instrucciones textuales.
- Capacidades de modelo base Qwen2.5-VL-7B-Instruct: tool calling, function calling, agentes y razonamiento multi-paso, según la documentacion del modelo base (no detalladas en la model card del adaptador).
- Capacidades multilingues: no disponibles en la model card; las hereda del modelo base.
- Capacidad especial: el adaptador esta diseñado para que el modelo responda a la evidencia visual del video y no a sesgos del dataset; el paper lo evalua con un protocolo de auditoria de evidencia (evidence audit).

## Casos de uso

- Investigacion en evaluacion de dependencia de evidencia: usar el adaptador con los scripts de `iclropen/evidence-audit-code` para auditar hasta que punto un modelo de video temporal grounding acierta por evidencia visual frente a por sesgos de lenguaje, comparando respuestas sobre video limpio, video con evento editado y video con edicion placebo.
- Reproduccion de baselines en video temporal grounding: cargar el adaptador sobre Qwen2.5-VL-7B-Instruct y ejecutar la evaluacion Charades-STA con `--model  --adapter <repo>` para obtener resultados reproducibles del protocolo del paper.
- Desarrollo de sistemas de recuperacion de segmentos de video: integrar el modelo base con el adaptador para localizar instantaneas de eventos en footage (por ejemplo, "persona abriendo una puerta") en pipelines de indexacion automatica de archivos audiovisuales.
- Sistemas de vigilancia y analitica de video: usar la localizacion temporal para marcar intervalos de interes en grabaciones de larga duracion a 2 fps con hasta 768 fotogramas de entrada, dejando el analisis de alto nivel a modulos posteriores.
- Deteccion de atajos y sesgos de dataset: emplear el checkpoint como referencia en estudios de robustez y comparar sus respuestas con las del modelo base sin adaptador ante ediciones controladas del video.
- Generacion de citas y explicaciones sobre video: en aplicaciones que requieran justificar por que se ha seleccionado un intervalo, el adaptador ayuda a que la respuesta dependa del contenido visual en lugar de la coocurrencia estadistica entre prompt y anotacion.
- Docencia y experimentacion en tecnicas LoRA: el repositorio sirve como ejemplo reproducible de un adaptador entrenado con un objetivo regularizado (Group-DRO y cota placebo), con codigo de entrenamiento y evaluacion publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint aparece en la Tabla 34 (Apéndice F) del paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, pero los valores numericos no se proporcionan en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base Qwen2.5-VL-7B-Instruct debe cargarse aparte en bfloat16 (segun el ejemplo de uso se carga con `torch_dtype=torch.bfloat16` y `device_map="auto"`).
- VRAM estimada para inferencia: no disponible de forma exacta en la informacion proporcionada. Con el modelo base de 7.000 millones de parametros en bfloat16, se requiere una GPU con capacidad suficiente para pesos y activaciones; no se especifica un minimo en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el ejemplo de uso emplea transformers 4.51.3 y peft 0.20.0 con qwen-vl-utils. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Restriccion de compatibilidad: los adaptadores guardados con transformers 4.51 y con la version 5 usan nombres de modulo distintos; cargar con la version equivocada no produce error pero deja los pesos LoRA sin usar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-bound100-005-s0 (adaptador sobre Qwen2.5-VL-7B-Instruct) | 7.000 millones en el base; LoRA r=16, alpha=32 | No disponible | Video temporal grounding (Charades-STA) con objetivo placebo-control | apache-2.0 | Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-bound100-005-s0 |
| Qwen2.5-VL-7B-Instruct (modelo base) | 7.000 millones | No disponible en esta informacion | Vision-lenguaje general | apache-2.0 | Hugging Face: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct |
| Otras variantes del estudio (α, cota y holgura distintas) | No disponible | No disponible | Video temporal grounding con objetivo placebo-control | apache-2.0 | No disponible en esta informacion |

No se dispone de datos de rendimiento numerico en la informacion proporcionada para comparar los modelos entre si.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere Qwen2.5-VL-7B-Instruct y transformers 4.51.3 con peft 0.20.0. Con otras versiones puede cargarse sin error pero los pesos LoRA no se aplican.
- Los pesos LoRA del vision tower son cero debido al gradient checkpointing; el adaptador no modifica el vision tower y solo afecta al modelo de lenguaje.
- La model card indica que el checkpoint forma parte de una release anonima para revision en ICLR 2027 y que se mantiene sin cambios como parte de dicha release; su proposito es academico y de reproducibilidad, no un producto listo para produccion.
- Entrenamiento limitado a 2.400 pares de Charades-STA, 300 pasos de optimizador y una sola semilla (0); no hay evidencia en la informacion disponible de generalizacion a otros datasets o dominios de video.
- No se han publicado resultados de benchmarks en la informacion disponible; no hay datos de sesgos, tasa de alucinacion ni rendimiento por idioma.
- Los idiomas soportados no estan documentados en la model card del adaptador.
- La licencia apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia y debe revisarse por separado.
- Puede existir riesgo de alucinacion en la prediccion de intervalos temporales, especialmente fuera del dominio de Charades-STA; no se cuantifica en la informacion disponible.
- Las ediciones de video usadas en entrenamiento (swap, mask, blur, tshift, shuffle) estan disenadas para el protocolo del paper y no cubren todas las degradaciones posibles en produccion.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-bound100-005-s0
- Repositorio Hugging Face del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Codigo y scripts de evaluacion: https://huggingface.co/iclropen/evidence-audit-code
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos de los autores: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
