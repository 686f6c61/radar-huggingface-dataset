# k0bek/qwen2.5-1.5b-dpo-lora

## Resumen

`qwen2.5-1.5b-dpo-lora` es un conjunto de cuatro adaptadores LoRA (PEFT) publicados por el usuario k0bek sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, entrenados con un bucle DPO implementado desde cero en PyTorch sobre pares de preferencia de HuggingFaceH4/ultrafeedback_binarized. No es un modelo nuevo: es un artefacto de investigacion pensado como ablacion controlada en la que solo varian la cantidad de datos de entrenamiento y el parametro beta de DPO, manteniendo fijos el resto de hiperparametros.

La relevancia no esta en la calidad del texto generado —que el autor declara explicitamente no haber evaluado— sino en la reproducibilidad del protocolo: se publican las metricas por paso, las probabilidades logaritmicas por par de evaluacion y un analisis con intervalos de confianza bootstrap. Los resultados muestran mejoras claras en reward accuracy al aumentar datos y actualizaciones (+14,8 puntos porcentuales de v2 frente a v1), efectos pequenos e indeterminados para beta y un desplazamiento minimo del ranking absoluto de respuestas.

El modelo base tiene 1,5 mil millones de parametros, arquitectura transformer densa, ventana de contexto de 32.768 tokens y licencia Apache-2.0. El proyecto es relevante para quienes investigan alineamiento con DPO a escala pequena, para quienes necesitan una referencia reproducible de entrenamiento de preferencias y para quienes quieren medir el efecto real de LoRA en modelos de 1,5B con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (modelo base Qwen2.5-1.5B-Instruct) con adaptadores LoRA; sin datos adicionales de la arquitectura interna en la informacion disponible |
| Parametros totales | No disponible (el checkpoint publicado contiene solo los pesos del adaptador LoRA; el modelo base tiene 1,5B parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; el entrenamiento DPO se limito a 2048 tokens descartando pares mas largos |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos LoRA en safetensors; la cuantizacion dependera del despliegue del modelo base) |
| Idiomas soportados | Ingles (segun metadatos del modelo); el modelo base Qwen2.5 admite mas idiomas, no confirmado aqui |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA en subcarpetas `dpo_v1` a `dpo_v4`) |

## Arquitectura y entrenamiento

El artefacto consiste en adaptadores LoRA de rango r = 8, alpha = 16 y dropout 0 aplicados a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del transformer Qwen2.5-1.5B-Instruct. El entrenamiento utiliza DPO con un bucle propio en PyTorch, optimizador AdamW con tasa de aprendizaje 5e-6, weight decay 0,01, warmup del 5% y decaimiento lineal, un lote de 2 pares con 4 pasos de acumulacion, 1 epoca, semilla 42 y una unica A100 de 40 GB. El modelo de referencia es la misma red con el adaptador desactivado.

Las cuatro variantes del experimento son: `dpo_v1` (1000 pares, 125 actualizaciones, beta 0,1), `dpo_v2` (4995 pares, 625 actualizaciones, beta 0,1), `dpo_v3` (4995 pares, 625 actualizaciones, beta 0,05) y `dpo_v4` (4995 pares, 625 actualizaciones, beta 0,5). El dataset de origen es UltraFeedback Binarized (HuggingFaceH4), cuyas respuestas fueron generadas por otros modelos de lenguaje. No se aplico RLHF adicional ni otras tecnicas de alineamiento.

Una observacion tecnica relevante del autor: en v2 a v4 la probabilidad logaritmica media de ambas respuestas (elegida y rechazada) disminuyo, mas en la rechazada, porque DPO solo optimiza la diferencia entre ambas. Ademas, la ganancia no se debe a una preferencia por respuestas mas largas: la reward accuracy es mayor cuando la respuesta elegida es la mas corta (73,4% frente a 61,6% en v3).

## Capacidades

- Generacion de texto en ingles con el comportamiento heredado de Qwen2.5-1.5B-Instruct (razonamiento basico, codigo, matematicas y comprension lectora).
- Ajuste fino de preferencias orientado a alinear respuestas con pares anotados de UltraFeedback; el efecto es un desplazamiento pequeno de las preferencias, no un aumento visible de calidad.
- Evaluacion reproducible de DPO: permite reproducir el entrenamiento (configuracion, semilla, metricas por paso) y comparar variantes beta y volumen de datos.
- Integracion directa con el ecosistema PEFT y Transformers; los adaptadores se cargan sobre el modelo base sin modificar sus pesos.
- No se documentan capacidades de tool calling, agentes, multi-step reasoning, vision, audio ni modo de razonamiento extendido en esta ficha; el modelo base Qwen2.5-1.5B-Instruct las puede ofrecer, pero no han sido validadas en esta variante.
- Capacidad multilingue: solo ingles declarado en los metadatos del modelo.

## Casos de uso

- Investigacion sobre DPO a pequena escala: usar `dpo_v2` frente a `dpo_v3` y `dpo_v4` como referencia reproducible para estudiar el efecto de beta y del volumen de datos, con los ficheros `metrics.jsonl` y `results/analysis.json` ya publicados.
- Punto de partida para ablaciones propias: el codigo y los hiperparametros estan documentados (LoRA r=8, lr 5e-6, 1 epoca, semilla 42), lo que permite extender el experimento con otras semillas o datasets sin reentrenar desde cero la configuracion de referencia.
- Validacion de metodologia de evaluacion de preferencias: el autor proporciona intervalos bootstrap y separa reward accuracy, pair accuracy y accuracy por token, util como plantilla para evaluar otros adaptadores DPO.
- Servicio experimental de ajuste de tono: desplegar el adaptador `dpo_v3` sobre Qwen2.5-1.5B-Instruct mediante PEFT para medir en produccion (con datos propios) si el ligero sesgo de preferencias es utile o perceptible.
- Base para aprendizaje de preferencias con feedback de usuarios en productos de bajo coste: a 1,5B parametros, cabe en una GPU de 16 GB, y el adaptador puede sustituirse sin re-desplegar el modelo base.
- Transferencia de configuracion a modelos mayores: los hallazgos sobre beta y tamano de dataset se pueden probar en adaptadores equivalentes sobre Qwen2.5 de mayor tamano usando el mismo bucle DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente metricas internas de DPO sobre 499 pares reservados de `test_prefs`:

| Adaptador | Pares de entrenamiento | Actualizaciones | Beta | Reward accuracy | Pair accuracy | Accuracy por token |
|---|---:|---:|---:|---:|---:|---:|
| Modelo base | - | - | - | - | 46,9% | 59,5% |
| `dpo_v1` | 1.000 | 125 | 0,1 | 49,5% | 46,7% | 59,9% |
| `dpo_v2` | 4.995 | 625 | 0,1 | 64,3% | 47,1% | 60,3% |
| `dpo_v3` | 4.995 | 625 | 0,05 | 66,7% | 46,9% | 60,1% |
| `dpo_v4` | 4.995 | 625 | 0,5 | 62,1% | 46,7% | 60,3% |

Diferencias en reward accuracy con intervalos de confianza al 95% (bootstrap pareado, sin correccion por comparaciones multiples):

| Comparacion | Diferencia | Intervalo 95% |
|---|---:|---:|
| v2 - v1 | +14,8 pp | 9,2 a 20,6 |
| v3 - v2 | +2,4 pp | -0,4 a 5,2 |
| v4 - v2 | -2,2 pp | -6,0 a 1,8 |
| v3 - v4 | +4,6 pp | 1,0 a 8,2 |

Cada variante se entreno con una sola semilla, por lo que la variabilidad entre ejecuciones no esta cubierta. La calidad del texto generado no se evaluo.

## Requisitos de hardware

- VRAM para el modelo base en FP16: en torno a 3 GB de pesos mas memoria de activaciones; con 4 a 6 GB deberia caber en inferencia para contextos moderados. El adaptador LoRA (r=8 sobre cuatro proyecciones) anade decenas de megabytes, no cambia la huella.
- GPU de consumo: cabe en GPUs de 8 GB como RTX 3060 Ti o RTX 4060 (con cuantizacion de 4 a 8 bits del base para contextos largos), y con holgura en RTX 4070/4080/4090 de 12 a 24 GB.
- GPU de datacenter: el entrenamiento se realizo con una A100 de 40 GB; para evaluacion e inferencia basta una T4 o L4.
- Opciones de despliegue: el autor proporciona ejemplos con `peft` y `transformers` (`PeftModel.from_pretrained` con `subfolder`). No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama con adaptadores, aunque PEFT es compatible con vLLM mediante LoRA adapters y los pesos del base pueden convertirse a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento uso pares de hasta 2048 tokens con lote efectivo de 8, lo que da una nocion del coste de entrenamiento pero no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Notas |
|---|---|---|---|---|---|
| `qwen2.5-1.5b-dpo-lora` | 1,5B + LoRA | 32.768 | Apache-2.0 | Adaptador DPO sobre Qwen2.5-1.5B-Instruct | Artefacto de investigacion, calidad no evaluada |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache-2.0 | Modelo instruct estandar | Modelo base sin ajuste DPO; mas idiomas |
| Zephyr-7B-beta (DPO sobre Mistral) | 7B | 32.768 | Apache-2.0 | Modelo DPO completo | Referencia clasica de DPO, 4,6 veces mayor |
| HuggingFace TRL DPO checkpoints sobre Qwen2.5 | 1,5B | 32.768 | Apache-2.0 | Adaptadores DPO entre otros | No hay comparativa numerica disponible aqui; el autor no incluye otros modelos |

No se dispone de comparativas oficiales con segmentaciones comparables (mismo dataset, mismas metricas) para este adaptador; la comparativa anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- El autor indica explicitamente que son checkpoints de investigacion para una comparacion controlada, que **no** se evaluo la calidad del texto generado y que no cabe esperar respuestas visiblemente mejores que el modelo base.
- El efecto sobre las preferencias es ligero: la pair accuracy se mantiene en el entorno del 46,7% a 47,1% frente al 46,9% del modelo base, es decir, practicamente sin cambios en el ranking de respuestas.
- Cada variante se entreno con una unica semilla (42), por lo que la variacion entre ejecuciones no esta cubierta; los intervalos de confianza se calcularon sin corregir por comparaciones multiples.
- Sesgos heredados del modelo base Qwen2.5 y del dataset UltraFeedback, cuyas respuestas fueron generadas por otros modelos de lenguaje, con terminos de uso propios que pueden aplicar.
- Idioma: solo ingles declarado; el entrenamiento con UltraFeedback no ejercita otros idiomas.
- Limitacion de contexto en entrenamiento: los pares con mas de 2048 tokens se descartaron, lo que sesga el entrenamiento hacia textos cortos.
- Restricciones de licencia: Apache-2.0 tanto para el modelo base como para los adaptadores; el dataset se publica con licencia MIT. El uso comercial es permitido, pero conviene revisar las condiciones de los modelos generadores del dataset.
- En v2 a v4 la probabilidad media de ambas respuestas disminuyo (mas la rechazada), un efecto conocido de DPO que conviene monitorizar si se reutiliza el adaptador en produccion.
- El repositorio ocupa 0,0 GB en la informacion disponible; las metricas y pesos son pequenos y las evaluaciones del autor se basan en 499 pares, por lo que la potencia estadistica es limitada para diferencias menores de unos pocos puntos.

## Enlaces

- [Hugging Face: k0bek/qwen2.5-1.5b-dpo-lora](https://huggingface.co/k0bek/qwen2.5-1.5b-dpo-lora)
- [Modelo base: Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [Dataset: HuggingFaceH4/ultrafeedback_binarized](https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized)
- No se encontraron papers, blogs, repositorios ni demos adicionales en la informacion disponible.
