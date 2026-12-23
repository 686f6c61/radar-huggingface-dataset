# cyttic/trocr-small-BY5-bridgeinit-random

## Resumen

`cyttic/trocr-small-BY5-bridgeinit-random` es un modelo de vision-encoder-decoder para reconocimiento optico de caracteres (OCR) y transcripcion de imagen a texto, derivado de `cyttic/trocr-hebrew-small-untrained` mediante fine-tuning con la libreria Transformers. Pertenece a la familia TrOCR, que combina un encoder de vision con un decoder de texto para convertir imagenes de texto en cadenas de caracteres.

El modelo cuenta con 235.097.600 parametros y se distribuye en formato safetensors dentro de un repositorio de 2,8 GB. Su nombre sugiere una inicializacion tipo "bridge init" con pesos aleatorios y un entrenamiento sobre un conjunto de datos no documentado. Los resultados declarados por el autor son muy pobres: CER de 0,7778 y WER de 1,2169 sobre el conjunto de evaluacion, lo que indica que el modelo no ha convergido a un nivel utilizable en produccion.

Se trata de un artefacto experimental de investigacion, con licencia CC BY-NC-SA 4.0 (uso no comercial), sin documentacion sobre datos de entrenamiento ni idiomas soportados. Su relevancia es limitada fuera de experimentos de inicializacion y comparacion de estrategias de fine-tuning en OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (familia TrOCR) |
| Parametros totales | 235.097.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un vision-encoder-decoder de la familia TrOCR, implementado en Transformers con `image-text-to-text` como pipeline. El encoder procesa la imagen de entrada y el decoder genera la secuencia de texto correspondiente. El modelo parte de `cyttic/trocr-hebrew-small-untrained`, un checkpoint base no entrenado, y se ha sometido a fine-tuning con inicializacion "bridge init" y pesos aleatorios, segun indica el propio nombre del repositorio.

El entrenamiento se realizo con el Trainer de Transformers durante 1 epoca completa (15.500 pasos), con learning rate de 5e-05, batch size efectivo de 16 (8 por dispositivo con 2 pasos de acumulacion de gradientes), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 1.550 pasos de warmup, seed 42 y precision mixta nativa (AMP). El conjunto de datos de entrenamiento no esta documentado. La perdida de entrenamiento se mantiene en torno a 12,2-13,4 durante todo el proceso y la perdida de validacion desciende solo hasta 6,0933, lo que confirma que el modelo no ha aprendido una tarea de transcripcion funcional.

## Capacidades

- Transcripcion de imagen a texto (OCR) mediante pipeline `image-text-to-text`.
- Generacion de secuencias de texto condicionada a una imagen de entrada.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el nombre del checkpoint base sugiere hebreo, pero no hay confirmacion en la model card.
- No se ha documentado modo thinking, vision adicional, audio ni otras capacidades especiales.

## Casos de uso

- Experimentos de inicializacion de modelos OCR: el checkpoint sirve como referencia para comparar estrategias de inicializacion (bridge init con pesos aleatorios frente a inicializacion preentrenada) en tareas de transcripcion de imagen a texto.
- Investigacion sobre convergencia en fine-tuning de TrOCR: los registros de perdida y las metricas CER/WER por paso permiten analizar curvas de aprendizaje en regimenes de entrenamiento cortos (1 epoca).
- Reproduccion de pipelines de evaluacion OCR: el modelo puede utilizarse para validar scripts de calculo de CER y WER con `evaluate` en Transformers.
- Baseline negativo en benchmarks internos: dado su bajo rendimiento (CER 0,7778, WER 1,2169), es util como cota inferior al comparar modelos OCR propios.
- Pruebas de integracion de pipelines `image-text-to-text`: permite verificar el flujo completo de carga, inferencia y postprocesado en entornos de desarrollo sin depender de modelos de gran tamano.
- Estudio de sesgos y fallos en OCR con modelos inicializados aleatoriamente: util para caracterizar modos de fallo antes de invertir en entrenamiento completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion no documentado):

| Metrica | Valor |
|---|---|
| Loss (validacion final) | 6,0933 |
| CER | 0,7778 |
| WER | 1,2169 |

Evolucion durante el entrenamiento (seleccion de pasos):

| Paso | Epoch | Validation Loss | CER | WER |
|---|---|---|---|---|
| 2000 | 0,1290 | 6,5693 | 0,8402 | 1,4154 |
| 4000 | 0,2581 | 6,3272 | 0,7807 | 1,1604 |
| 6000 | 0,3871 | 6,2835 | 0,8062 | 1,2792 |
| 8000 | 0,5161 | 6,1851 | 0,7630 | 1,1248 |
| 10000 | 0,6452 | 6,1460 | 0,7845 | 1,1443 |
| 12000 | 0,7742 | 6,1220 | 0,7896 | 1,1791 |
| 14000 | 0,9032 | 6,1016 | 0,7830 | 1,2277 |
| 15500 | 1,0 | 6,0933 | 0,7778 | 1,2169 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,94 GB solo para pesos (235 M de parametros), mas overhead de activaciones y del encoder de vision; en la practica, entre 1,5 y 2,5 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,47 GB para pesos, con un total realista de 1-2 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Transformers (libreria nativa), vLLM no aplica de forma estandar para vision-encoder-decoder de este tipo, TGI con soporte limitado, y exportacion a ONNX para entornos de produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-small-BY5-bridgeinit-random | 235 M | no disponible | CER 0,7778 / WER 1,2169 (evaluacion propia) | CC BY-NC-SA 4.0 | Hugging Face |
| microsoft/trocr-small-printed | ~334 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| microsoft/trocr-base-printed | ~558 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| microsoft/trocr-large-printed | ~1,3 B | no disponible | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a la familia TrOCR de Microsoft como referencia de la misma arquitectura; los datos de rendimiento de esos modelos no estan incluidos en la informacion proporcionada y no se han inventado.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,7778 y WER de 1,2169 indican que el modelo no produce transcripciones utilizables en la practica.
- Inicializacion aleatoria ("random" y "bridgeinit" en el nombre) y entrenamiento de solo 1 epoca: no ha convergido.
- Conjunto de datos de entrenamiento y evaluacion no documentado, lo que impide evaluar sesgos y generalizacion.
- Idiomas soportados no disponibles; el checkpoint base sugiere hebreo, pero no hay confirmacion.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinacion y salidas degeneradas en OCR: al no haber aprendido la tarea, es probable que genere secuencias sin relacion con la imagen.
- No apto para produccion sin un reentrenamiento completo y evaluacion en un conjunto representativo.
- Model card generada automaticamente con secciones "More information needed"; ausencia de documentacion sobre usos previstos y limitaciones declaradas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-small-BY5-bridgeinit-random
- Modelo base: https://huggingface.co/cyttic/trocr-hebrew-small-untrained
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Paper de TrOCR (referencia de arquitectura): https://arxiv.org/abs/2109.10282
