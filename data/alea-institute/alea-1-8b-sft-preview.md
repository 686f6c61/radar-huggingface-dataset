# alea-institute/alea-1.8b-sft-preview

## Resumen

ALEA 1.8B SFT Preview es un checkpoint de investigacion de un modelo de lenguaje compacto de 1.837 millones de parametros, desarrollado por alea-institute. Se construye sobre la arquitectura OLMo 2 (46 capas) y parte del modelo base alea-institute/alea-1.8b-preview, al que se aplica un post-entrenamiento con datos de tareas propias (alea-tasks-combined-v1) orientadas a dominios legal y financiero, ademas de texto fundacional.

El modelo esta disenado para explorar el seguimiento de instrucciones y tareas documentales en un formato reducido: clasificacion de clausulas contractuales, extraccion estructurada de campos en JSON y definiciones breves. Su relevancia radica en que es un checkpoint publico de investigacion (fase 2, paso 23.957) con pesos abiertos en safetensors y compatibilidad con Transformers, lo que permite reproducir y comparar el efecto del post-entrenamiento sobre un modelo base de ~1.8B.

La model card advierte de que se trata de un checkpoint de investigacion, no de un modelo listo para produccion, y detalla una peculiaridad tecnica importante: la configuracion publicada contiene un valor heredado de rope_theta de 10.000 junto a un valor anidado de 500.000, y el autor indica que debe seleccionarse explicitamente 10.000 en ambos campos para reproducir el entrenamiento verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer OLMo 2, 46 capas |
| Parametros totales | 1.837.389.312 (~1.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en metadatos del Hub; la model card indica que el modelo base es CC BY 4.0 y que la coleccion de tareas se publica bajo CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OLMo 2 con 46 capas y 1.837 millones de parametros, inicializado desde alea-institute/alea-1.8b-preview. El post-entrenamiento se realizo sobre texto fundacional y sobre el dataset alea-tasks-combined-v1, una coleccion de tareas orientadas a dominios legal y financiero. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; solo se indica que el checkpoint publico corresponde a la fase 2, paso 23.957, y que existen checkpoints anteriores accesibles para comparacion.

Un detalle tecnico relevante es la configuracion de RoPE: el config publicado contiene un valor heredado de rope_theta de 10.000 y un valor anidado de 500.000. El autor recomienda fijar explicitamente 10.000 en ambos campos (rope_theta y rope_parameters) para cargar el modelo con los valores de entrenamiento verificados. El ejemplo de carga usa bfloat16, device_map="auto" y una plantilla de conversacion con marcadores propios (start, user, eot, assistant) y tokens de parada con IDs 7 y 1.

## Capacidades

- Generacion de texto en formato de conversacion de un solo turno con marcadores propios (start, user, eot, assistant).
- Seguimiento de instrucciones basicas: definiciones breves y respuestas concisas.
- Clasificacion de clausulas contractuales.
- Extraccion estructurada de campos en JSON a partir de un pasaje proporcionado.
- Tareas documentales sobre texto legal y financiero (dominio declarado en los tags).
- Decodificacion greedy y muestreada; el autor reporta que el modelo devuelve el JSON solicitado y se detiene correctamente en una extraccion de contrato.
- No se documentan tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Clasificacion de clausulas contractuales: dado un fragmento de contrato y un conjunto de etiquetas, el modelo asigna la categoria correspondiente. Es adecuado porque el post-entrenamiento se realizo sobre tareas legales y el modelo esta calibrado para respuestas cortas y etiquetadas.
- Extraccion estructurada a JSON: se le entrega un pasaje (por ejemplo, un aviso contractual) y una lista de campos; el modelo devuelve el JSON solicitado y se detiene al final del turno. Util para pipelines de ingestion documental donde se necesita salida parseable.
- Definiciones y glosarios financieros: generacion de definiciones breves de terminos contables (ingresos frente a beneficio, por ejemplo), aprovechando su tamano reducido para despliegues con poca VRAM.
- Prototipado de asistentes documentales: al ser un checkpoint de investigacion con revisiones etiquetadas (phase2-step-023957), sirve para comparar el efecto del SFT frente al modelo base en tareas de extraccion y clasificacion.
- Preprocesado en pipelines de compliance: clasificacion preliminar de clausulas o avisos antes de revision humana, con coste de inferencia bajo gracias a los ~1.8B parametros.
- Evaluacion academica de post-entrenamiento: el modelo permite reproducir experimentos de continued training y post-training sobre OLMo 2 en un presupuesto de computo reducido, con checkpoints intermedios disponibles para analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,7 GB solo para pesos (1.837M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de secuencia y lote.
- En cuantizacion de 8 bits: aproximadamente 1,8-2 GB de pesos; en 4 bits, aproximadamente 0,9-1 GB. No obstante, el autor no publica versiones cuantizadas (GGUF, AWQ, GPTQ).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4090) para bfloat16 con secuencias cortas; A100/H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, con 8 GB de VRAM es suficiente para inferencia en bfloat16 con contexto moderado.
- Opciones de despliegue: Transformers (metodo documentado por el autor), vLLM y TGI son compatibles con arquitecturas OLMo 2 en safetensors, aunque no estan documentadas explicitamente en la model card; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALEA 1.8B SFT Preview | 1.837M | no disponible | no disponible en metadatos (base CC BY 4.0) | safetensors en Hugging Face, revisiones etiquetadas |
| ALEA 1.8B Preview (base) | ~1.8B | no disponible | CC BY 4.0 segun la model card | safetensors en Hugging Face |
| OLMo 2 (familia de la que deriva) | no disponible en la informacion | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion (fase 2, paso 23.957), no un modelo validado para produccion.
- La configuracion publicada de RoPE es ambigua (10.000 heredado frente a 500.000 anidado); si no se fija explicitamente 10.000 en ambos campos, la inferencia puede degradarse.
- La licencia no aparece en los metadatos del Hub; la model card solo documenta CC BY 4.0 para el modelo base y para la coleccion de tareas, y advierte de que algunas tarjetas de benchmarks upstream no listan licencia. Verificar terminos antes de uso comercial.
- No se documentan idiomas soportados; el ejemplo y las tareas estan en ingles, por lo que el rendimiento en castellano es incierto.
- No se documenta la longitud de contexto; el ejemplo usa un unico turno y el autor recomienda proporcionar el pasaje relevante, lo que sugiere ventanas cortas.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El repo ocupa 143,3 GB, muy por encima de los ~3,7 GB de pesos en bfloat16, probablemente por checkpoints intermedios en ramas; descargar solo la revision deseada.
- No se publican cuantizaciones, lo que limita el despliegue en entornos sin GPU o con herramientas tipo llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-1.8b-sft-preview
- Modelo base: https://huggingface.co/alea-institute/alea-1.8b-preview
- Dataset de tareas: https://huggingface.co/datasets/alea-institute/alea-tasks-combined-v1
- Dataset de preentrenamiento: https://huggingface.co/datasets/alea-institute/alea-mix-v1-sw32k
- Revisiones y checkpoints: https://huggingface.co/alea-institute/alea-1.8b-sft-preview/refs
