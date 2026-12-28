# Dmitriy-Zemskov/ViorikaLM-BASE

## Resumen

ViorikaLM-BASE es un modelo de lenguaje generativo de tipo causal (GPT) desarrollado por el usuario Dmitriy-Zemskov, con una arquitectura transformer decoder personalizada de 12 capas y 12 cabezas de atencion. Cuenta con aproximadamente 250 millones de parametros y fue entrenado desde cero sobre el conjunto de datos WikiText-103. Su proposito declarado es experimental: probar el pipeline completo de implementacion de arquitectura, entrenamiento y publicacion en Hugging Face.

El modelo se encuentra en una fase muy temprana de entrenamiento (under-trained), con solo 2 epocas sobre WikiText-103, una longitud maxima de secuencia de 128 tokens y un batch size de 8, entrenado en una unica GPU NVIDIA GTX 1070 de 8 GB. Aunque la model card declara soporte para ingles y ruso, el propio autor indica que el modelo soporta principalmente ingles. La licencia es MIT y el repositorio ocupa 6,3 GB.

Es relevante ahora como ejemplo de proyecto experimental de bajo presupuesto (entrenamiento en hardware consumer) y como referencia para desarrolladores que quieran replicar pipelines de entrenamiento desde cero. No obstante, su estado subentrenado y su ventana de contexto de 128 tokens lo hacen inadecuado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal personalizado (12 capas, 12 cabezas de atencion) |
| Parametros totales | ~250 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru (segun tags; la model card indica que soporta principalmente ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 6,3 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder causal personalizado con 12 capas y 12 cabezas de atencion, con aproximadamente 250 millones de parametros. No se especifica si utiliza mecanismos adicionales como atencion lineal, decodificacion especulativa o variantes MoE; la model card solo describe la arquitectura base.

El entrenamiento se realizo desde cero sobre el dataset `wikitext-103-raw-v1`, con 2 epocas, batch size de 8, optimizador Adam con learning rate 3e-4 y una longitud maxima de secuencia de 128 tokens. El hardware utilizado fue una unica GPU NVIDIA GTX 1070 con 8 GB de VRAM. No se menciona el numero total de tokens procesados, la composicion detallada del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El autor describe explicitamente el checkpoint como muy temprano y subentrenado.

## Capacidades

- Generacion de texto autoregresiva basica en ingles (y, segun los tags, ruso, aunque la model card indica soporte principalmente en ingles).
- Tareas de dialogo y chatbot, segun los tags del modelo, aunque sin evidencia de calidad en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.
- Capacidades multilingues limitadas: tags en/r u, pero el autor indica que el modelo soporta principalmente ingles.

## Casos de uso

- Experimentacion educativa con pipelines de entrenamiento desde cero: el modelo sirve como referencia para implementar una arquitectura transformer decoder, entrenar sobre WikiText y publicar en Hugging Face, dado que el autor documenta el proceso completo.
- Pruebas de integracion con la libreria transformers: permite validar flujos de carga con `AutoModelForCausalLM` y `AutoTokenizer`, generacion con `model.generate` y parametros de muestreo (temperature, do_sample), util para desarrolladores que quieran verificar sus propios pipelines.
- Prototipado de interfaces de generacion de texto en entornos de bajo presupuesto: al ser un modelo de ~250M de parametros, puede ejecutarse en hardware consumer para pruebas preliminares de prompts y generacion de texto corto (hasta 128 tokens de contexto).
- Evaluacion comparativa de checkpoints subentrenados: util como linea base para medir el efecto de aumentar epocas, batch size o longitud de secuencia en un proyecto de investigacion propio.
- Demostraciones academicas de modelos causales pequenos: adecuado para explicar en clases o talleres como funciona un transformer decoder y que limitaciones presenta un modelo entrenado con recursos minimos.
- Pruebas de generacion de texto en ingles con prompts cortos: puede emplearse para observar el comportamiento de la generacion con temperature y sampling en un modelo de ~250M, siempre que se acepte la baja calidad esperada por el estado subentrenado.
- Integracion en endpoints compatibles con text-generation-inference: los tags indican compatibilidad con TGI y endpoints, por lo que puede desplegarse para pruebas de infraestructura, no para cargas reales de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de ~250M de parametros en precision completa (fp32) se requeriria del orden de 1 GB de pesos mas overhead; en fp16 aproximadamente 0,5 GB. El autor no proporciona cifras de inferencia.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA GTX 1070 de 8 GB, lo que sugiere que la inferencia cabe en GPUs consumer de gama media.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas (como la GTX 1070 usada para entrenar), aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ViorikaLM-BASE | ~250M | 128 tokens | MIT | Hugging Face | Experimental, subentrenado, 2 epocas sobre WikiText-103 |
| GPT-2 (small) | 124M | 1024 tokens | MIT | Hugging Face | Modelo de referencia de OpenAI, ampliamente usado y entrenado a mayor escala |
| GPT-2 (medium) | 355M | 1024 tokens | MIT | Hugging Face | Alternativa de tamano cercano, con contexto mayor y entrenamiento mas completo |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada |

La comparativa con GPT-2 se ofrece como referencia de categoria por tamano y tipo (causal LM), pero no se dispone de datos de rendimiento de ViorikaLM-BASE para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo explicitamente experimental y subentrenado (2 epocas sobre WikiText-103), por lo que la calidad de generacion es baja y no es apto para produccion.
- Ventana de contexto muy limitada: 128 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: alto, dado el estado temprano de entrenamiento y el dataset limitado (WikiText).
- Limitaciones de idioma: los tags indican en y ru, pero la model card especifica que soporta principalmente ingles; el soporte de ruso no esta verificado.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el estado del modelo desaconseja su uso en produccion.
- Caveat importante: el autor indica que es su primer modelo y que el objetivo es probar el pipeline completo, no ofrecer un modelo competitivo.
- No se documentan tipos de cuantizacion ni formatos de pesos alternativos (GGUF, etc.), lo que limita opciones de despliegue en entornos no transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Dmitriy-Zemskov/ViorikaLM-BASE
- Discord del autor: https://discord.gg/DUzP7CXqJt
- Dataset WikiText-103: no se proporciona enlace directo en la informacion disponible.
