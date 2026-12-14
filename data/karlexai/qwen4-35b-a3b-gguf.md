# KarLexAI/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Cuenta con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, a los que se suma una tabla de embeddings n-gram de 20.000 millones de parametros. El modelo es multimodal (procesa texto e imagenes) y esta disenado para tareas de razonamiento, conversacion y generacion de codigo con modo de pensamiento explicito.

La ficha que nos ocupa no documenta el modelo original, sino una cuantizacion GGUF de baja precision publicada por KarLexAI bajo la denominacion KLX. El aporte tecnico de esta version es el tratamiento diferenciado de la tabla n-gram: en lugar de almacenarla a 4,5 bits como hacen las cuantizaciones habituales, la guarda a 2,25 bits (tipo estandar Q2_0) y reinvierte el espacio ahorrado en los expertos. El resultado son archivos de entre 19,29 GB y 25,68 GB con menor divergencia KL que las cuantizaciones equivalentes de Unsloth al mismo tamano de archivo.

Esta relevante porque permite ejecutar un modelo MoE de 35B con capacidades multimodales y de razonamiento en hardware de consumo, manteniendo una fidelidad respecto al modelo original (BF16) notablemente alta para precisiones de 1 a 2 bits. Los archivos son GGUF estandar y funcionan con llama.cpp sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tabla de embeddings n-gram (engram) |
| Parametros totales | 55.518.065.792 (35B MoE + 20B tabla n-gram) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado en pruebas de contexto largo) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_S, IQ2_M (mezcla de tipos tensor estandar; tabla n-gram a Q2_0 / 2,25 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. A ello se anade una tabla de embeddings n-gram (`per_layer_token_embd`) de 20.000 millones de parametros, que en el modelo original en BF16 ocupa 40,96 GB de los 111,09 GB totales del checkpoint. El modelo es multimodal (pipeline image-text-to-text) y soporta modo de razonamiento con etiquetas think.

La cuantizacion KLX no modifica la arquitectura: reempaqueta los pesos. La innovacion esta en la asignacion de bits. Las cuantizaciones convencionales de este modelo almacenan la tabla n-gram a 4,5 bits, de modo que mas de la mitad de cada archivo corresponde a dicha tabla. KLX la almacena a 2,25 bits con el tipo estandar Q2_0 y dedica el presupuesto liberado a los tensores de los expertos. En llama.cpp la tabla n-gram se mantiene en RAM del sistema mediante memory-mapping, no en VRAM, por lo que el ahorro afecta a disco y memoria total, mientras que la parte que se descarga a GPU (con `-ngl 99`) es mayor que en los archivos de Unsloth del mismo tamano. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento explicito con modo de pensamiento (etiquetas think).
- Comprension de imagenes (entrada image-text-to-text).
- Tool calling / function calling, evaluado por el autor en la comparativa.
- Manejo de contexto largo, con pruebas especificas reportadas.
- Capacidades de codigo y matematicas: no detalladas en la informacion disponible, aunque el modelo base se presenta como orientado a razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local con imagenes: el modelo acepta entradas de imagen y texto, por lo que puede emplearse en un asistente de escritorio que responda preguntas sobre capturas, diagramas o documentos escaneados sin enviar datos a la nube, usando el archivo IQ2_M (25,68 GB) en una GPU de 24 GB con la tabla n-gram en RAM.
- Razonamiento con traza explicita: el modo de pensamiento permite auditar el proceso de razonamiento en tareas de analisis, lo que resulta util en entornos educativos o de verificacion donde se necesita ver los pasos intermedios.
- Automatizacion con tool calling: el modelo soporta function calling (puntuacion de 86,0 a 87,8 en la evaluacion del autor), lo que permite integrarlo en agentes que consulten APIs, bases de datos o sistemas de archivos en flujos multi-paso.
- Procesamiento de documentos largos: las pruebas de contexto largo del autor (95,3 a 98,7 puntos) indican que el modelo mantiene el rendimiento con entradas extensas, adecuado para resumir contratos, informes o hilos de correo completos.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con el archivo IQ1_S (19,29 GB, 13,25 GB en GPU) cabe en tarjetas de 16 GB, lo que habilita prototipado de agentes y chat local en equipos de desarrollo convencionales.
- Generacion de codigo asistida en local: al ejecutarse con llama.cpp y soportar tool calling, puede integrarse en editores o pipelines de CI/CD como revisor o generador de parches en entornos con requisitos de privacidad.
- Investigacion sobre cuantizacion: los archivos y la metodologia de evaluacion (divergencia KL sobre 11 conjuntos de texto, acuerdo top-1, tool calling, contexto largo y vision) sirven como referencia para estudiar el impacto de la asignacion de bits en modelos MoE con tablas de embeddings grandes.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion (ejecuciones propias con ajustes identicos; BF16 en dos H100, resto en una H100 por archivo). KLD mas baja es mejor; el resto, mas alto es mejor.

| Archivo | Tamano | Sin tabla n-gram | KLD media (11 conjuntos) | Precision | Tool calling | Contexto largo | Vision |
|---|---|---|---|---|---|---|---|
| BF16 | 111,09 GB | 70,13 GB | 0 | 92,8 | 87,2 | 97,3 | 86,0 |
| KLX-IQ1_S | 19,29 GB | 13,53 GB | 0,185 | 92,0 | 86,8 | 95,3 | 83,3 |
| KLX-IQ1_M | 20,37 GB | 14,61 GB | 0,154 | 91,9 | 87,8 | 98,7 | 85,2 |
| UD-IQ1_S | 21,27 GB | 9,75 GB | 0,265 | 86,3 | 85,2 | 92,0 | 87,7 |
| UD-IQ1_M | 22,35 GB | 10,83 GB | 0,218 | 88,9 | 88,0 | 98,0 | 87,2 |
| UD-IQ2_XXS | 23,40 GB | 11,88 GB | 0,169 | 89,8 | 86,8 | 97,3 | 87,2 |
| UD-IQ2_XS | 24,47 GB | 12,95 GB | 0,140 | 90,7 | 87,8 | 94,7 | 88,0 |
| KLX-IQ2_S | 24,63 GB | 18,87 GB | 0,088 | 91,0 | 86,0 | 98,0 | 84,8 |
| UD-IQ2_S | 25,54 GB | 14,02 GB | 0,111 | 91,6 | 88,5 | 95,3 | 87,6 |
| KLX-IQ2_M | 25,68 GB | 19,92 GB | 0,078 | 90,9 | 87,2 | 96,7 | 86,4 |
| UD-IQ2_M | 26,61 GB | 15,09 GB | 0,093 | 92,5 | 86,0 | 97,3 | 87,7 |

El propio autor advierte de que las diferencias de hasta 3 puntos en precision, tool calling, contexto largo y vision estan dentro del ruido entre ejecuciones (intervalos de confianza del 95 % de aproximadamente ±2 a ±5 puntos). La ventaja de KLX se mide en divergencia KL y en tamano de archivo y memoria total; comparados por tamano sin la tabla n-gram (que reside en RAM del sistema), los archivos de Unsloth son mas eficientes en VRAM.

## Requisitos de hardware

- VRAM estimada (pesos descargados a GPU con `-ngl 99`, sin cache KV):
  - KLX-IQ1_S: 13,25 GB.
  - KLX-IQ1_M: 14,32 GB.
  - KLX-IQ2_S: 18,59 GB.
  - KLX-IQ2_M: 19,64 GB.
- La tabla n-gram (entre 5,8 GB y 6,8 GB aproximadamente segun el archivo) se mantiene en RAM del sistema mediante memory-mapping; hay que sumarla a la memoria total disponible, no a la VRAM.
- GPU recomendadas: H100 o A100 para las evaluaciones del autor; en consumo, los archivos IQ1 caben en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, RTX 5070 Ti) y los IQ2 en tarjetas de 24 GB (RTX 4090, RTX 3090). Para IQ2_M conviene margen adicional por el cache KV.
- Despliegue: llama.cpp estandar (sin parches), con soporte de texto e imagenes. No se mencionan otros runtimes (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo activa unos 3.000 millones de parametros por token, lo que en la practica se traduce en velocidad de generacion propia de un modelo denso de ese tamano, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / precision (mejor archivo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B KLX (esta ficha) | 35B MoE + 20B n-gram (3B activos) | No disponible | 0,078 KLD / 90,9 precision (IQ2_M) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B Unsloth Dynamic | 35B MoE + 20B n-gram (3B activos) | No disponible | 0,093 KLD / 92,5 precision (UD-IQ2_M) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B BF16 (original) | 55,5B totales | No disponible | 0 KLD / 92,8 precision | Apache 2.0 | Safetensors en Hugging Face |

No se dispone de informacion sobre otros modelos de la misma categoria (por ejemplo, alternativas MoE de otros fabricantes) en los datos proporcionados.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits introducen degradacion medible: KLD de 0,078 a 0,185 frente a BF16, con perdidas de precision de hasta 6,5 puntos en el archivo mas pequeno (IQ1_S: 92,0 frente a 92,8 de BF16, dentro del ruido segun el autor, pero con vision reducida a 83,3 frente a 86,0).
- En comparacion por tamano sin la tabla n-gram, los archivos de Unsloth son mas eficientes en VRAM; KLX optimiza disco y memoria total, no el consumo de GPU.
- La tabla n-gram ocupa RAM del sistema (memory-mapped); en equipos con poca RAM total el modelo puede no cargar aunque la GPU tenga VRAM suficiente.
- Las cifras de benchmarks son del autor de la cuantizacion, no de evaluaciones independientes; los intervalos de confianza (±2 a ±5 puntos) hacen que diferencias pequenas no sean significativas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan datos especificos de mitigacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen puede tener terminos adicionales que deben consultarse en su repositorio.
- El modelo incluye modo de razonamiento con etiquetas think; en produccion hay que gestionar su eliminacion o exposicion segun el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia (Unsloth Dynamic GGUFs): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Archivo KLX-IQ1_S: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ1_S.gguf
- Archivo KLX-IQ1_M: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ1_M.gguf
- Archivo KLX-IQ2_S: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ2_S.gguf
- Archivo KLX-IQ2_M: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ2_M.gguf
