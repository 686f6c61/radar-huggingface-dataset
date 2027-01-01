# claaat/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario claaat. El repositorio pone a disposicion del usuario final variantes cuantizadas de 2,30 GB a 4,48 GB (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) listas para su uso en llama.cpp, Ollama y LM Studio, con una matriz de importancia ("imatrix") aplicada a todas las tallas inferiores a Q8_0. Con 4.205.751.296 parametros en peso completo, es un modelo de 4B orientado a generacion de texto conversacional.

Su relevancia practica radica en la metodologia de cuantizacion: el autor mide la divergencia KL frente al modelo original sobre 20.440 tokens y reporta que su Q4_K_M tiene una distancia de 0,0172 frente a los 0,0296 de la mezcla estandar de llama.cpp, una reduccion del 42%. Esta documentacion permite elegir el compromiso tamano-calidad con datos cuantitativos en lugar de estimaciones. El repositorio se publico el 1 de enero de 2027 y Practicamente no tiene traccion todavia (0 descargas, 0 likes), por lo que debe considerarse una cuantizacion no oficial de un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; transformers/text-generation) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF, con imatrix en todas las inferiores a Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo total: 16,1 GB |

## Arquitectura y entrenamiento

La informacion disponible corresponde unicamente a la cuantizacion, no al entrenamiento del modelo base. El modelo original Qwen/Qwen3.5-4B es un modelo de generacion de texto de aproximadamente 4,2B parametros; su arquitectura interna (transformer denso, atencion lineal, MoE u otra) y sus datos de entrenamiento no se detallan en la model card, que delega todo el credito en los autores originales de Qwen. Por tanto, el numero de tokens, la composicion del dataset y el uso de RLHF/DPO son "no disponible".

Sobre la cuantizacion, el autor indica que utilizo llama.cpp build b13865 y una matriz de importancia (imatrix) para todas las tallas por debajo de Q8_0. En lugar de aplicar un reparto fijo de bits por tipo de tensor, midio el "dano" de cada matriz y asigno mas bits a los tensores sensibles. El test de comparacion se realizo sobre 20.440 tokens de Wikipedia, preguntas en varios idiomas, instrucciones y tareas de Python, sin reutilizar el texto de test para construir los ficheros. El resultado verificado frente a la mezcla estandar de llama.cpp es significativo: el Q4_K_M del repositorio queda en una distancia de 0,0172 frente a 0,0296 del estandar; Q3_K_M en 0,0465 frente a 0,1112; Q5_K_M en 0,0101 frente a 0,0137; y Q6_K en 0,0059 frente a 0,0095. Frente al repositorio de unsloth (mismo modelo), su Q4_K_M es ligeramente mejor en distancia (0,0172 frente a 0,0290) con el mismo tamano (2,74 GB).

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation; tag conversational).
- Razonamiento y respuesta a instrucciones: la model card indica que el test de evaluacion incluye instrucciones y tareas de Python.
- Codigo: se evalua con tareas de Python, aunque no se especifican benchmarks de programacion.
- Multilingue: el test de cuantizacion incluye preguntas en varios idiomas, pero no hay lista oficial de idiomas soportados (no disponible).
- No hay soporte documentado de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se mencionan modos especiales (thinking, vision, audio) ni etiquetas think en la model card.

## Casos de uso

- Asistente conversacional local en portatil o mini-PC: la variante Q4_K_M de 2,74 GB cabe en 4-8 GB de VRAM o incluso en CPU, permitiendo un chat multi-turno sin conexion en equipos sin GPU dedicada.
- Generacion y completado de codigo en entornos con restricciones de red: el test del autor incluye tareas de Python y el fichero Q5_K_M (3,09 GB) equilibra fidelidad (95,5% de misma siguiente palabra) y tamano para informacion de desarrollo aislada.
- Integracion en aplicaciones via llama.cpp u Ollama: los comandos documentados (`llama-cli -hf claaat/Qwen3.5-4B-GGUF:Q4_K_M` y `ollama run hf.co/claaat/Qwen3.5-4B-GGUF:Q4_K_M`) permiten levantar un endpoint local compatible en pocos minutos.
- Prototipado de agentes simples con poca ventana: al ser un modelo de 4B, es adecuado para tareas encadenadas cortas en las que no se requiere contexto largo ni razonamiento avanzado, con bajo coste de inferencia.
- Sustitucion de modelos de mayor tamano en entornos embebidos (Raspberry Pi, Jetson, portatiles sin GPU): la variante Q3_K_M (2,30 GB) es la opcion minima, con 89,9% de coincidencia con el original en la siguiente palabra, suficiente para clasificacion o resumen.
- Evaluacion de cuantizaciones en un pipeline de ML: el repositorio sirve como material de comparacion para medir el efecto de distintas cuantizaciones sobre la calidad de salida antes de elegir un fichero para produccion.
- Chat offline con privacidad total: al ejecutarse en local con llama.cpp, los datos no salen del equipo, lo que encaja en entornos sanitarios o juridicos donde se usan modelos pequenos para tareas de redaccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion frente al original:

| Fichero | Tamano | Distancia (KL, menor es mejor) | Misma siguiente palabra |
|---|---|---|---|
| Q3_K_M | 2,30 GB | 0,0465 | 89,9% |
| Q4_K_M | 2,74 GB | 0,0172 | 93,7% |
| Q5_K_M | 3,09 GB | 0,0101 | 95,5% |
| Q6_K | 3,46 GB | 0,0059 | 96,6% |
| Q8_0 | 4,48 GB | 0,0018 | 98,2% |

Comparativa con la mezcla estandar de llama.cpp (misma talla, misma imatrix):

| Talla | Fichero de claaat | Mezcla estandar |
|---|---|---|
| Q3_K_M | 0,0465 | 0,1112 |
| Q4_K_M | 0,0172 | 0,0296 |
| Q5_K_M | 0,0101 | 0,0137 |
| Q6_K | 0,0059 | 0,0095 |

Comparativa con unsloth/Qwen3.5-4B-GGUF (mismos 20.440 tokens de test):

| Fichero | Tamano | Distancia | Misma siguiente palabra |
|---|---|---|---|
| Q3_K_M | 2,29 GB | 0,0971 | 86,3% |
| Q4_K_M | 2,74 GB | 0,0290 | 92,2% |
| UD-Q4_K_XL | 2,91 GB | 0,0213 | 93,2% |
| Q5_K_M | 3,14 GB | 0,0127 | 94,9% |
| Q6_K | 3,53 GB | 0,0062 | 96,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,3 GB y 4,5 GB segun la cuantizacion, mas el overhead de contexto y KV cache (no se indica la longitud de contexto, por lo que no se puede estimar el KV cache con precision).
- Cabe en GPU consumer: cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060, RTX 2060 6GB) puede ejecutar Q4_K_M o Q5_K_M con holgura; Q8_0 de 4,48 GB cabe en 8 GB. En GPUs de 4 GB, solo caben Q3_K_M y Q4_K_M con contexto corto.
- Tambien funciona en CPU: al ser GGUF con llama.cpp, la inferencia en CPU es viable con Q3_K_M o Q4_K_M para prototipado, aunque el autor no reporta velocidad.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU con 8 GB o mas (RTX 4070, RTX 3070, A10, L4) ejecuta el modelo con margen.
- Opciones de despliegue: llama.cpp (b13865 o posterior), Ollama, LM Studio. Comandos documentados: `llama-cli -hf claaat/Qwen3.5-4B-GGUF:Q4_K_M` y `ollama run hf.co/claaat/Qwen3.5-4B-GGUF:Q4_K_M`. No se menciona vLLM ni TGI (el formato GGUF no es el nativo de esas herramientas).
- Latencia y throughput: no disponibles. El autor indica explicitamente que no midio velocidad ni probo textos largos.
- Requisito de version: es obligatorio usar llama.cpp posterior al 12 de noviembre de 2026, porque las versiones anteriores no leen las matrices unidas de este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/Qwen3.5-4B-GGUF | 4,2B | no disponible | GGUF (5 cuantizaciones) | Apache-2.0 | Hugging Face, 0 descargas |
| unsloth/Qwen3.5-4B-GGUF | 4,2B | no disponible | GGUF | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (original) | 4,2B | no disponible | safetensors (no confirmado) | Apache-2.0 | Hugging Face |

La diferencia medible entre las dos cuantizaciones es la distancia KL reportada por el autor (0,0172 en Q4_K_M frente a 0,0290 de unsloth), con tamanos equivalentes. El original se distribuye como modelo base; el repositorio analizado solo anade las cuantizaciones GGUF preparadas para llama.cpp, Ollama y LM Studio.

## Limitaciones y advertencias

- No es una release oficial de los autores del modelo original: todos los creditos corresponden a Qwen/Qwen3.5-4B y la cuantizacion es un trabajo de terceros.
- La distancia de cuantizacion mide la fidelidad al original, no la calidad de las respuestas.
- No se midieron velocidad ni comportamiento en textos largos: el rendimiento en contexto extendido es desconocido.
- Solo texto: no hay ficheros para imagenes ni audio en este repositorio.
- Riesgo de contaminacion: el autor advierte de que el modelo puede haber aprendido de los textos publicos usados en el test; esto afecta por igual a todos los ficheros.
- Compatibilidad de version: las matrices unidas requieren llama.cpp posterior al 12 de noviembre de 2026; con versiones anteriores los ficheros no se leen.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos, pero el repositorio en si tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.
- Idiomas, longitud de contexto y sesgos del modelo base no estan documentados en la informacion disponible; no hay datos sobre alucinacion especificos de esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/claaat/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion comparable de unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
