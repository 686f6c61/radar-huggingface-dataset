# Muath-S-Alshammari/daleel-qwen3.5-9b-nf4

## Resumen

`Muath-S-Alshammari/daleel-qwen3.5-9b-nf4` es una copia cuantizada a 4 bits NF4 de `Qwen/Qwen3.5-9B` (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), publicada por Muath-S-Alshammari como artefacto listo para cargar del proyecto Daleel. El modelo base es un transformer de Qwen con 9.000 millones de parametros nominales segun el nombre del checkpoint, y esta copia conserva unicamente la parte textual (`Qwen3_5ForCausalLM`), sin las ramas de imagen y video del modelo original.

La cuantizacion se aplico con bitsandbytes a todas las capas lineales salvo la cabeza de salida, en NF4 con doble cuantizacion y `compute_dtype` en bfloat16, sin ningun tipo de ajuste fino posterior. El objetivo es acelerar la carga del modelo en la demo Daleel, que responde preguntas en arabe sobre derecho laboral saudita a partir de articulos recuperados.

Su relevancia practica es acotada pero util: el autor verifico que los 1667 tensores del repositorio coinciden en dtype, forma y sha256 con los obtenidos al cuantizar el modelo original en el momento de cargarlo, y que con decodificacion greedy el texto generado en 5 preguntas de desarrollo es identico byte a byte al del camino de carga upstream. Es, por tanto, un espejo reproducible de una configuracion de cuantizacion concreta, no un modelo refinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForCausalLM` (solo componente de texto) |
| Parametros totales | 9.000 millones nominales segun el nombre del checkpoint; recuento de parametros sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes), con doble cuantizacion, almacenamiento uint8 y computo en bfloat16 |
| Idiomas soportados | No disponible en la model card; las etiquetas incluyen `arabic` |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (repositorio de transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen3.5-9B: un transformer causal de 9.000 millones de parametros nominales, del que esta reproduccion incluye exclusivamente la torre de texto. No se han publicado en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, datos de preentrenamiento, composicion del corpus ni sobre etapas de alineamiento como RLHF o DPO.

La intervencion realizada sobre el modelo upstream es una cuantizacion post-entrenamiento con bitsandbytes: se convierten a 4-bit NF4 todas las capas lineales excepto la cabeza de salida, se activa la doble cuantizacion de los parametros de cuantizacion y se fija bfloat16 como dtype de computo. El proceso se hizo con transformers 5.27.1, bitsandbytes 0.51.0 y torch 2.15.0+cu134. Los limites de cuantizacion se guardan en `config.json`, por lo que no hace falta pasar una `BitsAndBytesConfig` al cargar el modelo. No hay fine-tuning ni modificacion de los pesos fuera de la propia cuantizacion.

## Capacidades

- Generacion de texto autorregresiva en el componente de texto del modelo base.
- Respuesta a preguntas en arabe dentro del dominio del corpus recuperado de la demo Daleel.
- Generacion con citacion de articulos proporcionados como contexto, segun el diseno de la demo.
- Control de admision o rechazo de consultas ("gate decisions") en el pipeline de la demo, tal como se describe en la verificacion.
- No incluye el procesamiento de imagen ni de video del modelo upstream.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles mas alla de la etiqueta `arabic`; el modelo base declara el conjunto completo de idiomas de Qwen.

## Casos de uso

- Prototipo de investigacion en consultas legales en arabe: el modelo esta pensado para responder preguntas sobre derecho laboral saudita a partir de articulos recuperados, y su cuantizacion reduce el coste de carga en equipos modestos.
- Evaluacion reprodudible de cuantizacion: sirve para comparar el comportamiento de NF4 frente a la cuantizacion al vuelo, ya que el autor documenta hashes por tensor y equivalencia byte a byte en una muestra de 5 preguntas.
- Despliegue en una unica GPU de consumo para demos interactivas, aprovechando que la configuracion de cuantizacion va embebida en `config.json` y evita logica extra de carga.
- Sistema de preguntas y respuestas documentales con citas, cuando se dispone de un retriever previo que inyecta los articulos en el contexto del prompt.
- Entorno de investigacion comparativa de pipeline RAG en arabe, con la limitacion de que el autor solo verifico el comportamiento en 5 preguntas sin casos de rechazo.
- Formacion y pruebas de integracion de pipelines basados en transformers con `Qwen3_5ForCausalLM`, dado que el repositorio se limita al modelo de texto y simplifica el envoltorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada es de equivalencia funcional: coincidencia de sha256, dtype y forma en 1667 tensores, y texto generado byte a byte identico al del modelo upstream cuantizado al cargar, sobre 5 preguntas de desarrollo de Daleel con decodificacion greedy. El autor advierte explicitamente de que esas comprobaciones no demuestran la correccion de las respuestas. Ambas se ejecutaron en una RTX 4070.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 7,7 GB, dato que no debe interpretarse como requisito de VRAM. Con pesos 4-bit NF4, un modelo de 9.000 millones de parametros nominales exige aproximadamente 5-6 GB solo para pesos, mas cache KV y activaciones; esta estimacion es orientativa y no proviene de la model card.
- GPU recomendadas: no especificadas por el autor. Las pruebas de verificacion se realizaron en una NVIDIA RTX 4070, lo que indica que el repositorio se cargo en una GPU de consumo con 12 GB en ese entorno, con un unico `cuda:0` como `device_map`.
- Compatibilidad con GPU de consumo: utilizable en tarjetas con capacidad bfloat16, como RTX 30xx y 40xx, siempre que se reserve memoria suficiente para KV cache y secuencias largas.
- Opciones de despliegue: `transformers` con bitsandbytes es la via documentada. No hay pesos GGUF en el repositorio, por lo que llama.cpp y Ollama no son aplicables sin una conversion adicional. No se mencionan vLLM ni TGI, y la cuantizacion NF4 de bitsandbytes no esta soportada de forma general por esas motorizaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Muath-S-Alshammari/daleel-qwen3.5-9b-nf4` | 9.000 millones nominales, 4-bit NF4 | No disponible | Equivalencia byte a byte con el upstream cuantizado al cargar en 5 preguntas | Apache-2.0 | Hugging Face, repositorio de 7,7 GB |
| `Qwen/Qwen3.5-9B` (upstream) | 9.000 millones nominales | No disponible | Referencia de comparacion; sin datos de benchmarks en esta ficha | Apache-2.0 | Hugging Face |
| Otras copias NF4 de Qwen3.5-9B | Identicas en arquitectura | No disponible | No disponible | Apache-2.0 si son derivados sin cambios de licencia | No identificadas en la informacion proporcionada |

## Limitaciones y advertencias

- El proposito declarado es un prototipo de investigacion; no es asesoramiento legal ni un sistema oficial.
- El modelo puede dar respuestas incorrectas o citar articulos equivocados, segun la propia model card.
- La verificacion de la cuantizacion cubre 5 preguntas de desarrollo con decodificacion greedy y ninguna de ellas fue rechazada, por lo que no se evaluaron casos de rechazo.
- No se ha evaluado el modelo para ningun uso distinto del descrito, y las limitaciones del modelo upstream se aplican igualmente.
- Solo contiene la parte textual del modelo original: no hay imagen ni video.
- No hay informacion sobre sesgos, longitud de contexto, listado de idiomas o riesgo de alucinacion distinto del advertido.
- Requisitos de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y conservacion del fichero `LICENSE`. El `LICENSE` del modelo upstream se incluye sin cambios.
- El recuento de parametros y el numero de descargas y likes son base de datos no verificada o nulos (0 descargas y 0 likes en el momento de la consulta), por lo que la disponibilidad de soporte de la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Muath-S-Alshammari/daleel-qwen3.5-9b-nf4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision del modelo base citada en la model card: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
- Ficheros del repositorio relevantes: `config.json`, `tensor_hashes.json`, `LICENSE`
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
