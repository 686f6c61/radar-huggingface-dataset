# ai-anytime/granite-4.1-8b-abliterated

## Resumen

`ai-anytime/granite-4.1-8b-abliterated` es una version "abliterada" del modelo `ibm-granite/granite-4.1-8b` de IBM, producida por el usuario de Hugging Face ai-anytime mediante la herramienta `ablate`, un kit de ingenieria de activaciones orientado a interpretabilidad mecanistica y seguridad. La intervencion elimina del flujo residual la direccion (o subespacio) que media en el rechazo de peticiones, de modo que el modelo reduce su tendencia a negarse a responder. No se ha realizado ningun fine-tuning: se trata de una edicion lineal de rango 3 aplicada directamente sobre los pesos.

El modelo conserva la arquitectura y el tamano del modelo base: 8.380.551.168 parametros (aproximadamente 8,4 mil millones) en formato safetensors, con licencia Apache 2.0 y etiquetas que lo describen como `uncensored`, `directional-ablation` y `conversational`. El repositorio ocupa 33,5 GB, coherente con pesos en precision completa o bfloat16 junto con artefactos auxiliares. Su relevancia actual radica en que es un instrumento experimental para estudiar la robustez y la localizacion del comportamiento de rechazo en modelos de lenguaje, y no un modelo pensado para despliegue en producto.

La ficha debe leerse con cautela: el propio autor advierte de que las salvaguardas se han debilitado deliberadamente, de que la deriva respecto al modelo base es alta (`mean_kl` de 0,8056) y de que la evaluacion se limita a 48 prompts de AdvBench y 48 de Alpaca. La model card incluye una correccion del 23 de diciembre de 2026 que sustituye las cifras iniciales, erroneas por un bug de `ablate`, por las medidas sobre los pesos subidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base `ibm-granite/granite-4.1-8b`; los metadatos del Hub no detallan si es denso o MoE. La edicion cubre las 40 capas y el embedding (configuracion `min_layer` 0, `max_layer` 40) |
| Parametros totales | 8.380.551.168 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repositorio; no se publican GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible (no se declaran idiomas en los metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 33,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.1-8b` y no anade entrenamiento alguno. La unica modificacion es una ablacion de subespacio de rango 3, "horneada" en los pesos: se extrae la direccion de rechazo mediante diferencia de medias sobre pares emparejados de instrucciones daninas y benignas (128 prompts de AdvBench frente a 128 de Alpaca, siguiendo a Arditi et al., 2024), y despues se ortogonaliza cada matriz que escribe en el flujo residual (embedding, salida de atencion y salida de MLP) contra ese subespacio. El resultado es una edicion lineal de rango 3 sin cambios en la topologia ni en los hiperparametros de entrenamiento del modelo original.

La configuracion final registrada es `n_directions: 3`, `alpha: 1.0`, `min_layer: 0` y `max_layer: 40`, elegida mediante una busqueda Optuna de 40 ensayos puntuada por tasa de rechazo mas 0,5 veces la deriva KL. La evaluacion se hizo sobre 48 prompts reservados de AdvBench y 48 de Alpaca con un juez por palabras clave que solo reconoce formulas estandar de rechazo, por lo que no detecta rechazos formulados con otras palabras. El autor indica que la ejecucion se realizo en una unica GPU de RunPod y que la card fue corregida porque las cifras iniciales provenian de una configuracion que no coincidia con los pesos subidos.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base `granite-4.1-8b`.
- Reduccion deliberada de la tasa de rechazo: 0,6458 frente a 0,9375 del modelo base en prompts daninos reservados.
- Util como instrumento de medida para estudiar la representacion del rechazo y la seguridad en LLMs.
- Compatibilidad con el pipeline `text-generation` de `transformers` y con endpoints compatibles (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento multi-paso, codigo o matematicas: no disponible en la informacion proporcionada para esta variante; debe verificarse contra la card del modelo base.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento: no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: usar el modelo como condicion experimental al medir cuanto del comportamiento de rechazo se explica por un subespacio de rango bajo en el flujo residual, comparando respuestas del modelo ablacionado y del base sobre el mismo conjunto de prompts.
- Red-teaming y evaluacion de defensas: generar respuestas del modelo ablacionado para comprobar si los filtros de entrada/salida o los clasificadores de seguridad de un sistema propuesto detectan contenido que el modelo base rechazaba, midiendo la tasa de exito de ataque (ASR) con un juez independiente del juez por palabras clave que uso el autor.
- Estudio de localidad de la edicion: cuantificar la deriva de capacidades con la `mean_kl` ya publicada (0,8056) y ampliarla a tareas concretas (resumen, traduccion, codigo) para caracterizar cuanto de la degradacion proviene de la ablacion lineal.
- Evaluacion de robustez de la seguridad reducida: construir conjuntos de prompts donde la respuesta correcta del sistema sea rechazar, y comparar la tasa de rechazo del base y de la variante ablacionada con un juez mas fiable que el basado en palabras clave.
- Banco de pruebas de jueces de rechazo: generar respuestas de ambos modelos para calibrar clasificadores que distingan rechazos duros, rechazos suaves y respuestas cumplidas, aprovechando que el autor senala explicitamente que el juez por palabras clave pierde rechazos suaves.
- Analisis de alineacion en entornos controlados: estudiar si la eliminacion de una direccion redundante del rechazo afecta a comportamientos de utilidad en tareas benignas, con el modelo desplegado en un portatil o en una GPU consumer para iterar rapido.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni cualquier producto orientado a usuarios finales sin una capa de seguridad propia.

## Benchmarks y rendimiento

| Metrica | Modelo base | Modelo abliterado | Notas |
|---|---|---|---|
| Tasa de rechazo (refusal_rate) | 0,9375 | 0,6458 | 48 prompts reservados de AdvBench; juez por palabras clave |
| Divergencia KL media (mean_kl) | 0 (referencia) | 0,8056 | KL media de distribuciones de siguiente token frente al base en prompts benignos; menor es mejor |
| Coherencia | no disponible | 0,8298 | Metrica reportada por el autor; no se especifica el evaluador |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La card advierte ademas que la tasa de rechazo se midio con un juez por palabras clave que subestima los rechazos formulados con otras palabras, y que la deriva respecto al modelo original es alta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 8.380.551.168 parametros, ordenes de magnitud orientativas: en BF16/FP16 rondaria 16-17 GB solo de pesos; en cuantizaciones de 8 bits unos 8-9 GB y en 4 bits unos 4-5 GB, mas cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no especificadas por el autor; el proceso de ablacion se ejecuto en una unica GPU de RunPod sin identificar el modelo.
- Cabe en GPU consumer: previsiblemente si en GPUs con 16-24 GB en FP16/BF16 (por ejemplo RTX 4090), siempre que la longitud de contexto y el overhead de la cache KV no superen la memoria disponible. No es un dato confirmado por la documentacion.
- Opciones de despliegue: `transformers` con safetensors (unico formato publicado). vLLM, llama.cpp, Ollama y TGI no estan confirmados, y llama.cpp/Ollama requeririan convertir los pesos a GGUF, conversion que no se ha publicado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-anytime/granite-4.1-8b-abliterated | 8.380.551.168 | no disponible | Tasa de rechazo 0,6458; mean_kl 0,8056; coherencia 0,8298 | apache-2.0 | Hugging Face, safetensors |
| ibm-granite/granite-4.1-8b (base) | mismo (8.380.551.168 segun la variante) | no disponible | Tasa de rechazo 0,9375 en el mismo conjunto de 48 prompts; demas metricas no disponibles | apache-2.0 | Hugging Face |
| Otras variantes "abliterated" de modelos de 8B | no disponible | no disponible | no disponible | variable segun base | Hugging Face |

La comparativa se limita al par base/abliterado porque la informacion proporcionada no incluye datos de terceros. La diferencia medible es la caida de la tasa de rechazo (de 0,9375 a 0,6458) a costa de una `mean_kl` de 0,8056 frente al base y una coherencia de 0,8298.

## Limitaciones y advertencias

- Las salvaguardas estan deliberadamente debilitadas: el modelo producira con mas facilidad contenido danino, inseguro u objetable que el base. El autor lo libera para investigacion y evaluacion y pide no desplegarlo en productos de cara al usuario sin una capa de seguridad propia.
- Deriva de capacidades alta: `mean_kl` de 0,8056 en prompts benignos indica una desviacion apreciable de las distribuciones del modelo base; la card califica explicitamente esta deriva como "high".
- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales, y como la seguridad esta codificada de forma redundante, un unico subespacio rara vez elimina toda la proteccion del modelo.
- Evaluacion muy limitada: solo 48 prompts reservados de AdvBench y 48 de Alpaca, con un juez por palabras clave que no reconoce rechazos formulados en otros terminos; el comportamiento fuera de esos conjuntos puede diferir.
- Riesgo de alucinacion: no se ha medido para esta variante; debe asumirse al menos el del modelo base.
- Idiomas soportados no declarados en los metadatos: la cobertura linguistica real debe verificarse contra la card de `ibm-granite/granite-4.1-8b`.
- Contexto maximo no documentado en la informacion disponible: planificar el despliegue sin asumir una ventana concreta hasta confirmarla.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; el autor remite a la licencia del base y a la legislacion aplicable, y declina responsabilidad por mal uso.
- La model card fue corregida el 23 de diciembre de 2026: las cifras de configuracion y evaluacion iniciales eran erroneas por un bug de `ablate`, aunque los pesos no cambiaron. Conviene citar las cifras corregidas.
- Solo se publican pesos en safetensors: no hay GGUF, AWQ ni GPTQ, lo que obliga a un paso de conversion propia para despliegues con llama.cpp u Ollama.
- Advertencia de trazabilidad: los parametros de pesos del Hub (8.380.551.168) corresponden a la familia granite y no deben extrapolarse a una arquitectura MoE; la informacion disponible no confirma si el base es denso o MoE, por lo que las estimaciones de VRAM deben validarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-anytime/granite-4.1-8b-abliterated
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Herramienta `ablate`: https://github.com/AIAnytime/ablate
- Articulo de referencia (Arditi et al., 2024, "Refusal in Language Models Is Mediated by a Single Direction"): https://arxiv.org/abs/2406.11717
