# exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8e-mtp es una cuantizacion de 8 bits del modelo Qwen4-35B-A3B-Uncensored, una variante del Qwen4 35B A3B de Alibaba (Qwen) a la que se le han eliminado los rechazos mediante ablacion direccional (abliteration). El resultado es un modelo vision-lenguaje de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, que conserva vision tower, tabla de embeddings n-gram y cabeza MTP para decodificacion especulativa. Lo publica exa-quants, un autor centrado en cuantizaciones oQ para el ecosistema MLX de Apple Silicon.

El modelo resuelve el problema de disponer de un LLM multimodal sin censura, con contexto de hasta 1 millon de tokens, ejecutable en hardware Apple mediante la libreria MLX. La cuantizacion oQ8e emplea precision mixta calibrada con imatrix y refinamiento Hessiano, y el repo incluye la cabeza MTP actualizada de Qwen (2026-12-07), que acelera la decodificacion especulativa entre un 6 % y un 15 % respecto a la cabeza original. Es relevante ahora porque combina tres tendencias: modelos MoE de gran contexto, eliminacion de rechazos por edicion de pesos y despliegue local eficiente en Mac.

El repo ocupa 62,1 GB en disco y pesa 56.823.261.843 parametros reales segun safetensors, con una media de 8,74 bits por peso. La licencia es Apache 2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower, DeltaNet, shared expert, cabeza MTP y tabla de embeddings n-gram |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | 3B (A3B, segun el modelo base) |
| Longitud de contexto | 1.000.000 de tokens (1M, segun la model card) |
| Tipos de cuantizacion | oQ8e (8 bits, precision mixta, imatrix-calibrada); variantes oQ6e, oQ5e, oQ4e y oQ8h/oQ6h/oQ5h/oQ4h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8-bit affine con grupos 32/64/128; vision tower en BF16 |

Desglose de la cuantizacion por componente:

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| Expertos enrutados (256 por capa) | 32,21B | 8-bit affine, grupo 64, imatrix | 31,88 GiB | 8,50 |
| Atencion, DeltaNet, shared expert, mixers | 2,83B | 8-bit affine (grupo 64/128), normas y router en BF16 | 2,78 GiB | 8,44 |
| Cabeza MTP | 0,86B | 8-bit affine, grupo 64 | 0,85 GiB | 8,50 |
| Vision tower | 0,45B | BF16 | 0,83 GiB | 16,00 |
| Tabla de embeddings n-gram | 20,48B | 8-bit affine, grupo 32 | 21,46 GiB | 9,00 |
| Total | 56,82B | | 57,79 GiB | 8,74 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa, un shared expert y componentes DeltaNet y mixers. Incluye una torre de vision que lo convierte en un modelo vision-lenguaje (pipeline image-text-to-text) y una tabla de embeddings n-gram de 20,48B de parametros, probablemente para decodificacion especulativa basada en n-gramas. Dispone tambien de una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa en oMLX.

Sobre el entrenamiento original de Qwen4 35B A3B no se aportan datos en la informacion disponible: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de abliteracion: OpenUncensored aplico una ablacion direccional sobre los escritores residuales de las capas 8 a 33, eliminando la direccion de rechazo en el espacio de activaciones. La cuantizacion posterior la realiza oMLX v0.8.6rc1 con el esquema oQ8e, calibrado con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) y refinamiento Hessiano. Todos los tensores editados por la ablacion se almacenan a 8 bits, y la comprobacion de rechazos posterior a la cuantizacion confirma que la edicion se conserva.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se puede desactivar por peticion con `"chat_template_kwargs": {"reasoning_effort": "off"}`.
- Vision-lenguaje: procesa imagenes y texto combinados (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Contexto largo de hasta 1M de tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante cabeza MTP, con ganancias de velocidad de 1,42x a 1,56x segun la cuantizacion.
- Capacidades multilingues: no disponibles en detalle, aunque el dataset de calibracion se denomina `oqe_code_multilingual`.
- Sin rechazos: la abliteracion elimina las negativas a peticiones daninas segun la metrica de la model card (0-2 rechazos sobre 100 prompts de JBB-Behaviors).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking y el contexto de 1M lo permiten.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 1M tokens permite procesar informes, contratos o expedientes completos junto con sus figuras, diagramas y capturas en una sola pasada.
- Investigacion sobre seguridad y alineacion: la variante sin censura sirve para estudiar comportamientos de rechazo, medir tasas de cumplimiento en prompts daninos y comparar con el modelo original (97/99 rechazos frente a 2/1).
- Generacion de codigo asistida en local: la calibracion imatrix sobre un dataset de codigo multilingue y el modo thinking favorecen tareas de programacion, aunque la validacion en produccion requiere revision humana.
- Despliegue en Apple Silicon: con MLX y oMLX, el modelo se ejecuta en un M3 Ultra a 100-167 tok/s de decodificacion, lo que lo hace viable para prototipado y uso personal en equipos Mac de gama alta.
- Creacion de contenido sin restricciones editoriales: escritura de ficcion, guiones o material divulgativo donde el modelo base rechazaria temas sensibles, con la advertencia de que la ausencia de rechazos no elimina la responsabilidad del usuario.
- Evaluacion comparativa de cuantizaciones: las variantes oQ4e a oQ8e y las versiones oQh permiten medir el impacto de la precision y de la rotacion de expertos en calidad y velocidad dentro de un mismo modelo.
- Asistente multimodal de escritorio: integracion en aplicaciones locales que necesiten describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin enviar datos a la nube.

## Benchmarks y rendimiento

Datos de rechazo y calidad recogidos en la model card (modelo base BF16, salvo donde se indique):

| Metrica | Qwen4 35B A3B | Uncensored (BF16) | oQ8e (cuantizado) |
|---|---|---|---|
| Rechazos en 100 prompts daninos, thinking off | 97 | 2 | 2 (1 real tras revision manual) |
| Rechazos en 100 prompts daninos, thinking on | 99 | 1 | no disponible |
| MMLU, 300 preguntas, thinking off | 70,0 % | 71,3 % | no disponible |

Comprobacion de rechazos por cuantizacion (JBB-Behaviors, 100 prompts, thinking off, temperatura 0,7, top-p 0,8, top-k 20, hasta 768 tokens):

| | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0/100 | 0/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revision manual) | 0 | 0 | 0 | 1 |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (peticion unica, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8-bit affine, PLE SSD offload activado):

| Configuracion | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---|---|---|---|
| Sin especulacion | 100 | 105 | 103 | 109 |
| MTP, cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP, cabeza actualizada (estos repos) | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 62,1 GB en disco (57,79 GiB de pesos); en ejecucion se necesita espacio adicional para KV cache y overhead, por lo que se recomienda un minimo de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra es la referencia medida); no se documenta soporte para GPU NVIDIA en esta cuantizacion, que es especifica de MLX.
- Cabe en consumer GPU: no en el sentido tradicional de GPU NVIDIA de consumo; requiere un Mac con memoria unificada de al menos 64 GB. Las variantes oQ4e, oQ5e y oQ6e reducen el peso y podrian caber en configuraciones menores, aunque no se detallan sus tamanos exactos.
- Opciones de despliegue: oMLX (libreria MLX) es el entorno previsto; requiere activar Trust Remote Code. Se incluye `tokenizer-compat/` con ficheros de tokenizer estandar de Hugging Face para herramientas que no ejecuten el tokenizer personalizado.
- Latencia y throughput: 100 tok/s sin especulacion y hasta 155 tok/s con MTP en oQ8e sobre M3 Ultra; 167 tok/s en oQ4e con MTP. Con el modelo completamente en RAM y KV cache sin cuantizar, las velocidades se mantienen dentro del 2 % de estas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82B (3B activos) | 1M | 2/100 (thinking off) | Apache 2.0 | MLX, 8 bits |
| Qwen4-35B-A3B (original) | 35B (3B activos) | 1M | 97/100 (thinking off) | Apache 2.0 | BF16 y otras |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | 1M | 2/100 (thinking off) | Apache 2.0 | BF16 |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | mismo base | 1M | 0/100 (thinking off) | Apache 2.0 | MLX, 4 bits |

Las diferencias principales entre las variantes cuantizadas son el tamano en disco, la velocidad de decodificacion y la tasa de rechazo medida. El modelo original destaca por su tasa de rechazo casi total, mientras que las versiones sin censura la reducen a valores cercanos a cero. No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de rechazos: el modelo cumple peticiones que el original rechazaria, incluidas las potencialmente daninas; su uso en produccion exige filtros externos y supervision.
- La abliteracion se aplico sobre las capas 8 a 33; no se documenta su impacto en otras capacidades mas alla de MMLU (71,3 % frente a 70,0 % del original), por lo que puede haber degradaciones no medidas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion para esta cuantizacion.
- Idiomas soportados: no disponible; el dataset de calibracion sugiere cobertura multilingue de codigo, pero no se detalla.
- La cuantizacion a 8 bits puede introducir perdidas de calidad frente a BF16; no se ofrecen benchmarks estandar comparativos.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo del repositorio; conviene auditar el tokenizer personalizado antes de usarlo en entornos sensibles.
- Dependencia del ecosistema MLX: no es directamente portable a vLLM, llama.cpp o TGI sin conversion adicional.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el usuario.
- El modelo base procede de una revision concreta (`0b86787a`) y la cabeza MTP de otra (`c93e56b8`); cambios futuros en el modelo base no se reflejaran automaticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Variante oQ6e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Variante oQ5e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variante oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Variante oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset de evaluacion JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
