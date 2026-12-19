# comfortxyz/lm70m-stepcredit-s0-wu100

## Resumen

`lm70m-stepcredit-s0-wu100` es un modelo de lenguaje de tipo GPT-NeoX con la arquitectura y dimensiones de Pythia-70M (6 capas, anchura 512, 8 cabezas de atencion), publicado por el usuario `comfortxyz` como parte de una serie de experimentos sobre dinamica de entrenamiento y atribucion por paso (credit attribution). No es un modelo pensado para uso en produccion, sino un artefacto de investigacion que acompania a las ejecuciones principales de 30.000 pasos `lm70m-stepcredit-s0`, `-s1` y `-s2`.

Esta variante concreta, denominada `wu100`, parte de los pesos iniciales de la semilla 0 y del mismo orden de datos y conjunto de evaluacion, cambiando una unica configuracion: 100 pasos de warm-up en lugar de 300. El entrenamiento se detiene en el paso 2.000, manteniendo el esquema de tasa de aprendizaje del run largo (warm-up lineal seguido de decaimiento coseno hasta el 10 % a lo largo de 30.000 pasos), de modo que sus pasos pueden compararse directamente con los mismos pasos de la semilla 0.

Su relevancia radica en el nivel de trazabilidad que expone: snapshots cada 10 o 50 pasos, los tokens exactos de cada lote de entrenamiento, y registros de la contribucion exacta de cada grupo de parametros al cambio de la perdida de evaluacion mediante gradientes integrados y valores de Shapley. El repositorio de 35,2 GB esta licenciado bajo Apache 2.0 y marcado como "Released for review".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) con forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | ~70 millones (forma Pythia-70M; el conteo exacto no se detalla en la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento usa secuencias de 512 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en fp32) |
| Idiomas soportados | no disponibles (entrenado sobre el Pile sin copyright con tokenizador de Pythia) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch `.pt` (snapshots en fp32 y `final_state.pt` con estado de AdamW y loss scaler) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-NeoX con la configuracion de Pythia-70M: 6 capas, dimension de modelo 512 y 8 cabezas de atencion. El entrenamiento emplea el dataset Pile sin copyright (revision `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia, lotes de 128 secuencias de 512 tokens, optimizador AdamW con betas (0.9, 0.95), recorte de gradiente de 1.0 y precision mixta fp16. Los hiperparametros especificos de esta variante son warm-up de 100 pasos, tasa de aprendizaje pico de 0.001 y weight decay de 0.01.

La innovacion tecnica no reside en la arquitectura sino en el registro experimental: el run guarda snapshots de todos los parametros en fp32 cada 121 pasos (cada 10 hasta el paso 1.000, cada 50 despues), los ids de los tokens de cada lote de entrenamiento en arrays uint16 de forma (500, 128, 512), y logs por paso con la tasa de aprendizaje, la perdida de entrenamiento y evaluacion, el cambio real en perdida de evaluacion y su descomposicion exacta sobre 8 grupos de parametros (`emb_in`, `L0`-`L5`, `emb_out`) mediante gradientes integrados, ademas de descomposiciones mas finas por subbloque (normas, atencion, MLP, cabeza de salida), valores de Shapley por ventanas de 100 pasos y metricas auxiliares como normas de gradiente, normas de actualizacion y coseno entre actualizaciones consecutivas.

## Capacidades

- Generacion de texto autoregresiva basica de un modelo de 70 millones de parametros.
- Razonamiento y conocimiento limitados por el tamano y por el escaso numero de pasos (2.000) de este run corto.
- Codigo y matematicas: no se documentan capacidades especificas ni evaluaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el entrenamiento usa el Pile sin copyright, mayoritariamente en ingles.
- Capacidades especiales: no es un modelo de chat ni tiene modo de razonamiento; su proposito es servir de base para analisis de atribucion por paso.

## Casos de uso

- Investigacion en dinamica de entrenamiento: el modelo permite reproducir y analizar como el cambio en la perdida de evaluacion se reparte entre grupos de parametros paso a paso, gracias a los logs `lca.csv`, `lca_parts.csv` y `lca_fine.csv`.
- Estudios de sensibilidad al warm-up: al ser la unica diferencia frente a la semilla 0 un warm-up de 100 pasos en lugar de 300, sirve para aislar el efecto del warm-up sobre la dinamica temprana comparando los primeros 2.000 pasos.
- Validacion de tecnicas de credit attribution: los valores de Shapley por ventanas de 100 pasos en `split_100.csv` permiten contrastar metodos de atribucion de contribuciones en modelos pequenos y entrenamientos controlados.
- Analisis de la relacion entre datos y actualizaciones: los tokens exactos por lote en `tokens/` permiten correlacionar ejemplos concretos con cambios en la perdida y con la direccion de la actualizacion (`ucos`).
- Reproduccion de figuras y experimentos: el repositorio incluye `load_run.py` y `reproduce_onset_figure.ipynb` para cargar snapshots, lotes y creditos por paso y regenerar las figuras del estudio.
- Docencia y prototipado de infraestructura de entrenamiento: un modelo de 70 millones de parametros con snapshots frecuentes es adecuado para probar pipelines de analisis, almacenamiento de checkpoints y herramientas de trazabilidad sin coste elevado de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la configuracion del run y los ficheros de logs; no incluye cifras de MMLU, HumanEval, GSM8K ni de perplejidad final.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~70 millones de parametros en fp32, los pesos ocupan aproximadamente 280 MB; en fp16 unos 140 MB. Con overhead de activaciones para contexto de 512 tokens, la inferencia cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: al publicarse en formato PyTorch `.pt` y no en safetensors ni GGUF, no es directamente compatible con llama.cpp, Ollama o vLLM sin conversion previa; el uso previsto es cargar los snapshots con `torch.load` mediante el script `load_run.py` incluido en el repositorio.
- Latencia y throughput estimados: no disponibles. Para un modelo de este tamano en GPU consumer se espera un throughput alto, pero no hay mediciones publicadas.
- Nota sobre almacenamiento: el repositorio ocupa 35,2 GB debido a los snapshots frecuentes en fp32 y a los logs, no por el tamano del modelo en si.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `comfortxyz/lm70m-stepcredit-s0-wu100` | ~70M | 512 tokens de entrenamiento (contexto maximo no disponible) | Investigacion de atribucion por paso | Apache 2.0 | Hugging Face, 0 descargas |
| Pythia-70M (EleutherAI) | 70M | 2048 tokens | Modelo base de investigacion con checkpoints | Apache 2.0 | Hugging Face, ampliamente usado |
| GPT-Neo 125M (EleutherAI) | 125M | 2048 tokens | Modelo base de investigacion | MIT | Hugging Face |
| SmolLM-135M (HuggingFace) | 135M | 2048 tokens | Modelo pequeno para dispositivos | Apache 2.0 | Hugging Face |

Frente a Pythia-70M, del que hereda arquitectura y tokenizador, este run se distingue por el registro exhaustivo de creditos por paso y por un entrenamiento mucho mas corto (2.000 pasos frente a los 143.000 de Pythia), lo que lo hace menos capaz como modelo de lenguaje pero mas util como objeto de estudio. No hay datos de rendimiento publicados que permitan comparar calidad.

## Limitaciones y advertencias

- Modelo de investigacion con solo 2.000 pasos de entrenamiento: su calidad como generador de texto sera muy inferior a la de un Pythia-70M completamente entrenado.
- No es un modelo de chat ni tiene ajuste por instrucciones (no se menciona RLHF, DPO ni SFT); no debe usarse como asistente.
- Riesgo elevado de alucinacion y de texto incoherente por el entrenamiento truncado y el tamano reducido.
- Sesgos conocidos: no documentados, pero el entrenamiento sobre el Pile sin copyright hereda los sesgos del corpus; el modelo card no incluye analisis de sesgos.
- Limitaciones de idioma: no se declaran idiomas soportados; el Pile es mayoritariamente ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion por su estado de entrenamiento.
- Estado "Released for review": el autor lo publica para revision, no como version estable.
- Los pesos estan en formato `.pt` en fp32, lo que exige conversion para usarlos con herramientas de inferencia estandar (llama.cpp, vLLM, TGI).
- El repositorio de 35,2 GB incluye snapshots y logs; descargarlo completo es costoso y probablemente innecesario si solo se quieren los pesos finales.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0-wu100
- Ficheros y documentacion mencionados en la model card (dentro del repositorio): `DATASHEET.md`, `load_run.py`, `reproduce_onset_figure.ipynb`, `snapshots/step_XXXXXX.pt`, `final_state.pt`, `tokens/`, `logs/lca.csv`, `logs/lca_parts.csv`, `logs/lca_fine.csv`, `logs/split_100.csv`, `logs/docs.csv`, `logs/settings.json`, `logs/eval_tokens.npy`, `logs/probes.csv`.
- Dataset Pile sin copyright (revision citada en la model card): revision `3be90335b66f24456a5d6659d9c8d208c0357119`.
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios externos ni demos adicionales.
