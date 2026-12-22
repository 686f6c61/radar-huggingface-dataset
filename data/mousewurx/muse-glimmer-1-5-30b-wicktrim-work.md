# MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-work

## Resumen

Muse Glimmer 1.5 30B WickTrim-work es un repositorio de trabajo publicado por el usuario MouseWurX que contiene cuantizaciones GGUF experimentales del modelo base Muse Glimmer 1.5 30B, desarrollado por Meta. El objetivo del proyecto WickTrim es asignar tipos de cuantizacion de llama.cpp por bloques del modelo segun su sensibilidad estimada, de modo que las partes mas criticas reciban mas bits y las menos criticas se compriman mas agresivamente.

Este repositorio concreto documenta un primer intento fallido (21 de diciembre de 2026) en el que las cuantizaciones WickTrim a 3 y 4 bits obtuvieron una divergencia KL entre 3,3 y 5,7 veces peor que los ficheros estandar de llama.cpp del mismo tamano. Los dos ficheros WickTrim fueron retirados el 22 de diciembre de 2026 y solo se conservan los dos ficheros `STOCK` de referencia junto con los resultados brutos y las estimaciones por capa.

El modelo base tiene 27.854.794.240 parametros (aproximadamente 27,9 mil millones) y el repositorio ocupa 53,5 GB. Es relevante como caso practico de analisis de sensibilidad por capas en cuantizacion mixta y como advertencia sobre estimadores de coste poco fiables en modelos con escalado de salidas por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Meta; el repositorio solo distribuye cuantizaciones GGUF) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ3_XXS (11,50 GB) e IQ4_XS (15,26 GB) en los ficheros STOCK; WickTrim mixto con imatrix en los ficheros retirados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B en la documentacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. La model card si menciona que el modelo escala las salidas de sus capas y suaviza las puntuaciones finales, lo que, segun el autor, podria explicar por que las capas finales parecen mas baratas de cuantizar de lo que realmente son.

Tampoco hay datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO). El trabajo documentado en este repositorio es exclusivamente de cuantizacion: WickTrim estima el coste de cuantizar cada parte del modelo y asigna tipos estandar de llama.cpp en consecuencia, usando una matriz de importancia (imatrix) comun para cada par de ficheros. En el primer intento, el estimador predijo una caida de coste de unas 100 veces entre las capas 17 y 30, lo que llevo a asignar unos 2 bits (IQ2_XXS) a casi todas las capas de la 27 a la 51. Las mediciones posteriores mostraron que las capas tardias son las mas sensibles: comprimir una sola capa a IQ2_XXS anadio 0,0143 de KLD en la capa 47 frente a una estimacion de 0,010, mientras que la capa 4 anadio 0,0032 frente a una estimacion de 0,897. La escala del estimador deriva unas 700 veces entre capas, frente a un limite de confianza de 8.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y los ficheros son del modelo de texto (no multimodal).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que los GGUF pueden servirse mediante endpoints compatibles con llama.cpp.
- Razonamiento, codigo, matematicas y tool calling: no hay informacion especifica en la documentacion proporcionada sobre estas capacidades del modelo base.
- Capacidades multilingues: no disponible.
- Modo de pensamiento o etiquetas think: no se menciona en la informacion disponible.
- Vision o audio: no disponible; la model card indica explicitamente que los ficheros son solo del modelo de texto.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion mixta: el repositorio sirve como banco de pruebas reproducible para comparar cuantizaciones GGUF personalizadas frente a las estandar de llama.cpp, con metricas de KLD sobre wikitext-2 y sobre las propias respuestas del modelo.
- Inferencia local de un modelo de 30B en GPU de consumo: los ficheros STOCK IQ3_XXS (11,50 GB) e IQ4_XS (15,26 GB) permiten ejecutar el modelo base en tarjetas con 12-16 GB de VRAM usando llama.cpp, a costa de una perdida de calidad medible (KLD de 0,105 y 0,022 respectivamente frente al BF16).
- Servicio de chat conversacional con llama.cpp: el modelo esta etiquetado como conversacional y los GGUF son compatibles con endpoints, por lo que puede desplegarse detras de un servidor llama.cpp para prototipos de asistente.
- Investigacion sobre estimadores de sensibilidad por capa: los ficheros `err-*.tsv` y `kld.tsv` permiten reproducir el analisis de por que el estimador de WickTrim fallo en las capas finales de este modelo.
- Baseline para futuras cuantizaciones: los ficheros STOCK con sus checksums sirven como referencia para validar nuevas propuestas de cuantizacion (por ejemplo, el plan de 3 bits corregido publicado en el repositorio de release).
- Analisis de deriva de cuantizacion en produccion: la metrica "KLD on its own answers" sobre tareas de tool calling retenidas ofrece un metodo para medir el impacto real de una cuantizacion en el comportamiento del modelo, no solo en la perplejidad.

## Benchmarks y rendimiento

Resultados del primer intento (21 de diciembre de 2026), medidos sobre wikitext-2 frente al modelo BF16 completo:

| Fichero | Tamano | KLD vs BF16 (wikitext-2) | Misma palabra top | KLD en sus propias respuestas | Velocidad de escritura | Veredicto |
|---|---|---|---|---|---|---|
| `STOCK-IQ3_XXS.gguf` | 11,50 GB | 0,105 ± 0,002 | 87,5% | 0,050 | 90 t/s | mejor |
| `WICK-3-IQ3_XXS.gguf` | 11,50 GB | 0,345 ± 0,004 | 78,0% | 0,189 | 105 t/s | pierde: 3,3 veces la deriva de stock |
| `STOCK-IQ4_XS.gguf` | 15,26 GB | 0,022 ± 0,0003 | 94,3% | 0,011 | 115 t/s | mejor |
| `WICK-4-IQ4_XS.gguf` | 15,26 GB | 0,125 ± 0,002 | 87,5% | 0,050 | 94 t/s | pierde: 5,7 veces la deriva de stock |

Mediciones de sensibilidad por capa (comprimiendo una capa a IQ2_XXS, 22 de diciembre de 2026):

| Capa comprimida | KLD anadido real | Coste estimado |
|---|---|---|
| 4 | 0,0032 | 0,897 |
| 13 | 0,0023 | 1,096 |
| 21 | 0,0084 | 0,237 |
| 30 | 0,0085 | 0,017 |
| 38 | 0,0125 | 0,026 |
| 47 | 0,0143 | 0,010 |

Resultados del segundo intento (plan de 3 bits corregido, publicado en el repositorio de release):

| Fichero | Tamano | KLD vs BF16 (wikitext-2) |
|---|---|---|
| IQ3_XXS stock (llama.cpp, imatrix) | 11,50 GB | 0,105 |
| IQ4_XS stock (llama.cpp, imatrix) | 15,26 GB | 0,022 |
| Plan nuevo WickTrim (GGUF plano) | 11,50 GB | 0,080 |
| WICK-3-R (WickTrim + redondeo aprendido) | 11,50 GB | 0,068 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,5 GB para IQ3_XXS y 15,26 GB para IQ4_XS, mas la sobrecarga de contexto y KV cache.
- GPU recomendadas: no se especifican en la documentacion; las pruebas de velocidad se realizaron en una tarjeta de centro de datos alquilada cuyo modelo no se indica.
- GPU de consumo: IQ3_XXS cabe en tarjetas de 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070); IQ4_XS requiere 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090). El autor advierte que no ha probado tarjetas domesticas y que las velocidades diferiran.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de imatrix); otros motores compatibles con GGUF como Ollama o vLLM no se mencionan en la documentacion.
- Latencia y throughput: 90 t/s (STOCK IQ3_XXS), 105 t/s (WICK-3), 115 t/s (STOCK IQ4_XS) y 94 t/s (WICK-4) en la tarjeta de centro de datos usada para las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 (wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B WickTrim-work (este repo) | 27,9B | no disponible | 0,105 (IQ3_XXS stock) / 0,022 (IQ4_XS stock) | Apache-2.0 | Hugging Face, trabajo en curso |
| Muse Glimmer 1.5 30B WickTrim-GGUF (release) | 27,9B | no disponible | 0,068 (WICK-3-R, 11,50 GB) | Apache-2.0 | Hugging Face, release |
| Muse Glimmer 1.5 30B GSQ-RCO (ISTA-DASLab) | 27,9B | no disponible | no medido por el autor | no disponible | Hugging Face |
| Muse Glimmer 1.5 30B base (Meta) | 27,9B | no disponible | referencia BF16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los ficheros WickTrim de este repositorio fueron retirados por su mal rendimiento: la deriva KLD era 3,3 veces mayor que stock a 3 bits y 5,7 veces mayor a 4 bits. No deben usarse en produccion.
- El estimador de coste por capa de WickTrim fallo en este modelo: su escala deriva unas 700 veces entre capas, muy por encima del limite de confianza de 8 que maneja el autor. La causa exacta no esta probada.
- Los ficheros disponibles son solo del modelo de texto; no incluyen capacidades multimodales.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en la documentacion proporcionada.
- Las velocidades medidas proceden de una tarjeta de centro de datos alquilada; el rendimiento en GPU de consumo no ha sido probado.
- El repositorio se describe como trabajo en curso (`work-in-progress`) y contiene un borrador de model card sin completar (`files/README.md`) que el autor pide ignorar.
- La licencia Apache-2.0 se hereda del modelo base de Meta; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-work
- Repositorio de release (segundo intento, 3 bits): https://huggingface.co/MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Grafica del segundo intento: https://mousewurx-wicktrim-paper.static.hf.space/graphs/glimmer-wikitext.svg
- Grafica del primer intento: https://mousewurx-wicktrim-paper.static.hf.space/graphs/glimmer-first-try.svg
