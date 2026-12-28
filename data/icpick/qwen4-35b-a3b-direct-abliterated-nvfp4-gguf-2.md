# IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF es una cuantizacion GGUF en formato NVFP4 del modelo Qwen4-35B-A3B, un modelo de lenguaje multimodal de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El modelo original lo desarrolla Qwen (Alibaba), y esta version concreta la publica el usuario IcPick, que aplica una "abliteracion" (eliminacion de las direcciones de rechazo en los pesos) para reducir los sesgos de censura del modelo base, junto con ajustes para el modo de razonamiento directo y conciso.

La ficha tecnica del autor destaca tres modificaciones principales: abliteracion con bajo KLD (divergencia de Kullback-Leibler) para los idiomas ingles y chino, una reduccion del 85% en la verbosidad de las etiquetas think manteniendo la capacidad de razonamiento, y un sistema de decodificacion especulativa con el modelo auxiliar DFlash2-Q8 mas un mecanismo MTP (Multi-Token Prediction) integrado. Ademas, incluye un archivo mmproj que permite procesar imagenes, y una configuracion de KV cache con offload a memoria RAM del host ("KVMem") disenada para sostener un contexto de hasta 1 millon de tokens en una sola GPU Blackwell de 32 GB de VRAM.

Por el numero de descargas (8517 en menos de un mes desde su creacion el 6 de diciembre de 2026), se trata de una de las cuantizaciones activas de Qwen4-35B-A3B en el repositorio. Es relevante para desarrolladores que quieran ejecutar localmente un MoE multimodal de 35B en hardware de consumo de gama alta (32 GB) con respuestas menos condicionadas por los filtros de seguridad del modelo original, siempre que acepten los riesgos y limitaciones que implica la abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, con vision-language y MTP integrado |
| Parametros totales | 56.376.752.001 segun metadatos del Hub (modelo base declarado como 35B en el nombre) |
| Parametros activos | 3.000.000.000 por token (segun el nombre A3B del modelo) |
| Longitud de contexto | Hasta 1.000.000 de tokens (con la configuracion KVMem de offload a RAM del host) |
| Tipos de cuantizacion | NVFP4 (GGUF) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file NVFP4, 39.67 GiB) |
| Libreria | llama.cpp (gguf) |
| Pipeline | image-text-to-text |
| Tamano del repo | 129.1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (y las variantes RadixArk/Qwen4-35B-A3B-NVFP4 y RadixArk/Qwen4-35B-A3B-Dflash2) |
| Cuantizado por | IcPick |
| Etiquetas think | "concise thinking" y "direct thinking": reduccion del 85% en la verbosidad de las etiquetas think |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts multimodal de Qwen con una relacion de activacion muy esparsa: de los 35B nominales (56.376.752.001 parametros segun los metadatos del Hub) se activan aproximadamente 3B por token. Esta variante concreta es una re-cuantizacion creada por la comunidad (IcPick) que parte de Qwen/Qwen4-35B-A3B y aplica tres tecnicas sucesivas: abliteracion de los pesos con bajo KLD en ingles y chino, ajuste del modo de razonamiento con etiquetas think reducidas al 15% de su extension original, y soporte para decodificacion especulativa mediante el modelo externo DFlash2-Q8 (etiquetado como "speculative-decoding") mas una cabeza MTP incrustada en el propio modelo.

La cuantizacion se realiza en NVFP4, un formato de coma flotante de 4 bits nativo de las GPU Blackwell de NVIDIA, lo que reduce el peso principal a 39.67 GiB sin salir del ecosistema GGUF. El repositorio incluye tambien un archivo mmproj para la torre de vision, con lo que se mantiene la capacidad image-text-to-text, y un conjunto de scripts y un motor externo ("1M KVMem Engine") publicados en GitHub que permite volcar parte del KV cache a la RAM del sistema anfitrion, de forma que el modelo puede atender el contexto completo de 1M tokens en una GPU de 32 GB de VRAM (Blackwell).

No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se empleo RLHF o DPO. Tampoco se detalla el proceso de abliteracion mas alla de la referencia a "low-KLD EN/ZH" (es decir, minimizando el dano al modelo medido con KLD).

## Capacidades

- Generacion de texto y razonamiento en modo directo/conciso: el modelo puede responder con cadenas de razonamiento breves gracias al ajuste de etiquetas think, que reduce su verbosidad en un 85%.
- Razonamiento multimodal: procesa imagenes y texto mediante el archivo mmproj (pipeline image-text-to-text).
- Tool calling y function calling: etiquetado explicitamente como "tool-calling".
- Capacidad para agentes y razonamiento multi-paso: compatible con "endpoints_compatible" y "conversational".
- Contexto largo de hasta 1M tokens con la configuracion KVMem (offload de KV cache a RAM del host).
- Capacidades multilingues: ingles y chino.
- Capacidad de vision: soportada via mmproj.
- Decodificacion especulativa externa (DFlash2-Q8) y prediccion multi-token (MTP) integrada, orientadas a acelerar la inferencia.
- Compatible con llama.cpp y con endpoints compatibles con la API de chat de OpenAI.

## Casos de uso

- Atencion al cliente automatizada con historial largo: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 1M tokens mediante el motor KVMem, lo que permite incluir manuales completos, historiales extensos o bases de conocimiento sin truncar.
- Asistencia de codigo en pipelines CI/CD: al soportar tool calling y formato GGUF bajo llama.cpp, se puede integrar en scripts de revision automatica de pull requests, generacion de pruebas o correccion de errores.
- Analisis de documentos con imagenes: la capacidad image-text-to-text con mmproj permite extraer y resumir informacion de capturas de pantalla, diagramas o PDF escaneados en flujos ofimaticos.
- Ejecucion local en estacion de trabajo de investigacion: un MoE de 35B con 3B activos y cuantizacion NVFP4 en una GPU Blackwell de 32 GB permite experimentar con un modelo multimodal sin depender de la nube, apropiado para entornos con requisitos de privacidad.
- Evaluacion de sesgos y filtros de seguridad: el hecho de estar abliterado lo hace util para estudios comparativos sobre el efecto de la abliteracion en la tasa de rechazo y en la calidad de las respuestas, comparando frente al Qwen4-35B-A3B original.
- Generacion de codigo creativo y depuracion sin restricciones semanticas: en aplicaciones donde las politicas de rechazo del modelo base interrumpen tareas legitimas (por ejemplo, seguridad ofensiva o analisis de malware en entornos controlados), esta variante reduce las negativas automaticas.
- Chatbot bilingue en ingle y chino: los dos idiomas declarados cubren la mayoria de los casos de soporte tecnico en mercados internacionales con documentacion en ambas lenguas.
- Agentes de un solo nodo con decodificacion especulativa: la combinacion de DFlash2-Q8 y MTP permite acelerar la generacion en tareas agenticas de varios pasos sobre una unica GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no proporciona metricas de MMLU, HumanEval, GSM8K ni equivalentes para esta cuantizacion. Unica referencia numerica declarada: la reduccion del 85% en la verbosidad de las etiquetas think y una abliteracion con bajo KLD en ingles y chino, sin cifras concretas de KLD, tasas de rechazo ni impacto en la calidad.

## Requisitos de hardware

- VRAM para inferencia: el archivo NZFP4 principal ocupa 39.67 GiB, por lo que se necesita una GPU con aproximadamente 40 GB de VRAM para cargar los pesos completos en un solo dispositivo. Al cargar el archivo mmproj adicional (vision), la VRAM requerida aumenta en unos pocos GB.
- GPU recomendadas: NVIDIA Blackwell de 32 GB (configuracion objetivo del autor, con el motor KVMem que vuelca KV cache a RAM), NVIDIA RTX PRO 6000 Blackwell (96 GB), A100 40 GB / 80 GB, H100 80 GB. Las RTX 4090 (24 GB) no pueden cargar el archivo NVFP4 completo en un solo dispositivo.
- Cabe en consumer GPU: unicamente en GPUs de consumo con 48 GB o mas (por ejemplo, RTX 5090 de 32 GB si se recurre a offload de KV cache y, dependiendo del backend, a offload parcial de pesos). En una RTX 5090 de 32 GB, el autor declara que funciona con su configuracion KVMem para 1M de contexto, aunque sin detallar la latencia.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte de mmproj y decodificacion especulativa), Ollama (via GGUF), servidores compatibles con la API de OpenAI ("endpoints_compatible"), y el motor propio KVMem publicado por el autor en GitHub.
- Latencia y throughput: no se han publicado datos concretos. El autor indica que DFlash2-Q8 y MTP se emplean para acelerar la decodificacion, pero sin cifras de tokens por segundo ni comparativa frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la informacion | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) | Modelo original con politicas de seguridad sin abliterar |
| Qwen4-35B-A3B-NVFP4 (RadixArk) | 35B / 3B activos | No disponible en la informacion | Apache-2.0 | Hugging Face | Cuantizacion NVFP4 sin abliteracion |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B / 3B activos | No disponible en la informacion | Apache-2.0 | Hugging Face | Variante con decodificacion especulativa DFlash2 |
| Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF (esta ficha) | 35B / 3B activos | 1M tokens (con KVMem) | Apache-2.0 | Hugging Face (IcPick) | Abliterado, con mmproj, etiquetas think reducidas |

No se dispone de datos de rendimiento de ninguno de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto declarado, licencia y disponibilidad. No se identifican alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina las direcciones de rechazo del modelo, lo que reduce los filtros de seguridad del modelo original. Esto implica un mayor riesgo de generar contenido danino o inapropiado y no es aconsejable su uso en produccion sin una capa de moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad para esta cuantizacion; la cuantizacion NVFP4 y la abliteracion pueden degradar la precision del modelo base.
- Solo ingles y chino: no hay soporte declarado para castellano, por lo que su uso en mercados hispanohablantes implicara una calidad inferior a la de un modelo entrenado en espanol.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo derivado conserva las obligaciones de atribucion y de declarar cambios. Conviene revisar ademas las condiciones del modelo base Qwen4-35B-A3B.
- Requisito de hardware: el archivo NVFP4 de 39.67 GiB exige GPUs Blackwell con al menos 40 GB o configuraciones con offload de KV cache; no es viable en GPUs de consumo de 24 GB sin descarga parcial de pesos.
- El contexto de 1M tokens solo es practicable con el motor KVMem y con offload de KV cache a RAM del host; la latencia en ese modo no esta documentada y probablemente sea alta.
- El repositorio pesa 129.1 GB, por lo que la descarga y el almacenamiento requieren espacio considerable.
- La cuantizacion NVFP4 depende de kernels especificos para Blackwell; no es portable a GPUs Ampere o Ada sin soporte de ese formato en el backend.
- El autor no proporciona informacion sobre el dataset de entrenamiento ni sobre evaluaciones de seguridad de la version abliterada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo cuantizado de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo auxiliar DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor KVMem y scripts (GitHub): https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
- Variante relacionada del mismo autor: https://huggingface.co/IcPick/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4-GGUF
- Descarga del GGUF principal: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF/resolve/main/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4.gguf
