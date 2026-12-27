# catalyst-cooperative/Qwen4-35B-A3B-oQ2.5h-mtp-text

## Resumen

Qwen4-35B-A3B-oQ2.5h-mtp-text es una cuantizacion de aproximadamente 2,5 bits del modelo Qwen/Qwen4-35B-A3B, creada por Catalyst Cooperative en formato MLX para Apple Silicon. Se trata de un build solo de texto: elimina el codificador de vision del modelo original, lo que ahorra 0,9 GB. Los pesos ocupan 14,2 GB de memoria, a los que se suma una tabla de n-gramas de 12,8 GB que puede residir en el SSD. El repo completo requiere 27 GB de disco.

La cuantizacion oQ2.5h es obra de Jundot, autor de oMLX, y parte de Jundot/Qwen4-35B-A3B-oQ2.5h-mtp, al que se le Ha retirado el codificador de vision sin modificar el resto de pesos. Se conserva la cabeza de prediccion multi-token (MTP), que oMLX aprovecha para acelerar la generacion.

Su relevancia es de nicho pero concreta: Catalyst Cooperative publica datos abiertos sobre el sistema energetico estadounidense y desarrolla agent skills para que agentes de IA consulten esos datos. Este build es, de momento, el modelo mas pequeno que emplean en sus pruebas de regresion de calidad con agentes, sustituyendo a su build de 8 bits de Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de Qwen/Qwen4-35B-A3B); nombres de arquitectura en tags: qwen4_moe |
| Parametros totales | 35B segun el nombre del modelo base; el recuento de parametros no esta verificado |
| Parametros activos | 3B segun el nombre del modelo base (A3B); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.5h (aprox. 2,5 bits, formato oQh / oqh-trellis); pesos en aproximadamente 14,2 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX, safetensors; incluye tabla de n-gramas de 12,8 GB para offload en SSD |
| Biblioteca | mlx |
| Requiere | oMLX 0.8.6rc2 o posterior (otros servidores MLX no cargan el formato oQh) |
| Tamano del repo | 27,0 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura del identificador. Esta ficha no dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La unica innovacion tecnica documentada en este build es la conservacion de la cabeza MTP (multi-token prediction), que oMLX usa con la opcion Lightning MTP para acelerar la generacion.

La cuantizacion oQ2.5h distribuye los bits de forma no uniforme y emplea el formato oQh con codificacion trellis. La model card remite a Jundot/Qwen4-35B-A3B-oQ2.5h-mtp para conocer el reparto exacto de bits y la deriva respecto al modelo original. Ademas, el build incorpora una tabla de n-gramas de 12,8 GB que oMLX puede mantener en el SSD (SSD N-gram Offload). Los archivos Python del tokenizer son los originales del modelo base y no se han modificado; oMLX 0.8.9 los carga sin la opcion Trust Remote Code.

## Capacidades

- Generacion de texto, unica modalidad: el codificador de vision se ha eliminado y este build no lee imagenes ni video.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas en esta ficha; la model card remite a la del modelo original para habilidades y limites.
- Uso como agente: Catalyst Cooperative lo ha evaluado en tareas de respuesta a preguntas sobre datos energeticos mediante llamadas a herramientas (tool calling), con resultados que superan a su build de 8 bits de Qwen3.5-9B.
- Modo thinking: no disponible.
- Capacidades multilingues: no disponibles.
- Prediccion multi-token (MTP) para decodificacion acelerada en oMLX.

## Casos de uso

- Agentes sobre datos energeticos: preguntas en lenguaje natural contra catalogos y conjuntos de datos de Catalyst Cooperative mediante herramientas; el modelo fue seleccionado precisamente por dar mas respuestas correctas y completas que un 9B en 8 bits.
- Ejecucion local en Apple Silicon: despliegue en un Mac con 32 GB o mas de memoria unificada mediante oMLX, sin depender de APIs hospedadas, para equipos que requieren soberania de datos.
- Analisis de informes y documentos tecnicos de texto largo: la ventana de contexto no esta documentada, pero el formato oQh incluye offload de la tabla de n-gramas y MTP para reducir latencia en prompts extensos.
- Automatizacion de consultas a APIs mediante tool calling en pipelines internos, donde el modelo traduce peticiones a llamadas de funcion.
- Regresion de calidad de agent skills: usar el build como cota inferior de una matriz de modelos de distintos tamanos para medir degradacion al reducir parametros.
- Prototipado de asistentes con requisitos de licencia permisiva (Apache 2.0) y ejecucion en hardware de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unica referencia comparativa de la model card: en las pruebas de Catalyst Cooperative sobre preguntas de datos energeticos con llamadas a herramientas, este build dio mas respuestas correctas y completas que su build de 8 bits de Qwen3.5-9B, y leyo aproximadamente un tercio de los tokens o menos. No se publican cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Memoria: los pesos ocupan 14,2 GB; la tabla de n-gramas suma 12,8 GB (puede quedarse en el SSD con SSD N-gram Offload). Disco: 27 GB.
- Equipos Apple Silicon: un Mac de 16 GB no puede mantener los pesos en memoria; oMLX ofrece MoE Expert Offload hacia SSD, pero la model card advierte de que ralentiza el modelo varias veces, especialmente con prompts largos, y solo se ha probado limitando memoria en un Mac mayor.
- Con 48 GB de memoria o mas se recomienda desactivar SSD N-gram Offload: en sus pruebas la lectura de prompts fue aproximadamente un 25% mas rapida.
- GPU NVIDIA o AMD: no disponible; el formato oQh solo es cargable por oMLX, segun la model card.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior (0.8.9 sin Trust Remote Code). vLLM, llama.cpp, Ollama y TGI no soportan este formato.
- Latencia y throughput: no disponibles en cifras; solo las mejoras relativas citadas (MTP, offload y lectura de prompts).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5h-mtp-text (este) | 35B MoE, ~3B activos (no verificado) | no disponible | MLX oQh / oMLX | Apache 2.0 | Solo texto; ~14,2 GB de pesos + 12,8 GB de n-gramas |
| Qwen/Qwen4-35B-A3B (original) | 35B MoE, ~3B activos | no disponible | safetensors / MLX | Apache 2.0 | Incluye codificador de vision; pesos a mayor precision |
| Jundot/Qwen4-35B-A3B-oQ2.5h-mtp | 35B MoE | no disponible | MLX oQh / oMLX | Apache 2.0 | Misma cuantizacion con vision (0,9 GB mas) |
| catalyst-cooperative/Qwen3.5-9B-oQ8e-mtp-text | 9B | no disponible | MLX / oMLX | Apache 2.0 | 8 bits; usado antes como referente pequeno; en sus pruebas rindio peor y consumio mas tokens |

## Limitaciones y advertencias

- Solo texto: sin soporte de imagenes ni video; cualquier flujo que dependa del codificador de vision falla en este build.
- Dependencia estricta de oMLX (0.8.6rc2 o posterior); no es cargable en ecosistemas MLX ni en servidores clasicos.
- Cuantizacion agresiva de 2,5 bits: la model card remite a la del modelo de Jundot para conocer la deriva respecto al original; en tareas sensibles a precision conviene validar frente a pesos de mayor bit.
- La tabla de n-gramas anade 12,8 GB de E/S o de RAM; sin 48 GB de memoria los prompts se leen mas despacio.
- No cabe en Macs de 16 GB; el MoE Expert Offload es experimental y ralentiza varias veces.
- Sin datos sobre sesgos, alucinacion, idiomas soportados ni contexto maximo; no disponibles.
- Licencia Apache 2.0 con enlace a la licencia del modelo base; sin restricciones comerciales conocidas.
- Repo de 27 GB en disco; descargas y almacenamiento a tener en cuenta.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el.

## Enlaces

- https://huggingface.co/catalyst-cooperative/Qwen4-35B-A3B-oQ2.5h-mtp-text
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2.5h-mtp
- https://github.com/jundot/omlx
- https://huggingface.co/catalyst-cooperative
- https://docs.catalyst.coop/agent-skills/
- https://huggingface.co/catalyst-cooperative/Qwen3.5-9B-oQ8e-mtp-text
- https://github.com/catalyst-cooperative/agent-skills/issues/92
