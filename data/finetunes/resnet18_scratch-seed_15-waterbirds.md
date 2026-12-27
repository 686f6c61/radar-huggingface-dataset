# finetunes/resnet18_scratch-seed_15-waterbirds

## Resumen

`resnet18_scratch-seed_15-waterbirds` es una red neuronal convolucional ResNet-18 de 11,2 millones de parametros entrenada desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos Waterbirds, una tarea de clasificacion binaria (ave terrestre frente a ave acuatica) disenada para estudiar el sesgo de correlacion entre la etiqueta y el fondo de la imagen. Lo publica el usuario `finetunes` en Hugging Face con licencia Apache 2.0 y pipeline `image-classification`.

El modelo forma parte de una familia de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparametros que solo difieren en la semilla de entrenamiento. El objetivo declarado es estudiar la *multiplicidad predictiva*: medir cuanto varian las predicciones de modelos equivalentes en entrenamiento cuando solo cambia la inicializacion y el orden de los datos. Cada ejecucion publica ademas los logits (`eval_logits.npy`) y las representaciones de la penultima capa (`eval_embeddings.npy`, float16) para todos los ejemplos del split de test, lo que permite analisis de desacuerdo entre modelos sin reejecutar la inferencia.

Es relevante ahora como artefacto de investigacion reproducible: el modelo no busca rendimiento estado del arte, sino servir de referencia controlada para medir variabilidad entre semillas y sesgo de atajo (shortcut learning). La precision global en test es del 68,04 %, pero la peor precision por grupo cae al 16,36 %, lo que ilustra de forma cuantitativa el clasico problema de Waterbirds.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), config de `microsoft/resnet-18` sin pesos preentrenados |
| Parametros totales | 11.187.138 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 128x128 px (evaluacion: resize a 146 px y center crop) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16 autocast; artefacto principal en safetensors) |
| Idiomas soportados | no aplica (clasificacion de imagenes); metadatos de idioma no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de transformers); ficheros auxiliares `eval_logits.npy` y `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

ResNet-18 clasica: convoluciones 3x3 con normalizacion por lotes, cuatro etapas con bloques residuales basicos (2 bloques por etapa) y cabecera de clasificacion lineal a 2 clases. Se toma unicamente la configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), sin cargar pesos preentrenados. Entrada a 128 px; durante entrenamiento se aplica `RandomResizedCrop` con escala [0.35, 1.0] y flip horizontal; en evaluacion, resize a 146 px y center crop.

Entrenamiento sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), evaluacion sobre `test`. Hiperparametros: 40 epocas, batch 64, AdamW con lr 0.001 y weight decay 0.05 (sin aplicar a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo de la ultima epoca. Tiempo de entrenamiento: 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti. No se emplean tecnicas de RLHF ni DPO (tarea de vision supervisada). La reproducibilidad se documenta con semilla de entrenamiento 15, commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`, versiones exactas de dependencias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0) y algoritmos deterministas habilitados; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack software.

## Capacidades

- Clasificacion de imagenes binaria en dos clases: ave terrestre (`landbird`) y ave acuatica (`waterbird`).
- Inferencia con `transformers` mediante `pipeline("image-classification")` y compatible con endpoints.
- Exportacion de logits y embeddings de la penultima capa para todos los ejemplos de test, util para analisis de calibracion y desacuerdo entre semillas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes.
- No tiene capacidad multilingue: solo procesa imagenes.
- No dispone de modo de pensamiento ni salida explicativa; solo etiquetas y puntuaciones.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla (15) con los otros 19 modelos de la serie para medir tasas de desacuerdo y varianza de la frontera de decision con datos e hiperparametros identicos.
- Investigacion de sesgo de atajo en Waterbirds: la brecha entre precision global (68,04 %) y peor grupo (16,36 %) sirve como caso de control para evaluar tecnicas de reequilibrio (reweighting, group DRO, data augmentation).
- Analisis de representaciones: los `eval_embeddings.npy` en float16 permiten entrenar clasificadores lineales sobre la penultima capa sin reejecutar el backbone y estudiar separabilidad de grupos.
- Linea base reproducible en articulos: al publicar semilla, commit, dependencias y `uv.lock`, este modelo se puede citar como referencia exacta en experimentos de comparacion de metodos de robustez.
- Pruebas de integracion de pipelines de vision: al ser muy ligero (11,2 M de parametros), sirve para validar un end-to-end de `transformers` o de un endpoint de clasificacion en CI sin coste de GPU.
- Docencia y formacion: ejemplo minimo para explicar entrenamiento desde cero, curvas de aprendizaje y evaluacion desagregada por subgrupos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados, `verified: false`):

| Metrica (test) | Valor |
|---|---|
| Accuracy global | 0,6804 |
| Macro F1 | 0,5942 |
| Worst-group accuracy | 0,1636 |
| Accuracy landbird/land | 0,9769 |
| Accuracy landbird/water | 0,4891 |
| Accuracy waterbird/land | 0,1636 |
| Accuracy waterbird/water | 0,8271 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican por ser un modelo de vision; no hay tabla comparativa frente a baselines en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de cientos de megabytes en fp32 (11,2 M de parametros) mas el coste de activaciones para un lote pequeno a 128 px; no se publica una cifra medida.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; entrenamiento validado en una NVIDIA GeForce RTX 5070 Ti (1,8 minutos para 40 epocas).
- Cabe en GPU de consumo: si, incluidas GPUs de gama de entrada; tambien es viable en CPU para inferencia.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), endpoints de Hugging Face; no se documentan exportaciones a ONNX, GGUF ni despliegues con vLLM/TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma explicita; el tiempo de entrenamiento de 1,8 minutos en una RTX 5070 Ti indica un coste de computo muy bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_15-waterbirds (este) | 11,2 M | imagen 128x128 px | acc 68,04 %; macro F1 59,42 %; WGA 16,36 % | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (seeds 0-19) | 11,2 M | imagen 128x128 px | no disponibles en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (pesos preentrenados en ImageNet-1k) | 11,7 M aprox. segun arquitectura estandar | imagen 224x224 px (config estandar) | no disponible para Waterbirds | no disponible en la informacion proporcionada | Hugging Face |

Nota: solo se dispone de datos de este modelo y de referencias de la model card; los valores de rendimiento de las alternativas en Waterbirds no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion, no de produccion: entrenado con 40 epocas y sin seleccion de modelo (se publica la ultima epoca), lo que puede limitar la precision final.
- Sesgo de atajo severo: la peor precision por grupo (16,36 % en waterbird/land) muestra que el modelo depende en gran medida del fondo de la imagen; el 97,69 % de acierto en landbird/land frente al 48,91 % en landbird/water indica que la etiqueta esta correlacionada con el contexto visual.
- Tarea muy acotada: solo clasifica dos clases; no generaliza a otras categorias sin reentrenamiento.
- Reproducibilidad limitada fuera del entorno original: la igualdad bit a bit solo se espera con la misma GPU (RTX 5070 Ti) y el mismo stack software (CUDA 13.2, cuDNN 92801, torch 2.16.0, etc.).
- Riesgo de alucinacion no aplica en el sentido linguistico, pero las puntuaciones de confianza pueden no estar calibradas; los logits se publican precisamente para analizar este aspecto.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo carece de garantias y los resultados en peor grupo lo desaconsejan para aplicaciones reales con grupos de interes.
- No se dispone de informacion sobre sesgos por raza, genero u otros atributos sensibles; no hay documentacion de evaluacion etica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_15-waterbirds
- Dataset utilizado: https://huggingface.co/datasets/grodino/waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
