# Hooshaai/bert-comp-slicegpt-sst2

## Resumen

`Hooshaai/bert-comp-slicegpt-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido a partir de `google-bert/bert-base-uncased` (109 483 778 parámetros, 12 capas, dimensión oculta 768) y comprimido físicamente con el motor `slicegpt` (`PCAActivationAwareSVDCompressor`) de la librería NeuralOps. El modelo está ajustado sobre GLUE SST-2 y se publica como ejemplo del "Compressor Zoo" de NeuralOps, una iniciativa centrada en compresión de modelos y recuperación mediante LoRA ("LoRA healing").

La compresión empleada es una factorización de bajo rango consciente de las activaciones (PCA-ASVD): por cada capa lineal se estima la covarianza de las activaciones de entrada, se rota el peso con los autovectores de esa covarianza, se trunca a las `keep` coordenadas principales y se almacena como factorización de rango `keep`. En el rank publicado (`k=64`) el modelo pasa de 109,5 M a 35 170 562 parámetros, lo que supone una reducción del 67,88 % y un ratio de compresión físico de 3,113x.

Es relevante como referencia negativa y como caso de estudio metodológico: el autor reporta una precisión en SST-2 validation de 50,92 % frente al 91,63 % del modelo profesor, es decir, una caída de 40,71 puntos. Con ese dato, el checkpoint sirve para evaluar los límites de la compresión agresiva con recuperación LoRA de presupuesto corto, no como clasificador de sentimiento listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional, 12 capas, D=768) con capas lineales sustituidas por factorizaciones de bajo rango PCA-ASVD |
| Parametros totales | 35 170 562 (comprimido); 109 483 778 en el modelo base sin comprimir |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; se indica compresion por factorizacion de bajo rango (rank k=64), no cuantizacion de enteros |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict PyTorch serializado); assets de tokenizador `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

Datos adicionales del perfil de compresion: metodo `slicegpt` (`PCAActivationAwareSVDCompressor`), rank `k=64`, ratio fisico 3,113x, reduccion del 67,88 %, tamano del repo 0,1 GB, recuperacion LoRA aplicada con `r=8`, 50 pasos, `lr=2e-4` y presupuesto de 45 s.

## Arquitectura y entrenamiento

Parte de `google-bert/bert-base-uncased` (BERT-base, 12 capas de transformer encoder, 768 dimensiones ocultas, 109 483 778 parametros) ajustado para clasificacion de secuencias con `num_labels=2` sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `PCAActivationAwareSVDCompressor` (registro `slicegpt`), que opera capa por capa sobre las matrices lineales objetivo: (1) recoge online la covarianza de activaciones de entrada C = E[X^T X]; (2) obtiene la rotacion ortogonal Q por descomposicion espectral de C; (3) rota el peso como W_pca = W @ Q; (4) trunca a las `keep` coordenadas principales; y (5) almacena la factorizacion de rango `keep` con U = W_pca[:, :keep] y V = Q[:, :keep]^T. La reduccion de parametros por capa responde a la relacion (d_out + d_in) frente a (d_out * d_in).

El pipeline de evaluacion se ejecuto fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica LoRA healing dirigido con `r=8`, 50 pasos, tasa de aprendizaje `2e-4` y 45 s de presupuesto. Con `k=64` la precision zero-shot fue 49,08 % y tras LoRA healing 50,92 %. Los ranks `k=256`, `k=128` y `k=32` terminaron en `FAIL_CRASH` segun la tabla publicada por el autor. No se detalla en la informacion disponible el numero de tokens de entrenamiento del ajuste original en SST-2, la composicion exacta del dataset ni si hubo RLHF o DPO (en un encoder de clasificacion no seria el mecanismo habitual).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (salida de 2 clases: 0 = negativo, 1 = positivo) segun el ejemplo de inferencia de la model card.
- Encoder bidireccional apto para representaciones contextuales de secuencia; el clasificador final es una cabeza sobre el token `[CLS]`.
- No se declara soporte de generacion de texto: es un modelo de clasificacion, no autoregresivo.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no disponible: el modelo esta etiquetado solo como `en` y usa vocabulario `bert-base-uncased`.
- Capacidad de vision o audio: no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- Estudio comparativo de metodos de compresion: sirve como punto de referencia reproducible para medir el coste en precision de PCA-ASVD con rank `k=64` frente al modelo profesor en SST-2 (50,92 % frente a 91,63 %), dentro de un banco de pruebas de tecnicas como SliceGPT, ASVD o destilacion.
- Pruebas de integracion de la libreria NeuralOps: el checkpoint permite validar el flujo `compress_model` + carga de `pytorch_model.bin` con `strict=False` y verificar que la topologia de bajo rango se reconstruye correctamente antes de desplegar otros modelos comprimidos.
- Analisis de robustez de LoRA healing: con 50 pasos y `r=8` el autor reporta una recuperacion de 1,84 puntos (49,08 % a 50,92 %), por lo que el artefacto es util para calibrar presupuestos de recuperacion y decidir si merecen la pena frente a un reentrenamiento completo.
- Evaluacion de latencia y huella de memoria en GPU de consumo: al ocupar 0,1 GB de repo y 35,17 M de parametros, permite medir throughput y VRAM en tarjetas pequenas (RTX 3090 y similares) como linea base de un modelo comprimido de 3,11x.
- Comparacion frente al modelo base sin comprimir en pipelines de clasificacion de resenas: ejecutando ambos en el mismo conjunto de validacion se cuantifica la perdida real de precision y se documenta el compromiso tamano/calidad antes de decidir una compresion en produccion.
- Docencia y divulgacion sobre compresion de modelos: el caso ilustra de forma medible por que una reduccion del 67,9 % de parametros sin recuperacion suficiente destruye la utilidad de un clasificador (caida de 40,71 puntos), y sirve de ejemplo para explicar la diferencia entre compresion fisica y compresion efectiva.
- Filtrado de bajo riesgo en preprocesado: en escenarios donde solo se necesita una senal debil de polaridad o un tamiz previo de bajo coste, el modelo puede ejecutarse en CPU con 35 M de parametros; con un 50,92 % de precision sobre SST-2 su utilidad practica es limitada, por lo que solo es razonable como etapa de descarte o en estudios controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre GLUE SST-2, split de validacion (872 muestras):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (modelo final, k=64 + LoRA) | 50,92 % |
| GLUE SST-2 Accuracy zero-shot tras compresion (k=64) | 49,08 % |
| Teacher baseline (`google-bert/bert-base-uncased` fine-tuned SST-2) | 91,63 % |
| Parity delta frente al teacher | -40,71 % |

Evaluacion multi-rank publicada por el autor (RTX 3090 24 GB, SST-2 validation):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot Acc | Healed Acc | Parity vs teacher (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 128 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 64 (publicado) | 3,11x | 35 170 562 (-67,9 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |
| 32 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas distintas de SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 35 170 562 parametros en FP32 el peso ocupa aproximadamente 141 MB, y alrededor de 70 MB en FP16/BF16; a ello hay que sumar activaciones y buffers de inferencia.
- GPU recomendadas: el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB). Por tamano, el modelo cabe holgadamente en cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPUs de centro de datos como A100 o H100, aunque no se publican mediciones especificas en esas tarjetas.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del checkpoint (repo de 0,1 GB).
- Opciones de despliegue: la model card documenta carga mediante `transformers` (`BertForSequenceClassification`) mas `neuralops` (`compress_model`, `load_surgeried_model` desde `neuralops.hub`). La reconstruccion exige aplicar primero la topologia de compresion (`method: slicegpt`, `rank: 64`) y despues cargar el state dict con `strict=False`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. El unico dato temporal publicado es el presupuesto de 45 s para la fase de LoRA healing durante la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-slicegpt-sst2` (k=64) | 35 170 562 (3,11x comprimido respecto al base) | no disponible | 50,92 % (autor, no verificado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` fine-tuned en SST-2 (teacher citado por el autor) | 109 483 778 | no disponible (BERT-base: 512) | 91,63 % (baseline reportado por el autor) | Apache-2.0 en el modelo base | Hugging Face |
| `google-bert/bert-base-uncased` sin ajustar | 109 483 778 | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos para comparar con otros checkpoints comprimidos de BERT para SST-2 (por ejemplo, variantes de destilacion o de poda de otros autores) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Precision muy baja: 50,92 % en SST-2 validation equivale practicamente a clasificar al azar en una tarea binaria. El propio autor reporta un parity delta de -40,71 % frente al teacher de 91,63 %. No es apto para uso en produccion como clasificador de sentimiento.
- Resultados no verificados: la metrica del model-index esta marcada con `verified: false`, por lo que debe tratarse como declaracion del autor.
- Ranks alternativos fallidos: `k=256`, `k=128` y `k=32` aparecen como `FAIL_CRASH`; solo `k=64` esta serializado, lo que sugiere fragilidad del pipeline de compresion en esta configuracion.
- Carga no estandar: no es un checkpoint cargable directamente con `AutoModel.from_pretrained`; requiere reconstruir la topologia comprimida con `neuralops` y cargar el state dict con `strict=False`, con el riesgo de silenciar discrepancias de claves.
- Idiomas: solo ingles (`en`); el vocabulario `bert-base-uncased` no cubre adecuadamente otros idiomas.
- Longitud de contexto: no se especifica en la ficha del modelo comprimido; el modelo base es un encoder limitado a 512 tokens.
- Sesgos: proceden del corpus de entrenamiento de `bert-base-uncased` (predominantemente texto web en ingles) y de SST-2; no se documenta ningun analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: no aplica de forma directa por ser un clasificador de dos clases, pero la salida puede ser erronea con alta frecuencia dado el nivel de precision reportado.
- Restricciones de licencia: MIT para el checkpoint publicado; el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache-2.0), que debe respetarse al distribuir derivados.
- Reproducibilidad: conviene fijar la version de `neuralops`, `transformers` y PyTorch para reconstruir la arquitectura, dado que la carga depende de la definicion exacta de las capas de bajo rango.
- Uso comercial: la licencia MIT permite uso comercial, pero las limitaciones de precision hacen inviable un despliegue real basado en este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-slicegpt-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor slicegpt: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/slicegpt.py
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
- Otros enlaces (paper, blog, demo) sobre este checkpoint: no disponible en la informacion proporcionada.
