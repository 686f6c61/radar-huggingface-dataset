# alphaedge-ai/mt5-base-ltz-32768

## Resumen

`alphaedge-ai/mt5-base-ltz-32768` es una version recortada (trimmed) de `google/mt5-base`, el modelo text-to-text multilingue de Google basado en la arquitectura T5. El recorte se ha realizado mediante reduccion de vocabulario, pasando de 250.112 tokens a 32.768 tokens, lo que reduce el numero de parametros un 57,32% (de 582.401.280 a 248.560.896) y el peso del repositorio a aproximadamente 2,0 GB. El modelo esta especializado en luxemburgues (codigo de idioma `lb`).

La reduccion de vocabulario se ha guiado con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los tokens mas frecuentes en luxemburgues y conservando los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original. El resultado es un modelo con una huella de memoria mucho menor, adecuado para despliegue en entornos con recursos limitados, aunque con un rendimiento degradado en idiomas distintos del luxemburgues.

Es relevante ahora porque demuestra una tecnica practica de compresion de modelos multilingues de gran vocabulario (mT5 tiene 250.000 tokens) sin reentrenar desde cero, y porque el pipeline declarado es `fill-mask` aunque el modelo base es text-to-text, lo que conviene verificar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5/mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base mT5-base soporta hasta 512 tokens de entrada/salida, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas externas) |
| Idiomas soportados | luxemburgues (`lb`) segun la model card; el vocabulario recortado elimina tokens de otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,0 GB |
| Modelo base | google/mt5-base |
| Relacion con el base | quantized (recorte de vocabulario) |
| Pipeline declarado | fill-mask |
| Dataset de mineria | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (Xue et al., 2021): un transformer encoder-decoder con atencion completa, preentrenado de forma multitarea con objetivos de denoising tipo span corruption. No se ha reentrenado desde cero: el proceso de trimming consiste en eliminar del vocabulario los tokens poco frecuentes en el corpus de luxemburgues y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida del decoder, conservando el resto de pesos del modelo original.

El vocabulario pasa de 250.112 a 32.768 tokens (reduccion del 86,90%), lo que explica la reduccion del 57,32% en parametros totales. Se conservan los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>`, necesarios para el objetivo de denoising y para representar caracteres fuera del vocabulario. No se documenta en la model card si hubo ajuste fino posterior, RLHF, DPO ni calibracion tras el recorte.

## Capacidades

- Generacion de texto condicionada (text-to-text) en luxemburgues, heredada del modelo base.
- Relleno de huecos (fill-mask) segun el pipeline declarado en el Hub, aunque el modelo base es encoder-decoder y no una mascara bidireccional clasica.
- Tareas de denoising con tokens sentinela `<extra_id_N>`.
- Procesamiento de texto en luxemburgues con un vocabulario especifico y compacto.
- Capacidad multilingue muy limitada: los tokens de otros idiomas se han eliminado del vocabulario.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Procesamiento de texto en luxemburgues en entornos con poca memoria: el modelo ocupa aproximadamente 2,0 GB en safetensors frente a los ~2,3 GB de pesos del mT5-base original, lo que facilita su despliegue en instancias pequenas o en contenedores con limites de RAM.
- Clasificacion y etiquetado de textos en luxemburgues: usando el encoder como extractor de representaciones para tareas downstream (sentimiento, topicos, deteccion de idioma) con un vocabulario adaptado al idioma.
- Relleno de huecos y correccion de texto: el pipeline `fill-mask` declarado permite completar palabras o fragmentos en frases en luxemburgues, util en herramientas de asistencia editorial.
- Generacion aumentada por recuperacion (RAG) en luxemburgues: como generador o reranker ligero en pipelines donde el contexto es corto y el idioma esta acotado.
- Prototipado e investigacion sobre trimming: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en el rendimiento de modelos multilingues.
- Despliegue en edge o CPU: al ser un modelo de ~248 millones de parametros, es viable en inferencia sobre CPU con cuantizacion externa para tareas de baja latencia y bajo volumen.
- Traduccion o parafraseo luxemburgues-castellano: solo si se acepta una degradacion notable, ya que el vocabulario recortado elimina tokens frecuentes en castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,0 GB de pesos mas activaciones y cache de atencion; en fp16/bf16, alrededor de 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16 con batch pequeno; A100, H100, RTX 4090 o RTX 3090 son sobradas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o similares con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (libreria declarada), vLLM, TGI, llama.cpp (requiere conversion a GGUF), Ollama (via GGUF) y ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-ltz-32768 | 248.560.896 | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 250.112 | 512 (segun paper mT5) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.176.640 | 250.112 | 512 (segun paper mT5) | Apache 2.0 | Hugging Face |
| google/mt5-base (fine-tune luxemburgues) | 582.401.280 | 250.112 | 512 (segun paper mT5) | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa se limita a variantes de la familia mT5; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en luxemburgues; el rendimiento en otros idiomas, incluido el castellano, sera previsiblemente pobre.
- El pipeline declarado (`fill-mask`) no coincide con la naturaleza encoder-decoder de mT5; conviene verificar el comportamiento real antes de integrarlo en produccion.
- No hay benchmarks publicados que cuantifiquen la perdida de calidad frente al mT5-base original.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano, agravado por el vocabulario reducido.
- No se documenta si el modelo ha recibido ajuste fino tras el recorte, por lo que su calidad en tareas concretas es incierta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base mT5 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El numero de descargas (10) y likes (0) indica un modelo muy poco validado por la comunidad.
- La fecha de creacion (2026-03-10) y actualizacion (2026-12-22) son posteriores a la mayoria de referencias publicas; conviene revisar la model card actualizada antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-ltz-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
