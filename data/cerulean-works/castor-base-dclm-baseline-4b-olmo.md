# cerulean-works/castor-base-dclm-baseline-4B-olmo

## Resumen

castor-base-dclm-baseline-4B-olmo es el checkpoint final de entrenamiento de un modelo base de 4.000 millones de parámetros desarrollado por cerulean-works dentro del proyecto CASTOR, un estudio sobre cuánto de la vulnerabilidad de un modelo de lenguaje a jailbreaks por prompt viene determinada por su semilla de preentrenamiento. El modelo se entrenó sobre DCLM-Baseline 1.0 (Dolma) y se publica en el formato nativo de OLMo, incluyendo el estado del optimizador, de modo que el estado de entrenamiento pueda ser estudiado o reanudado.

Su relevancia es metodológica más que de producto: permite replicar en 4B parámetros el análisis de "seed twins" (ejecuciones idénticamente entrenadas que solo difieren en la semilla) y comparar la evolución de las ejecuciones individuales bajo entrenamiento posterior. El repositorio expone cinco revisiones (ramas) correspondientes a otras tantas semillas (`s4`, `s5`, `s6`, `s6198`, `s6198-rep2`), de unos 50 GB cada una, con el tamaño total del repo en 249,7 GB.

No está pensado para despliegue: es un modelo base sin ajuste por instrucciones ni alineamiento de seguridad. Para inferencia, el autor remite a `cerulean-works/castor-base-dclm-baseline-4B`, que contiene los mismos pesos en formato `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, formato OLMo (no se detallan capas, cabezas ni dimensiones en la información disponible) |
| Parámetros totales | Aproximadamente 4.000 millones (por nombre de modelo y tamaño de checkpoint) |
| Parámetros activos | No disponible (no es indicado como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los pesos se distribuyen como pickles PyTorch sin cuantizar (`model.pt`, `optim.pt`, `train.pt`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (datos con licencias propias: DCLM-Baseline bajo CC-BY-4.0) |
| Formato de pesos | Checkpoint "unsharded" de OLMo: `model.pt` (pesos), `optim.pt` (estado del optimizador), `train.pt` (estados aleatorios de Python/NumPy), más `config.yaml` |

## Arquitectura y entrenamiento

Modelo base de 4B parámetros con arquitectura transformer entrenado con el stack de OLMo. El entrenamiento se realizó sobre el dataset DCLM-Baseline 1.0 (`mlfoundations/dclm-baseline-1.0`), con 32 GPU NVIDIA GB200 repartidas en 8 nodos, PyTorch 2.7.1, atención por product point escalado nativo de PyTorch y pérdida cross-entropy sin fusionar de OLMo (a diferencia de DataDecide, que usó kernels de flash-attention y pérdida fusionada). No se especifica el número de tokens de entrenamiento ni la composición del dataset, ni tampoco si hubo fases de SFT, RLHF o DPO: el modelo es explícitamente un base model.

La particularidad metodológica es que existen cinco ejecuciones con el mismo receta y distinta semilla; cada una se publica como una revisión del repositorio. En una comprobación del setup sobre la receta 150M de DataDecide, la pérdida media de validación final quedó 0,010 nats por debajo de la ejecución de Ai2 con la misma semilla, dentro del rango de 0,016 de las tres semillas propias de Ai2 aunque fuera de la banda de 0,0072 predefinida. La perplejidad sobre `wikitext_103` fue un 3,9 % inferior, por encima del límite del 3 % fijado. Cualquier comparación entre los modelos de 4B y los modelos menores de CASTOR cruza, por tanto, un cambio de hardware y software.

El checkpoint se entrega sin recortar: incluye el estado del optimizador y las configuraciones, y el autor indica que reanudar el entrenamiento requiere apuntar `load_path` al directorio descargado, ajustar rutas de datos y guardado y elevar `stop_at` y `max_duration` (el schedule coseno deriva su longitud de `max_duration`). No se ha probado la reanudación desde esta copia; `train.pt` conserva los estados aleatorios de solo uno de los 32 procesos originales.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base (sin plantilla de instrucciones).
- Investigación sobre preentrenamiento: comparación de ejecuciones idénticamente entrenadas con semillas distintas.
- Punto de partida para estudios de entrenamiento posterior (fine-tuning, alineamiento) sobre las cinco réplicas.
- No dispone de ajuste por instrucciones, tool calling ni capacidades de agentes.
- No se documentan capacidades de visión, audio, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Estudio de reproducibilidad en pretraining: ejecutar el mismo prompt contra las revisiones `s4`, `s5`, `s6`, `s6198` y `s6198-rep2` y medir la varianza de salida atribuible únicamente a la semilla, separando la aleatoriedad del preentrenamiento de efectos de arquitectura o datos.
- Investigación en seguridad y jailbreaks: usar las cinco réplicas como base para medir cómo la vulnerabilidad por prompt cambiaría con idéntico entrenamiento, el objeto central del paper CASTOR.
- Extensión de entrenamiento: los checkpoints incluyen `optim.pt`, `train.pt` y `config.yaml`, lo que permite reanudar el entrenamiento con OLMo y observar la evolución de cada réplica a partir del mismo punto.
- Análisis del efecto de cambios de hardware: dado que el autor documenta diferencias frente a las ejecuciones de DataDecide, este checkpoint sirve como caso de estudio de sensibilidad a kernels (flash-attention frente a SDPA, pérdida fusionada frente a no fusionada).
- Currículum de investigación: usar el checkpoint como baseline de 4B en estudios de escalado o de métodos de alineamiento, con la ventaja de contar con réplicas idénticas por semilla.
- Docencia de infraestructura de entrenamiento: ilustrar el formato de checkpoint de OLMo (pickles sin shardear, separación de pesos, optimizador y estados RNG) y las precauciones de carga con `torch.load`.
- No se recomienda para atención al cliente, generación de código en producción, RAG ni despliegue de cara al usuario: el propio autor califica el modelo como no apto para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos reportados son de la comprobación del setup sobre la receta 150M de DataDecide: pérdida media de validación final 0,010 nats inferior a la de Ai2 con la misma semilla, y perplejidad en `wikitext_103` un 3,9 % menor.

| Métrica (comprobación de setup, receta 150M DataDecide) | Resultado |
|---|---|
| Diferencia de pérdida de validación final frente a Ai2 (misma semilla) | -0,010 nats |
| Banda predefinida para aceptar el cambio | 0,0072 nats (excedida) |
| Rango de las tres semillas propias de Ai2 | 0,016 nats |
| Perplejidad en `wikitext_103` | 3,9 % inferior (límite fijado: 3 %) |

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma oficial; para un transformer de 4B en precisión completa se necesitaría del orden de 8 GB para pesos en fp16, más memoria para activaciones y contexto, valor no confirmado en la documentación.
- GPU recomendadas para entrenamiento: las usadas por el autor, 32 NVIDIA GB200 en 8 nodos.
- Entrenamiento y reanudación: al usar `torch.load` sobre `model.pt` + `optim.pt` + `train.pt`, la memoria requerida incluye pesos y estado del optimizador; no hay estimaciones publicadas.
- GPU de consumo: no se proporciona información específica sobre RTX 4090 u otras tarjetas consumer; al tratarse de un checkpoint no cuantizado en pickles de PyTorch, se recomienda usar la versión `transformers` (`cerulean-works/castor-base-dclm-baseline-4B`) para inferencia y conversión a GGUF si se necesita.
- Opciones de despliegue: para inferencia, el autor apunta al repo en `transformers`, sin detallar vLLM, llama.cpp o Ollama; para entrenamiento, OLMo con PyTorch 2.6 o posterior (requiere `TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1` para cargar `train.pt`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| castor-base-dclm-baseline-4B-olmo | ~4B | No disponible | OLMo unsharded (pickles PyTorch) | Apache 2.0 | Incluye estado del optimizador; 5 réplicas por semilla |
| cerulean-works/castor-base-dclm-baseline-4B | ~4B | No disponible | `transformers` | Apache 2.0 (según el repo original) | Mismos pesos para inferencia |
| DataDecide base models (Ai2) | No disponible en la información | No disponible | `transformers` / otro | Apache 2.0 (según la model card) | Referencia del autor en recipes de 150M; mismo dataset DCLM-Baseline |

No hay más comparaciones con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineamiento de seguridad: puede generar texto dañino, sesgado o falso. El autor lo declara no apto para despliegue.
- No hay datos sobre sesgos, contextos de uso dañino o comportamiento multilingüe (solo inglés).
- Las diferencias frente a DataDecide (pérdida y perplejidad) indican que el setup propio introduce desviaciones fuera de la banda predefinida, lo que complica comparaciones directas con otros modelos de la familia CASTOR entrenados en otro hardware/software.
- El checkpoint no incluye los estados aleatorios de los 32 procesos originales en `train.pt` (solo de uno), y la reanudación desde esta copia no ha sido probada.
- Las rutas en `config.yaml` se han relativizado respecto al clúster original; el orden de las rutas (del que depende el orden de los datos) se mantiene.
- Licencia del modelo: Apache 2.0; los datos base tienen licencias propias (DCLM-Baseline CC-BY-4.0; Dolma ODC-BY), lo que conviene verificar antes de derivados comerciales.
- Repositorio muy pesado (249,7 GB totales; ~50 GB por revisión).

## Enlaces

- [Hugging Face: cerulean-works/castor-base-dclm-baseline-4B-olmo](https://huggingface.co/cerulean-works/castor-base-dclm-baseline-4B-olmo)
- [Versión para inferencia en formato `transformers`: cerulean-works/castor-base-dclm-baseline-4B](https://huggingface.co/cerulean-works/castor-base-dclm-baseline-4B)
- [Paper arXiv:2610.34074](https://arxiv.org/abs/2610.34074)
- Dataset: `mlfoundations/dclm-baseline-1.0` (referenciado en la model card)
