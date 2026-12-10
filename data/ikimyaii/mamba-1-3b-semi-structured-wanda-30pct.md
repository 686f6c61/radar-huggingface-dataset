# ikimyaii/Mamba-1.3B-semi-structured-Wanda-30pct

## Resumen

Mamba-1.3B-semi-structured-Wanda-30pct es una variante podada del modelo de lenguaje Mamba-1.3B-100B del proyecto FLA (Flash Linear Attention), publicada por el usuario ikimyaii. Se trata de un checkpoint experimental de investigación, no de un modelo entrenado desde cero: parte de los pesos del modelo base y les aplica una poda one-shot (sin reentrenamiento) del 30 % de dispersión semi-estructurada mediante el algoritmo Wanda, usando el código oficial de locuslab. El objetivo es servir como línea base para comparar otras técnicas de poda (los modelos EHWS del mismo autor) sobre arquitecturas de espacio de estados.

El resultado es un modelo de 1.334.740.992 parámetros que conserva la arquitectura Mamba original (SSM selectivo, no transformer) pero con las capas lineales internas de cada bloque dispersas fila a fila: cada fila elimina sus pesos con menor puntuación `|W| * sqrt(||X||)`, de modo que todas las filas tienen exactamente el mismo número de ceros y el trabajo por fila queda perfectamente balanceado. La poda afecta a `in_proj`, `x_proj` y `out_proj`; `dt_proj`, `conv1d`, `A_log`, `D`, los embeddings y `lm_head` permanecen densos.

La relevancia es acotada pero clara para quien investiga compresión de modelos SSM: demuestra que una poda del 30 % sin reentrenamiento degrada muy poco la perplejidad (de 10,03 a 10,40 en WikiText-2 y de 14,12 a 14,71 en C4) y que la precisión zero-shot media incluso mejora ligeramente (0,4350 a 0,4391). Es un artefacto de referencia, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo, no transformer) |
| Parametros totales | 1.334.740.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base se entrena con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible; pesos en bfloat16 (el autor advierte que Mamba desborda en fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mamba del checkpoint base fla-hub/mamba-1.3B-100B, un modelo de espacio de estados selectivo (selective state space model) de la familia Mamba, entrenado sobre 100.000 millones de tokens segun indica el nombre del modelo base. No es un transformer: no usa atencion, sino una recurrencia selectiva con parámetros dependientes de la entrada que permite procesar secuencias con coste lineal. El checkpoint publicado no ha sido reentrenado; es el resultado de aplicar poda one-shot sobre los pesos del modelo base.

El proceso de poda sigue el método Wanda con el código oficial (locuslab/wanda, commit 8e8fc87, rama unstructured, `use_variant=False`). La calibración usa 128 secuencias de C4 de 2.048 tokens con semilla 0. Los bloques se podan en orden y cada bloque se calibra sobre las salidas de los bloques ya podados anteriores, siguiendo el esquema de los drivers oficiales; el recorrido de capas es código nuevo del autor, mientras que la matemática de poda es la oficial. La poda se realizó en bfloat16 y tardó 2,8 minutos en una A100 de 40 GB. La dispersión medida sobre los pesos finales es de 0,2938, y se verificó en las 192 capas podadas que cada fila tiene el mismo número de no ceros.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Mamba-1.3B-100B.
- Razonamiento y respuesta a preguntas de opción múltiple evaluables con lm-evaluation-harness (ARC, BoolQ, HellaSwag, OpenBookQA, RTE, Winogrande).
- Modelado de lenguaje y cálculo de perplejidad en dominios como WikiText-2 y C4.
- Procesamiento de secuencias con coste lineal en la longitud, propio de la arquitectura SSM.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en compresión de modelos SSM: sirve como línea base para medir el impacto de distintas técnicas de poda (Wanda, SparseGPT, EHWS) sobre Mamba, comparando perplejidad y precisión zero-shot contra este checkpoint.
- Estudio de dispersión semi-estructurada: al tener todas las filas el mismo número de no ceros, es útil para prototipar kernels y formatos de sparse que exploten el balanceo por fila.
- Evaluación de robustez a la poda sin reentrenamiento: permite cuantificar cuánta calidad se pierde al eliminar el 30 % de los pesos lineales internos sin fine-tuning posterior.
- Reproducción de experimentos: el autor documenta el commit exacto del código Wanda, la semilla, el dataset de calibración y el hardware, lo que facilita replicar el pipeline.
- Benchmarking de inferencia con flash-linear-attention: requiere `import fla` y `AutoModelForCausalLM.from_pretrained(...)`, por lo que sirve para validar integraciones de la librería FLA con pesos dispersos.
- Docencia y divulgación: ejemplo didáctico de poda one-shot aplicada a una arquitectura no transformer, con métricas antes/después publicadas.

## Benchmarks y rendimiento

Perplejidad (protocolo de evaluación de ELSA, en bfloat16):

| Conjunto | Denso | Este modelo |
|---|---|---|
| WikiText-2 | 10,03 | 10,40 |
| C4 | 14,12 | 14,71 |

Precisión zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2329 | 0,2432 |
| arc_easy | 0,5644 | 0,5657 |
| boolq | 0,6040 | 0,6073 |
| hellaswag | 0,3898 | 0,3837 |
| openbookqa | 0,1980 | 0,2020 |
| rte | 0,5343 | 0,5451 |
| winogrande | 0,5217 | 0,5264 |
| Media | 0,4350 | 0,4391 |

## Requisitos de hardware

- El checkpoint pesa 2,7 GB en safetensors, lo que corresponde a 1.334.740.992 parámetros en bfloat16 (unos 2,67 GB solo de pesos).
- Inferencia en bfloat16: cabe en GPUs de consumo con al menos 4 GB de VRAM libre, aunque el uso real depende de la longitud de secuencia y del estado recurrente.
- El autor advierte que Mamba desborda en fp16; debe usarse bfloat16 o cuantización explícita.
- La poda se realizó en una A100 de 40 GB, pero la inferencia no requiere ese hardware.
- Despliegue: requiere la librería `flash-linear-attention` instalada (`import fla`) y carga mediante `AutoModelForCausalLM.from_pretrained(...)`. No se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dispersión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-1.3B Wanda 30 %) | 1,33 B | no disponible | 29,38 % semi-estructurada | no disponible | Hugging Face (0 descargas) |
| fla-hub/mamba-1.3B-100B (base denso) | 1,33 B | no disponible | 0 % | no disponible | Hugging Face |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de otros checkpoints podados comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- La poda es one-shot y sin reentrenamiento: aunque la degradación es pequeña en las métricas publicadas, puede ser mayor en tareas fuera de la distribución evaluada.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe verificarse en el modelo base fla-hub/mamba-1.3B-100B.
- No se documentan idiomas soportados; el modelo base se entrena presumiblemente en inglés (C4, WikiText-2), por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- El modelo desborda en fp16; usar bfloat16 o cuantización adecuada.
- Requiere la dependencia `flash-linear-attention`, lo que limita la portabilidad frente a transformers estándar.
- No se documentan capacidades de tool calling, agentes ni instrucciones; es un modelo base, no ajustado por instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-1.3B-semi-structured-Wanda-30pct
- Modelo base: https://huggingface.co/fla-hub/mamba-1.3B-100B
- Código oficial de Wanda: locuslab/wanda, commit 8e8fc87 (no se proporciona URL directa en la información disponible)
