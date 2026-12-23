# Hooshaai/bert-comp-cr-compressor-sst2

## Resumen

`bert-comp-cr-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parametros, 12 capas, dimension oculta 768) afinado sobre GLUE SST-2 y posteriormente comprimido mediante el motor `cr_compressor` (`CRCompressor`) de la libreria NeuralOps. La compresion aplica descomposicion interpolativa por columnas y filas sobre las capas lineales, reduciendo el modelo a 29.857.538 parametros (3,667x de ratio fisico, -72,73 %) en el rango de exhibicion `k=32`, con un ajuste posterior mediante LoRA (`r=8`, 50 pasos, `lr=2e-4`).

El modelo resuelve clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo). Su relevancia es metodologica mas que de rendimiento: sirve como caso reproducible de compresion fisica de un transformer con telemetria completa por rango y evaluacion Pareto en cuatro configuraciones (`k=256, 128, 64, 32`). El resultado declarado es una accuracy de 50,92 % en la particion de validacion de SST-2 frente al 91,63 % del profesor sin comprimir, es decir, un delta de -40,71 puntos: el artefacto documenta el coste real de la compresion agresiva y no un modelo listo para produccion.

El repositorio ocupa 0,1 GB, se distribuye bajo licencia MIT y se carga con la libreria `neuralops`, no con el pipeline estandar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768, con capas lineales sustituidas por factores de bajo rango `cr_compressor` |
| Parametros totales | 29.857.538 (comprimido, `k=32`); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base BERT: 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint es de precision completa en PyTorch (`pytorch_model.bin`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, activos de tokenizador (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base-uncased: 12 capas de encoder con atencion multi-cabeza, dimension de modelo 768 y 109.483.778 parametros. Sobre el modelo afinado en GLUE SST-2 se aplica el compresor `cr_compressor` (familia `low_rank`), que descompone las capas lineales en bases de columnas esqueleto y proyecciones interpolativas (descomposicion CR: Column-Row / interpolative decomposition). El checkpoint empaquetado corresponde al rango `k=32`, con 29.857.538 parametros y un ratio de compresion fisica de 3,667x.

El proceso de recuperacion combina compresion cero-shot con un ajuste LoRA dirigido (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) que se activa cuando la caida de accuracy supera el 2 % junto con una reduccion mayor de 1,10x. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2. El profesor de referencia alcanza 91,63 % de accuracy; el checkpoint final se queda en 50,92 %. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (SST-2): salida de dos logits, 0 = negativo, 1 = positivo.
- Razonamiento y generacion de texto: no disponibles; es un modelo de clasificacion con cabeza `BertForSequenceClassification`, no un modelo generativo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (`en`).
- Capacidades especiales: ninguna documentada; el interes esta en la telemetria de compresion (`compression_summary.json`) y en la reconstruccion reproducible del topologia comprimida.

## Casos de uso

- Investigacion en compresion de modelos: reproducir el punto de la curva Pareto `k=32` (3,667x de ratio, 50,92 % de accuracy) para comparar tecnicas de descomposicion de bajo rango frente a poda o cuantizacion.
- Validacion de pipelines de recuperacion LoRA: el repositorio permite comprobar si el ajuste LoRA de 50 pasos y 45 s recupera accuracy tras la compresion, y medir el delta frente al profesor.
- Analisis de coste-accuracy en clasificacion de sentimiento: usar las cuatro configuraciones (`k=256, 128, 64, 32`) para trazar la frontera entre ahorro de parametros y perdida de precision antes de decidir un despliegue real.
- Prototipado de inferencia en CPU o GPU de gama baja: con 29,86 M de parametros y 57,0 MB de pesos, el checkpoint sirve para probar flujos de carga comprimida en entornos con VRAM reducida.
- Docencia y formacion tecnica: ejemplo autocontenido de compresion fisica de un transformer con artefactos de configuracion y telemetria incluidos.
- Integracion en el ecosistema NeuralOps: usar `load_surgeried_model` para validar la API del hub y la reconstruccion de topologias comprimidas en pipelines propios.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Modelo / configuracion | Ratio fisico | Parametros comprimidos | Accuracy SST-2 (validacion) | Delta vs profesor (91,63 %) |
|---|---:|---:|---:|---:|
| Profesor `bert-base-uncased` afinado SST-2 | 1,00x | 109.483.778 | 91,63 % | — |
| `k=256` (LoRA) | 1,63x | 67.016.450 (-38,8 %) | 50,92 % | -40,71 |
| `k=128` (LoRA) | 2,39x | 45.782.786 (-58,2 %) | 49,08 % | -42,55 |
| `k=64` (LoRA) | 3,11x | 35.165.954 (-67,9 %) | 49,08 % | -42,55 |
| `k=32` (checkpoint empaquetado, LoRA) | 3,67x | 29.857.538 (-72,7 %) | 50,92 % | -40,71 |

Accuracy cero-shot por rango: 60,78 % en `k=256` y 50,92 % en `k=128`, `k=64` y `k=32`. La evaluacion se realizo sobre 872 muestras de validacion de GLUE SST-2 en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 29,86 M de parametros y pesos de 57,0 MB, la inferencia en precision completa requiere aproximadamente 0,2-0,5 GB contando activaciones y el modelo base reconstruido.
- GPU recomendadas: la evaluacion del autor se hizo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, con margen amplio; el cuello de botella es la reconstruccion de la topologia, no la memoria.
- Opciones de despliegue: libreria `neuralops` (`load_surgeried_model` o `compress_model` + carga manual del state dict) junto con `transformers` para el tokenizador. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta un presupuesto de 45 s para el ajuste LoRA de recuperacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Hooshaai/bert-comp-cr-compressor-sst2` (k=32) | 29,86 M | no disponible (base BERT: 512) | 50,92 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` afinado SST-2 (profesor) | 109,48 M | 512 | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, `transformers` |
| Compresion de bajo rango generica de BERT-base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos comparables de terceros con la misma tecnica de compresion; la unica referencia cuantitativa es el profesor declarado por el autor.

## Limitaciones y advertencias

- Rendimiento muy por debajo del profesor: 50,92 % frente a 91,63 % en SST-2, un delta de -40,71 puntos. El resultado es practicamente equivalente a la linea base aleatoria en una tarea binaria, por lo que el checkpoint no es apto para uso en produccion.
- El resultado de 50,92 % esta marcado como `verified: false` en el model-index; no hay verificacion independiente.
- La carga requiere reconstruir primero la topologia comprimida con `compress_model` y despues cargar el state dict con `strict=False`; no funciona como un checkpoint estandar de `transformers` sin ese paso.
- La model card mezcla identificadores de repositorio (`Hooshaai/...` en el ID de Hugging Face y `tahamajs/...` en los ejemplos de codigo), lo que puede provocar errores de descarga si se copian literalmente.
- Idioma limitado al ingles; no hay evaluacion multilingue.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de predicciones sin sentido por la caida de accuracy.
- Licencia MIT: permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue real.
- No hay datos de cuantizacion, latencia ni throughput, lo que impide estimar costes de inferencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-cr-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cr_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
