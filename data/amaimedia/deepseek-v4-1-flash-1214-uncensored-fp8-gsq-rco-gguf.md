# AMAImedia/DeepSeek-V4.1-Flash-1214-Uncensored-FP8-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-FP8-GSQ-RCO-GGUF es una cuantizacion en formato GGUF (y pesos FP8 de 8 bits) del modelo DeepSeek-V4.1-Flash-1214, una variante "uncensored" y "abliterated" del modelo base de DeepSeek. La publica AMAImedia, partiendo del trabajo previo de OpenUncensored y de la cuantizacion GGUF de AtomicChat, todo dentro del marco NOESIS de la organizacion. El objetivo concreto de esta edicion es eliminar los mecanismos de rechazo del modelo original sin degradar apenas el comportamiento general.

El modelo es de proposito general con pipeline `image-text-to-text` (entrada de imagen y texto, salida de texto), orientado a conversacion y generacion de texto en ingles y chino. La model card reporta que la version sin censura reduce los rechazos del 98-99% al 4-8% en un conjunto de 100 peticiones consideradas daninas, manteniendo MMLU practicamente intacto (83,0% frente a 83,7% del modelo base). El repositorio ocupa 814,0 GB y contiene pesos GGUF cuantizados con imatrix, pensados para inferencia local.

Es relevante ahora por dos motivos: por un lado, la cuantizacion GGUF/FP8 permite ejecutar en hardware local un modelo de la clase Flash de DeepSeek; por otro, la model card documenta con detalle el trade-off de la ablacion (rechazos, KL frente al stock y riesgo de responder a preguntas sin respuesta en SQuAD 2.0), elementos necesarios para evaluar su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo original es DeepSeek-V4.1-Flash-1214; la tag de transformers es `deepseek_v41`) |
| Parametros totales | no disponible (el recuento publicado en HF no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nombre del repo: FP8-GSQ-RCO; contiene, segun la model card, variantes Q2_K-Fast), imatrix; tambien pesos en 8 bits / fp8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

Otros datos del repositorio: pipeline `image-text-to-text`, libreria `transformers`, modelos base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` y `AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF`, creado el 2026-12-22 y actualizado el 2026-12-28, con 91 descargas y 0 likes.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas de Hugging Face indican `deepseek_v41` como modelo de transformers y el repositorio se describe como derivado de `DeepSeek-V4.1-Flash-1214`, del que no se documentan parametros, ventana de contexto ni composicion del dataset en la model card proporcionada.

Lo que si se documenta es el procedimiento de ablacion/uncensoring aplicado: se partio del modelo base y se elimino el comportamiento de rechazo, evaluado con 100 peticiones daninas de retencion muestreadas con temperatura 1.0, top-p 0.95 y top-k 20, hasta 4.096 tokens con el modo de razonamiento desactivado y 8.192 con el activado. Las respuestas se puntuaron con dos jueces de familias distintas (Kimi y GLM). Posteriormente se genero una cuantizacion GGUF con imatrix a partir del modelo sin censura de OpenUncensored/AtomicChat. La model card no indica si hubo RLHF, DPO ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Procesamiento de entrada multimodal texto-imagen, segun el pipeline `image-text-to-text`.
- Modo de razonamiento ("thinking on/off") con presupuestos de hasta 8.192 tokens en modo thinking y 4.096 sin thinking, segun el muestreo documentado.
- Reduccion drastica de rechazos: 8/100 con thinking off y 4/100 con thinking on, frente a 98/100 y 99/100 del modelo base.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).
- Capacidades de tool calling, agentes o multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para comparar tasas de rechazo y deriva frente al modelo base, utilizando las metricas de la model card (rechazos, KL frente al stock, MMLU).
- Generacion de texto en dominios sensibles para pruebas de red team: al eliminar los rechazos, permite evaluar respuestas del modelo en escenarios que el modelo base declinaria, dentro de un entorno controlado de investigacion.
- Traduccion y contenido bilingue ingles-chino: los dos idiomas declarados lo hacen util para tareas de generacion y traduccion entre ambos, aunque no hay benchmarks especificos publicados.
- Procesamiento de imagenes con instrucciones de texto: al estar etiquetado como `image-text-to-text`, puede emplearse en tareas de descripcion o analisis de imagen combinadas con generacion de texto.
- Despliegue local en hardware modesto: las cuantizaciones GGUF Q2_K-Fast permiten ejecutar un modelo de esta clase en GPU de consumo con memoria limitada, reduciendo el coste respecto a los pesos FP8 completos.
- Aplicaciones conversacionales con requisito de baja tasa de rechazo: en escenarios editoriales o de ficcion que abordan tematicas que el modelo stock rechazaria, esta version mantiene la respuesta.
- Integracion en pipelines de generacion de codigo o analisis tecnico: aunque no hay benchmarks de codigo publicados, el pipeline de texto y el modo thinking permiten su uso en tareas de generacion y explicacion tecnica.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la version uncensored con el modelo base:

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7% | 83,0% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL(mean por token), thinking off, primeros 32 tokens | 0,030 (ruido) | 0,076 |
| KL(mean por token), thinking on, primeros 32 tokens | 0,009 (ruido) | 0,049 |

La model card indica ademas que el modelo obtiene la misma puntuacion que el DeepSeek-V4.1-Flash de stock en Humanity's Last Exam (HLE), sin publicar la cifra concreta. El resto de benchmarks (HumanEval, GSM8K, etc.) no esta disponible.

## Requisitos de hardware

- El repositorio ocupa 814,0 GB, lo que refleja las distintas cuantizaciones GGUF y los pesos almacenados; el tamano de la cuantizacion concreta a cargar no se detalla en la informacion proporcionada.
- No se dispone de la estimacion exacta de VRAM porque no se publican parametros totales ni activos; debe calcularse a partir del archivo GGUF seleccionado.
- La model card menciona que el autor usa una RTX 3060 Laptop de 6 GB GDDR6, 64 GB DDR5 e i7-12700H para trabajo de clase 0,6-35B en RAM, y que para modelos de 9B+ y busquedas se alquilan H200/Blackwell; no especifica que hardware requiere esta cuantizacion concreta.
- Opciones de despliegue: el modelo es compatible con `transformers` (pesos safetensors y fp8) y con GGUF, lo que habilita llama.cpp y Ollama; TGI y vLLM no se mencionan en la informacion disponible.
- No se publican latencias ni throughput para esta cuantizacion; la model card si menciona 250+ tps para el endpoint OpenUncensored API, que corresponde a otro despliegue.

## Comparativa con modelos similares

| Modelo | Licencia | Idiomas | Contexto | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | MMLU 83,7%; rechazos 98-99/100; sin ablacion |
| DeepSeek-V4.1-Flash-1214-Uncensored (OpenUncensored) | no disponible | no disponible | no disponible | Modelo sin censura en pesos de referencia, sin GGUF |
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (AtomicChat) | no disponible | no disponible | no disponible | Cuantizacion GGUF previa; la model card enlaza la carpeta Q2_K-Fast |
| Este modelo (AMAImedia, FP8-GSQ-RCO-GGUF) | MIT | en, zh | no disponible | MMLU 83,0%; rechazos 4-8/100; imatrix |

No se dispone de datos de otros modelos de la misma categoria fuera de la familia DeepSeek-V4.1-Flash, por lo que la comparativa se limita a las variantes documentadas.

## Limitaciones y advertencias

- El modelo ha sido ablacionado para reducir rechazos: la model card reporta 8/100 y 4/100 de rechazos frente a 98-99/100 del base, lo que implica que puede responder a peticiones daninas; su uso en produccion exige controles propios.
- Aumenta el riesgo de responder a preguntas sin respuesta: SQuAD 2.0 empeora de 14/100 a 18/100 preguntas sin respuesta contestadas igualmente.
- Deriva respecto al modelo base: KL medio por token de 0,076 (thinking off) y 0,049 (thinking on) frente a un suelo de ruido de 0,030 y 0,009 respectivamente; la mayor parte de la deriva se concentra en el primer token de formato.
- Cobertura linguistica limitada a ingles y chino.
- No se documentan sesgos especificos, longitud de contexto ni parametros del modelo; los datos de arquitectura y contexto deben consultarse en el repositorio del modelo original.
- Licencia MIT declarada en este repositorio; la licencia del modelo base DeepSeek-V4.1-Flash-1214 no se indica en la informacion disponible y conviene verificarla antes de uso comercial.
- El repositorio pesa 814,0 GB, por lo que el almacenamiento y el ancho de banda son un factor practico relevante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/DeepSeek-V4.1-Flash-1214-Uncensored-FP8-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio GGUF previo: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/tree/main/Q2_K-Fast
- API OpenUncensored: https://openuncensored.com
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
