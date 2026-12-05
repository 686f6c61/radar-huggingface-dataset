# cooler8/Gemma-4-yejintuning9

## Resumen

`cooler8/Gemma-4-yejintuning9` es un modelo de lenguaje de texto puro derivado de la familia Google Gemma 4, desarrollado por el usuario independiente cooler8. Se trata de un ajuste fino (fine-tuning) de 29.954.167.100 parámetros (29,9542B) que parte de varios modelos base de la comunidad, principalmente `ActionPower/ActionPower-ELLI-v3` y `google/gemma-4-31B-it`. El modelo está especializado en razonamiento nativo con modo thinking y en el idioma coreano, aunque también declara soporte de inglés.

La propuesta central del autor es mantenerse estrictamente por debajo de los 30.000 millones de parámetros eliminando por completo la torre de visión del modelo multimodal original y reasignando ese presupuesto de parámetros a un ensanchamiento de la capa MLP (`intermediate_size = 20736`). Sobre esa base aplica una receta de "cruce quirúrgico" de capas entre modelos de la comunidad, compresión FP8 dinámica y una LoRA de restauración del modo thinking.

El resultado declarado es un modelo de generación de texto con etiquetas think nativas (canal `thought` restaurado), plantilla de chat canónica de Gemma 4 y un rendimiento interno en el conjunto de evaluación coreano `kai7_strict` de 0,7035, superando en 1,91 puntos porcentuales a la versión anterior `v8` de la misma saga. Es relevante para quien busque un modelo sub-30B centrado en coreano con razonamiento explícito y cuantización FP8 lista para servir con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `Gemma4ForCausalLM` (`model_type = "gemma4_text"`), torre de vision eliminada |
| Parametros totales | 29.954.167.100 (29,9542B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; la configuracion de ejemplo usa `max_model_len=16384` |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC` via `compressed-tensors`); pesos publicados en FP8 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 31,38 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4 en su variante puramente textual. Conserva las 60 capas del transformer original (sin eliminar ninguna), con `self_attn` tomado integramente de `VIDraft/JGOS-31B-Think` y un injerto quirurgico de tensores MLP de `FINAL-Bench/JGOS-31B-Citizen-R` en las capas superiores (L34-L59, 78 tensores, con rampa coseno en L34-L41). El ancho de la capa MLP se amplia a `intermediate_size = 20736` (81 x 256), 128 neuronas por capa mas que el valor 20608, aprovechando el presupuesto liberado al eliminar el codificador de vision.

La receta de entrenamiento combina varias tecnicas. Primero, una compresion Cholesky-Wanda en float64 con calibracion sobre 256 tokens coreanos para llevar los pesos a FP8 dinamico. Despues, una LoRA de restauracion del modo thinking (`r=32, alpha=64`) destilada desde el profesor `ActionPower/ActionPower-ELLI-v3`, con 2.463 trazas de razonamiento verificadas que cubren siete dominios de evaluacion coreanos, entrenada con perdida de entropia cruzada solo sobre el turno del asistente (2 epocas, 308 pasos, `peak_lr = 5e-5`, perdida de 0,3914 a 0,0521). Finalmente, una fusion selectiva por capas con rampa coseno que aplica la LoRA a 0,50x en capas bajas (L0-L24) y escala hasta 1,00x en capas altas de razonamiento (L36-L59). El autor declara verificacion de contaminacion cero contra un indice de 13-gramas de 1.170.030 entradas sobre 14 benchmarks coreanos e ingleses.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con plantilla de chat canonica de Gemma 4.
- Razonamiento nativo con modo thinking activado por defecto (`enable_thinking=true`), con canal `thought` restaurado y tasa de apertura declarada del 100,0%.
- Razonamiento matematico y de dominio STEM (evaluado en Hard-STEM-500 y Ko-MuSR).
- Comprension lectora y conocimiento en coreano (KMMLU-Pro, CLIcK).
- Seguimiento de instrucciones estrictas (IFEval-Ko, tanto en metrica estricta como media4).
- Razonamiento multi-paso y de sentido comun (Com2-Ko, Multi-Marker-600).
- Capacidad de desactivar el modo thinking (`enable_thinking=false`) con fugas declaradas de 0 de 2495 casos.
- No dispone de vision ni audio: la torre multimodal fue eliminada por completo.
- No se declara soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Razonamiento y respuesta a preguntas en coreano: el modelo esta afinado sobre KMMLU-Pro y CLIcK, por lo que resulta adecuado para asistentes de conocimiento general en coreano con justificacion paso a paso mediante el canal think.
- Tutoria STEM en coreano: con Hard-STEM-500 en 0,8240 y Ko-MuSR en 0,8613, puede emplearse en plataformas educativas que requieran resolucion de problemas matematicos y cientificos con traza de razonamiento visible.
- Seguimiento estricto de instrucciones en produccion: su IFEval-Ko estricto de 0,9272 lo hace util para pipelines que exigen formato de salida controlado (JSON, listas, restricciones de longitud) en coreano.
- Generacion de contenido editorial y cultural coreano: el eje culture_kor del entrenamiento y su rendimiento en comprension lectora lo orientan a tareas de resumen y redaccion con contexto cultural local.
- Despliegue en inferencia de alto rendimiento: al publicarse en FP8 dinamico y con soporte de vLLM, encaja en servicios con GPUs de datacenter que necesiten baja latencia y contexto de hasta 16K tokens.
- Evaluacion comparativa de modelos coreanos: sirve como referencia sub-30B en la linea `k-ai-leaderboard` para contrastar variantes de razonamiento con y sin thinking.
- Asistente conversacional multi-turno: la plantilla canonica de Gemma 4 y el modo thinking conmutable permiten alternar respuestas rapidas (sin thinking) y respuestas razonadas (con thinking) segun la carga.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto `eval8` (8.209 items, `enable_thinking=True`, `max_tokens=8192`, `temp=0.0`), comparando con la version anterior `v8`:

| Benchmark | v8 (nothink, 20608) | v9 (think, 20736) | Delta |
|---|---|---|---|
| KMMLU-Pro (2.822) | 0,7066 | 0,7644 | +0,0578 |
| CLIcK (1.995) | 0,9830 | 0,9378 | -0,0452 |
| Ko-MuSR (750) | 0,7653 | 0,8613 | +0,0960 |
| Com2-Ko (500) | 0,7800 | 0,7440 | -0,0360 |
| KoBALT-700 | 0,6571 | 0,6486 | -0,0085 |
| IFEval-Ko (342, strict / mean4) | 0,8392 / 0,8657 | 0,9006 / 0,9177 | +0,0614 / +0,0520 |
| Hard-STEM-500 | 0,7920 | 0,8240 | +0,0320 |
| Multi-Marker-600 | 0,8200 | 0,8467 | +0,0267 |
| mean4 (media de 4) | 0,8087 | 0,8269 | +0,0182 |
| kai5 (estimacion Common-5) | 0,6590 | 0,6735 | +0,0145 |
| kai7_strict / kai7_mean4 | 0,6844 / 0,6882 | 0,7035 / 0,7059 | +0,0191 / +0,0177 |

Escalado por longitud de generacion (4 benchmarks, `max_tokens` de 2048 a 8192):

| Cap | KP | CL | MU | CO | mean4 |
|---|---|---|---|---|---|
| 2048 | 0,7179 | 0,9133 | 0,8053 | 0,7140 | 0,7876 |
| 4096 | 0,7445 | 0,9288 | 0,8467 | 0,7360 | 0,8140 |
| 8192 | 0,7644 | 0,9378 | 0,8613 | 0,7440 | 0,8269 |

No se han publicado resultados de benchmarks estandar internacionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 31,38 GB, por lo que se necesita al menos una GPU con 40 GB (A100 40GB, L40S) dejando margen para KV cache; con `gpu_memory_utilization=0.90` en una A100 80GB o H100 se obtiene holgura para contexto de 16K.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB para produccion; A100 40GB como minimo ajustado.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) en FP8 sin cuantizacion adicional a 4 bits, que no se distribuye en el repositorio.
- Despliegue: la model card proporciona ejemplo con vLLM (`max_model_len=16384`, `gpu_memory_utilization=0.90`). No se confirma soporte en llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cooler8/Gemma-4-yejintuning9 | 29,95B | 16K (uso declarado) | Apache 2.0 | FP8, texto puro, thinking nativo, foco coreano |
| ActionPower/ActionPower-ELLI-v3 | no disponible | no disponible | Apache 2.0 | Profesor BF16 usado para destilar el thinking; superado en KoBALT, IFEval-Ko y Ko-MuSR segun el autor |
| VIDraft/JGOS-31B-Think | ~31B (por nombre) | no disponible | no disponible | Base de las capas de atencion y del modo thinking |
| google/gemma-4-31B-it | ~31B (por nombre) | no disponible | Gemma (no confirmada aqui) | Modelo instructivo multimodal original; esta variante elimina la vision |

Los datos de parametros y contexto de los modelos comparables no estan detallados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un ajuste comunitario con 0 descargas y 0 likes en el momento de la ficha; no ha pasado por una validacion externa independiente.
- Los benchmarks son internos del autor (`eval8`, `kai7`) y no corresponden a suites estandar internacionales; deben interpretarse con cautela.
- El foco esta en coreano e ingles; el rendimiento en castellano u otros idiomas no esta evaluado ni declarado.
- La eliminacion de la torre de vision implica perdida total de capacidades multimodales respecto a Gemma 4 original.
- Se observan regresiones en CLIcK (-0,0452) y Com2-Ko (-0,0360) al activar thinking, lo que sugiere sensibilidad al modo de razonamiento segun la tarea.
- El contexto maximo real no se documenta de forma explicita; el valor 16384 procede del ejemplo de despliegue, no de una especificacion formal.
- Riesgo de alucinacion no cuantificado; no se publican tasas de fidelidad ni evaluaciones de toxicidad o sesgo.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4, cuyos terminos de uso pueden imponer restricciones adicionales que conviene revisar antes de un uso comercial.
- El checkpoint se distribuye unicamente en FP8 dinamico; no hay versiones BF16 o GGUF en el repositorio, lo que limita el despliegue en entornos sin soporte de `compressed-tensors`.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning9
- Modelo base principal: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Modelo base de atencion y thinking: https://huggingface.co/VIDraft/JGOS-31B-Think
- Modelo base de injerto MLP: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
