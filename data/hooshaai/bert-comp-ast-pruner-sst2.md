# Hooshaai/bert-comp-ast-pruner-sst2

## Resumen
`bert-comp-ast-pruner-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento en GLUE SST-2 y comprimido con el motor `ast_pruner` (`ASTPruner`) de la libreria NeuralOps. Lo publica el usuario Hooshaai dentro del "Compressor Zoo" de NeuralOps, un catalogo de modelos comprimidos y "curados" mediante LoRA.

El modelo aplica poda semiestructurada vectorizada 2:4 / N:M con calibracion por Jacobiano empirico, rotacion de coordenadas PCA y un Straight-Through Estimator suave (STE). En el checkpoint serializado con rango `k=32`, la compresion fisica es de 1,00x (0,0 % de parametros eliminados), es decir, no hay reduccion efectiva de tamano respecto al BERT base.

Su relevancia es metodologica mas que de rendimiento: sirve como caso de estudio de un pipeline de compresion que, en este punto, degrada la exactitud de SST-2 del 91,63 % del profesor al 51,38 % (cerca del azar en una tarea binaria), con una diferencia de paridad de -40,25 puntos. Es util para investigar fallos de poda y estrategias de recuperacion, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); no se distribuye GGUF ni safetensors |

Otros datos del repositorio: tamano del repo 0,4 GB; libreria `neuralops`; pipeline `text-classification`; modelo base `google-bert/bert-base-uncased`; dataset `nyu-mll/glue` (config `sst2`).

## Arquitectura y entrenamiento
La arquitectura subyacente es BERT-base no case-sensitive: 12 capas de encoder transformer, dimension oculta 768 y 109.483.778 parametros. Se parte de `google-bert/bert-base-uncased` y se aplica el compresor `ast_pruner` (`ASTPruner`, familia `pruning`), que implementa poda semiestructurada 2:4 / N:M vectorizada, calibracion mediante Jacobiano empirico, rotacion de coordenadas PCA y un estimador STE suave.

El pipeline evalua varios rangos (`k=256, 128, 64, 32`) sobre el split de validacion de SST-2 (872 muestras) en una RTX 3090 de 24 GB. La politica de NeuralOps aplica "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresion zero-shot cae mas de 2,0 puntos con una reduccion superior a 1,10x. En este checkpoint el rango final es `k=32`, con "LoRA Recovery Applied: False" y ratio de compresion 1,000x. No se detallan en la informacion disponible los datos de entrenamiento del afinado original ni el numero de tokens.

## Capacidades
- Clasificacion de sentimiento binaria en ingles (SST-2: 0 = negativo, 1 = positivo).
- Clasificacion de texto generica al ser un `BertForSequenceClassification` con `num_labels=2`.
- Inferencia en PyTorch mediante `transformers` tras reconstruir la topologia comprimida con NeuralOps.
- Carga directa con la API `neuralops.hub.load_surgeried_model`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue no disponible: solo ingles.

## Casos de uso
- Investigacion de compresion de modelos: reproducir el pipeline `ast_pruner` sobre BERT-base y medir la caida de exactitud en SST-2 para estudiar fallos de poda con STE y calibracion Jacobiana.
- Analisis de "LoRA healing": usar este checkpoint (sin recuperacion aplicada, 51,38 %) como linea base frente a variantes con LoRA activado para evaluar si la recuperacion de rango bajo corrige la degradacion.
- Docencia y divulgacion sobre poda semiestructurada: ejemplo practico de por que un ratio de compresion de 1,00x implica que no hay ahorro real de memoria ni de computo.
- Validacion de pipelines de evaluacion: comprobar el comportamiento de scripts de evaluacion sobre GLUE SST-2 (872 muestras de validacion) con un modelo de exactitud cercana al azar.
- Pruebas de integracion de la libreria NeuralOps: verificar que `compress_model` y `load_surgeried_model` reconstruyen correctamente la topologia y cargan el state dict con `strict=False`.
- Referencia negativa en benchmarks internos: fijar un suelo de rendimiento (51,38 %) contra el que comparar futuras tecnicas de compresion sobre el mismo modelo base.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados, `verified: false`) en el `model-index` de la model card:

| Modelo | Dataset / split | Metrica | Valor |
|---|---|---|---|
| bert-comp-ast-pruner-sst2 (k=32) | GLUE SST-2 / validation (872 muestras) | Accuracy | 51,38 % |
| Profesor (BERT-base SST-2, referencia del autor) | GLUE SST-2 | Accuracy | 91,63 % |
| Diferencia de paridad | GLUE SST-2 | Accuracy | -40,25 % |

Evaluacion multi-rango del autor (todos los rangos con ratio fisico 1,00x y 109.483.778 parametros):

| Rank (k) | Ratio fisico | Zero-shot Acc | Healed Acc |
|---|---|---|---|
| 256 | 1,00x | 51,38 % | 51,38 % |
| 128 | 1,00x | 51,38 % | 51,38 % |
| 64 | 1,00x | 51,38 % | 51,38 % |
| 32 (serializado) | 1,00x | 51,38 % | 51,38 % |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 para los pesos (109,5 M de parametros), mas activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con 2 GB o mas de VRAM; la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB), pero es sobredimensionada para este tamano.
- Cabe en GPU consumer: si, incluidas GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: PyTorch con `transformers` (`BertForSequenceClassification`) tras reconstruir la topologia con NeuralOps; la API `neuralops.hub.load_surgeried_model`. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-ast-pruner-sst2 (k=32) | 109,5 M | no disponible | 51,38 % (declarado, sin verificar) | MIT | Hugging Face (Hooshaai) |
| google-bert/bert-base-uncased | 109,5 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Profesor BERT-base SST-2 (referencia del autor) | 109,5 M | no disponible | 91,63 % | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias
- Exactitud de 51,38 % en una tarea binaria: practicamente equivalente a una prediccion aleatoria; el modelo no es apto para uso en produccion.
- El ratio de compresion es 1,00x (0,0 % de parametros eliminados), por lo que no aporta ningun ahorro de memoria ni de computo respecto al BERT base.
- La metrica declarada no esta verificada (`verified: false`).
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La carga requiere reconstruir la topologia con NeuralOps antes de aplicar el state dict (`strict=False`), lo que anade dependencia de una libreria concreta y riesgo de desajustes silenciosos.
- La model card incluye un identificador de repositorio en los ejemplos (`tahamajs/bert-comp-ast-pruner-sst2`) distinto del ID real (`Hooshaai/bert-comp-ast-pruner-sst2`), lo que puede provocar errores al copiar el codigo.
- Licencia MIT: permite uso comercial, pero el modelo en si no ofrece rendimiento utilizable.
- Riesgo de alucinacion no aplicable (tarea de clasificacion), pero si de predicciones sin sentido por la degradacion de pesos.
- No se documentan sesgos especificos ni datos de cuantizacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-ast-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/ast_pruner.py
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
