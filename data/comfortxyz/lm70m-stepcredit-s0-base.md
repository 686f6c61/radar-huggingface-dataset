# comfortxyz/lm70m-stepcredit-s0-base

## Resumen

`comfortxyz/lm70m-stepcredit-s0-base` es un modelo de lenguaje pequeno con arquitectura GPT-NeoX de la misma forma que Pythia-70M (6 capas, anchura 512, 8 cabezas de atencion), desarrollado por el usuario `comfortxyz`. No es un modelo orientado a produccion, sino un artefacto de investigacion sobre dinamica de entrenamiento y atribucion: el repositorio publica, paso a paso, el reparto exacto del credito de cada actualizacion sobre la perdida de evaluacion, desglosado entre grupos de parametros.

Se trata de una ejecucion corta (2.000 pasos) que arranca de los pesos iniciales de la semilla 0 y usa su mismo orden de datos y su mismo conjunto de evaluacion, sin cambiar ningun hiperparametro. Su proposito declarado es comprobar hasta que punto una repeticion reproduce los primeros pasos de la ejecucion principal de 30.000 pasos (`lm70m-stepcredit-s0`), de modo que sus pasos sean directamente comparables con los de esta.

El entrenamiento usa el dataset The Pile sin material con copyright (revision `3be90335b66f24456a5d6659d9c8d208c0357119`), tokenizador de Pythia, lotes de 128 x 512 tokens, AdamW (0,9, 0,95), recorte de gradiente 1,0 y precision mixta fp16, con 300 pasos de calentamiento y tasa de aprendizaje maxima de 0,001. El interes actual del modelo es metodologico: ofrece snapshots cada 10 o 50 pasos y registros de atribucion por paso que permiten estudiar como evoluciona la contribucion de cada bloque de la red durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | aproximadamente 70 millones (forma Pythia-70M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los lotes de entrenamiento son de 512 tokens) |
| Tipos de cuantizacion | no disponible (el repositorio publica snapshots en fp32 y estado final con precision mixta fp16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (snapshots `step_XXXXXX.pt` en fp32 y `final_state.pt` con parametros, estado de AdamW y loss scaler) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-NeoX con la forma exacta de Pythia-70M: 6 bloques, dimension de modelo 512 y 8 cabezas de atencion. El entrenamiento se realizo sobre The Pile sin material con copyright (revision `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia, en lotes de 128 secuencias de 512 tokens, optimizador AdamW con betas (0,9, 0,95), recorte de norma de gradiente 1,0 y precision mixta fp16. El calendario de tasa de aprendizaje es el de la ejecucion principal de 30.000 pasos: 300 pasos de calentamiento lineal hasta una tasa maxima de 0,001 y despues decaimiento coseno hasta el 10 % a lo largo de 30.000 pasos, con weight decay de 0,01. Esta ejecucion se detiene en el paso 2.000.

La innovacion tecnica no esta en el modelo sino en el registro que lo acompana. Para cada paso se almacena el cambio real de la perdida de evaluacion y su descomposicion exacta por integracion de gradientes a lo largo del paso, repartida en 8 grupos de parametros (`emb_in`, `L0`-`L5`, `emb_out`), con terminos separados de primer orden (`fo`), weight decay (`wd`) y gradiente del lote de entrenamiento (`trainfo`), ademas de normas de gradiente, normas de actualizacion y coseno entre actualizaciones consecutivas. Tambien se publica un desglose mas fino por subbloque (`ln1`, `attn`, `ln2`, `mlp`, `ln_f`, `head`), los valores de Shapley de la perdida de evaluacion por ventanas de 100 pasos, los tokens exactos de cada lote de entrenamiento y el conjunto de evaluacion (64 documentos reservados).

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 70 millones de parametros.
- Capacidad de modelado de lenguaje en ingles (el corpus de entrenamiento es The Pile), aunque el autor no declara la lista de idiomas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- Capacidades especiales de analisis: el repositorio permite inspeccionar la contribucion por paso de cada bloque al cambio de la perdida de evaluacion, reconstruir los lotes exactos de cada paso y reproducir figuras de credito acumulado.

## Casos de uso

- Estudio de atribucion de entrenamiento: cargar `logs/lca.csv` y `logs/lca_parts.csv` para analizar que grupos de parametros (embeddings, bloques, cabeza de salida) concentran el credito en los primeros 2.000 pasos y compararlo con la ejecucion principal de 30.000 pasos.
- Reproducibilidad de semillas: usar este run como control de la semilla 0 para medir cuanta variacion introduce una repeticion de los primeros pasos frente a la ejecucion original, gracias a que comparte pesos iniciales, orden de datos y conjunto de evaluacion.
- Analisis de la dinamica de la tasa de aprendizaje: al conservar el calendario completo de 30.000 pasos, los registros permiten estudiar el efecto del calentamiento de 300 pasos sobre las normas de gradiente y de actualizacion en cada bloque.
- Investigacion sobre weight decay: los campos `wd` y `fo` de `lca_parts.csv` permiten cuantificar la contribucion relativa del weight decay frente al gradiente de evaluacion en cada paso y grupo de parametros.
- Validacion de tecnicas de atribucion: los valores de Shapley por ventanas de 100 pasos (`logs/split_100.csv`) sirven para contrastar metodos aproximados de atribucion contra un reparto exacto de la perdida de evaluacion.
- Docencia y experimentacion con modelos pequenos: al ser un modelo de 70 millones de parametros con arquitectura estandar y licencia Apache 2.0, puede usarse como banco de pruebas para instrumentar entrenamientos y estudiar el aprendizaje temprano sin requerir hardware de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye registros de perdida de entrenamiento y de evaluacion por paso, pero no se proporcionan valores numericos de MMLU, HumanEval, GSM8K ni de otras pruebas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de 70 millones de parametros, la inferencia en fp16 requiere del orden de cientos de megabytes, aunque este dato no figura en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano del modelo (70 millones de parametros) es compatible con GPU de consumo, pero no se documenta.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El repositorio proporciona `load_run.py` para cargar snapshots, lotes y credito por paso, y `reproduce_onset_figure.ipynb` para reproducir figuras a partir de los registros.
- Latencia y throughput estimados: no disponible.
- Nota sobre almacenamiento: el repositorio ocupa 35,2 GB, principalmente por los snapshots en fp32 y los tokens de entrenamiento almacenados en `tokens/*.npy` (uint16, forma 500 x 128 x 512 por archivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `comfortxyz/lm70m-stepcredit-s0-base` | aproximadamente 70 M (forma Pythia-70M) | no disponible | Investigacion de atribucion por paso; run corto de 2.000 pasos | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Pythia-70M | 70 M | 2.048 tokens (no confirmado en la informacion proporcionada) | Modelo base de investigacion sobre dinamica de entrenamiento | Apache 2.0 (no confirmado en la informacion proporcionada) | Ampliamente disponible |
| `comfortxyz/lm70m-stepcredit-s0` | aproximadamente 70 M | no disponible | Run principal de 30.000 pasos del mismo estudio | Apache 2.0 (segun el mismo autor) | Referenciado en la model card |

La comparativa se limita a estos modelos porque la informacion proporcionada no incluye datos de rendimiento de alternativas. La diferencia clave frente a Pythia-70M es que este repositorio publica snapshots intermedios y atribucion exacta por paso, no un modelo entrenado hasta convergencia.

## Limitaciones y advertencias

- Modelo de investigacion en estado "Released for review": no ha sido validado para uso en produccion.
- Entrenado solo 2.000 pasos con un calendario de tasa de aprendizaje disenado para 30.000, por lo que su calidad como modelo de lenguaje es muy limitada y no comparable con un modelo entrenado completo.
- No se documentan idiomas soportados; el corpus de entrenamiento es The Pile, predominantemente en ingles.
- No se documenta longitud de contexto maxima; los lotes de entrenamiento son de 512 tokens.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al tratarse de un modelo de 70 millones de parametros entrenado parcialmente, cabe esperar generaciones poco fiables.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado ni validado para ello.
- El repositorio ocupa 35,2 GB, lo que puede ser un coste relevante si solo se necesita el modelo y no los registros de atribucion.
- Los datos de atribucion dependen de la revision concreta del dataset The Pile (`3be90335b66f24456a5d6659d9c8d208c0357119`) y del orden de datos de la semilla 0; no son extrapolables a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0-base
- Run principal referenciado: `lm70m-stepcredit-s0` (no se proporciona URL directa en la informacion disponible)
- Archivos internos del repositorio: `DATASHEET.md`, `load_run.py`, `reproduce_onset_figure.ipynb`, `logs/settings.json`, `logs/lca.csv`, `logs/lca_parts.csv`, `logs/lca_fine.csv`, `logs/split_100.csv`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
