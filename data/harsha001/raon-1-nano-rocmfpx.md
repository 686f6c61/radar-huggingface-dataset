# Harsha001/Raon-1-nano-ROCmFPX

## Resumen

Raon-1-nano-ROCmFPX es una cuantización en formato GGUF de 8 bits del modelo Raon-1-nano desarrollado por KRAFTON AI, un modelo pequeno de 3.100 millones de parametros orientado a conversacion, seguimiento de instrucciones y tool calling en coreano e ingles. El modelo base utiliza una arquitectura con una tabla de embeddings por capa de 1.500 millones de parametros (casi la mitad del total) y una cabeza de prediccion multi-token (MTP) de una capa.

La ficha corresponde a un repositorio publicado por el usuario independiente Harsha001 orientado a hardware AMD (Vulkan, Strix Halo) que requiere una build especifica del proyecto HV3002/ROCmFPX, ya que 23 de sus pesos emplean el tipo ROCmFPX de 8 bits y no cargan en llama.cpp estandar ni en la rama propia de llama.cpp de KRAFTON. **El repositorio esta ARCHIVADO**: los ficheros se eliminaron el 31 de diciembre de 2026 y ya no pueden descargarse; la pagina se mantiene solo como documentacion. Los datos de calidad publicados muestran que esta mezcla ofrece practicamente la misma fidelidad que un Q8_0 estandar (KL frente a F16 de 0,000341 frente a 0,000344) con 4 MB menos de tamano.

Su relevancia actual es limitada por el archivado, pero sigue siendo una referencia util para entender las tecnicas de cuantizacion ROCmFPX aplicadas a modelos pequenos y el comportamiento de cuantizaciones de 8, 6 y 4 bits sobre este modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tabla de embeddings por capa y cabeza MTP de una capa (heredada del modelo base) |
| Parametros totales | 3.100 millones (1.500 millones corresponden a la tabla de embeddings por capa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de ejecucion con `-c 32768` (no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | GGUF 8 bits con 23 pesos en tipo ROCmFPX 8-bit y el resto en Q8_0 estandar; el autor indica que en 6 y 4 bits los tipos ROCmFPX rinden peor que los estandar en este modelo |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `Raon-1-nano-Q8_0-ROCmFPX-mix.gguf`, 3,45 GB) |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano de KRAFTON AI es un transformer denso de 3.100 millones de parametros con dos rasgos estructurales destacables: una tabla de embeddings por capa de 1.500 millones de parametros (aproximadamente el 48% del total) y una cabeza de prediccion multi-token (MTP) de una sola capa incluida en el fichero GGUF, aunque el autor de la cuantizacion no la probo. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni innovaciones adicionales del entrenamiento original.

La variante publicada en este repositorio es una mezcla obtenida comparando cada peso de un Q8_0 estandar con su version ROCmFPX de 8 bits y conservando la variante de menor error en 23 pesos: la proyeccion de salida de atencion en 16 capas y la proyeccion down del feed-forward en 7 capas. La medicion se realizo con `llama-perplexity --kl-divergence` de llama.cpp contra un GGUF F16 convertido de los pesos de KRAFTON, sobre 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2) tras expandir cada fichero a F16. El resultado: perplejidad de 19,22 frente a 19,20 del F16 y KL de 0,000341 frente a 0,000344 del Q8_0 estandar, con un 98,90% de coincidencia en el token top frente al F16.

## Capacidades

- Generacion de texto en coreano e ingles, con respuestas coherentes en ambos idiomas (comprobado con una pregunta sobre la capital de Corea respondida en coreano).
- Seguimiento de instrucciones y conversacion multi-turno, segun la descripcion del modelo base.
- Tool calling y function calling, indicados como caso de uso del modelo base Raon-1-nano.
- Razonamiento aritmetico y factual basico: en pruebas codiciosas en CPU respondio correctamente a 17 x 23 = 391 y nombro Canberra como capital de Australia.
- Generacion de codigo: escribio una funcion iterativa de Fibonacci en Python correcta en las pruebas del autor.
- Cabeza de prediccion multi-token (MTP) de una capa presente en el fichero, no probada.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional en coreano e ingles: el modelo esta disenado para conversacion y seguimiento de instrucciones con una ventana de hasta 32.768 tokens, suficiente para dialogos multi-turno extensos con historial completo.
- Integracion de tool calling en agentes ligeros: su soporte declarado de function calling permite conectarlo a APIs externas en flujos de automatizacion donde el coste computacional debe ser bajo.
- Generacion de codigo asistida en local sobre equipos con GPU AMD: al ejecutarse con `llama-server -ngl 99`, puede servir como autocompletado o generador de funciones en entornos de desarrollo sin dependencia de la nube.
- Traduccion y atencion al cliente bilingue coreano-ingles: el modelo cubre ambos idiomas de serie, lo que permite clasificar, responder y resumir tickets en las dos lenguas con un unico modelo pequeno.
- Evaluacion de tecnicas de cuantizacion: la tabla de KL y coincidencia de token top publicada convierte este repositorio en material de referencia para comparar Q8_0, Q6_K, Q4_K_M y ROCmFPX 8/6/4 bits sobre un mismo modelo base.
- Despliegue en hardware de gama integrada con Vulkan o ROCmFPX: pensado para Strix Halo y GPUs AMD, permite inferencia local con 3,45 GB de pesos en equipos sin GPU dedicada de gran VRAM.
- Prototipado de inferencia con prediccion multi-token: la cabeza MTP incluida en el GGUF puede servir para experimentar con decodificacion especulativa, aunque el autor no la ha validado.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas de fidelidad de cuantizacion medidas con `llama-perplexity --kl-divergence` sobre wikitext-2 en ingles:

| Variante | Tamano | KL a F16 | Mismo token top que F16 |
|---|---:|---:|---:|
| Raon-1-nano Q8_0 ROCmFPX-mix (este fichero) | 3,45 GB | 0,000341 | 98,90% |
| Q8_0 estandar | 3,45 GB | 0,000344 | 98,95% |
| ROCmFPX 8-bit en todos los pesos principales | 3,42 GB | 0,000363 | 98,84% |
| Q6_K estandar | 2,70 GB | 0,0034 | 96,2% |
| ROCmFPX 6-bit | 2,70 GB | 0,0037 | 95,8% |
| Q4_K_M estandar | 2,13 GB | 0,0197 | 91,7% |
| ROCmFPX 4-bit (FP4) | 2,14 GB | 0,0221 | 91,2% |

Perplejidad del fichero: 19,22 (F16 de referencia: 19,20). El autor advierte que la medicion es sobre texto en ingles y no informa directamente sobre calidad en coreano ni en tool calling. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 3,45 GB; con overhead de contexto KV y buffers de ejecucion en llama.cpp, se puede estimar un consumo de entre 4 y 6 GB para la ventana completa de 32.768 tokens, aunque el autor no publica cifras medidas.
- El autor indica que **no se ha probado en hardware AMD**: no hay datos de velocidad ni calidad en ROCm ni Vulkan.
- GPU objetivo declaradas por las etiquetas: AMD (ROCmFPX/Vulkan) y Strix Halo. Cabe en GPUs de consumo con 8 GB o mas; el repo no detalla modelos concretos.
- Opciones de despliegue: llama-server de la rama `main` de HV3002/ROCmFPX con `-ngl 99 -c 32768 --jinja`. No carga en llama.cpp estandar ni en la rama de KRAFTON. Como alternativa, el autor recomienda los GGUF oficiales de KRAFTON, cuyo Q8_0 ofrece la misma calidad.
- Latencia y throughput: no disponibles. El unico dato de rendimiento citado en la model card corresponde a otro modelo (DeepSeek-V4.1-Flash-1214 en Strix Halo de 128 GB, unos 21 tokens por segundo), no a este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-ROCmFPX (esta ficha) | 3,1 B | hasta 32.768 (ejemplo) | GGUF 8-bit ROCmFPX-mix, 3,45 GB | Apache-2.0 | Archivado, no descargable |
| KRAFTON/Raon-1-nano-gguf (Q8_0 oficial) | 3,1 B | no disponible en la ficha | GGUF, Q8_0/Q6_K/Q4_K_M | Apache-2.0 | Disponible |
| KRAFTON/Raon-1-nano (pesos originales) | 3,1 B | no disponible en la ficha | safetensors (base) | Apache-2.0 | Disponible |

## Limitaciones y advertencias

- Repositorio archivado: los ficheros se eliminaron el 31 de diciembre de 2026 y no pueden descargarse; los 2.338 descargas historicas son el unico registro de uso.
- Dependencia de un fork no estandar: 23 pesos usan el tipo ROCmFPX 8-bit, por lo que llama.cpp estandar y la rama de KRAFTON fallan al cargar; se requiere compilar la rama `main` de HV3002/ROCmFPX.
- No se ha probado en hardware AMD, pese a estar orientado a AMD y Vulkan.
- La ficha no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones especificas de contexto o idioma del modelo base.
- Las metricas de calidad se han medido solo sobre texto en ingles de wikitext-2; no hay evaluacion de coreano ni de tool calling.
- La cabeza MTP incluida en el GGUF no ha sido probada.
- Es una publicacion no oficial: los derechos sobre el modelo son de KRAFTON AI, bajo Apache-2.0; la licencia permite uso comercial siempre que se cumplan las condiciones de Apache-2.0 (atribucion y aviso de licencia).
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio de la cuantizacion (archivado): https://huggingface.co/Harsha001/Raon-1-nano-ROCmFPX
- Modelo base KRAFTON/Raon-1-nano: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUF oficiales de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo mencionado en la model card (no relacionado): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
