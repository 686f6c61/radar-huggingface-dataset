# MAI-final/pcc-latent-ckpts-fresh

## Resumen

El repositorio `MAI-final/pcc-latent-ckpts-fresh`, publicado por la organizacion MAI-final, es una coleccion de checkpoints de investigacion para un estudio comparativo de razonamiento latente sobre la tarea PCC (PCC latent-reasoning comparison). No es un modelo con pesos unicos, sino un archivo experimental de 384,9 GB con decenas de celdas que cruzan modelo base, metodo de entrenamiento, conjunto de datos y numero de saltos (hops), con una o mas semillas por celda.

Los modelos base empleados son GPT-2 small y medium, OLMo-2-1B, Llama-3.2-1B y Qwen3.5-0.8B. Los metodos comparados incluyen entrenamiento con cadena de razonamiento escrita (`cot`, referencia), solo respuesta (`nocot`), y metodos de razonamiento latente como `coconut`, `codi`, `pause`, `pausecur` y `simcot`. Las tareas PCC son de tipo aritmetico y de busqueda en tabla (`arith`, `numlookup`, `onetok`, `twotok`) con cadenas de 4, 8, 12 y 16 saltos.

Su relevancia es metodologica: permite reproducir y auditar comparaciones controladas entre paradigmas de razonamiento latente frente a chain-of-thought explicito, con metricas de exactitud sobre validacion (500 preguntas frente a un azar aproximado de 0,15). El codigo de carga y evaluacion vive en el repositorio separado `MAI-final/pcc-latent-code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers decoder-only (GPT-2 small/medium, OLMo-2-1B, Llama-3.2-1B, Qwen3.5-0.8B) segun celda |
| Parametros totales | Variable por celda: GPT-2 small (~124M), GPT-2 medium (~355M), OLMo-2-1B, Llama-3.2-1B, Qwen3.5-0.8B |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en `.pt`; Qwen3.5 requiere carga en `float32`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`: `best.pt`, `final.pt`) y directorios `best/` para CODI |

## Arquitectura y entrenamiento

Cada celda combina un modelo base transformer decoder-only con un metodo de entrenamiento concreto. `cot` entrena sobre la cadena de razonamiento escrita y actua como referencia; `nocot` entrena solo con la respuesta; el resto (`coconut`, `codi`, `pause`, `pausecur`, `simcot`) son metodos de razonamiento latente, es decir, que realizan pasos intermedios en espacio latente en lugar de emitir tokens de razonamiento. Los metodos curriculares (`coconut`, `pausecur`, `simcot`) incluyen un checkpoint `final.pt` correspondiente al ultimo estadio del curriculum, ademas del mejor checkpoint en validacion (`best.pt`).

El entrenamiento se realiza sobre conjuntos de la tarea PCC, con variantes `arith`, `numlookup`, `onetok` y `twotok`, y cadenas de 4, 8, 12 o 16 saltos (`8h`, `12h`, `16h`). Cada carpeta de semilla contiene `best.pt` (o `best/` en CODI), `config.yaml` resuelto y `train.log`. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- No es un modelo de proposito general: los checkpoints estan especializados en las tareas sinteticas PCC de aritmetica y busqueda en tabla con cadenas de 4 a 16 saltos.
- Razonamiento multi-paso sobre tareas estructuradas, comparando cadenas explicitas frente a pasos latentes.
- Evaluacion controlada por semilla para medir varianza entre ejecuciones.
- Carga programatica mediante `methods.runners.load(method, run_dir, ckpt)` desde el repositorio de codigo.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de experimentos de razonamiento latente: cargar cada celda con `methods.runners.load` y ejecutar la evaluacion sobre las 500 preguntas de validacion para replicar las cifras publicadas en la model card.
- Analisis de estabilidad por semilla: comparar `s0` y `s1` en las celdas con multiples semillas (`gpt2m_coconut_onetok_8h`, `gpt2m_codi_onetok_4h`, `gpt2m_pausecur_onetok_8h`) para cuantificar la varianza del entrenamiento.
- Estudio de metodos curriculares: cargar `final.pt` en `coconut`, `pausecur` y `simcot` para analizar el comportamiento al final del curriculum frente al mejor checkpoint en validacion.
- Investigacion de colapso de metodos latentes: las celdas con exactitud cercana al azar (por ejemplo `gpt2m_coconut_arith_8h` con 0,148 o `gpt2m_codi_onetok_8h` con 0,144) sirven como casos de estudio de fallo de aprendizaje.
- Comparacion entre modelos base de distinto tamano: contrastar GPT-2 small frente a GPT-2 medium, OLMo-2-1B, Llama-3.2-1B y Qwen3.5-0.8B bajo el mismo metodo y tarea.
- Validacion de pipelines de evaluacion propios: usar los checkpoints como referencia para verificar que una implementacion de evaluacion reproduce las exactitudes de la model card.
- Estudio de escalado de saltos: comparar `onetok_4h`, `onetok_8h`, `onetok_12h` y `onetok_16h` para analizar como degrada el rendimiento con la profundidad de la cadena.

## Benchmarks y rendimiento

Exactitud maxima en validacion (maximo sobre semillas, 500 preguntas, azar aproximado 0,15):

| Celda | Semillas | Exactitud valid. |
|---|---|---|
| gpt2m_coconut_arith_8h | s0 | 0,148 |
| gpt2m_coconut_numlookup_8h | s0 | 0,980 |
| gpt2m_coconut_onetok_4h | s0 | 0,994 |
| gpt2m_coconut_onetok_8h | s0, s1 | 0,910 |
| gpt2m_coconut_onetok_8h_fbstd | s0 | 1,000 |
| gpt2m_coconut_twotok_8h | s0 | 0,148 |
| gpt2m_codi_onetok_4h | s0, s1 | 0,148 |
| gpt2m_codi_onetok_8h | s0 | 0,144 |
| gpt2m_cot_arith_8h | s0 | 1,000 |
| gpt2m_cot_numlookup_8h | s0 | 1,000 |
| gpt2m_cot_onetok_4h | s0 | 1,000 |
| gpt2m_cot_onetok_8h | s0 | 1,000 |
| gpt2m_cot_twotok_8h | s0 | 1,000 |
| gpt2m_nocot_arith_8h | s0 | 0,162 |
| gpt2m_nocot_numlookup_8h | s0 | 0,158 |
| gpt2m_nocot_onetok_4h | s0 | 0,150 |
| gpt2m_nocot_onetok_8h | s0 | 0,150 |
| gpt2m_nocot_twotok_8h | s0 | 0,156 |
| gpt2m_pause_arith_8h | s0 | 0,168 |
| gpt2m_pause_numlookup_8h | s0 | 0,160 |
| gpt2m_pause_onetok_4h | s0 | 0,134 |
| gpt2m_pause_onetok_8h | s0 | 0,144 |
| gpt2m_pause_twotok_8h | s0 | 0,150 |
| gpt2m_pausecur_arith_8h | s0 | 0,150 |
| gpt2m_pausecur_numlookup_8h | s0 | 0,994 |
| gpt2m_pausecur_onetok_12h | s0 | 0,152 |
| gpt2m_pausecur_onetok_16h | s0 | 0,160 |
| gpt2m_pausecur_onetok_4h | s0 | 0,998 |
| gpt2m_pausecur_onetok_8h | s0, s1 | 0,988 |
| gpt2m_pausecur_twotok_8h | s0 | 0,132 |
| gpt2m_simcot_arith_8h | s0 | 0,992 |
| gpt2m_simcot_numlookup_8h | s0 | 1,000 |
| gpt2m_simcot_onetok_12h | s0 | 1,000 |
| gpt2m_simcot_onetok_4h | s0 | 1,000 |
| gpt2m_simcot_onetok_8h | s0 | 1,000 |
| gpt2m_simcot_twotok_8h | s0 | 1,000 |
| gpt2s_coconut_onetok_4h | s0 | 0,150 |
| gpt2s_cot_arith_8h | s0 | 1,000 |
| gpt2s_cot_numlookup_8h | s0 | 1,000 |
| gpt2s_cot_onetok_4h | s0 | 1,000 |
| gpt2s_cot_onetok_8h | s0 | 1,000 |
| gpt2s_cot_twotok_8h | s0 | 1,000 |
| gpt2s_nocot_arith_8h | s0 | 0,150 |
| gpt2s_nocot_numlookup_8h | s0 | 0,150 |
| gpt2s_nocot_onetok_4h | s0 | 0,150 |
| gpt2s_nocot_onetok_8h | s0 | 0,136 |
| gpt2s_nocot_twotok_8h | s0 | 0,148 |
| gpt2s_pause_arith_8h | s0 | 0,154 |
| gpt2s_pause_numlookup_8h | s0 | 0,164 |
| gpt2s_pause_onetok_4h | s0 | 0,152 |
| gpt2s_pause_onetok_8h | s0 | 0,132 |
| gpt2s_pause_twotok_8h | s0 | 0,156 |
| gpt2s_pausecur_onetok_4h | s0 | 0,998 |
| gpt2s_pausecur_onetok_8h | s0 | 0,150 |
| gpt2s_simcot_arith_8h | s0 | 0,684 |
| gpt2s_simcot_numlookup_8h | s0 | 1,000 |
| gpt2s_simcot_onetok_8h | s0 | 1,000 |
| gpt2s_simcot_twotok_8h | s0 | 1,000 |
| llama1b_coconut_onetok_8h | s0 | 0,154 |
| llama1b_codi_onetok_4h | s0 | 0,994 |
| llama1b_pausecur_onetok_8h | s0 | 0,150 |
| llama1b_simcot_onetok_8h | s0 | 1,000 |
| olmo1b_coconut_onetok_8h | s0 | 0,150 |
| olmo1b_nocot_onetok_8h | s0 | 0,160 |
| olmo1b_pausecur_onetok_8h | s0 | 0,522 |
| olmo1b_simcot_onetok_8h | s0 | 1,000 |
| qwen06b_codi_onetok_4h | s0 | 0,986 |
| qwen35_coconut_onetok_8h | s0 | 0,154 |
| qwen35_nocot_onetok_8h | s0 | 0,168 |
| qwen35_pausecur_onetok_8h | s0 | 0,140 |
| qwen35_simcot_onetok_8h | s0 | 1,000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los modelos base van de ~124M a ~1B parametros, por lo que en `float16` o `float32` caben en GPU consumer de gama media. Qwen3.5 requiere carga en `float32` segun la model card.
- GPU recomendadas: no disponible. Cualquier GPU con al menos 8 GB de VRAM deberia poder cargar los modelos base de hasta 1B en `float32`; se desconoce el requisito de VRAM para entrenamiento o para el estado latente de cada metodo.
- GPU consumer: si cabe en RTX 3060, RTX 4060, RTX 4090 y similares para inferencia de los modelos base de hasta 1B, siempre que se cumpla el requisito de precision de cada celda.
- Opciones de despliegue: carga mediante `methods.runners.load(method, run_dir, ckpt)` del repositorio `MAI-final/pcc-latent-code`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 384,9 GB; la model card indica descargar solo la carpeta de la semilla necesaria.

## Comparativa con modelos similares

| Modelo / repositorio | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAI-final/pcc-latent-ckpts-fresh | 124M a ~1B segun celda | No disponible | No disponible | Hugging Face, 0 descargas, 3 likes |
| MAI-final/pcc-latent-code | No aplica (codigo) | No disponible | No disponible | Repositorio de codigo referenciado |
| GPT-2 small / medium originales | ~124M / ~355M | 1024 tokens | MIT (segun fuentes publicas; no verificado en esta ficha) | Hugging Face |
| Llama-3.2-1B | ~1B | No verificado en esta ficha | Llama 3.2 Community License | Hugging Face |
| OLMo-2-1B | ~1B | No verificado en esta ficha | Apache 2.0 (segun fuentes publicas; no verificado en esta ficha) | Hugging Face |

La comparativa no es directa: este repositorio contiene checkpoints de investigacion sobre tareas sinteticas, no modelos de proposito general.

## Limitaciones y advertencias

- No es un modelo para uso en produccion: los checkpoints estan entrenados exclusivamente en tareas sinteticas PCC.
- Las celdas con exactitud cercana al azar (0,15) no representan modelos que hayan aprendido la tarea; la model card advierte que `best.pt` en esos casos es solo la epoca temprana con el ruido mas favorable.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no disponibles.
- Qwen3.5 requiere `transformers` 5.x y carga en `float32`; no cargara correctamente con versiones anteriores ni en precision reducida.
- El repositorio completo ocupa 384,9 GB; descargarlo entero es impracticable para la mayoria de entornos. Hay que descargar solo la carpeta de semilla concreta.
- La mayoria de celdas tienen una sola semilla (`s0`), lo que limita la estimacion de varianza.
- No se han publicado resultados de benchmarks estandar; las cifras de la model card son de validacion sobre 500 preguntas de tareas sinteticas.
- No hay informacion sobre sesgos, alucinacion en uso general ni restricciones adicionales de uso.
- La carga requiere el repositorio de codigo `MAI-final/pcc-latent-code`; sin el, los checkpoints no son directamente utilizables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MAI-final/pcc-latent-ckpts-fresh
- Repositorio de codigo referenciado: MAI-final/pcc-latent-code (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, demos ni otros enlaces en la informacion proporcionada.
