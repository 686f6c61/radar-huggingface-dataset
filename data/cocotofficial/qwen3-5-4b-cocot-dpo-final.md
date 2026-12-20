# cocotofficial/Qwen3.5-4B-CoCoT-DPO-final

## Resumen

Qwen3.5-4B-CoCoT-DPO-final es un ajuste fino completo (full-parameter DPO) del modelo Qwen3.5-4B-CoCoT-SFT-final, desarrollado por cocotofficial sobre la base Qwen/Qwen3.5-4B. El modelo esta especializado en una tarea muy concreta: reconstruir imagenes de referencia como codigo Three.js r160 (modulo ES) y responder preguntas de razonamiento espacial sobre el codigo generado. El pipeline declarado es image-text-to-text y el checkpoint pesa 5.174.964.736 parametros (repo de 10,4 GB).

La relevancia de este checkpoint es que sirve como punto de partida de la etapa final GSPO (cocot-gspo-final, aun no publicada) y que el DPO reduce drasticamente el truncado del "Coder": del 16,5% en SFT-final al 2,3% en DPO-final, con una tasa de acierto HSS-133 de 50,38 ± 4,19 frente a 45,86 ± 3,28 del SFT-final. El entrenamiento se hizo con beta 0.1, lr 1e-6, 4 prompts por actualizacion, 2 epocas (30 actualizaciones) y 112 pares de entrenamiento (60 prompts) frente a 35 de validacion (18 prompts), partiendo de SFT-final congelado como referencia.

El uso previsto requiere modo thinking (`enable_thinking=True`): el modelo razona, declara su propia lista de objetos a preservar y, tras la etiqueta think de cierre, escribe el modulo Three.js. La prompt limpia elimina la lista de objetos y la pista de anotacion que si existian en la version original v9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors` BF16, 724 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta primero con SFT (Qwen3.5-4B-CoCoT-SFT-final) y despues con DPO de parametros completos sobre el dataset cocotofficial/cocot-dpo-4b-final. La model card no describe la arquitectura interna del backbone (tipo de atencion, capas, dimension oculta), por lo que esos datos quedan como no disponibles. Lo que si se detalla es el procedimiento de DPO: script `scripts/dpo/train_scaled.py` del codigo CoCoT, beta 0.1, learning rate 1e-6, 4 prompts por actualizacion, 2 epocas (30 actualizaciones) y SFT-final congelado como referencia.

Un detalle tecnico relevante es que los pares de preferencia se muestrearon del modelo SFT v9 y luego se limpiaron al nuevo formato de prompt, en lugar de remuestrearse desde SFT-final. La precision de preferencia en validacion fue de 0,778 tras la primera epoca y 0,861 tras la segunda; el checkpoint publicado es el de la epoca 2. El `config.json` original del entrenamiento declaraba `"dtype": "float32"` pese a que los tensores son BF16; el archivo subido se corrigio a `bfloat16` para igualar la configuracion de SFT-final. No se incluye estado de optimizador.

## Capacidades

- Generacion de codigo Three.js r160 como modulo ES a partir de imagenes de referencia.
- Razonamiento espacial multimodal: reconstruccion de escenas y respuesta a preguntas sobre el codigo generado (protocolo HSS-133, donde el propio modelo actua como Coder y como Reader).
- Modo thinking con `enable_thinking=True`: el modelo razona antes de emitir codigo y declara explicitamente su lista de objetos a preservar ("Object references I'll preserve and bind: [...]").
- Capacidad conversacional y de seguimiento de instrucciones en formato de prompt especifico (system prompt v9 limpio + turno de usuario con la pregunta downstream + imagenes).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni audio en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Reconstruccion automatica de escenas 3D desde imagenes: dado un conjunto de imagenes de referencia, el modelo genera un modulo Three.js r160 que reproduce la escena, util para prototipado rapido de escenas web.
- Evaluacion de razonamiento espacial en pipelines de investigacion: el modelo puede actuar como Coder y Reader en el protocolo HSS-133, permitiendo medir la consistencia entre el codigo emitido y las respuestas a preguntas sobre el.
- Generacion de escenas interactivas para demos web: el codigo Three.js producido se integra directamente en paginas web sin post-procesado, gracias a la salida en formato modulo ES.
- Prototipado de videojuegos o experiencias 3D ligeras: el modelo traduce referencias visuales en codigo funcional, reduciendo el tiempo de arranque de escenas sencillas.
- Investigacion sobre DPO en modelos multimodales: el checkpoint y sus datasets asociados (cocot-sft-final, cocot-dpo-4b-final, cocot-gspo-final) permiten reproducir y comparar etapas SFT, DPO y GSPO.
- Formacion y benchmarking de modelos de codigo visual: sirve como linea base para comparar truncado de generacion (2,3% frente a 16,5% en SFT-final) y tasa de acierto en tareas espaciales.
- Asistencia en la creacion de escenas 3D para educacion: el modelo puede generar escenas didacticas a partir de imagenes de referencia y responder preguntas sobre la geometria resultante.

## Benchmarks y rendimiento

Evaluacion HSS-133 (self-read, 133 preguntas del dataset 333evaluate-set-mmsi-hss, semillas 42/43/44, 399 respuestas por modelo, juez Claude Opus 5.5 con juicio ciego holístico pass/fail):

| Modelo | HSS-133 pass rate | Aprobadas | Coder truncado (status `length`) |
|---|---:|---:|---:|
| SFT-final | 45,86 ± 3,28 | 183/399 | 16,5% |
| DPO-final | 50,38 ± 4,19 | 201/399 | 2,3% |

Bootstrap pareado DPO − SFT: +4,51 puntos, IC 95% [−1,25, 10,28] (incluye 0). La model card advierte que estos numeros no son directamente comparables con los originales de v9, que usaron otro juez (claude-opus-5 con rubrica) y el prompt original del Coder (lista de objetos + pista). Como referencia, v9 4B bajo ese protocolo: SFT 44,36 ± 2,26 y DPO 49,37 ± 5,12.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de ~5,17 mil millones de parametros en BF16 requiere aproximadamente 10,3 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs con 16 GB o mas en BF16 y en GPUs consumer de 8-12 GB con cuantizacion, aunque no hay datos oficiales.
- Cabe en consumer GPU: no confirmado; no se publican cuantizaciones GGUF ni AWQ/GPTQ.
- Opciones de despliegue: transformers (libreria declarada), con tag endpoints_compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HSS-133 pass rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-DPO-final | 5.174.964.736 | no disponible | 50,38 ± 4,19 | apache-2.0 | Publicado en HF |
| Qwen3.5-4B-CoCoT-SFT-final | no disponible | no disponible | 45,86 ± 3,28 | apache-2.0 (heredada) | Publicado en HF |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | no disponible | Publicado en HF |

No se dispone de datos de benchmarks de la base Qwen3.5-4B ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita a los checkpoints de la misma familia CoCoT.

## Limitaciones y advertencias

- Especializacion muy estrecha: el modelo esta entrenado para reconstruir imagenes como codigo Three.js y responder preguntas HSS; su rendimiento fuera de ese dominio no esta evaluado.
- Requiere un formato de prompt concreto (system prompt v9 limpio, turno de usuario con la pregunta downstream e imagenes en orden) y modo thinking activado; desviarse de ese formato puede degradar la salida.
- El checkpoint es el de la epoca 2 de DPO y sirve como punto de partida de la etapa GSPO, que aun no se ha publicado; no es el modelo final de la cadena.
- El intervalo de confianza del bootstrap pareado DPO − SFT incluye 0, por lo que la mejora de +4,51 puntos no es estadisticamente concluyente al 95%.
- Los numeros HSS-133 no son comparables con los de v9 por diferencias de juez y prompt; no deben mezclarse en comparativas.
- Riesgo de alucinacion en la generacion de codigo Three.js no cuantificado; el truncado del Coder se reduce al 2,3% pero no desaparece.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones de la base Qwen3.5-4B y de los datasets asociados.
- El repo ocupa 10,4 GB y no incluye estado de optimizador; el `config.json` fue corregido manualmente de float32 a bfloat16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- SFT-final: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-final
- Dataset DPO: https://huggingface.co/datasets/cocotofficial/cocot-dpo-4b-final
- Dataset SFT: https://huggingface.co/datasets/cocotofficial/cocot-sft-final
- Dataset GSPO: https://huggingface.co/datasets/cocotofficial/cocot-gspo-final
- Dataset de evaluacion HSS: https://huggingface.co/datasets/cocotofficial/333evaluate-set-mmsi-hss
- SFT v9: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-equal-20261201
- SFT v9 DPO+GSPO: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60
- Dataset v9: https://huggingface.co/datasets/cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9
- Dataset DPO v9: https://huggingface.co/datasets/cocotofficial/cocot-dpo-v9-4b
- Dataset GSPO v9: https://huggingface.co/datasets/cocotofficial/cocot-gspo-v9
