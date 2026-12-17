# cimo001/jhu-clsp

## Resumen

`cimo001/jhu-clsp` es una exportación en formato ONNX del modelo multimodal de lenguaje mmBERT-small, desarrollado originalmente por el grupo JHU-CLSP (Johns Hopkins University Center for Language and Speech Processing). Se distribuye como un modelo de tipo `fill-mask` orientado a predicción de palabras enmascaradas (masked language modeling) y está pensado para ejecutarse con `onnxruntime` en CPU o GPU sin necesidad de infraestructura de entrenamiento.

El repositorio incluye una variante optimizada del grafo (`model_mask.onnx`) que incorpora una entrada adicional `mask_index`, de modo que la proyección al vocabulario se calcula únicamente sobre la posición enmascarada. Esto reduce la salida de `[batch, length, 256000]` a `[batch, 256000]` y, según el autor, acelera la inferencia aproximadamente 4 veces sin alterar los valores. El modelo está etiquetado como multilingüe y se publica bajo licencia MIT, con un tamaño de repositorio de 1,1 GB en precisión FP32.

Su relevancia radica en que ofrece una vía sencilla y reproducible para desplegar un modelo de enmascarado multilingüe con vocabulario de 256.000 tokens en entornos con recursos limitados, mediante ONNX Runtime y un pipeline de tokenización e inferencia ya incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like) para masked language modeling; no se detalla en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (única precisión publicada en el repositorio) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; el ejemplo muestra inglés, italiano y japonés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_mask.onnx` + `model_mask.onnx_data`) y tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es mmBERT-small, un encoder de tipo transformer con pipeline `fill-mask` y un vocabulario de 256.000 tokens. El repositorio no documenta el número de capas, dimensiones ocultas, número de cabezas de atención ni el presupuesto de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineamiento), por lo que estos datos deben considerarse no disponibles.

La innovación técnica destacable de esta exportación es el grafo `model_mask.onnx`, que añade la entrada `mask_index` de forma `[batch, 1]` y restringe la proyección al vocabulario exclusivamente a la posición enmascarada. Las entradas del modelo son `input_ids`, `attention_mask` y `mask_index`, todas en `int64`. Se permite una única posición enmascarada por fila del batch; para puntuar varias posiciones del mismo texto hay que duplicar la fila. La salida son logits en bruto sobre los que se aplica softmax. El tokenizador añade `<bos>` y `<eos>`, el padding usa `<pad>` (id 0) con `attention_mask` a 0, y el token de máscara tiene id 4. Se recomienda normalizar la entrada con NFKC para obtener puntuaciones multilingües consistentes.

## Capacidades

- Predicción de palabras enmascaradas (masked language modeling) en textos multilingües.
- Puntuación de candidatos mediante softmax sobre los logits de la posición enmascarada.
- Procesamiento por lotes (`batch`) con padding dinámico hasta la secuencia más larga.
- Ejecución en CPU y GPU mediante `onnxruntime` / `onnxruntime-gpu`.
- Soporte multilingüe con vocabulario de 256.000 tokens (el ejemplo cubre inglés, italiano y japonés).
- Pipeline de tokenización con `tokenizers` y ejemplos de uso completos en `src/helper.py` y `src/example.py`.
- No se documentan capacidades de generación autoregresiva, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Corrección ortográfica y de palabras faltantes: dado un texto con un hueco marcado con `<mask>`, el modelo devuelve una distribución sobre el vocabulario que permite elegir la palabra más probable y ofrecer alternativas ordenadas por probabilidad.
- Autocompletado de consultas en buscadores: se enmascara el término final de una consulta y se usan las predicciones top-k como sugerencias, aprovechando el vocabulario multilingüe de 256.000 tokens.
- Puntuación de candidatos en sistemas de recuperación: para una frase con un hueco y una lista de términos candidatos, se compara la probabilidad asignada a cada uno y se reordena la lista.
- Detección de errores gramaticales o de colocaciones: se enmascara cada token de una frase y se mide la probabilidad del token original; los valores anómalamente bajos señalan posibles errores.
- Etiquetado débil y aumento de datos: generar sustituciones plausibles para tokens enmascarados permite crear variantes de frases para entrenar clasificadores con menos datos etiquetados.
- Servicio de inferencia ligero en producción: al estar exportado a ONNX con el grafo `model_mask.onnx`, puede desplegarse con `onnxruntime` en contenedores sin GPU y con latencia reducida gracias a la proyección restringida a una sola posición.
- Análisis multilingüe comparado: el mismo pipeline permite evaluar la probabilidad de una palabra en inglés, italiano o japonés aplicando normalización NFKC, útil para estudios de cobertura léxica entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento explícito es la afirmación del autor de que el grafo `model_mask.onnx` es aproximadamente 4 veces más rápido que la variante que proyecta sobre todas las posiciones, sin cifras absolutas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,1 GB en FP32, por lo que la inferencia en GPU requiere al menos ese orden de magnitud de memoria más el overhead de ONNX Runtime.
- GPU recomendadas: no se especifican; cualquier GPU compatible con `onnxruntime-gpu` (CUDA) es apta, incluidas RTX 4090, A100 o H100, aunque el tamaño del modelo no exige GPU de gama alta.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM, dado el tamaño del repositorio en FP32.
- Opciones de despliegue: `onnxruntime` (CPU) y `onnxruntime-gpu` (GPU); el repositorio incluye `src/helper.py` para configurar proveedor de ejecución, hilos y opciones de memoria.
- Latencia y throughput estimados: no disponibles; solo se indica la mejora relativa de ~4x del grafo con `mask_index`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| cimo001/jhu-clsp (mmBERT-small ONNX) | no disponible | no disponible | fill-mask multilingüe | MIT | ONNX |
| Modelos BERT multilingües tipo mBERT | no disponible en esta ficha | no disponible | fill-mask multilingüe | según variante | safetensors / ONNX |
| XLM-RoBERTa (variantes) | no disponible en esta ficha | no disponible | fill-mask multilingüe | MIT (según variante) | safetensors / ONNX |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas; los parámetros, contexto y rendimiento de los modelos comparables no están documentados en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo multilingüe entrenado sobre corpus web, es esperable un sesgo hacia idiomas con mayor presencia en los datos, pero no se aportan evidencias.
- Riesgo de alucinación: limitado al ámbito de fill-mask; el modelo no genera texto libre, pero puede asignar probabilidad alta a palabras incorrectas en contextos ambiguos.
- Limitaciones de contexto: la longitud máxima de secuencia no está documentada; el ejemplo solo muestra frases cortas.
- Restricción operativa: solo admite una posición enmascarada por fila del batch; para puntuar varias posiciones hay que duplicar la fila, lo que incrementa el coste de cómputo.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; conviene conservar el aviso de copyright.
- Caveat de producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad; se recomienda evaluar el modelo en el dominio objetivo antes de desplegarlo.
- El nombre del modelo base (`jhu-clsp`) es genérico y no identifica una versión concreta de mmBERT-small, lo que dificulta rastrear la procedencia exacta de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/cimo001/jhu-clsp
- Repositorio del modelo base (referencia): no disponible en la información proporcionada
- Paper de mmBERT: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
