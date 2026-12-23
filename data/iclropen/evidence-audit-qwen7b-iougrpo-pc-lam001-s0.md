# iclropen/evidence-audit-qwen7b-iougrpo-pc-lam001-s0

## Resumen

`evidence-audit-qwen7b-iougrpo-pc-lam001-s0` es un adaptador LoRA (PEFT) sobre el modelo base multimodal Qwen2.5-VL-7B-Instruct, desarrollado por el grupo de investigacion asociado al paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). Resuelve una tarea concreta: la localizacion temporal de evidencia en video (video temporal grounding), es decir, identificar el intervalo de tiempo que respalda una respuesta o afirmacion sobre un video.

El adaptador se entrena con GRPO (Group Relative Policy Optimization) utilizando una recompensa de IoU temporal a 2 fps, mas un termino de control placebo (λ = 0.01) que penaliza la dependencia de pistas espurias. Este diseno busca que el modelo dependa realmente de la evidencia visual y no de atajos del dataset. El checkpoint corresponde al seed 0 y se publica como copia anonima para revision, con una copia equivalente bajo el espacio `jinzijie-bupt`.

Es relevante porque aborda un problema metodologico en grounding temporal: modelos que aciertan el intervalo sin usar la evidencia real. El adaptador solo modifica el modelo de lenguaje (los pesos LoRA de la torre de vision quedaron a cero por el gradient checkpointing), y requiere transformers 4.51.x y peft 0.20 para cargarse correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (modelo base de 7B; adaptador LoRA r=16, alpha=32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Tamano del repositorio | 0,2 GB |
| Libreria | peft |
| Entrada de video | 2 fps, maximo 768 frames |
| Etiquetas | peft, safetensors, lora, video-temporal-grounding, charades-sta, arxiv:2611.30320 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa video e imagenes junto con texto. El LoRA tiene rango r=16, alpha=32 y dropout 0,05, aplicado a las proyecciones q/k/v/o y gate/up/down. Segun la model card, los pesos LoRA de la torre de vision recibieron gradiente nulo bajo gradient checkpointing, por lo que el adaptador modifica unicamente el modelo de lenguaje.

El entrenamiento emplea GRPO con una recompensa de IoU temporal a 2 fps y un termino de control placebo con peso λ = 0,01. Los hiperparametros son: coeficiente KL de 0,04, 8 muestras por pregunta, 4 preguntas por paso, 20 pasos de warm-up, 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 600 pasos de optimizador, tasa de aprendizaje 1e-5 y seed 0. La plantilla de prompt es `timer1_default` y el entrenador es `code/30_grpo_plus_placebo.py`.

## Capacidades

- Localizacion temporal de evidencia en video (video temporal grounding) sobre el dataset Charades-STA.
- Generacion de texto y razonamiento multimodal heredados del modelo base Qwen2.5-VL-7B-Instruct.
- Procesamiento de video a 2 fps con hasta 768 frames.
- Capacidades de vision-lenguaje del modelo base (descripcion de imagenes y video, respuesta a preguntas visuales).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de evidencia en video: el adaptador puede usarse para verificar si la respuesta de un modelo sobre un video esta respaldada por un intervalo concreto, aplicando los scripts de auditoria del repositorio de codigo con `--model  --adapter <este repo>`.
- Localizacion de momentos en video para busqueda: dado un video y una consulta textual, devolver el intervalo temporal que contiene la accion descrita, util en sistemas de indexacion y recuperacion de video.
- Evaluacion de dependencia de evidencia: el termino placebo permite medir si un modelo de grounding acierta el intervalo por evidencia real o por sesgos del dataset, util en investigacion de robustez.
- Generacion de anotaciones temporales para datasets: el adaptador puede proponer intervalos sobre videos nuevos para acelerar el etiquetado en Charades-STA o dominios similares.
- Analisis de contenido audiovisual en investigacion: localizar eventos concretos en grabaciones para estudios de comportamiento o vigilancia no invasiva.
- Integracion en pipelines de evaluacion de modelos multimodales: como adaptador de referencia para comparar modelos de grounding temporal bajo el protocolo del paper.
- Prototipado de asistentes de video: combinar el grounding temporal con el modelo base para responder preguntas indicando el momento exacto que justifica la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador aparece en las Tablas 23, 26-29, 32, 33, 37 y 38 (Apéndice F) del paper arXiv:2611.30320, pero los valores numericos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo base de 7B, la VRAM depende del modelo base y de la cuantizacion elegida (el adaptador ocupa 0,2 GB).
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base Qwen2.5-VL-7B-Instruct se ejecuta tipicamente en GPUs de 16-24 GB en bf16, pero no hay dato confirmado para este adaptador.
- Cabida en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers 4.51.3 con peft 0.20.0 y qwen-vl-utils, segun el ejemplo de uso de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

Advertencia de carga: los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos; cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar. El script `tools/check_lora_keys.py` del repositorio de codigo verifica que el adaptador se ha cargado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-iougrpo-pc-lam001-s0 | LoRA sobre 7B | No disponible | Video temporal grounding (Charades-STA) | Apache 2.0 | HF (iclropen y jinzijie-bupt) |
| evidence-audit-qwen7b-iougrpo-2fps-s0 | LoRA sobre 7B | No disponible | Video temporal grounding | No disponible | HF (referenciado en la model card) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible en la informacion | Vision-lenguaje general | Apache 2.0 | HF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje; los pesos LoRA de la torre de vision son cero, por lo que no mejora la percepcion visual del modelo base.
- Requiere transformers 4.51.x y peft 0.20.0; con transformers 5 los pesos LoRA se cargan sin error pero no se aplican.
- Entrenado exclusivamente con 2.400 pares del split de entrenamiento de Charades-STA, lo que limita su generalizacion fuera de ese dominio y dataset.
- Riesgo de alucinacion: no se han publicado metricas de fiabilidad en la informacion disponible.
- Sesgos conocidos y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe respetarse.
- El repositorio es una copia anonima para revision; la version mantenida bajo el espacio `jinzijie-bupt` es la de referencia.
- Número de descargas muy bajo (19) y sin likes, lo que indica que es un artefacto de investigacion y no un modelo validado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-iougrpo-pc-lam001-s0
- Copia mantenida por los autores: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-iougrpo-pc-lam001-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
