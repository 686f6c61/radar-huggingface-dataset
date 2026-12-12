# comfortxyz/lm70m-stepcredit-s0-lr5e-4

## Resumen

`comfortxyz/lm70m-stepcredit-s0-lr5e-4` es un modelo de lenguaje de 70 millones de parametros con la forma de Pythia-70M (arquitectura GPT-NeoX, 6 capas, anchura 512, 8 cabezas de atencion), publicado por el usuario comfortxyz. No es un modelo pensado para uso en produccion, sino un artefacto de investigacion sobre dinamica de entrenamiento: su interes reside en que acompanan a los pesos un conjunto exhaustivo de registros que descomponen, paso a paso, el cambio en la perdida de evaluacion entre grupos de parametros mediante gradientes integrados y valores de Shapley.

Se trata de la variante corta de una familia de tres ejecuciones principales de 30.000 pasos (`lm70m-stepcredit-s0`, `-s1`, `-s2`). Esta ejecucion parte de los pesos iniciales y del orden de datos de la semilla 0, cambia unicamente la tasa de aprendizaje maxima (5e-4 en lugar de 1e-3) y se detiene en el paso 2.000, manteniendo el calendario de 30.000 pasos para que sus pasos sean directamente comparables con los de la semilla 0.

El modelo usa el dataset The Pile en su version sin derechos de autor (revision `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia, lote de 128 secuencias de 512 tokens, AdamW con betas (0,9, 0,95), recorte de gradiente de 1,0 y precision mixta fp16. La licencia es Apache 2.0. El repositorio ocupa 35,2 GB, dominado por los snapshots de parametros en fp32 y los tensores de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) con la forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | 70 millones (aproximado, segun la forma de Pythia-70M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (los pesos se publican en fp32) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, fp32): snapshots cada 10 pasos hasta 1.000 y cada 50 despues, mas `final_state.pt` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT-NeoX con la configuracion exacta de Pythia-70M: 6 capas, dimension de modelo 512 y 8 cabezas de atencion. El entrenamiento emplea The Pile sin derechos de autor (revision `3be90335b66f24456a5d6659d9c8d208c0357119`) tokenizado con el tokenizador de Pythia, en lotes de 128 secuencias de 512 tokens. El optimizador es AdamW con betas (0,9, 0,95), recorte de norma de gradiente a 1,0 y precision mixta fp16.

La innovacion del artefacto no esta en la arquitectura sino en el registro de la dinamica de entrenamiento. Para cada paso se guarda la tasa de aprendizaje, la perdida de entrenamiento, la perdida de evaluacion y el cambio real de esta ultima descompuesto de forma exacta entre 8 grupos de parametros (emb_in, L0 a L5, emb_out) mediante gradientes integrados a lo largo del paso. Ademas se publica un desglose mas fino por subbloque (normas pre-atencion, atencion, norma pre-MLP, MLP, norma final y cabeza de salida), el juego de 8 jugadores con valores de Shapley y dividendos de cada coalicion por ventanas de 100 pasos, los identificadores de token de cada lote de entrenamiento, los documentos consumidos por paso y el conjunto de evaluacion (64 documentos reservados). El calendario de aprendizaje es calentamiento lineal de 300 pasos seguido de decaimiento coseno hasta el 10 % a lo largo de 30.000 pasos, con decaimiento de peso de 0,01.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 70 millones de parametros.
- Modelado de lenguaje y calculo de perplejidad sobre texto en ingles de The Pile.
- Trazabilidad exacta del efecto de cada paso de optimizacion sobre la perdida de evaluacion, desglosada por grupos y subbloques de parametros.
- Analisis de atribucion mediante gradientes integrados y valores de Shapley sobre coaliciones de grupos de parametros.
- Reproducibilidad completa del orden de datos: los tensores de tokens permiten reconstruir cada lote de entrenamiento.
- Comparacion controlada de hiperparametros: al compartir pesos iniciales, orden de datos y conjunto de evaluacion con la semilla 0, aisla el efecto de la tasa de aprendizaje.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; no se documentan capacidades multilingues.

## Casos de uso

- Investigacion en dinamica de entrenamiento: el modelo permite estudiar como se reparte la mejora de la perdida entre capas y matrices a lo largo de los pasos, usando `logs/lca.csv` y `logs/lca_parts.csv` sin necesidad de reentrenar.
- Analisis de sensibilidad a la tasa de aprendizaje: al ser identico a la semilla 0 salvo por el pico de 5e-4 frente a 1e-3, sirve para medir el efecto de este hiperparametro paso a paso en los primeros 2.000 pasos.
- Validacion de metodos de atribucion: los valores de Shapley exactos por ventanas de 100 pasos (`logs/split_100.csv`) permiten contrastar aproximaciones mas baratas de atribucion de creditos.
- Estudio de la interaccion entre recorte de gradiente y decaimiento de peso: las columnas `clipnorm`, `wd`, `gnorm` y `tgnorm` documentan el comportamiento de ambos mecanismos en cada paso.
- Reproduccion de experimentos de scaling pequeno: la forma de Pythia-70M y el uso de The Pile permiten comparar directamente con la suite Pythia publica.
- Docencia y formacion en interpretabilidad: el conjunto de snapshots cada 10 pasos facilita ejercicios practicos de analisis de trayectorias de entrenamiento sin coste de computo.
- Analisis de estabilidad del optimizador: la columna `ucos` (coseno entre actualizaciones consecutivas) permite detectar cambios de regimen en la direccion del gradiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta registros de perdida de entrenamiento y de evaluacion por paso, sin cifras de MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 70 millones de parametros (unos 280 MB de pesos mas activaciones); en fp16, aproximadamente 140 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria puede ejecutar el modelo.
- Cabe en cualquier GPU consumer y en CPU sin dificultad.
- Opciones de despliegue: los pesos se distribuyen como ficheros `.pt` de PyTorch, por lo que la carga requiere `torch.load`; no se publican pesos en formato GGUF ni safetensors, de modo que llama.cpp u Ollama requeririan una conversion previa. Para inferencia simple basta con PyTorch; para servicio concurrente seria necesario convertir a safetensors y usar vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Enfoque |
|---|---|---|---|---|---|
| lm70m-stepcredit-s0-lr5e-4 | 70 M | 512 | The Pile (sin copyright), 2.000 pasos | Apache 2.0 | Investigacion de atribucion por paso |
| Pythia-70M | 70 M | 2.048 | The Pile, 300.000 pasos | Apache 2.0 | Suite publica de scaling interpretable |
| lm70m-stepcredit-s0 | 70 M | 512 | The Pile (sin copyright), 30.000 pasos | Apache 2.0 | Ejecucion principal de la misma familia |
| GPT-Neo-125M | 125 M | 2.048 | The Pile | MIT | Modelo base de referencia de EleutherAI |

La diferencia clave frente a Pythia-70M es que este modelo solo entrena 2.000 pasos y con un pico de tasa de aprendizaje distinto, por lo que su calidad de generacion sera muy inferior; su valor esta en los registros de atribucion, que Pythia no incluye. Frente a la ejecucion principal `lm70m-stepcredit-s0`, comparte pesos iniciales y datos, lo que permite una comparacion controlada del hiperparametro de tasa de aprendizaje.

## Limitaciones y advertencias

- Modelo de investigacion con solo 2.000 pasos de entrenamiento: la calidad del texto generado sera muy baja y no es apto para uso en produccion.
- Entrenado sobre The Pile, con sesgos conocidos de ese corpus (predominantemente ingles, sesgos de genero, raza y religion presentes en los datos web y academicos).
- Riesgo elevado de alucinacion y de texto incoherente por el escaso entrenamiento y el reducido tamano.
- Contexto limitado a 512 tokens, insuficiente para tareas de contexto largo.
- Idiomas: no se documenta soporte multilingue; el entrenamiento sobre The Pile favorece el ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es funcionalmente util para ello; ademas, el corpus de entrenamiento es la variante sin derechos de autor de The Pile, lo que mitiga pero no elimina los riesgos de contenido.
- Los pesos se publican en ficheros `.pt` cargados con `torch.load`, lo que implica riesgos de seguridad al deserializar; conviene cargarlos con `weights_only=True` o en un entorno aislado.
- El repositorio ocupa 35,2 GB, en gran parte por los snapshots en fp32 y los tensores de tokens, lo que exige espacio de almacenamiento considerable para un modelo de 70 millones de parametros.
- Estado declarado por el autor: "Released for review", es decir, no es una version final validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0-lr5e-4
- Ejecucion principal de la familia (referenciada en la model card): https://huggingface.co/comfortxyz/lm70m-stepcredit-s0
- Dataset The Pile (revision usada): https://huggingface.co/datasets/EleutherAI/pile
- Suite Pythia (arquitectura de referencia): https://huggingface.co/EleutherAI/pythia-70m
