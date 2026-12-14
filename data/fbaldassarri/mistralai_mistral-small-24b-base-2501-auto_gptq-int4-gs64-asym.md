# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int4-gs64-asym

## Resumen

Esta ficha describe una cuantizacion INT4 del modelo base Mistral Small 24B Base 2501, publicada por el usuario fbaldassarri bajo licencia Apache 2.0. No se trata de un modelo nuevo, sino de un artefacto de pesos comprimidos generado con Intel AutoRound v0.17.0 y exportado en formato AutoGPTQ, pensado para reducir el coste de memoria y acelerar la inferencia respecto al checkpoint original en bfloat16. El modelo subyacente es un transformer causal de Mistral AI orientado a generacion de texto y completado, sin ajuste por instrucciones ni por preferencias.

La relevancia de esta publicacion es acotada: se trata de una cuantizacion de pesos (weights-only quantization, WoQ) con 4 bits, tamano de grupo 64 y esquema asimetrico, calibrada sobre CPU. El autor declara explicitamente que el artefacto esta orientado a inferencia en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU Intel (AI Boost en Core Ultra) via OpenVINO, lo que lo situa en el nicho del despliegue en hardware Intel mas que en el de GPU de datacenter.

El repositorio ocupa 17,4 GB, coherente con pesos INT4 de un modelo de aproximadamente 24 000 millones de parametros, aunque el conteo exacto de parametros no se ha verificado. La model card no aporta informacion sobre la longitud de contexto, los idiomas soportados mas alla del ingles declarado ni el volumen de datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral), derivada de Mistral Small 24B Base 2501 |
| Parametros totales | No disponible (el autor no verifica el recuento; el nombre comercial indica 24B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4, group size 64, asimetrica (sym: false), metodo GPTQ via Intel AutoRound v0.17.0 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con configuracion AutoGPTQ (formato auto_gptq) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Mistral, segun el campo model_type de la model card. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni sobre el dataset de preentrenamiento (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. El autor no documenta ninguna innovacion arquitectonica del modelo original; la unica innovacion tecnica descrita es el proceso de cuantizacion.

La cuantizacion se realizo con Intel AutoRound 0.17.0 sobre torch.bfloat16, con 64 muestras de calibracion, 256 tokens de longitud de secuencia, batch de 2 y 200 iteraciones de ajuste SignSGD, ejecutadas en CPU durante 30 205,6 segundos (unas 503,4 minutos). Se registran metricas de perdida de reconstruccion por bloque sobre 40 bloques: la perdida final media es 0,00046 (mediana 0,000135, maximo 0,005218 en el bloque 39), con un factor de mejora medio de 6,13x y mediana de 2,16x respecto al baseline round-to-nearest. El bloque 39 presenta una degradacion notablemente superior a la mediana (unas 39 veces), lo que el autor senala como punto a vigilar aunque lo considera aceptable para la mayoria de usos.

## Capacidades

- Generacion de texto y completado autoregresivo a partir de texto crudo, al ser un modelo base sin ajuste instructivo.
- Razonamiento y conocimiento general heredados del checkpoint Mistral Small 24B Base 2501, sin datos de evaluacion publicados en esta ficha.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible (el modelo base no es instructivo y la model card no lo declara).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; el resto de idiomas no esta documentado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia optimizada en CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU Intel (OpenVINO), segun declara el autor.

## Casos de uso

- Completado de texto en aplicaciones locales sobre CPU Intel: el modelo puede ejecutarse en equipos sin GPU dedicada gracias a la cuantizacion INT4 y a la ruta intel-extension-for-pytorch, ideal para prototipos y herramientas de escritorio.
- Generacion aumentada por recuperacion (RAG) en ingles: al ser un modelo base, encaja como generador de respuestas a partir de contexto recuperado, siempre que se construya un prompt de completado adecuado y se validen las respuestas.
- Procesamiento por lotes de texto en servidores con CPU: la reduccion de memoria frente a bfloat16 permite ejecutar tareas de completado a gran escala en infraestructura sin aceleradores, con el ahorro de coste asociado.
- Despliegue en portatiles con Core Ultra y NPU AI Boost: mediante OpenVINO se puede aprovechar la NPU para inferencia de baja potencia en asistentes de escritura o autocompletado offline.
- Evaluacion y experimentacion con cuantizacion: el repositorio incluye la receta de replicacion completa (auto-round-pipeline y llamada directa a AutoRound), lo que lo hace util como referencia para estudiar el impacto de W4G64 asimetrico en un modelo de 24B.
- Filtrado y clasificacion de texto mediante completado: tareas de etiquetado o extraccion donde el modelo base se usa con prompts de completado y verificacion posterior, adecuadas por el bajo coste de inferencia en CPU.
- Base para ajuste fino posterior: al conservar la licencia Apache 2.0 y el formato AutoGPTQ, puede servir como punto de partida para experimentos de adaptacion, aunque la cuantizacion limita la calidad frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas internas de reconstruccion de la cuantizacion (perdida por bloque), no evaluaciones de calidad downstream como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 17,4 GB en disco, lo que da una referencia del orden de magnitud de los pesos INT4, pero el autor no publica cifras de VRAM ni de memoria RAM necesaria.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor orienta el artefacto a CPU Intel, iGPU Arc y NPU Intel, no a GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no confirmada. El formato AutoGPTQ es compatible con GPUs NVIDIA en general, pero esta cuantizacion concreta no ha sido validada por el autor en ese hardware.
- Opciones de despliegue: transformers (ejemplo incluido en la model card), intel-extension-for-pytorch para CPU e iGPU Arc, OpenVINO para NPU Intel y text-generation-inference segun los tags. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El autor afirma una aceleracion de 2-3x respecto a la version sin cuantizar, sin especificar hardware ni condiciones de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Esta ficha (Mistral Small 24B Base 2501 INT4 AutoGPTQ) | No verificado (nombre comercial 24B) | No disponible | INT4, gs64, asimetrica, AutoRound | Apache 2.0 | Orientado a CPU/iGPU/NPU Intel; sin benchmarks publicados |
| mistralai/Mistral-Small-24B-Base-2501 (original) | No disponible en esta ficha | No disponible | bfloat16 | Apache 2.0 | Checkpoint de referencia sin comprimir; mayor precision y mayor huella de memoria |
| Otras cuantizaciones INT4 del mismo modelo base | No verificado | No disponible | INT4 (GPTQ, AWQ u otras) | Apache 2.0 | No se dispone de datos comparativos de calidad ni de rendimiento en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- Es un modelo base, no instructivo: no sigue instrucciones de forma fiable y requiere prompts de completado; no debe usarse directamente como asistente conversacional sin ajuste o ingenieria de prompts.
- Perdida de calidad por cuantizacion: el autor reconoce una ligera caida de precision en W4G64; el bloque 39 muestra una degradacion de aproximadamente 39 veces la mediana de perdida, lo que puede afectar a las capas finales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad publicadas para esta cuantizacion.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base, sin auditoria publicada.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta verificado y podria degradarse adicionalmente por la cuantizacion.
- Contexto: longitud no documentada, por lo que no se puede garantizar el comportamiento en ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad del despliegue recae en el usuario.
- El autor declara inference: false en los metadatos, lo que puede indicar que el artefacto no esta pensado para su uso directo en el pipeline de Hugging Face sin configuracion adicional.
- Validacion limitada a hardware Intel: no hay evidencia de que funcione correctamente en GPU NVIDIA o AMD con las herramientas habituales (vLLM, TGI) sin pruebas adicionales.
- Fecha de creacion futura (2026-12-14) en los metadatos, lo que sugiere que el artefacto puede ser reciente o que los metadatos no son fiables; conviene verificar el estado del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int4-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- auto-round-pipeline (receta de replicacion citada por el autor): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
