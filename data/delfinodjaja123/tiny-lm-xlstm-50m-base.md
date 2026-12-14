# delfinodjaja123/Tiny-LM-xLSTM-50M-base

## Resumen

Tiny-LM-xLSTM-50M-base es un modelo de lenguaje de tipo base, con aproximadamente 52,1 millones de parámetros, desarrollado por el usuario delfinodjaja123 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un experimento de entrenamiento desde cero que emplea una arquitectura xLSTM (concretamente bloques mLSTM), una alternativa a los transformers tradicionales que sustituye la atención por mecanismos de memoria lineal con puertas. El modelo fue entrenado con unos mil millones de tokens del corpus SmolLM-Corpus sobre una única GPU de portátil (RTX 5050), lo que lo convierte en un ejemplo de modelo pequeño reproducible en hardware de consumo.

El modelo no está ajustado para instrucciones ni para diálogo: es un modelo base que continúa texto. Su ventana de contexto es de solo 512 tokens y su vocabulario personalizado es de 16.384 entradas. Está entrenado exclusivamente en inglés y no ha pasado por pruebas de seguridad.

Su relevancia es principalmente educativa y de investigación: permite estudiar el comportamiento de la arquitectura xLSTM a pequeña escala, comparar su rendimiento frente a un modelo hermano de 21M parámetros con idéntico pipeline de entrenamiento, y experimentar con inferencia en hardware muy limitado. No es adecuado para aplicaciones de producción que requieran fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xLSTM (bloques mLSTM), 10 bloques, 4 cabezas, dimensión de embedding 640 |
| Parametros totales | 52,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Vocabulario | 16.384 (+1), tokenizador personalizado |
| Datos de entrenamiento | 1B tokens de ecreeth/1b-smollm-corpus |
| Hardware de entrenamiento | RTX 5050 (portátil) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura xLSTM con diez bloques de tipo mLSTM, cuatro cabezas de atención y un tamaño de embedding de 640 dimensiones. La xLSTM es una familia de arquitecturas recurrentes con puertas que buscan capturar dependencias de largo alcance mediante memoria matricial, en contraste con la atención cuadrática de los transformers. El tokenizador es personalizado, con un vocabulario de 16.384 entradas más un token adicional.

El entrenamiento se realizó desde cero sobre aproximadamente mil millones de tokens del corpus ecreeth/1b-smollm-corpus, en una sola GPU RTX 5050 de portátil. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata, por tanto, de un modelo estrictamente base. Tampoco se detalla la composición exacta del dataset ni el número de pasos de entrenamiento. Una limitación técnica destacable es la ausencia de caché KV: cada token nuevo reprocesa todo el contexto, lo que penaliza la velocidad de generación.

## Capacidades

- Generación de texto por continuación de prompt, sin modo chat ni instrucciones.
- Razonamiento lingüístico básico a nivel de gramática y coherencia local (reflejado en BLiMP y tareas de sentido común).
- Capacidad limitada de respuesta a preguntas simples (BoolQ, SciQ) y de elección entre alternativas (ARC-Easy, PIQA).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingüismo: únicamente inglés.
- No incluye modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación sobre arquitecturas xLSTM: sirve como banco de pruebas a pequeña escala para estudiar cómo se comportan los bloques mLSTM frente a transformers de tamaño similar en tareas de modelado de lenguaje.
- Docencia y experimentación educativa: permite reproducir un pipeline completo de entrenamiento e inferencia en una GPU de portátil, ideal para cursos sobre fundamentos de modelos de lenguaje.
- Generación de texto de relleno y prototipado: útil para probar interfaces, pipelines de tokenización o sistemas de generación antes de integrar un modelo mayor.
- Evaluación comparativa de tokenizadores: al usar un tokenizador personalizado de 16.384 entradas, permite estudiar el impacto del vocabulario en el rendimiento de modelos pequeños.
- Pruebas de despliegue en hardware limitado: su reducido tamaño (0,2 GB) facilita validar flujos de carga con transformers y scripts de inferencia en entornos con recursos mínimos.
- Estudio de limitaciones y alucinación: su tendencia documentada a afirmar hechos falsos y a caer en bucles repetitivos lo hace útil como caso de estudio sobre fallos en modelos pequeños.
- Benchmarking de infraestructura: sirve para medir latencia y throughput de la arquitectura xLSTM sin caché KV en distintas configuraciones de hardware.

## Benchmarks y rendimiento

Resultados zero-shot con lm-eval y un wrapper personalizado. Ambos modelos usaron los mismos datos, tokenizador y configuración de entrenamiento.

| Tarea (accuracy, %) | 21M | 50M |
|---|---|---|
| BLiMP | 72,0 | 75,0 |
| HellaSwag | 27,5 | 27,7 |
| PIQA | 57,8 | 60,7 |
| ARC-Easy | 41,1 | 47,1 |
| WinoGrande | 50,2 | 50,8 |
| LAMBADA | 12,7 | 20,1 |
| BoolQ | 49,4 | 56,7 |
| SciQ | 67,0 | 73,4 |

| Otras métricas | 21M | 50M |
|---|---|---|
| HellaSwag acc_norm | 27,8 | 29,2 |
| PIQA acc_norm | 57,9 | 60,0 |
| ARC-Easy acc_norm | 38,0 | 41,7 |
| SciQ acc_norm | 58,2 | 62,7 |
| Perplejidad LAMBADA (menor es mejor) | 420,0 | 148,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión nativa (52,1 M de parámetros, repositorio de 0,2 GB); en fp16 rondaría los 0,1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna; el propio autor entrenó el modelo en una RTX 5050 de portátil, por lo que la inferencia cabe holgadamente en GPUs como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (versión 5, según la model card), con `trust_remote_code=True`; el repositorio incluye un script `inference.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras. La ausencia de caché KV implica que cada token generado reprocesa todo el contexto, por lo que la generación es lenta a medida que crece la secuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tiny-LM-xLSTM-50M-base | 52,1 M | 512 | Apache 2.0 | Arquitectura xLSTM, solo inglés, modelo base |
| Tiny-LM-xLSTM-21M-base | 21 M aprox. | 512 | Apache 2.0 | Modelo hermano del mismo autor, mismo pipeline; peor rendimiento en todos los benchmarks reportados |
| SmolLM-135M (referencia de la familia SmolLM) | 135 M | 2.048 | Apache 2.0 | Transformer, ajustado para instrucciones en variantes posteriores; datos no verificados en esta ficha |

La comparación con modelos de la familia SmolLM se ofrece solo como referencia de categoría (modelos pequeños en inglés); no se dispone de resultados de benchmarks de esos modelos en la información proporcionada, por lo que no se comparan cifras directamente.

## Limitaciones y advertencias

- Alucinación frecuente: el autor advierte que el modelo a menudo afirma cosas falsas; no debe usarse para datos factuales.
- Bucles repetitivos: puede entrar en repeticiones, especialmente con decodificación greedy.
- Rendimiento cercano al azar en HellaSwag y WinoGrande, y BoolQ por debajo de la línea base de responder siempre "sí".
- Solo inglés, sin ajuste por instrucciones y sin pruebas de seguridad.
- Sin caché KV: la generación es lenta porque cada token reprocesa el contexto completo.
- Ventana de contexto muy corta (512 tokens); `model.generate()` no limita el contexto, por lo que hay que controlar manualmente la longitud de prompt más tokens nuevos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ofrece garantías de calidad ni de seguridad para producción.
- Requiere `transformers` 5 y `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisarlo antes de usarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delfinodjaja123/Tiny-LM-xLSTM-50M-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ecreeth/1b-smollm-corpus
- Modelo hermano de 21M (referenciado en la model card): https://huggingface.co/delfinodjaja123/Tiny-LM-xLSTM-21M-base
