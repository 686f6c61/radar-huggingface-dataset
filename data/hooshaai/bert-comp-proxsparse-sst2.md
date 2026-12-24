# Hooshaai/bert-comp-proxsparse-sst2

## Resumen

`Hooshaai/bert-comp-proxsparse-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido comprimiendo y afinando `google-bert/bert-base-uncased` sobre la tarea GLUE SST-2. Lo publica el usuario Hooshaai dentro del zoo de modelos comprimidos de la librería NeuralOps (proyecto NeuralOps, repositorio `tahamajs/NeuralOps`), y utiliza el motor de poda `ProxSparsePruner` (clave de registro `proxsparse`), que aplica esparcimiento por gradiente proximal con restricción estructurada, 2:4 o por percentil, con opción de recuperación mediante LoRA.

El modelo conserva los 109 483 778 parámetros del BERT-Base original: el ratio de compresión físico es 1,00x y la reducción de parámetros es del 0,0 %, por lo que en la práctica se trata de un checkpoint de 208,9 MB con la misma huella que el profesor. La accuracy declarada en la partición de validación de GLUE SST-2 (872 muestras) es del 82,34 %, frente al 91,63 % de la línea base del profesor, lo que supone una diferencia de paridad de -9,29 puntos porcentuales. Es relevante como ejemplo reproducible de un pipeline de compresión con evaluación multi-rango (k = 256, 128, 64 y 32) y telemetría serializada, más que por su rendimiento absoluto.

El pipeline es `text-classification`, el idioma soportado es únicamente inglés y la licencia es MIT. El repositorio tiene 48 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta 768), cabeza de clasificación de secuencias con 2 etiquetas |
| Parametros totales | 109 483 778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-Base admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el repositorio empaqueta pesos en `pytorch_model.bin` sin indicar cuantización |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`pytorch_model.bin`); sin safetensors ni GGUF en el repositorio |
| Libreria | neuralops |
| Modelo base | google-bert/bert-base-uncased |
| Metodo de compresion | ProxSparsePruner (`proxsparse`), rango de showcase k = 32 |
| Ratio de compresion fisico | 1,00x (reducción de parámetros del 0,0 %) |
| LoRA healing aplicado | No (`LoRA Recovery Applied: False`) |
| Tamano del repositorio | 0,2 GB (checkpoint de 208,9 MB) |
| Pipeline | text-classification |
| Dataset de evaluacion | nyu-mll/glue, configuración `sst2`, split `validation` (872 muestras) |
| Fecha de creacion / actualizacion | 2026-11-10 / 2026-12-19 |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder BERT-Base estándar (`google-bert/bert-base-uncased`): 12 capas, dimensión oculta 768, 109 483 778 parámetros, con una cabeza de clasificación de secuencias de dos clases (negativo / positivo) para SST-2. Sobre ese modelo base se aplica `ProxSparsePruner`, un podador de gradiente proximal que admite restricciones de esparcimiento estructuradas, 2:4 o por percentil, y que opcionalmente incorpora ajuste fino con LoRA y un mecanismo de fallback seguro. En este checkpoint concreto el rango seleccionado por el criterio de Pareto es k = 32, pero el resultado físico es un ratio de compresión de 1,00x y una reducción de parámetros del 0,0 %, es decir, no se elimina ninguna porción de la red.

La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras), con los rangos k = 256, 128, 64 y 32. La política del pipeline indica que, cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos porcentuales junto con una reducción superior a 1,10x, se aplica una curación LoRA dirigida (r = 8, 50 pasos, lr = 2e-4, presupuesto de 45 s). En esta ejecución no se activó la curación y los cuatro rangos producen exactamente la misma accuracy (82,34 %) y el mismo recuento de parámetros. El repositorio incluye `compression_summary.json` con la telemetría legible por máquina de todos los rangos evaluados, así como los recursos estándar del tokenizador `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de sentimiento binaria en inglés (negativo / positivo) sobre texto de una frase o párrafo, con la interfaz `BertForSequenceClassification` y `num_labels=2`.
- Generación de logits y predicción por `argmax`, integrable en pipelines de `transformers` y en el cargador propio de NeuralOps (`load_surgeried_model`).
- Reconstrucción reproducible de la topología comprimida mediante `compress_model(model, {"compressors": [{"method": "proxsparse", "rank": 32}]})` y posterior carga del state dict con `strict=False`.
- Telemetría de compresión exportable y legible por máquina (`compression_summary.json`) para comparar rangos k = 256, 128, 64 y 32.
- No soporta generación de texto, razonamiento de múltiples pasos, tool calling, function calling, agentes, visión, audio ni modo thinking: es exclusivamente un cabezal de clasificación.
- Multilingüe: no; el modelo está etiquetado únicamente para inglés y el tokenizador es el `bert-base-uncased` en inglés.

## Casos de uso

- Análisis de opiniones en productos o reseñas en inglés: se tokeniza el texto y se obtiene la etiqueta binaria con `argmax` sobre los logits; el modelo está ajustado específicamente sobre SST-2, de modo que su dominio de uso más directo son frases cortas de opinión.
- Moderación de contenido sensible a la polaridad: como filtro previo de los comentarios con carga emocional negativa antes de un modelo de moderación más grande, siempre que el texto esté en inglés.
- Enrutado y triaje de tickets de soporte en inglés: clasificar el ticket como positivo o negativo para priorizar la cola de atención; la salida de dos etiquetas es trivial de mapear a una categoría de prioridad.
- Investigación en compresión de modelos: sirve como punto de partida de una línea base de poda `proxsparse` para comparar el efecto de los rangos k = 256, 128, 64 y 32 sobre un BERT-Base, usando `compression_summary.json` como registro de resultados.
- Banco de pruebas de pipelines de despliegue: su tamaño (208,9 MB) y su arquitectura BERT-Base estándar permiten validar integraciones con `transformers`, el cargador de NeuralOps y formatos de serialización antes de pasar a modelos mayores.
- Etiquetado masivo de corpus en inglés para construir conjuntos de entrenamiento delimitados: aplicar el modelo a grandes volúmenes de texto para preanotar polaridad y luego revisar manualmente las predicciones de confianza baja.
- Evaluación de degradación por compresión en aduanas de modelos internas: integrar el checkpoint en un pipeline de CI que compruebe que la accuracy declarada (82,34 %) coincide con la reproducción local antes de publicar un modelo comprimido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index`: GLUE SST-2, split de validación (872 muestras), accuracy de 82,34 %. La métrica está marcada como no verificada (`verified: false`).

| Rango k | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109 483 778 (-0,0 %) | 82,34 % | 82,34 % | -9,29 % |
| 128 | 1,00x | 109 483 778 (-0,0 %) | 82,34 % | 82,34 % | -9,29 % |
| 64 | 1,00x | 109 483 778 (-0,0 %) | 82,34 % | 82,34 % | -9,29 % |
| 32 (checkpoint empaquetado) | 1,00x | 109 483 778 (-0,0 %) | 82,34 % | 82,34 % | -9,29 % |

La línea base del profesor es 91,63 % en GLUE SST-2. El delta de paridad es -9,29 puntos porcentuales en todos los rangos. La evaluación se midió físicamente en una NVIDIA GeForce RTX 3090 de 24 GB. No se publican en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks al margen de GLUE SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: aproximadamente 0,44 GB solo de pesos (109 483 778 parámetros en fp32) más las activaciones, que para secuencias cortas de clasificación son pequeñas; el checkpoint empaquetado ocupa 208,9 MB en el repositorio.
- GPU recomendadas: una NVIDIA GeForce RTX 3090 (24 GB) es la que documenta el autor para la evaluación, pero el modelo cabe holgadamente en cualquier GPU con 2 GB o más; no se publican pruebas en A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090, entre otras), siempre que la carga se haga en fp32 o fp16.
- Opciones de despliegue: carga directa con `transformers` (`AutoTokenizer` + `BertForSequenceClassification`) y reconstrucción previa con `neuralops.core.compression_pipeline.compress_model`; el cargador `neuralops.hub.load_surgeried_model` también está documentado. No hay formato GGUF ni safetensors en el repositorio, por lo que el uso con llama.cpp, Ollama o TGI requeriría conversión previa no documentada.
- Latencia y throughput: no disponibles en la información proporcionada; solo se menciona un presupuesto de curación LoRA de 45 s para el pipeline de evaluación, no una medición de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SST-2 | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Hooshaai/bert-comp-proxsparse-sst2 | 109 483 778 | No disponible (base de hasta 512 tokens) | 82,34 % (validación) | MIT | Hugging Face, 48 descargas, requiere la librería `neuralops` para reconstruir la topología |
| google-bert/bert-base-uncased (modelo base) | 109 483 778 | 512 tokens | Línea base del profesor citada en la ficha: 91,63 % | Apache 2.0 | Hugging Face |
| Checkpoints BERT-Base estándar ajustados en GLUE SST-2 (familia de la tarea) | 109 483 778 | 512 tokens | Habitualmente por encima del 91 % en validación | Apache 2.0 (modelo base) | Hugging Face |
| Otros métodos del Compressor Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT | Repositorio NeuralOps |

Comparativa cualitativa: frente al BERT-Base original y a los ajustes estándar de SST-2, este checkpoint presenta la misma arquitectura y el mismo número de parámetros, pero una accuracy 9,29 puntos inferior, sin reducción de tamaño asociada en esta configuración. La ventaja declarada es la reproducibilidad del pipeline de compresión y la telemetría de rangos k evaluados, no una mejora de eficiencia.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base `bert-base-uncased` y del corpus de inglés web con el que se entrenó; no se documenta ningún análisis de sesgo ni de subgrupos.
- Riesgo de alucinación: no aplica en sentido estricto porque el modelo no genera texto, pero sí hay riesgo de predicciones incorrectas y de sobreconfianza en dominios alejados de SST-2 (frases de opinión cortas en inglés).
- Limitaciones de idioma y contexto: solo inglés; no se especifica la longitud máxima de entrada en la ficha, aunque el backbone BERT-Base está limitado a 512 tokens.
- Calidad del rendimiento: la accuracy declarada de 82,34 % es 9,29 puntos inferior a la línea base citada del profesor (91,63 %) y la métrica figura como no verificada en el `model-index`; no hay ningún rango k que mejore el resultado.
- Compresión efectiva nula: el ratio físico es 1,00x y la reducción de parámetros 0,0 %, de modo que el modelo no aporta ahorro de memoria ni de cómputo respecto al BERT-Base original.
- Carga no estándar: el checkpoint empaquetado es un `pytorch_model.bin` con la topología de `proxsparse` en k = 32 y debe reconstruirse con `compress_model` antes de cargar el state dict con `strict=False`; sin ese paso la carga directa con `transformers` no reproduce el modelo descrito.
- Restricciones de licencia: MIT, permisiva para uso comercial, siempre que se conserve el aviso de copyright; la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) debe seguir cumpliéndose por separado.
- Caveat de producción: no hay datos de latencia, throughput, calibración ni pruebas de estrés; el uso en producción exigiría una evaluación propia en el dominio objetivo. El modelo tiene 48 descargas y 0 likes, por lo que no cuenta con validación de la comunidad. Conviene revisar también que la referencia del README (`tahamajs/bert-comp-proxsparse-sst2`) no coincide con el ID real del repositorio (`Hooshaai/bert-comp-proxsparse-sst2`) al seguirlo en código.

## Enlaces

- [Modelo en Hugging Face: Hooshaai/bert-comp-proxsparse-sst2](https://huggingface.co/Hooshaai/bert-comp-proxsparse-sst2)
- [Modelo base: google-bert/bert-base-uncased](https://huggingface.co/google-bert/bert-base-uncased)
- [Repositorio NeuralOps](https://github.com/tahamajs/NeuralOps)
- [Implementacion de ProxSparsePruner](https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/proxsparse.py)
- [Licencia MIT del proyecto NeuralOps](https://github.com/tahamajs/NeuralOps/blob/main/LICENSE)
- [Dataset: nyu-mll/glue](https://huggingface.co/datasets/nyu-mll/glue)
