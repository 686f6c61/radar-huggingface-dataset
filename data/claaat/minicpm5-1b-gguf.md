# claaat/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base openbmb/MiniCPM5-1B, publicada por el usuario claaat. El modelo original, desarrollado por OpenBMB, es un transformer de 1.080.632.832 parametros (aproximadamente 1,08 mil millones) orientado a generacion de texto y conversacion, con licencia Apache-2.0.

La relevancia de esta publicacion radica en el metodo de cuantizacion: el autor ha utilizado llama.cpp (build b13865) junto con una importance matrix (imatrix) ajustada por tamaño, asignando mas bits a las matrices mas sensibles. Segun la model card, el archivo Q4_K_M resultante presenta una distancia (divergencia KL) de 0,0397 respecto al original, frente a 0,0762 del mix habitual de llama.cpp del mismo tamaño, lo que supone una reduccion del 48%. Frente a la cuantizacion Q4_K_M publicada por el propio autor original (openbmb/MiniCPM5-1B-GGUF), la distancia es de 0,0397 frente a 0,0888.

El repositorio ocupa 4,1 GB en total y ofrece cinco tamanos de cuantizacion (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) pensados para su uso en llama.cpp, Ollama y LM Studio. Los datos de contexto, idiomas y arquitectura interna del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible; modelo base openbmb/MiniCPM5-1B) |
| Parametros totales | 1.080.632.832 (aprox. 1,08 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-1B es un transformer de 1,08 mil millones de parametros. La informacion proporcionada no detalla su arquitectura interna (numero de capas, dimensiones, mecanismo de atencion, posible atencion lineal o hibridaciones), ni el dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: el autor utilizo llama.cpp (build b13865) con una importance matrix para todos los tamanos por debajo de Q8_0, midio el daño de cada matriz y asigno mas bits a las mas sensibles. El test de evaluacion cubre 20.440 tokens de texto (Wikipedia, preguntas en varios idiomas, instrucciones y tareas de Python), sin usar texto de test para construir los archivos. La metrica de distancia es la divergencia KL respecto al modelo original (menor es mejor) y se complementa con el porcentaje de veces que el archivo y el original eligen la misma siguiente palabra.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante archivos GGUF.
- Descarga directa con `llama-cli -hf claaat/MiniCPM5-1B-GGUF:Q4_K_M` y con `ollama run hf.co/claaat/MiniCPM5-1B-GGUF:Q4_K_M`.
- Solo texto: no hay archivos para imagenes ni audio en este repositorio.
- Soporte de tool calling, function calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada sobre este modelo.

## Casos de uso

- Inferencia local en portatiles y equipos sin GPU dedicada: los tamanos Q3_K_M (0,58 GB) y Q4_K_M (0,69 GB) permiten ejecutar el modelo en CPU con llama.cpp o Ollama, siendo Q4_K_M la opcion recomendada por el autor para no especialistas.
- Prototipado rapido de aplicaciones conversacionales: la integracion con LM Studio y Ollama permite cargar el modelo con un comando y probar conversaciones multi-turno antes de comprometerse con infraestructura de produccion.
- Despliegue en dispositivos de borde o contenedores con memoria limitada: Q8_0 (1,15 GB) ofrece una fidelidad del 97,6% respecto al original en la siguiente palabra, adecuada cuando se dispone de aproximadamente 1,5 GB de RAM o VRAM.
- Evaluacion comparativa de cuantizaciones: las metricas de distancia KL y coincidencia de siguiente palabra publicadas permiten elegir el tamano segun el trade-off memoria/fidelidad en pipelines de investigacion.
- Integracion en aplicaciones de escritorio (por ejemplo, plugins de editores o asistentes locales) que requieren un modelo de ~1 B con licencia Apache-2.0 y bajo consumo de recursos.
- Generacion de texto offline en entornos con restricciones de conectividad o privacidad, ejecutando el archivo GGUF en local sin llamadas a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Archivo | Tamano | Distancia al original (KL, menor es mejor) | Misma siguiente palabra |
|---|---|---|---|
| MiniCPM5-1B-Q3_K_M.gguf | 0,58 GB | 0,0870 | 83,4% |
| MiniCPM5-1B-Q4_K_M.gguf | 0,69 GB | 0,0397 | 88,4% |
| MiniCPM5-1B-Q5_K_M.gguf | 0,79 GB | 0,0162 | 92,0% |
| MiniCPM5-1B-Q6_K.gguf | 0,89 GB | 0,0073 | 94,6% |
| MiniCPM5-1B-Q8_0.gguf | 1,15 GB | 0,0015 | 97,6% |

Comparacion con el mix habitual de llama.cpp (misma metrica):

| Tamano | Archivo del autor | Mix habitual |
|---|---|---|
| Q3_K_M | 0,0870 | 0,2362 |
| Q4_K_M | 0,0397 | 0,0762 |
| Q5_K_M | 0,0162 | 0,0240 |
| Q6_K | 0,0073 | 0,0102 |

Comparacion con el GGUF oficial de openbmb/MiniCPM5-1B-GGUF:

| Archivo | Tamano | Distancia al original | Misma siguiente palabra |
|---|---|---|---|
| MiniCPM5-1B-Q4_K_M.gguf (openbmb) | 0,69 GB | 0,0888 | 83,0% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (el peso ocupa el archivo mas una sobrecarga de contexto y runtime): Q3_K_M ~0,6 GB, Q4_K_M ~0,7 GB, Q5_K_M ~0,8 GB, Q6_K ~0,9 GB, Q8_0 ~1,15 GB; con contexto y KV cache anadidos, se recomienda reservar aproximadamente 0,5-1 GB extra.
- GPU recomendadas: por el tamaño reducido del modelo, cabe en practicamente cualquier GPU consumer (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB) y tambien en GPUs de datacenter (A100, H100) aunque su uso no es necesario para 1 B de parametros.
- Cabe en GPU consumer: si, todos los tamanos caben en GPU consumer de 4 GB o mas en VRAM.
- Opciones de despliegue: llama.cpp (build b13865 fue el usado para crear los archivos), Ollama y LM Studio, indicados explicitamente en la model card.
- Latencia y throughput: no disponible (el autor indica que no midio la velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| claaat/MiniCPM5-1B-GGUF | 1,08 B | GGUF | No disponible | Q3_K_M a Q8_0 | Apache-2.0 | Hugging Face (0 descargas) |
| openbmb/MiniCPM5-1B-GGUF | 1,08 B (base) | GGUF | No disponible | Q4_K_M reportado | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-1B (base) | 1,08 B | safetensors (original) | No disponible | No aplica | Apache-2.0 | Hugging Face |

La diferencia medible entre las dos publicaciones GGUF de 1,08 B esta en la fidelidad tras cuantizar: Q4_K_M de claaat presenta distancia 0,0397 frente a 0,0888 del Q4_K_M de openbmb en el mismo tamano (0,69 GB), y 88,4% frente a 83,0% de coincidencia de siguiente palabra. No se dispone de datos para comparar con otros modelos de ~1 B de parametros.

## Limitaciones y advertencias

- La distancia KL mide cercania al original, no calidad de las respuestas; un modelo base deficiente seguira siendolo tras cuantizar.
- El autor no midio velocidad ni probo textos largos; el rendimiento con contextos extensos no esta verificado.
- Solo texto: no hay archivos para imagenes ni audio.
- Existe riesgo de que el test de evaluacion publique textos que el modelo haya podido aprender (el autor lo senala como caveat para todos los archivos).
- Esta no es una publicacion oficial de los autores del modelo original (OpenBMB); el credito del modelo corresponde a openbmb/MiniCPM5-1B.
- Licencia Apache-2.0: uso comercial permitido con las condiciones de la licencia, sin restricciones adicionales segun la informacion disponible.
- No se dispone de datos sobre sesgos, alucinacion o idiomas soportados mas alla de la mencion a "preguntas en varios idiomas" en el test.
- Riesgo de alucinacion: no evaluado en la model card; el modelo base de 1 B de parametros es propenso a errores factuales, aunque no hay mediciones publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/claaat/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- GGUF oficial del autor original: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
