# 47z/cvpdl-count-lora

## Resumen

`47z/cvpdl-count-lora` es un adaptador LoRA (Low-Rank Adaptation) de tipo PEFT entrenado sobre el modelo base multimodal `Qwen/Qwen2.5-VL-3B-Instruct` para una tarea muy concreta: deteccion de objetos guiada por texto con un paso previo de conteo por clase. El autor lo presenta como el modelo final de un proyecto de fin de curso (CVPDL) y lo publica junto a un adaptador de control, `boxes-only/`, entrenado con el mismo dataset y la misma receta pero sin la linea de conteo en el objetivo de entrenamiento.

La innovacion del enfoque es el orden de generacion: el adaptador emite primero una linea `COUNT {"clase": n, ...}` con el numero de instancias por categoria y despues las cajas delimitadoras en formato de coordenadas. Segun los resultados reportados por el autor, este "contar primero" mejora de forma notable la F1@IoU 0.5 en deteccion abierta, especialmente en escenarios con objetos pequenos y densos como VisDrone (51,2 frente a 38,2 del control).

El modelo base tiene 3B parametros, es de tipo vision-language (image-text-to-text) y el adaptador ocupa un repositorio de 1,0 GB. El interes practico es acotado: es un experimento de investigacion reproducible, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2.5-VL-3B-Instruct) con adaptadores LoRA en el modelo de lenguaje |
| Parametros totales | 3B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen2.5-VL) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT, libreria `peft`) |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Configuracion LoRA | r=64, alpha=128, modulos q/k/v/o/gate/up/down del LM; encoder visual congelado |
| Entrenamiento | SFT de una sola etapa, 4.000 pasos, batch efectivo 32 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-VL-3B-Instruct`, un modelo multimodal de 3.000 millones de parametros que combina un encoder visual con un modelo de lenguaje transformer. Los LoRA (rango 64, alpha 128) se insertan unicamente en las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down` del modelo de lenguaje; el encoder visual permanece congelado. Esto concentra la adaptacion en la generacion textual de la secuencia de salida (conteo y cajas) sin alterar la representacion visual.

El entrenamiento es un SFT de una sola etapa de 4.000 pasos con batch efectivo de 32, en bf16. El autor publica dos variantes en el mismo repositorio: la raiz contiene el modelo que genera la linea `COUNT` antes de las cajas, y `boxes-only/` es el control entrenado con identicos datos y receta pero sin la linea de conteo en el objetivo. El prompt de inferencia debe incluir el bloque `COUNT_THINK` definido en `infer.py` para que el modelo emita el conteo; el control requiere `--plain`. El autor indica que la evaluacion a gran escala se ejecuto con vLLM, con reescalado 2x2 y fusion de resultados en `code/infer_vllm.py` y `code/bench.py` del repositorio GitHub.

## Capacidades

- Deteccion de objetos abierta guiada por texto: recibe una imagen y una lista de clases separadas por comas y devuelve cajas delimitadoras por clase.
- Conteo explicito por clase como paso previo a la localizacion (linea `COUNT {"clase": n}`).
- Salida estructurada y parseable: conteo mas lineas de cajas en coordenadas de pixel de la imagen original (el script `infer.py` revierte el reescalado).
- Capacidades vision-language heredadas del base Qwen2.5-VL-3B-Instruct (descripcion de imagen, VQA generico), aunque no son el objetivo del adaptador.
- Decodificacion greedy con `max_new_tokens` 10.000 en la configuracion de evaluacion del autor.
- No se documenta soporte de tool calling, agentes, modo thinking, audio ni capacidades multilingues especificas del adaptador.

## Casos de uso

- Deteccion de objetos en imagenes aereas o de dron: el adaptador reporta 51,2 de F1@IoU 0.5 en VisDrone (54,3 con reescalado 2x2), un escenario de objetos pequenos y densos donde el conteo previo ayuda a no colapsar el numero de detecciones.
- Inventario y conteo automatico en imagenes de escena: la linea `COUNT` proporciona directamente el numero de instancias por clase, util para tareas de auditoria o control de stock en imagenes fijas.
- Prototipado de pipelines de deteccion abierta sin entrenamiento adicional: se puede evaluar el adaptador sobre un dataset propio en formato de prompts con clases separadas por comas.
- Investigacion comparativa sobre objetivos de entrenamiento: el par raiz/`boxes-only/` permite reproducir el efecto de anadir el conteo explicito como tarea auxiliar.
- Generacion de anotaciones preliminares: las cajas en coordenadas de pixel original pueden volcarse a un formato de anotacion para revision humana posterior.
- Evaluacion en entornos con recursos limitados: el modelo base de 3B y el adaptador de 1,0 GB caben en una GPU de aproximadamente 10 GB de VRAM, lo que facilita replicar los experimentos en hardware de consumo.

## Benchmarks y rendimiento

Resultados reportados por el autor (F1@IoU 0.5, media por clase):

| Dataset | Count-first (raiz) | Control boxes-only |
|---|---|---|
| COCO | 65,9 | 60,1 |
| LVIS | 59,7 | 58,4 |
| VisDrone | 51,2 | 38,2 |
| VisDrone (2x2) | 54,3 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB en GPU segun el autor; el modelo base se carga en bf16 y el adaptador anade una fraccion pequena.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con 10 GB o mas de VRAM es suficiente (por ejemplo, RTX 3080/4080/4090, A10, L4, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con al menos 10 GB de VRAM.
- Opciones de despliegue: transformers + peft + accelerate para inferencia con `infer.py`; vLLM para evaluacion a gran escala (usado por el autor en `code/infer_vllm.py`). No se documentan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que en CPU la inferencia es muy lenta.
- Variables de entorno: `BASE_MODEL=/path/to/Qwen2.5-VL-3B-Instruct` para usar una copia local del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 47z/cvpdl-count-lora | 3B (base) + LoRA | no disponible | F1@0.5: COCO 65,9 / LVIS 59,7 / VisDrone 51,2 | no disponible | Hugging Face (24 descargas) |
| 47z/cvpdl-count-lora (boxes-only) | 3B (base) + LoRA | no disponible | F1@0.5: COCO 60,1 / LVIS 58,4 / VisDrone 38,2 | no disponible | Hugging Face, carpeta `boxes-only/` |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos de otros adaptadores comparables de deteccion abierta sobre Qwen2.5-VL-3B en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigacion para un proyecto de curso, con 24 descargas y 0 likes; no hay evidencia de uso en produccion.
- La licencia no esta declarada en el repositorio, lo que impide asumir permisos de uso comercial; conviene consultar la licencia del modelo base Qwen2.5-VL-3B-Instruct antes de cualquier despliegue.
- El adaptador solo funciona correctamente si el prompt incluye el bloque `COUNT_THINK` de `infer.py`; sin el, no emite la linea de conteo.
- La salida depende de que el modelo respete el formato de coordenadas y conteo; no se documenta tasa de fallo de parseo.
- Los resultados se limitan a F1@IoU 0.5 en tres datasets; no hay datos de precision/recall, mAP, ni evaluacion en dominios distintos.
- El entrenamiento congela el encoder visual, por lo que la calidad de deteccion en dominios muy alejados del dataset de entrenamiento puede degradarse.
- El autor recomienda GPU; en CPU la inferencia es muy lenta.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/47z/cvpdl-count-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio GitHub del proyecto: https://github.com/47zzz/cvpdl-final
