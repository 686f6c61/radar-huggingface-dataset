# comfortxyz/lm70m-stepcredit-s0-base

## Resumen

`lm70m-stepcredit-s0-base` es un modelo de lenguaje de investigación publicado por el usuario comfortxyz en Hugging Face. No es un modelo destinado a uso general, sino un artefacto experimental disenado para estudiar la dinamica de entrenamiento y la atribucion exacta del credito por paso (per-step credit attribution). Se trata de una ejecucion corta de 2.000 pasos que reproduce los primeros pasos de la semilla 0 de una familia de tres ejecuciones largas de 30.000 pasos (`lm70m-stepcredit-s0`, `-s1`, `-s2`), con el objetivo de medir la reproducibilidad de una reejecucion.

Arquitectonicamente es un GPT-NeoX con la forma de Pythia-70M: 6 capas, anchura 512 y 8 cabezas de atencion. Se entrena sobre el dataset The Pile (version sin derechos de autor, revision `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia, en lotes de 128 x 512 tokens, usando AdamW con clipping de gradiente 1.0 y precision mixta fp16. El contexto de entrenamiento es, por tanto, de 512 tokens.

Su relevancia no reside en capacidades generativas, sino en el conjunto de artefactos que acompanan a los pesos: snapshots cada pocos pasos, tokens exactos de cada lote de entrenamiento, y registros con la descomposicion exacta del cambio en la perdida de evaluacion por grupo de parametros mediante gradientes integrados y valores de Shapley. Es material para investigadores que estudian atribucion de credito, no un modelo para desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) con forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | Aproximadamente 70 millones (forma Pythia-70M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (entrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, fp32); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo GPT-NeoX con la configuracion exacta de Pythia-70M: 6 capas, dimension de modelo 512 y 8 cabezas de atencion. Se entrena sobre The Pile en su revision sin derechos de autor, tokenizado con el tokenizador de Pythia. La configuracion de entrenamiento incluye lotes de 128 secuencias de 512 tokens, optimizador AdamW con betas (0.9, 0.95), weight decay 0.01, clipping de gradiente 1.0 y precision mixta fp16. El schedule de learning rate es warm-up lineal de 300 pasos seguido de decaimiento coseno hasta el 10% a lo largo de 30.000 pasos, aunque esta ejecucion concreta se detiene en el paso 2.000.

La innovacion tecnica no esta en la arquitectura sino en el registro. El repositorio incluye snapshots de todos los parametros en fp32 cada 10 pasos hasta el paso 1.000 y cada 50 pasos despues, los identificadores de token de cada lote de entrenamiento (uint16, forma 500 x 128 x 512 por fichero), y varios registros CSV con la descomposicion del cambio real en la perdida de evaluacion. Esta descomposicion se calcula por gradientes integrados a lo largo del paso y se reparte en 8 grupos de parametros (emb_in, L0-L5, emb_out), con detalle adicional por sub-bloque (ln1, attn, ln2, mlp, ln_f, head) y con valores de Shapley exactos por ventanas de 100 pasos. No se documenta RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Generacion de texto basica en ingles, propia de un modelo de 70M parametros entrenado sobre The Pile.
- Razonamiento limitado y capacidad de codigo y matematicas muy restringidas por el tamano del modelo.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento sobre The Pile sugiere predominio del ingles.
- Sin modo de razonamiento (thinking mode), vision ni audio.
- Capacidad principal real: servir como objeto de estudio para atribucion de credito por paso y analisis de dinamica de entrenamiento.

## Casos de uso

- Investigacion en atribucion de credito: el modelo permite reproducir paso a paso como contribuye cada grupo de parametros al cambio en la perdida de evaluacion, usando los registros `lca.csv` y `lca_parts.csv`.
- Estudio de reproducibilidad de entrenamiento: al ser una reejecucion de los primeros 2.000 pasos de la semilla 0, permite cuantificar cuanto se desvia una reejecucion respecto al original con los mismos datos y semilla.
- Analisis de valores de Shapley en entrenamiento: los ficheros `split_100.csv` ofrecen el juego exacto de 8 jugadores sobre la perdida de evaluacion por ventanas de 100 pasos, util para validar metodos de atribucion.
- Investigacion sobre clipping de gradiente: los campos `gnorm`, `tgnorm` y `clipnorm` de `lca_parts.csv` permiten estudiar como interactua el clipping con la atribucion por paso.
- Docencia y divulgacion: los snapshots frecuentes y los tokens exactos de cada lote hacen del modelo un ejemplo didactico de trazabilidad completa de un entrenamiento.
- Validacion de metodos de interpretabilidad: la combinacion de snapshots, tokens y perdidas de evaluacion permite contrastar tecnicas de analisis de trayectorias de parametros con datos de referencia exactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (unos 70M parametros, aproximadamente 280 MB); el repositorio completo ocupa 35,2 GB por los snapshots y registros, no por el modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: los pesos se distribuyen como ficheros `.pt` de PyTorch; no hay formatos GGUF ni safetensors publicados, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| lm70m-stepcredit-s0-base | ~70M | 512 | Apache 2.0 | Investigacion de atribucion por paso |
| Pythia-70M | ~70M | 2048 | Apache 2.0 | Modelo base de proposito general para investigacion |
| GPT-Neo-125M | ~125M | 2048 | MIT | Modelo base de proposito general |

La comparacion directa con Pythia-70M es la mas pertinente, ya que comparten arquitectura y forma; la diferencia es que este artefacto se centra en la trazabilidad del entrenamiento y no en el rendimiento downstream. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado ni validado para uso en produccion.
- Capacidad generativa muy limitada por su tamano (70M parametros); propenso a incoherencias y errores factuales.
- Riesgo elevado de alucinacion en cualquier tarea generativa.
- Contexto de solo 512 tokens, insuficiente para la mayoria de aplicaciones reales.
- Idiomas no documentados; el entrenamiento sobre The Pile sugiere sesgo hacia el ingles.
- Sesgos heredados de The Pile, no evaluados ni mitigados en la model card.
- Estado "released for review": el autor lo publica para revision, no como version estable.
- La licencia Apache 2.0 permite uso comercial, pero el modelo carece de utilidad practica para ello.
- El repositorio incluye datos de entrenamiento (tokens) y registros; conviene revisar su naturaleza antes de redistribuirlos.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0-base
- Ejecuciones largas de referencia (mencionadas en la model card): `lm70m-stepcredit-s0`, `lm70m-stepcredit-s1`, `lm70m-stepcredit-s2` (no se proporcionan URL directas)
- Dataset The Pile, revision citada: `3be90335b66f24456a5d6659d9c8d208c0357119`
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
