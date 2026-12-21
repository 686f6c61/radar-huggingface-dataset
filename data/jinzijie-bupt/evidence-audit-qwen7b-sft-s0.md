# jinzijie-bupt/evidence-audit-qwen7b-sft-s0

## Resumen

`evidence-audit-qwen7b-sft-s0` es un adaptador LoRA de escalado supervisado (SFT) sobre el modelo base Qwen2.5-VL-7B-Instruct, publicado por el usuario jinzijie-bupt. Forma parte del material experimental del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), cuyo objetivo es medir y entrenar la dependencia de evidencia en tareas de localización temporal de vídeo. El adaptador se entrena sobre 2.400 pares del split de entrenamiento de Charades-STA y se libera como referencia para reproducir las filas SFT de las tablas del artículo.

El modelo no es un modelo completo, sino un conjunto de pesos LoRA (r=16, alpha=32) que se aplica sobre el modelo base de 7.000 millones de parámetros con capacidad de visión y lenguaje. El repo ocupa 0,6 GB e incluye tres carpetas: el adaptador raíz (transformers 4.51), una copia con nombres de módulo para transformers 5.x y una segunda ejecución (`run-b/`) con los mismos ajustes. Su relevancia radica en que documenta un caso concreto de evaluación de evidencia en grounding temporal de vídeo, un área donde la precisión aparente puede ocultar dependencia de atajos.

La licencia es Apache 2.0 y el adaptador se distribuye en formato safetensors con configuración PEFT. No se han publicado idiomas soportados ni pipeline de inferencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal visión-lenguaje) |
| Parametros totales | 7B en el modelo base; adaptador LoRA r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Tamano del repo | 0,6 GB |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal de 7.000 millones de parámetros que procesa vídeo e imágenes junto con texto. El LoRA tiene rango 16, alpha 32 y dropout 0,05, aplicado sobre las proyecciones q/k/v/o y gate/up/down. Según la model card, en las ejecuciones con transformers 4.51 se usó gradient checkpointing, lo que provocó que los pesos LoRA de la torre de visión no recibieran gradiente y quedaran a cero; por tanto, estos adaptadores modifican únicamente el modelo de lenguaje.

El entrenamiento es SFT supervisado con el mismo trainer y datos que los modelos placebo-controlados del artículo: se optimiza únicamente la verosimilitud de la respuesta, con los términos de margen desactivados. Se usaron 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente de 8, learning rate 5e-6 y semilla 0. La entrada de vídeo se muestrea a 2 fps con un máximo de 768 fotogramas y se emplea la plantilla de prompt `timer1_default`. El trainer es `code/27_papo_train_qcdro_v3seln_r5.py`. La carpeta `run-b/` contiene una segunda ejecución con los mismos ajustes sobre transformers 5.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding) sobre el conjunto Charades-STA.
- Procesamiento multimodal de vídeo e imágenes combinado con texto, heredado del modelo base Qwen2.5-VL-7B-Instruct.
- Razonamiento sobre evidencia temporal: el adaptador está entrenado para que la respuesta dependa de la evidencia visual, no de atajos.
- Generación de texto y respuestas en formato conversacional, heredadas del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de dependencia de evidencia en grounding temporal: el adaptador sirve como referencia SFT para comparar contra modelos placebo-controlados del artículo y medir si las respuestas se apoyan en la evidencia visual o en atajos del dataset.
- Reproducción de resultados del artículo: los scripts de evaluación del repositorio `Accuracy-Is-Not-Evidence` aceptan `--model  --adapter <este repo>` para reproducir las filas SFT de las tablas 1 y 4-10.
- Investigación en sesgos de datasets de vídeo: al estar entrenado sobre Charades-STA con un protocolo controlado, permite estudiar cómo el SFT afecta a la dependencia de evidencia en tareas de localización temporal.
- Localización de acciones en vídeos cortos: con entrada a 2 fps y hasta 768 fotogramas, el modelo puede señalar intervalos temporales de acciones en vídeos de decenas de segundos, útil en prototipos de análisis de vídeo.
- Línea base para comparativas de adaptadores: el repo incluye dos variantes (`transformers-v5/` y `run-b/`) que permiten comparar el efecto de la versión de transformers y de la semilla en el mismo ajuste.
- Auditoría de pipelines multimodales: el script `tools/check_lora_keys.py` del repositorio de código permite verificar que el adaptador se ha cargado realmente, útil en pipelines de evaluación donde un fallo silencioso de carga dejaría los pesos LoRA sin usar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 1 y 4-10, figura 1(b), figuras 3, 4, 5(a,b,d), 7 y 8(a,b) y apéndices B-F del artículo, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 7B parámetros y el adaptador añade 0,6 GB en disco.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` (4.51.3 con peft 0.20.0, o transformers 5.x con peft 0.19.1 o superior) y `qwen-vl-utils`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-sft-s0 | 7B (base) + LoRA r=16 | no disponible | Video temporal grounding (Charades-STA) | Apache 2.0 | Hugging Face, 36 descargas |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | Visión-lenguaje general | Apache 2.0 | Hugging Face |
| Modelos placebo-controlados del artículo | 7B (base) + LoRA | no disponible | Video temporal grounding | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El adaptador modifica únicamente el modelo de lenguaje: los pesos LoRA de la torre de visión quedaron a cero por el gradient checkpointing en las ejecuciones con transformers 4.51.
- Los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno bajo la versión equivocada no lanza error pero deja los pesos LoRA sin usar. Hay que usar la carpeta correspondiente (`transformers-v5/` para transformers 5.x).
- El entrenamiento se limita a 2.400 pares de Charades-STA y 300 pasos de optimizador, por lo que el ajuste es específico de esa tarea y dataset.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados más allá de lo heredado del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene sus propios términos que deben verificarse.
- El número de descargas (36) y likes (0) indica un uso muy limitado; no hay evidencia de validación en producción.
- La fecha de creación (2026-11-21) y la referencia a ICLR 2027 corresponden a la información proporcionada; verificar la vigencia del artículo y del repositorio antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-sft-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Artículo (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
