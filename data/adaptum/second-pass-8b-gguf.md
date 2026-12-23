# adaptum/second-pass-8b-GGUF

## Resumen

Second Pass 8B es un ajuste fino (fine-tune) de Qwen/Qwen3-8B, publicado por adaptum, orientado a una tarea muy concreta: limpiar dictados cortos en ingles. El modelo elimina arranques falsos, muletillas y repeticiones accidentales, conserva la correccion final del hablante y devuelve unicamente el texto que este queria escribir. Forma parte de Adaptum Companion, una aplicacion de dictado para Mac que ejecuta el modelo en local con llama.cpp.

Se distribuye unicamente como GGUF cuantizado a Q5_K_M (un archivo de 5,85 GB), con 8.190.735.360 parametros en los pesos y alrededor de 6 GB de memoria necesarios en carga. El modelo se entreno con LoRA sobre dictados inventados, promediando y fusionando los adaptadores de tres ejecuciones, y se convirtio despues a GGUF. La licencia es Apache 2.0, la misma que la del modelo base.

Su relevancia es acotada pero clara: demuestra un caso de uso de ajuste fino extremadamente especializado, con un prompt fijo y decodificacion greedy, para una tarea de postprocesado de voz a texto que un modelo generalista suele resolver de forma menos consistente. No es un modelo conversacional ni un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-8B, ajuste fino con LoRA fusionado) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (unica disponible en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de aproximadamente 8.200 millones de parametros, y se ajusta mediante LoRA sobre un conjunto de dictados inventados. Los adaptadores de tres ejecuciones de entrenamiento se promediaron y se fusionaron en los pesos base; posteriormente el modelo resultante se convirtio a GGUF y se cuantizo a Q5_K_M. Segun la model card, no se utilizaron grabaciones ni dictados de personas reales.

El entrenamiento esta ligado a un unico prompt de sistema fijo, que instruye al modelo para eliminar arranques falsos, muletillas y tartamudeos, aplicar la correccion final del hablante, conservar nombres, numeros, matices y citas, corregir puntuacion y mayusculas, y no responder al hablante. El prompt incluye etiquetas think en el turno del asistente, aunque la salida esperada es texto limpio. La model card recomienda decodificacion greedy. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Limpieza de dictados cortos en ingles: eliminacion de arranques falsos, muletillas y repeticiones accidentales.
- Aplicacion de correcciones finales del hablante ("no wait, Tuesday" pasa a "Tuesday").
- Conservacion de palabras, nombres, numeros, matices, citas y alternativas reales del texto original.
- Correccion de puntuacion y mayusculas en el texto resultante.
- Respeto de texto ya fluido: no reescribe dictados que no necesitan cambios.
- No es un modelo de chat ni de proposito general; no se documenta soporte de tool calling, agentes, vision ni audio.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Postprocesado de dictado en aplicaciones de voz a texto: el modelo recibe la transcripcion bruta y devuelve texto escrito limpio, listo para pegar en un documento o correo. Es su caso de uso principal y el que integra Adaptum Companion en Mac con llama.cpp.
- Correccion de notas de reunion: dictados con arranques falsos y autocorrecciones se convierten en actas legibles conservando nombres, cifras y matices, gracias a la instruccion de mantener cada palabra no afectada.
- Entrada de texto por voz en entornos sin conexion: al ser un GGUF Q5_K_M de 5,85 GB, puede ejecutarse localmente en un portatil sin depender de servicios en la nube.
- Normalizacion de transcripciones en pipelines de ASR: se situa como segunda pasada (de ahi el nombre) sobre la salida de un motor de reconocimiento de voz antes de almacenar o procesar el texto.
- Generacion de correos y mensajes dictados: el modelo aplica la correccion final del hablante y corrige puntuacion, lo que resulta adecuado para mensajes cortos de menos de 500 caracteres.
- Prototipado de flujos de limpieza de texto en investigacion: sirve como referencia de ajuste fino con LoRA fusionado y cuantizacion GGUF para una tarea acotada, evaluable con comprobaciones automaticas sobre la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente evaluaciones propias realizadas en Adaptum Companion con comprobaciones de la aplicacion sobre notas inventadas:

| Conjunto de notas | Resultado |
|---|---|
| Notas nuevas que necesitaban correccion | 57 de 60 correctas |
| Notas anteriores que necesitaban correccion | 329 de 366 correctas |
| Notas limpias dejadas tal cual | 393 de 394 |

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 6 GB en carga segun la model card, coherente con un GGUF Q5_K_M de 5,85 GB mas overhead de contexto.
- GPU recomendadas: no se especifican; por tamano, cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090, y en GPUs de datacenter como A100 o H100 con holgura.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6-8 GB de VRAM libres.
- Opciones de despliegue: llama.cpp (metodo documentado por el autor en Adaptum Companion), Ollama y otros runners compatibles con GGUF; vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaptum/second-pass-8b-GGUF | 8.190.735.360 | no disponible | Limpieza de dictados en ingles (prompt fijo) | Apache 2.0 | GGUF Q5_K_M en Hugging Face |
| Qwen/Qwen3-8B | ~8.200 millones | no disponible en esta ficha | Modelo base generalista | Apache 2.0 | Pesos originales en Hugging Face |
| Modelos de correccion gramatical tipo GEC | no disponible | no disponible | Correccion de texto escrito | variable | variable |

La comparativa mas directa es con su propio modelo base: Second Pass 8B hereda arquitectura y licencia de Qwen3-8B, pero restringe su comportamiento a un prompt fijo y a la tarea de limpieza de dictado, por lo que no debe usarse como sustituto generalista de Qwen3-8B. No se dispone de datos de benchmarks que permitan comparar su rendimiento con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo ingles, y evaluado unicamente hasta unos 500 caracteres por dictado.
- Puede eliminar un detalle que el hablante queria conservar: segun la model card, ocurrio en 8 de 700 notas anteriores. Se recomienda comprobar que la respuesta no anade palabras nuevas antes de usarla.
- No es un modelo de chat; su comportamiento depende de un prompt de sistema fijo y de decodificacion greedy, y otros prompts alteran sus respuestas.
- Riesgo de alucinacion o de reescritura no deseada fuera del dominio de dictados cortos en ingles.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial, igual que el modelo base.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la evaluacion publicada es interna del autor, sin benchmarks independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adaptum/second-pass-8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
