# ModalityDance/OPTD-DeepSeek-R1-Distill-Qwen-7B-Late

## Resumen

OPTD-DeepSeek-R1-Distill-Qwen-7B-Late es un ajuste fino del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (7.615.616.512 parametros) desarrollado por ModalityDance mediante una tecnica de destilacion denominada On-Policy Transition Distillation (OPTD), descrita en el articulo arXiv:2610.28048. El modelo parte de la base Qwen2 de DeepSeek y se especializa en matematicas y programacion, manteniendo la plantilla de chat de razonamiento nativa del modelo original.

La innovacion de OPTD consiste en ensenar al estudiante no solo la prediccion final del profesor, sino tambien como cambian sus predicciones a traves de las capas intermedias, usando respuestas generadas por el propio estudiante (on-policy). El sufijo "Late" identifica la colocacion de la supervision de transicion en las capas 13, 17 y 21 (indexadas desde cero); no denota version de lanzamiento ni ranking de calidad.

Es relevante para desarrolladores e investigadores que quieran evaluar variantes de destilacion sobre un modelo de razonamiento de 7B ya consolidado. El entrenamiento fue corto (100 actualizaciones) y el checkpoint se distribuye en BF16 completos con tokenizer y configuracion de generacion. La licencia no esta declarada de forma explicita y los terminos de los modelos subyacentes siguen aplicando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino sobre DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en |
| Licencia | no disponible (sujeta a las licencias upstream del modelo base y especialistas) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Qwen2 del estudiante original, un transformer decoder-only de aproximadamente 7.600 millones de parametros. El ajuste se realiza con OPTD, una variante de destilacion que combina la prediccion final del profesor con senales de transicion entre capas: el estudiante aprende como evolucionan las predicciones del profesor a lo largo de las capas 13, 17 y 21 (supervision "Late"). Las respuestas usadas durante el entrenamiento son generadas por el propio estudiante (on-policy), lo que alinea la distribucion de entrenamiento con la de inferencia.

El entrenamiento consta de solo 100 actualizaciones y se limita a los dominios de matematicas y programacion, con especialistas en esas areas como profesores. No se documenta en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO adicional. El repositorio incluye `training_metadata.json` con la configuracion y `checksums.json` con hashes SHA256 del checkpoint y el tokenizer; no se incluye estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento paso a paso con la plantilla de chat de razonamiento nativa del modelo base.
- Razonamiento matematico y resolucion de problemas algebraicos y aritmeticos.
- Generacion de codigo, con enfasis en los dominios vistos durante el entrenamiento.
- Conversacion multi-turno mediante la plantilla de chat del tokenizer.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- Capacidades multilingues limitadas al ingles segun el campo `language` de la model card.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso

- Asistencia en resolucion de problemas matematicos: el modelo puede recibir un enunciado y generar una cadena de razonamiento con la plantilla nativa, adecuado para tutoria o generacion de ejercicios resueltos.
- Generacion de codigo en entornos controlados: util para prototipado de funciones y scripts, ejecutando siempre el codigo generado en un sandbox aislado, como advierte la propia model card.
- Evaluacion de tecnicas de destilacion: investigadores pueden comparar este checkpoint "Late" con las variantes "Mid" de la coleccion OPTD para estudiar el efecto de la colocacion de la supervision de transicion.
- Baseline para experimentos de razonamiento en 7B: al partir de DeepSeek-R1-Distill-Qwen-7B, sirve como punto de comparacion reproducible con solo 100 actualizaciones de ajuste.
- Generacion de explicaciones paso a paso en ingles: para documentacion tecnica o material didactico donde se requiera justificar cada paso.
- Integracion en pipelines de inferencia con TGI: los tags indican compatibilidad con text-generation-inference, lo que facilita el despliegue como servicio de generacion de texto.
- Fine-tuning posterior en dominios especificos: al distribuirse pesos BF16 completos y tokenizer, puede servir de inicializacion para ajustes adicionales en matematicas o codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluacion del articulo (arXiv:2610.28048) e indica que las comparaciones deben hacerse con el modo de prompt, las revisiones de dataset, el numero de muestras y los graders del paper; el ejemplo de inferencia no reproduce las puntuaciones.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto moderado.
- En cuantizacion de 8 bits cabria en GPUs de 16 GB; en 4 bits, en torno a 8-10 GB, aunque no se publican checkpoints cuantizados en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) o similares con BF16; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers con accelerate (documentado en la model card), text-generation-inference (tag `text-generation-inference`), y endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPTD-DeepSeek-R1-Distill-Qwen-7B-Late | 7,6B | no disponible | Matematicas y codigo (destilacion OPTD) | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible en esta ficha | Razonamiento general | licencia del modelo base | Hugging Face |
| Variantes OPTD Mid | 7,6B | no disponible | Matematicas y codigo (otra colocacion de capas) | no disponible | Coleccion ModalityDance/optd |

La comparacion de rendimiento con alternativas no puede establecerse porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion y de respuestas incorrectas: la propia model card advierte que las respuestas generadas pueden ser erroneas.
- El codigo generado debe ejecutarse unicamente en un sandbox aislado.
- Licencia no declarada: los pesos subyacentes conservan los terminos upstream del modelo base y de los especialistas; no se otorga nueva licencia implicita, por lo que el uso comercial requiere revisar las licencias del modelo base.
- Entrenamiento muy corto (100 actualizaciones) y limitado a matematicas y codigo, lo que puede degradar capacidades generales fuera de esos dominios.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No se documenta soporte de tool calling ni de agentes.
- El nombre "Late" se refiere a la colocacion de capas, no a una version superior; no debe interpretarse como ranking de calidad frente a "Mid".
- Longitud de contexto no confirmada en la informacion disponible; conviene verificar la configuracion del tokenizer antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/OPTD-DeepSeek-R1-Distill-Qwen-7B-Late
- Articulo arXiv: https://arxiv.org/abs/2610.28048
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2610.28048
- Coleccion OPTD: https://huggingface.co/collections/ModalityDance/optd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
