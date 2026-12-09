# jinzijie-bupt/evidence-audit-qwen7b-sft-s0

## Resumen

`evidence-audit-qwen7b-sft-s0` es un adaptador LoRA (PEFT) sobre el modelo base Qwen2.5-VL-7B-Instruct, desarrollado por el investigador `jinzijie-bupt` (autor principal Zijie Jin). No es un modelo independiente, sino un ajuste fino supervisado (SFT) orientado a una tarea muy concreta: el *video temporal grounding* sobre el conjunto de datos Charades-STA, es decir, localizar el intervalo temporal de un vídeo que responde a una consulta en lenguaje natural.

El adaptador se publica como artefacto reproducible del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320), en el que se mide hasta qué punto un modelo acierta la respuesta por evidencia visual real o por atajos y sesgos del dataset. Este checkpoint SFT (semilla 0) sirve como referencia base frente a los modelos con control de placebo descritos en el paper.

Por su naturaleza, el modelo hereda la arquitectura y el contexto del Qwen2.5-VL-7B-Instruct (transformer multimodal con torre visual y ventana de contexto de 128k tokens en el modelo base), pero el ajuste LoRA solo modifica el modelo de lenguaje: los pesos LoRA de la torre visual quedaron a cero por el uso de *gradient checkpointing* durante el entrenamiento. Su relevancia es, por tanto, de investigación y evaluación, no de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0.6 GB en el repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT sobre Qwen2.5-VL-7B-Instruct con LoRA de rango r=16, alpha=32 y dropout 0.05, aplicado a las proyecciones q/k/v/o y gate/up/down. El entrenamiento usa 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente de 8, learning rate 5e-6 y semilla 0. La entrada de vídeo se muestrea a 2 fps con un máximo de 768 fotogramas y se emplea la plantilla de prompt `timer1_default`. El trainer es `code/27_papo_train_qcdro_v3seln_r5.py` del repositorio de código.

Una innovacion metodologica relevante del trabajo es el diseño de modelos *placebo-controlled*: además de este SFT estándar (que optimiza solo la verosimilitud de la respuesta, con los términos de margen desactivados), el paper entrena variantes que penalizan la dependencia de atajos, permitiendo medir si la precision se debe a evidencia visual genuina. El repositorio incluye tres carpetas: la raíz (adaptador final para transformers 4.51, probado con 4.51.3 y peft 0.20), `transformers-v5/` (los mismos pesos con nombres de modulo para transformers 5.x) y `run-b/` (una segunda ejecucion con los mismos ajustes sobre transformers 5, usada para la fila de Charades-CD de la Tabla 18). Cargar un adaptador bajo la version equivocada de transformers no lanza error pero deja los pesos LoRA sin usar; el script `tools/check_lora_keys.py` permite verificar la carga correcta.

## Capacidades

- Localizacion temporal de evidencia en video (*video temporal grounding*): dado un video y una consulta textual, el modelo predice el intervalo temporal que responde a la consulta.
- Razonamiento multimodal vision-lenguaje heredado del modelo base Qwen2.5-VL-7B-Instruct (comprension de imagenes y video, descripcion, respuesta a preguntas visuales).
- Procesamiento de video a 2 fps con hasta 768 fotogramas en el regimen de entrenamiento.
- Generacion de texto y respuesta a prompts en formato de plantilla `timer1_default`.
- Capacidades de tool calling, agentes, matemáticas o thinking mode: no documentadas para este adaptador en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la informacion proporcionada.

## Casos de uso

- Investigacion en video temporal grounding: usar el adaptador como linea base SFT para comparar contra variantes placebo-controlled y medir la dependencia de evidencia en Charades-STA.
- Auditoria de modelos multimodales: emplear los scripts del repositorio para comprobar si las predicciones temporales se apoyan en el contenido visual o en sesgos del dataset.
- Reproduccion de resultados del paper: cargar el adaptador con la version exacta de transformers indicada para replicar las tablas y figuras (Tablas 1, 6, 7, 9-11, 13, 14, 16, 17, 19-21, 23-28, 30, 32 y 33).
- Analisis de abla cion de entrenamiento: comparar la raiz, `transformers-v5/` y `run-b/` para estudiar el efecto de la version de transformers y de la semilla en el rendimiento.
- Prototipado de busqueda en video: indexar segmentos de video y consultar por intervalos temporales en un entorno de laboratorio, asumiendo las limitaciones de un adaptador de investigacion.
- Docencia y formacion: ejemplo reproducible de ajuste LoRA sobre un VLM de 7B con un presupuesto de computo modesto (300 pasos, 2.400 pares).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas y figuras del paper (arXiv:2611.30320) para las metricas, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 requiere aproximadamente 15-16 GB solo para pesos; con el adaptador LoRA (0.6 GB) y las activaciones de video (hasta 768 fotogramas a 2 fps) el consumo practico es mayor y depende del numero de fotogramas y de la resolucion.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y videos largos; RTX 4090 (24 GB) puede alojar el modelo en bf16 con lotes pequenos y resolucion moderada.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizacion o con configuraciones de video reducidas; en GPUs de 16 GB requiere cuantizacion del modelo base.
- Opciones de despliegue: transformers 4.51.3 con peft 0.20.0 (ruta principal), o transformers 5.x con peft 0.19.1 o superior usando la subcarpeta `transformers-v5/`; el modelo base puede servirse con vLLM o TGI, aunque el adaptador esta documentado solo para el flujo de transformers + peft.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-sft-s0 | 7B base + LoRA | no disponible | Video temporal grounding (Charades-STA) | apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en la informacion | VLM generalista | apache-2.0 | Hugging Face |
| Variantes placebo-controlled del paper | 7B base + LoRA | no disponible | Video temporal grounding con control de atajos | no disponible | Repositorio del paper |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador de investigacion, no un modelo de produccion: su rendimiento esta acotado al dominio de Charades-STA y al formato de prompt `timer1_default`.
- La torre visual no se ajusta: los pesos LoRA de la vision quedaron a cero por el gradient checkpointing, por lo que el adaptador solo modifica el modelo de lenguaje.
- Riesgo de incompatibilidad silenciosa: cargar el adaptador bajo la version equivocada de transformers no lanza error pero deja los pesos LoRA sin usar; es imprescindible verificar con `tools/check_lora_keys.py`.
- Riesgo de alucinacion y de dependencia de atajos del dataset: precisamente el fenomeno que el paper mide; la precision alta no garantiza que la prediccion se base en evidencia visual.
- Idiomas soportados y sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe respetarse.
- El repositorio tiene 27 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-sft-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Repositorio de codigo, datos y evaluacion: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
