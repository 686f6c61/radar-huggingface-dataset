# Lidor-Mashiach/NLI-DkNN-Qwen3-8B-Base-SNLI

## Resumen

NLI-DkNN-Qwen3-8B-Base-SNLI es un modelo de clasificacion de texto para inferencia de lenguaje natural (NLI) en tres clases (entailment, neutral, contradiction), obtenido mediante fine-tuning de Qwen/Qwen3-8B-Base sobre el corpus SNLI. Lo desarrolla Lidor-Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*, que analiza donde falla internamente un modelo cuando una parafrasis que preserva el significado invierte su prediccion.

El modelo tiene 7.568.417.792 parametros almacenados en bfloat16 (repo de 15,1 GB) y se distribuye en formato safetensors para transformers con la cabeza de clasificacion de secuencias. Es una de las 21 celdas modelo-corpus del estudio (correspondiente a la semilla 2134331396, la ultima de cinco), publicada para permitir la reproduccion y extension de las mediciones del paper.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de investigacion para estudiar robustez e interpretabilidad en NLI. El autor indica explicitamente que no esta validado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-8B-Base) con cabeza de clasificacion de secuencias (AutoModelForSequenceClassification) |
| Parametros totales | 7.568.417.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_seq_len de entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | en (solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base (descrito en Yang et al., 2025), un transformer decoder de 8.000 millones de parametros, al que se anade una cabeza de clasificacion de tres clases. El entrenamiento se realizo con transformers 5.14.1 usando atencion SDPA, precision bfloat16 (amp bf16), optimizador Adafactor y una longitud maxima de secuencia de 256 tokens. Los hiperparametros provienen de una busqueda Optuna que maximizaba la exactitud de validacion sobre un proxy muestreado de los splits de entrenamiento y validacion; la ejecucion final uso el split de entrenamiento completo: 2 epocas, batch size 4, acumulacion de gradientes de 4, learning rate 8,85e-06, weight decay 0,01, warmup ratio 0,03889, label smoothing 0,1, adam_beta2 0,999, adam_epsilon 1e-08 y max_grad_norm 1.

Un detalle tecnico relevante: al ser un decoder sin plantilla de pares, el estudio introdujo premisa e hipotesis separadas por un salto de linea, sin tokens especiales. El dataset de entrenamiento es stanfordnlp/snli (licencia CC BY-SA 4.0) y las etiquetas son 0 entailment, 1 neutral y 2 contradiction. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto en tres clases para NLI: entailment, neutral y contradiction.
- Lectura de pares premisa-hipotesis concatenados con un salto de linea, sin tokens especiales ni plantilla de pares.
- Inferencia por lotes con padding a la derecha (tokenizer.padding_side = "right") y token de pad configurado.
- Uso como objeto de analisis de interpretabilidad: el estudio emplea Deep k-Nearest Neighbors para localizar la inconsistencia semantica interna cuando una parafrasis fiel al significado invierte la etiqueta.
- Capacidad de evaluacion de robustez ante parafrasis (paraphrase-robustness), segun las etiquetas del repositorio.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes, modo de razonamiento ni multilingueismo.

## Casos de uso

- Investigacion en robustez de NLI: reproducir las mediciones del estudio sobre SNLI y analizar la sensibilidad del modelo a parafrasis que preservan el significado, usando la semilla 2134331396 como una de las cinco ejecuciones.
- Analisis de interpretabilidad con Deep k-Nearest Neighbors: inspeccionar las representaciones internas del modelo para localizar en que capa o componente aparece la inconsistencia semantica cuando la prediccion se invierte.
- Linea base en experimentos de clasificacion de pares de frases: servir como referencia de un modelo de 8B afinado en SNLI frente a encoders mas pequenos en estudios comparativos.
- Evaluacion de artefactos de anotacion en SNLI: medir cuanto de la exactitud reportada (93,06% en test) puede atribuirse a sesgos del corpus en lugar de a comprension robusta.
- Extension del estudio a otros corpus o arquitecturas: reutilizar la receta de fine-tuning (Optuna, Adafactor, bf16, max_seq_len 256) como punto de partida reproducible.
- Docencia y formacion en NLP: ilustrar el flujo completo de un modelo de clasificacion de secuencias con transformers y las limitaciones de las metricas de exactitud en NLI.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub):

| Split | Fuente | Ejemplos | Accuracy |
|---|---|---:|---:|
| Validation | conjunto de desarrollo | 9.842 | 93,50% |
| Test | conjunto de test | 9.824 | 93,06% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,1 GB solo para pesos (7.568.417.792 parametros x 2 bytes), mas overhead de activaciones y del tokenizador; en la practica se recomienda reservar entre 16 y 18 GB para secuencias de hasta 256 tokens.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para inferencia comoda; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar los pesos en bf16 con margen limitado.
- En consumer GPU: cabe en RTX 4090 y RTX 3090 en bf16; en tarjetas de 12-16 GB seria necesario cuantizar, aunque no se documentan cuantizaciones publicadas para este modelo.
- Opciones de despliegue: transformers (AutoTokenizer y AutoModelForSequenceClassification), text-embeddings-inference (etiqueta text-embeddings-inference en el Hub) y endpoints compatibles (etiqueta endpoints_compatible). No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SNLI test accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-Qwen3-8B-Base-SNLI | 7.568.417.792 | 256 tokens (entrenamiento) | 93,06% | apache-2.0 | Hugging Face (Lidor-Mashiach) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, encoders NLI de menor tamano o el propio Qwen3-8B-Base sin afinar) para construir una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo lee ingles y se entreno unicamente con SNLI; no hay validacion en otros dominios ni idiomas.
- Los corpus NLI contienen artefactos de anotacion: una exactitud alta en SNLI no demuestra comprension robusta, que es precisamente lo que el estudio mide.
- Este artefacto corresponde a una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas, por lo que no debe extrapolarse el comportamiento de esta ejecucion al metodo completo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir etiquetas erróneas ante pares fuera de la distribucion de SNLI o ante parafrasis que preservan el significado.
- No esta validado para uso en produccion, segun el propio autor.
- Restricciones de licencia: los pesos son Apache 2.0, pero el corpus de entrenamiento SNLI es CC BY-SA 4.0, lo que puede condicionar la redistribucion de derivados en determinados contextos.
- El modelo base Qwen3-8B-Base es un decoder sin plantilla de pares; usar una plantilla distinta a "premisa + salto de linea + hipotesis" puede degradar el rendimiento.
- En inferencia por lotes es obligatorio configurar padding a la derecha y un token de pad, de lo contrario los resultados pueden ser incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-Qwen3-8B-Base-SNLI
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Repositorio de codigo, metodo y resultados: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Coleccion de todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper: *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (conferencia o revista y enlace de publicacion: pendientes de actualizar)
