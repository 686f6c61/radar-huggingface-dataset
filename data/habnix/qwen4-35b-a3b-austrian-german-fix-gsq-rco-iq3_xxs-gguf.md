# habnix/Qwen4-35B-A3B-Austrian-German-Fix-GSQ-RCO-IQ3_XXS-GGUF

## Resumen

Qwen4-35B-A3B-Austrian-German-Fix-GSQ-RCO-IQ3_XXS-GGUF es una recuantizacion GGUF en formato IQ3_XXS del modelo Qwen4-35B-A3B, publicada por el usuario habnix a partir del build GSQ-RCO de ISTA-DASLab. Se trata de un modelo MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos, especializado en generacion de texto y orientado a corregir la fuga de idioma que presenta el modelo base al responder en aleman.

El problema que resuelve es concreto: Qwen4-35B-A3B tiende a introducir palabras en ingles y caracteres chinos en respuestas en aleman. Esta publicacion integra en los pesos dos LoRA ya fusionados (el Austrian-German Fix r1 de habnix y el Multilingual-Fix v3.1 de LPFchan), de modo que el usuario no necesita aplicar los adaptadores por separado. Los tensores de baja precision modificados se almacenan como Q8_0 para evitar perder el efecto de la correccion.

Es relevante porque demuestra un flujo de trabajo reproducible de correccion de idioma sobre un modelo cuantizado de bajo bitwidth: el autor publica mediciones comparativas con el original en dos motores (Strata y MoEShift) y documenta las limitaciones residuales. El modelo base procede de Qwen y la cuantizacion de ISTA-DASLab; todo el trabajo se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS con tensores modificados en Q8_0; tabla n-gram en Q8_0 o BF16 |
| Idiomas soportados | de, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos de 35B de parametros totales y 3B activos por token. Sobre el build cuantizado IQ3_XXS de ISTA-DASLab se fusionaron dos LoRA: el Austrian-German Fix r1 y el Multilingual-Fix v3.1 de LPFchan. La fusion se realizo mediante el script y receta de Max77788990. El proceso reemplazo 131 tensores, almacenando los tensores de baja precision modificados en Q8_0 para conservar el efecto de la correccion, mientras que los expertos, la capa MTP (Multi-Token Prediction) y los metadatos permanecen intactos respecto al original de ISTA. El archivo resultante es 0.67 GB mayor que el original.

El modelo base incluye una capa MTP (Multi-Token Prediction) que funciona como mecanismo de decodificacion especulativa: segun las mediciones del autor en Mac mini con MoEShift, acepta entre el 55 % y el 84 % de las predicciones en dos prompts, valores equivalentes a los del modelo sin corregir. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en el modelo base ni en los LoRA.

## Capacidades

- Generacion de texto en aleman y en ingles, con una reduccion significativa de la mezcla de idiomas respecto al modelo base.
- Tras la aplicacion de los dos LoRA, la fuga de palabras inglesas y caracteres chinos en respuestas alemanas baja de 57 a 6 casos de script incorrecto en el benchmark langleak-bench (180 respuestas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a aleman e ingles segun los tags declarados.
- Capa MTP integrada para prediccion especulativa de multiples tokens.
- No se declaran capacidades de vision, audio ni thinking mode.

## Casos de uso

- Atencion al cliente en aleman: el modelo puede gestionar conversaciones multi-turno en aleman con una tasa de mezcla de idiomas reducida, lo que evita respuestas con palabras en ingles o caracteres chinos, un problema frecuente en modelos multilingues aplicados a un solo idioma.
- Asistentes en austriaco-aleman: el LoRA Austrian-German Fix r1 adjusta la variante regional, adecuado para herramientas internas de administraciones o empresas austriacas que necesiten terminologia local.
- Ejecucion local en hardware de consumo: el formato GGUF IQ3_XXS de 16.2 GB cabe en una RTX 4080 de 16 GB (verificado con Strata) y en un Mac mini M4 de 16 GB (verificado con MoEShift), lo que permite desplegar un MoE de 35B en un solo equipo de escritorio.
- Generacion de texto en ingles: el modelo conserva las capacidades del Qwen4-35B-A3B base en ingles, con la ventaja de un tamaño de fichero inferior al de cuantizaciones de mayor precision.
- Procesado por lotes en aleman con MTP: la capa de prediccion especulativa integrada acelera la generacion de lotes largos sin requerir configuracion adicional, segun las pruebas en Mac mini (velocidad de 25-29 tok/s en dos prompts).
- Experimentacion en investigacion sobre fuga de idioma: el repositorio incluye el benchmark langleak-bench y resultados comparativos, util como referencia reproducible para estudiar correccion de mezcla de idiomas en modelos cuantizados.

## Benchmarks y rendimiento

Mediciones en RTX 4080 con Strata, 180 respuestas de langleak-bench (menor es mejor):

| Metrica | ISTA original | Con esta correccion |
|---|---:|---:|
| Script incorrecto | 57 | 6 |
| Script incorrecto mas palabras extranjeras | 92 | 15 |
| Thread (hilo mezclado) | 92 | 18 |

Mediciones en Mac mini M4 con MoEShift, 55 tareas (52 en aleman), una ejecucion por build:

| Metrica | ISTA original | Con esta correccion |
|---|---:|---:|
| Test rapido de velocidad, dos prompts | 27 y 32 tok/s | 25 y 29 tok/s |
| Mediana de tiempo por tarea | 32 s | 29 s |
| Total de las 55 tareas | 5.6 h | 3.5 h |
| Aceptacion MTP (dos prompts) | 55 % y 83-85 % | 56 % y 84 % |

El autor advierte que la diferencia de tiempo total se debe en gran medida a un poema que sin la correccion tardo 102 minutos frente a 12 minutos con ella, y que se trata de una sola ejecucion, por lo que no debe interpretarse como una aceleracion general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB para el fichero de pesos de 16.2 GB en IQ3_XXS con tensores modificados en Q8_0; el contexto adicional consume memoria extra.
- GPU recomendadas: RTX 4080 de 16 GB verificada con Strata; Mac mini M4 de 16 GB verificado con MoEShift. No se ha probado en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 4080 de 16 GB (y por extension en GPUs de 16 GB o mas). No esta confirmado en GPUs de 8 GB ni de 12 GB.
- Opciones de despliegue: Strata 0.2.29 (verificado, 1.021 tensores identicos al build de referencia), MoEShift 0.1.0-alpha.14 (verificado). llama.cpp no probado. vLLM, Ollama y TGI no aparecen en la informacion proporcionada.
- Latencia y throughput: 25-29 tok/s en dos prompts y mediana de 29 s por tarea en Mac mini M4 con MoEShift. En RTX 4080 no se publican valores de velocidad.
- Tamano del repositorio: 16.2 GB. La tabla n-gram de ISTA (necesaria para el setup de IQ3_XXS) ocupa 21.8 GB en Q8_0 o 41 GB en BF16 y debe descargarse por separado del repositorio de ISTA-DASLab.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Austrian-German-Fix-GSQ-RCO-IQ3_XXS (este) | 35B (3B activos) | no disponible | 6 errores de script en langleak-bench | Apache-2.0 | Hugging Face, formato GGUF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (original) | 35B (3B activos) | no disponible | 57 errores de script en langleak-bench | Apache-2.0 | Hugging Face, formato GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Austrian-German-Fix-LoRA (LoRA, no fusionado) | 35B (3B activos) + adaptador | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Las respuestas largas en aleman siguen conteniendo ocasionalmente palabras en ingles; en la ejecucion en Mac se detectaron "like", "repair", "preferences" y "causes".
- Persisten errores gramaticales y palabras alemanas inventadas.
- Las respuestas sobre derecho austriaco suelen citar articulos incorrectos; no son fiables para uso legal.
- La correccion no amplia el conocimiento del modelo; solo reduce la mezcla de idiomas.
- La capa MTP es la original de ISTA, sin mejora en la aceptacion de predicciones.
- El autor declara que los entrenamientos, mediciones y la model card fueron realizados por agentes de IA; existe riesgo de errores no detectados en la documentacion.
- Los tensores modificados se almacenan en Q8_0; volver a convertir a tipos de baja precision inferiores pierde la correccion.
- Si ya se habian preparado o extraido los expertos MoEShift, el tronco Strata y el pack del original de ISTA, esa preparacion debe repetirse.
- El nombre de fichero debe conservarse: sustituye al primer shard del build original de ISTA.
- No se ha probado en llama.cpp; el soporte y el comportamiento en ese motor no estan verificados.
- La tabla n-gram se descarga por separado desde el repositorio de ISTA y suma 21.8 GB (Q8_0) o 41 GB (BF16) al almacenamiento necesario.
- Descargas y likes del repositorio son 0 en el momento de la consulta; no existe validacion comunitaria independiente.
- El copyright y la autoria no estan declarados; el autor se identifica como Christian Haberl y atribuye la ejecucion a agentes de IA.

## Enlaces

- Pagina del modelo: https://huggingface.co/habnix/Qwen4-35B-A3B-Austrian-German-Fix-GSQ-RCO-IQ3_XXS-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla n-gram de ISTA: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram
- LoRA Austrian-German Fix r1: https://huggingface.co/habnix/Qwen4-35B-A3B-Austrian-German-Fix-LoRA
- LoRA Multilingual-Fix v3.1 (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/837e02a1cc57e119f808bac3df839692c0aa8ae8
- LoRA German-Fix de Max77788990 (receta y script de fusion): https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo Qwen4-35B-A3B (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark langleak-bench: https://github.com/baguvics/langleak-bench
