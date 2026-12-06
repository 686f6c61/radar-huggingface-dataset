# jcursed/gemma4-irrlicht-untied-26b-a4b-exl3-6bpw

## Resumen

Gemma-4-Irrlicht-Untied-26B-A4B EXL3 6bpw es una cuantizacion en formato EXL3 del modelo Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, publicada por el usuario jcursed. Se trata de un derivado de la familia Gemma 4 con arquitectura de mezcla de expertos (MoE), disenado para inferencia eficiente mediante el backend exllamav3 y el servidor TabbyAPI. El objetivo del autor es ofrecer los pesos del modelo base en un formato de 6 bits por peso que reduzca el espacio en disco y la VRAM necesaria sin renunciar a la precision practica.

El modelo base conserva la nomenclatura "26B-A4B", que indica aproximadamente 26 mil millones de parametros totales con unos 4 mil millones activos por token, aunque los safetensors del repositorio cuantizado suman 11.267.197.390 parametros almacenados (la discrepancia es habitual en repos cuantizados donde se omiten o fusionan algunos tensores). La cuantizacion alcanza 6,292 bits por peso de media, con embeddings y capas de normalizacion mantenidos en mayor precision y la cabeza de salida (lm_head) no atada cuantizada a 6 bpw.

La relevancia de esta ficha radica en que ejemplifica el flujo actual de publicacion de modelos en formatos especializados de inferencia (EXL3 para exllamav3), alejados del ecosistema GGUF o safetensors estandar. Es una pieza pensada para despliegues con TabbyAPI en entornos donde prima el rendimiento en GPU y la gestion eficiente de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Gemma 4 |
| Parametros totales | 11.267.197.390 (safetensors del repo cuantizado); el nombre indica ~26B totales / 4B activos en el modelo base |
| Parametros activos | ~4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 6 bpw (6,292 bpw efectivos; codebook mul1 + indice trellis) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Gemma 4, con enrutamiento disperso que activa aproximadamente 4 mil millones de parametros por token sobre un total cercano a 26 mil millones. Esta publicacion concreta no entrena el modelo: aplica una cuantizacion post-entrenamiento en formato EXL3, que combina un codebook de cuantizacion (mul1) con un indice trellis para representar los pesos a 6 bits. La calibracion se realizo sobre 250 filas de 2048 tokens.

El proceso de cuantizacion mantiene embeddings y capas de normalizacion en mayor precision, y cuantiza a 6 bpw la cabeza de salida no atada (untied lm_head), un detalle relevante porque las cabezas atadas a embeddings suelen degradarse mas con cuantizaciones agresivas. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Gemma 4.
- Razonamiento multi-paso y respuesta a instrucciones, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-turno: no confirmadas explicitamente.
- Capacidades multilingues: no disponibles.
- Modo thinking o vision: no disponible en la informacion proporcionada.
- Inferencia optimizada mediante exllamav3 y TabbyAPI, con soporte de cuantizacion EXL3.

## Casos de uso

- Despliegue local en GPU con TabbyAPI: el formato EXL3 y el backend exllamav3 estan pensados para servir el modelo como API compatible con OpenAI, lo que facilita integrarlo en aplicaciones existentes sin reescribir clientes.
- Prototipado de asistentes conversacionales: al ser un modelo MoE con ~4B parametros activos, ofrece latencia reducida por token y encaja en entornos de desarrollo donde se prioriza la velocidad de iteracion.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de un MoE Gemma 4 a 6 bpw frente a los pesos originales en tareas de generacion abierta.
- Generacion de texto en pipelines internos: con 22 GB en disco y licencia Apache 2.0, puede integrarse en servicios de resumen, redaccion o clasificacion sin restricciones de uso comercial.
- Experimentacion con arquitecturas MoE: permite estudiar el comportamiento de enrutamiento de expertos y el impacto de la cuantizacion en modelos con parametros activos reducidos.
- Base para fine-tuning ligero o evaluacion de adaptadores: aunque el formato EXL3 no es el ideal para entrenamiento, sirve como referencia de inferencia para comparar adaptadores entrenados sobre el modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 22,6 GB en disco; para inferencia en GPU se requiere al menos esa cantidad mas overhead de contexto y cache KV, por lo que se recomienda un minimo de 24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) como minimo ajustado; A100 40/80 GB, H100 o RTX 6000 Ada para margen comodo y contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB con contexto moderado; en GPUs de 16 GB no cabe sin reducir contexto o aplicar tecnicas adicionales no descritas.
- Opciones de despliegue: TabbyAPI con backend exllamav3, o cualquier host compatible con exllamav3 y soporte EXL3. No es compatible con llama.cpp, Ollama ni vLLM en formato nativo.
- Latencia y throughput: no disponibles; dependeran del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jcursed/gemma4-irrlicht-untied-26b-a4b-exl3-6bpw | ~11,3B almacenados (MoE ~26B/4B activos) | no disponible | EXL3 6 bpw | Apache 2.0 | Hugging Face |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B (base) | ~26B totales / ~4B activos | no disponible | safetensors | no disponible | Hugging Face |
| Cuantizaciones GGUF equivalentes del mismo base | ~26B totales / ~4B activos | no disponible | GGUF (Q4/Q6) | segun base | no disponible en la informacion |

La comparativa se limita al modelo base y a formatos alternativos del mismo origen, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto para contrastar con otros MoE de tamano similar.

## Limitaciones y advertencias

- La ficha no documenta sesgos conocidos del modelo base; se recomienda revisar la model card original de Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen para esta cuantizacion.
- La cuantizacion a 6 bpw puede introducir degradacion en tareas sensibles a precision numerica o de codigo, aunque el autor mantiene embeddings y normas en mayor precision.
- El formato EXL3 solo es utilizable con exllamav3 y TabbyAPI; no es portable a llama.cpp, Ollama, vLLM ni a la mayoria de frameworks de inferencia.
- No se dispone de informacion sobre idiomas soportados ni sobre longitud de contexto, lo que limita la planificacion de despliegues con requisitos especificos.
- La licencia Apache 2.0 aplica a esta cuantizacion, pero conviene verificar que el modelo base y sus datos de entrenamiento permitan uso comercial.
- El numero de descargas (82) y la ausencia de likes indican poca validacion comunitaria; usar con cautela en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcursed/gemma4-irrlicht-untied-26b-a4b-exl3-6bpw
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- TabbyAPI (servidor compatible): no disponible en la informacion proporcionada
- exllamav3 (backend): no disponible en la informacion proporcionada
