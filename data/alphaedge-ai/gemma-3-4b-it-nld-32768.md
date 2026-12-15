# alphaedge-ai/gemma-3-4b-it-nld-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-nld-32768` es una version recortada (*trimmed*) del modelo multimodal `google/gemma-3-4b-it`, publicada por el usuario alphaedge-ai. El recorte consiste en reducir el vocabulario del tokenizador de 262.144 a 32.768 tokens, lo que elimina los tokens poco frecuentes en neerlandes y reduce el numero total de parametros un 13,66% (de 4.300.079.472 a 3.712.713.072). El resultado es un modelo mas ligero en memoria, pensado para despliegues en neerlandes.

La operacion se apoya en el metodo *trimming* documentado en el blog de Hugging Face y en el dataset `lbourdois/fineweb-2-trimming` (200.000 textos usados para minar la frecuencia de tokens). Al conservar solo 32.768 entradas de vocabulario, el modelo mantiene la arquitectura y los pesos del Gemma 3 4B instruct original, pero pierde cobertura en idiomas distintos del neerlandes.

Es relevante porque demuestra una via practica de comprimir modelos abiertos sin reentrenar: se reduce el coste de memoria de la capa de embeddings y de la cabeza de salida, manteniendo (segun el autor) un rendimiento similar en el idioma objetivo. La ficha se basa exclusivamente en los metadatos y la model card disponibles; no hay informacion adicional sobre evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 3 4B |
| Parametros totales | 3.712.713.072 (original: 4.300.079.472) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Neerlandes (nl) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 7,4 GB |
| Vocabulario | 32.768 tokens (original: 262.144; reduccion del 87,50%) |
| Modelo base | google/gemma-3-4b-it |
| Libreria | transformers |
| Pipeline | text-generation (tag: image-text-to-text) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct: un transformer multimodal capaz de procesar texto e imagenes (etiqueta `image-text-to-text`), con pesos derivados directamente de `google/gemma-3-4b-it`. No se ha realizado un reentrenamiento completo; la modificacion consiste en recortar el vocabulario del tokenizador y eliminar las filas y columnas correspondientes de la matriz de embeddings y de la cabeza de salida (lm_head). Los parametros restantes conservan los valores del modelo base.

El proceso de seleccion de tokens se hizo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que se usan para minar la frecuencia de los tokens en neerlandes y conservar los 32.768 mas frecuentes. La model card no detalla si hubo ajuste fino posterior al recorte, ni datos sobre RLHF, DPO o composicion del dataset de entrenamiento original. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio metodo de trimming.

## Capacidades

- Generacion de texto conversacional en neerlandes, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del Gemma 3 4B instruct base, aunque limitados por el vocabulario reducido.
- Capacidad multimodal de entrada (imagen + texto) segun la etiqueta `image-text-to-text` del modelo base.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al neerlandes; el autor advierte que puede no funcionar bien en otros idiomas.
- Modo de razonamiento explicito (etiquetas think): no documentado en la model card.

## Casos de uso

- Atencion al cliente en neerlandes: el modelo puede gestionar conversaciones multi-turno usando la plantilla de chat, con un coste de memoria menor que el Gemma 3 4B completo, adecuado para despliegues con presupuesto de VRAM ajustado.
- Generacion de contenido editorial en neerlandes: redaccion de textos, resumenes y reescritura, aprovechando que el vocabulario esta optimizado para ese idioma.
- Clasificacion y etiquetado de textos neerlandeses: uso como modelo generativo para tareas de extraccion de informacion o categorizacion en pipelines de procesamiento de documentos.
- Prototipado rapido en portatiles con GPU consumer: al ocupar menos memoria que el original (7,4 GB en safetensors, reducible con cuantizacion), permite pruebas locales en equipos con 8-12 GB de VRAM.
- Asistentes conversacionales embebidos en aplicaciones neerlandesas: integracion via `transformers` con `device_map="auto"` para servicios de chat de bajo trafico.
- Evaluacion comparativa de tecnicas de compresion: util como caso de estudio para investigadores que quieran medir el impacto del trimming en calidad frente al modelo base.
- Descripcion de imagenes en neerlandes: si se confirma la capacidad multimodal heredada, puede usarse para generar descripciones o responder preguntas sobre imagenes en neerlandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que el modelo "deberia rendir de forma similar al original" en neerlandes, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5-8 GB en fp16/bf16 (3,71B parametros x 2 bytes + overhead); alrededor de 4-5 GB en cuantizacion de 8 bits y 2,5-3 GB en 4 bits, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para desarrollo.
- GPU consumer: cabe en RTX 3090/4090 en fp16; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) sera necesario cuantizar.
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No hay pesos GGUF publicados, por lo que llama.cpp/Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-nld-32768 | 3,71B | 32.768 | No disponible | Gemma Terms | Recortado para neerlandes |
| google/gemma-3-4b-it | 4,30B | 262.144 | No disponible | Gemma Terms | Modelo base multilingue |
| google/gemma-3-1b-it | 1B (aprox.) | No disponible | No disponible | Gemma Terms | Version mas pequena de la familia |
| Qwen2.5-3B-Instruct | 3B (aprox.) | No disponible | No disponible | Apache 2.0 (segun modelo) | Alternativa multilingue de tamano similar |

Los datos de contexto y benchmarks de los modelos comparables no estan en la informacion proporcionada; la comparativa se limita a parametros, vocabulario y licencia.

## Limitaciones y advertencias

- El recorte del vocabulario degrada el rendimiento en idiomas distintos del neerlandes; el autor lo advierte explicitamente.
- Riesgo de alucinacion heredado del Gemma 3 4B instruct; no hay evaluaciones especificas tras el trimming.
- No se han publicado benchmarks que verifiquen la afirmacion de rendimiento "similar al original".
- Licencia Gemma Terms of Use: existen restricciones y obligaciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun la model card.
- No se distribuyen pesos cuantizados oficiales; el despliegue en GPUs con poca VRAM requiere cuantizacion propia.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo base sin verificarla.
- El modelo tiene muy pocas descargas (45) y ningun "like", lo que reduce la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-nld-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
