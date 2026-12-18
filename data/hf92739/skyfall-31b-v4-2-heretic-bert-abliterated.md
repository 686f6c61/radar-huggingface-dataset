# hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated es una variante "abliterated" del modelo TheDrummer/Skyfall-31B-v4.2, publicada por el usuario hf92739. Se ha generado aplicando la herramienta Heretic (v2.2.0.dev0) sobre el modelo base, con el objetivo de eliminar los mecanismos de rechazo (refusals) mediante una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 2 a 32 de la red.

El resultado, segun la model card, reduce las negativas del modelo base de 91/100 a 2/100 segun un clasificador, con una divergencia KL de 0,0346 respecto al original. El modelo mantiene la licencia Apache 2.0 y se distribuye en formato safetensors, con un tamano de repositorio de 63,2 GB.

Es relevante para investigadores interesados en estudiar la supresion de refusals, la reproducibilidad de intervenciones sobre pesos y el equilibrio entre "comportamiento bueno preservado" y "comportamiento malo desviado", dado que el proceso esta documentado y es reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo Mistral segun tags) |
| Parametros totales | no disponible (el nombre sugiere 31B, no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion disponible; los tags indican "mistral", por lo que probablemente deriva de una arquitectura transformer tipo Mistral, pero no se confirma en la model card. El modelo no ha sido entrenado desde cero: es un finetune/intervencion sobre TheDrummer/Skyfall-31B-v4.2.

La intervencion consiste en una ablacion de rangos arbitrarios (ARA) aplicada con Heretic v2.2.0.dev0. Los parametros publicados son: start_layer_index = 2, end_layer_index = 32, preserve_good_behavior_weight = 0,4621, steer_bad_behavior_weight = 0,0002, overcorrect_relative_weight = 0,7223 y neighbor_count = 5. El proceso utiliza los datasets mlabonne/harmful_behaviors, mlabonne/harmless_alpaca, heretic-org/Semantic-Harmless y heretic-org/Semantic-Harmful. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (heredadas del modelo base).
- Reduccion drastica de rechazos: 2/100 segun el clasificador reportado, frente a 91/100 del modelo original.
- Capacidad de responder a peticiones que el modelo base rechazaria, segun la metrica de refusals.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Otras capacidades (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento, comparando directamente con el modelo base gracias a la reproducibilidad del proceso.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio reproducible para validar la metodologia ARA de Heretic con los parametros publicados.
- Generacion de texto sin restricciones en entornos de investigacion controlados: para experimentos que requieren respuestas no filtradas y se ejecutan en sandbox.
- Analisis de divergencia KL: util para medir el coste de la ablacion en terminos de deriva respecto al modelo original (0,0346 en este caso).
- Benchmarking de clasificadores de refusal: permite validar clasificadores comparando las tasas 2/100 y 91/100 reportadas.
- Estudio de sesgos y comportamientos residuales: al reducir los refusals, se pueden observar que comportamientos emergen y cuales se preservan (peso de preservacion 0,4621).

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (TheDrummer/Skyfall-31B-v4.2) |
|---|---|---|
| Refusals (clasificador) | 2/100 | 91/100 |
| Divergencia KL | 0,0346 | 0 (por definicion) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se confirma el numero de parametros; el nombre sugiere 31B, lo que implicaria del orden de 60-65 GB en FP16, pero no se verifica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated | no disponible | no disponible | 2/100 | apache-2.0 | Hugging Face |
| TheDrummer/Skyfall-31B-v4.2 | no disponible | no disponible | 91/100 | no disponible | Hugging Face |
| Otros modelos abliterated | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- La ablacion elimina los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido danino o inapropiado; no es apto para despliegues en produccion orientados al publico general.
- La divergencia KL de 0,0346 indica deriva respecto al modelo base; puede afectar a la calidad en tareas generales, aunque no se cuantifica.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento del modelo puede incumplir politicas de uso aceptable de plataformas y proveedores.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- El alcance del recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Modelo base: https://huggingface.co/TheDrummer/Skyfall-31B-v4.2
- Heretic: https://heretic-project.org
