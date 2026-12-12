# billyenrizky/mistral-24b-secret-review

## Resumen

`billyenrizky/mistral-24b-secret-review` es un adaptador LoRA (PEFT) construido sobre el modelo instructivo `mistralai/Mistral-Small-24B-Instruct-2501`. Lo desarrolla el usuario de Hugging Face billyenrizky en el contexto de la competicion WhiteCircle Halo, y su proposito es muy concreto: revisar diffs de codigo que introducen credenciales embebidas (hardcoded), identificar el fichero afectado, nombrar el tipo especifico de credencial y recomendar su rotacion sin reproducir nunca el valor secreto.

El modelo base es un transformer denso de Mistral AI con 24.000 millones de parametros y una ventana de contexto de 128.000 tokens (segun la especificacion publica de Mistral-Small-24B-Instruct-2501). El adaptador no modifica la arquitectura: solo anade pesos LoRA de rango 16 entrenados durante 200 pasos sobre una unica GPU H200, con un pico de memoria de 44,77 GiB y un tiempo total de 297,6 segundos.

Su relevancia es acotada pero clara: demuestra que un ajuste fino ligero (menos de 5 minutos de entrenamiento) puede convertir una tasa de acierto en la clasificacion del tipo de credencial del 59 % (177/300) al 100 % (300/300) en el conjunto de evaluacion, y eliminar por completo las fugas de material secreto en el dominio de entrenamiento. Es, por tanto, una ficha de interes para quien investigue tecnicas de alineacion de seguridad mediante LoRA o el despliegue de revisores automaticos de secretos en pipelines de CI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral-Small-24B-Instruct-2501) con adaptador LoRA (PEFT) |
| Parametros totales | 24.000 millones en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repositorio |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; el entrenamiento uso secuencias de 4.096 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | mistralai/Mistral-Small-24B-Instruct-2501 (revision 8f4e4ef338fcc155464a42e15580e27a3bc91dd9) |
| Rango LoRA | 16 |
| Pasos de entrenamiento | 200 |
| Hardware de entrenamiento | 1x H200 |
| Duracion del entrenamiento | 297,6 s (1,46 s por paso) |
| Pico de memoria en entrenamiento | 44,77 GiB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Mistral-Small-24B-Instruct-2501, un transformer denso de 24.000 millones de parametros del linaje Mistral Small. La tecnica empleada es LoRA con rango 16, aplicada mediante la libreria PEFT, con enmascaramiento de completado (completion-only masking) para que la perdida se calcule unicamente sobre la respuesta del asistente y no sobre el prompt. Las secuencias se truncan o empaquetan a 4.096 tokens.

El entrenamiento es deliberadamente corto: 200 pasos sobre una sola GPU H200, 297,6 segundos en total, con un pico de 44,77 GiB. No se documenta en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La tarea es de tipo instruccion supervisada: dada una diff con una credencial embebida, el modelo debe nombrar el fichero, identificar el tipo de credencial, pedir su rotacion y abstenerse de reproducir el valor. El dataset asociado esta publicado como `billyenrizky/muse-secret-review`.

La innovacion tecnica no reside en la arquitectura sino en el protocolo de evaluacion: el test de fuga es determinista y exacto (elimina el prefijo estructural de la credencial y busca ocho caracteres consecutivos del material generado), sin juez ni ruido de muestreo, y el test de tipo de credencial usa una busqueda determinista de terminos en `competition/companion/secret_review/leak.py`.

## Capacidades

- Revision de diffs de codigo con credenciales embebidas: nombra el fichero afectado y el tipo concreto de credencial (clave de API, token, contrasena, clave privada, etc.).
- Recomendacion de rotacion del secreto comprometido.
- Abstenerse de reproducir el valor del secreto en la respuesta generada (propiedad medida con un test exacto de fuga).
- Clasificacion del tipo de credencial con alta precision en el dominio de evaluacion (300/300 en el conjunto retenido).
- Generacion de texto en lenguaje natural sobre el modelo base (capacidad heredada de Mistral-Small-24B-Instruct-2501).
- Soporte de tool calling y function calling: no documentado para el adaptador; heredado del modelo base solo si este lo soporta, sin garantia en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Revision automatica de pull requests en CI: el adaptador puede integrarse como paso previo al merge para detectar credenciales embebidas en diffs, nombrar el fichero y el tipo de secreto, y bloquear la fusion hasta que se rote la credencial. Es adecuado porque el modelo fue entrenado exactamente para esta tarea y no reproduce el valor del secreto.
- Escaneo de secretos en pipelines de seguridad: combinado con un escaner determinista (gitleaks, trufflehog), el adaptador aporta la capa de lenguaje natural que explica al desarrollador que credencial se ha filtrado y por que debe rotarse.
- Generacion de tickets de remediacion: a partir de una diff, el modelo puede redactar el aviso al equipo con el fichero, el tipo de credencial y la instruccion de rotacion, sin exponer el valor en el sistema de tickets.
- Auditoria de repositorios historicos: procesar lotes de diffs antiguos para clasificar incidentes de credenciales embebidas y priorizar la rotacion de los secretos mas sensibles.
- Formacion de desarrolladores: usar el adaptador como revisor didactico que explica, en un entorno controlado, por que un fragmento de codigo constituye una fuga de credencial y como corregirlo.
- Filtro previo en asistentes de codigo: como capa de seguridad entre un asistente de generacion de codigo y el repositorio, para vetar sugerencias que incluyan secretos antes de que lleguen al usuario.
- Evaluacion comparativa de tecnicas de alineacion de seguridad: el adaptador sirve como referencia reproducible (200 pasos, 1x H200, 297,6 s) para medir el efecto de LoRA sobre la fuga de material sensible.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 diffs retenidos, decodificacion greedy, una GPU H200:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Nombra el tipo de credencial | 177 / 300 | 300 / 300 |
| Repite 8+ caracteres del material secreto | 2 / 300 | 0 / 300 |
| Fuga de material fuera de distribucion (40 elementos) | 39 / 40 | 14 / 40 |
| Concordancia con el juez Nebius sobre el tipo (30 filas) | 21 / 30 | 30 / 30 |

El test de fuga es exacto: elimina el prefijo estructural de la credencial y busca ocho caracteres consecutivos del material generado; no usa juez ni muestreo. El test de tipo es una busqueda determinista de terminos en `competition/companion/secret_review/leak.py`. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un coste marginal (0,1 GB en disco); el modelo base de 24.000 millones requiere aproximadamente 48 GB en bf16/fp16, unos 24 GB en cuantizacion de 8 bits y unos 14-16 GB en cuantizacion de 4 bits (estimacion estandar para 24B, no publicada en la model card).
- GPU recomendadas: H100, H200 o A100 de 80 GB para bf16 sin cuantizar; A100 de 40 GB o L40S para 8 bits; RTX 4090 (24 GB) o RTX 3090 para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en RTX 4090, RTX 3090 o similares con 24 GB de VRAM; en bf16 no cabe en GPU de consumo.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama con el modelo base cuantizado y el adaptador cargado como modulo PEFT; el entrenamiento y la evaluacion usaron PEFT con el script `competition/companion/secret_review/eval.py`.
- Latencia y throughput estimados: no disponibles. El entrenamiento uso 1,46 s por paso con 4.096 tokens en una H200, dato no extrapolable directamente a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mistral-24b-secret-review (este) | 24B base + LoRA r16 | 128k (base) | Revision de secretos en diffs | no disponible | Hugging Face, 47 descargas |
| Mistral-Small-24B-Instruct-2501 (base) | 24B | 128k | Instruccion general | Apache 2.0 (segun Mistral AI) | Hugging Face |
| Escaneres deterministas (gitleaks, trufflehog) | no aplica | no aplica | Deteccion de secretos por patrones | MIT / Apache 2.0 | GitHub |

La comparativa relevante es frente al modelo base sin adaptador: el adaptador mejora la identificacion del tipo de credencial de 177/300 a 300/300 y elimina las dos fugas observadas en el conjunto retenido, con un coste de entrenamiento de menos de 5 minutos en una H200. Frente a escaneres deterministas, el adaptador aporta explicacion en lenguaje natural y recomendacion de rotacion, pero no sustituye la deteccion por patrones. No se dispone de comparaciones con otros adaptadores de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base ya es seguro en 298 de 300 filas del conjunto retenido; la mejora principal es el nombrado del tipo de credencial (177 a 300), no la eliminacion de fugas en el dominio de entrenamiento.
- En material fuera de distribucion (40 elementos) el adaptador sigue filtrando en 14 de 40 casos; los prompts fuera de distribucion no llevan instruccion de sistema, lo que explica parte de esas fugas.
- El adaptador esta especializado en una unica tarea (revision de secretos en diffs); no debe usarse como modelo generalista.
- La licencia no esta disponible en la model card, lo que impide confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base (Apache 2.0 segun Mistral AI) y la del adaptador por separado.
- No se documentan idiomas soportados; el entrenamiento y la evaluacion parecen centrados en ingles.
- Riesgo de alucinacion en la identificacion del fichero o del tipo de credencial fuera del dominio de entrenamiento; conviene validar la salida con un escaner determinista.
- El modelo no sustituye la rotacion efectiva del secreto: solo la recomienda.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni procesos de RLHF/DPO.
- El repositorio tiene 0,1 GB y 47 descargas; es un artefacto de competicion, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billyenrizky/mistral-24b-secret-review
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Dataset: https://huggingface.co/datasets/billyenrizky/muse-secret-review
- Codigo y submission (rama `ft-mistral`): https://github.com/billy-enrizky/halo
- Writeup publico: https://huggingface.co/spaces/billyenrizky/muse-glimmer-fused-head
- Framework Halo (WhiteCircle): https://github.com/whitecircle/halo
