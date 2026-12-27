# hif1000/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion cuantizada en formato GGUF del modelo de lenguaje Muse-Glimmer-1.5-30B, desarrollado originalmente por meta-models. Esta version la publica el usuario hif1000 en Hugging Face y esta pensada para inferencia local en CPU y GPU mediante llama.cpp y motores compatibles con GGUF. El modelo base tiene 27.862.491.776 parametros, es de uso conversacional y se distribuye bajo licencia Apache 2.0.

La cuantizacion propuesta emplea una familia propia denominada SQ (SQ2_K_XL hasta SQ8), comparada con las cuantizaciones UD de Unsloth. El autor reporta valores de divergencia KL medidas con el modo `--kl-divergence` de `llama-perplexity` de llama.cpp: SQ2_K_XL obtiene KL 0,035780 frente a 0,059732 de UD-Q2_K_XL, y SQ8 obtiene KL 0,000816 con 26,124 GiB frente a 0,000896 de Q8_0 con 27,579 GiB.

Su relevancia radica en la reduccion de tamano conservando la calidad del modelo base: las variantes SQ4_K_XL y SQ5_K_XL ocupan 14,775 GiB y 20,180 GiB respectivamente, lo que permite desplegar un modelo de casi 28.000 millones de parametros en hardware de consumo. Ademas, el autor anuncia soporte en desarrollo para estas cuantizaciones en el motor de inferencia Shifter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.862.491.776 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SQ2_K_XL, SQ3_K_XL, SQ4_K_XL, SQ5_K_XL, SQ6_K_XL, SQ8 (familia SQ); comparable con UD-Q2_K_XL a UD-Q6_K_XL y Q8_0 de Unsloth |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B, ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de alineamiento como RLHF o DPO. Los metadatos del Hub unicamente indican que el modelo de origen lo publica meta-models y que tiene 27.862.491.776 parametros.

La contribucion tecnica documentada de esta version es el proceso de cuantizacion. Las variantes SQ se comparan con las cuantizaciones UD de Unsloth evaluando la divergencia KL frente al modelo sin cuantizar mediante `llama-perplexity --kl-divergence` de llama.cpp. Segun los datos del autor:

| Cuantizacion SQ | Tamano (GiB) | KL | Cuantizacion comparable | Tamano (GiB) | KL |
|---|---:|---:|---|---:|---:|
| SQ2_K_XL | 11,836 | 0,035780 | UD-Q2_K_XL | 11,585 | 0,059732 |
| SQ3_K_XL | 13,387 | 0,021226 | UD-Q3_K_XL | 13,146 | 0,032171 |
| SQ4_K_XL | 14,775 | 0,016058 | UD-Q4_K_XL (outlier) | 14,609 | 0,054126 |
| SQ5_K_XL | 20,180 | 0,002848 | UD-Q5_K_XL | 20,281 | 0,003960 |
| SQ6_K_XL | 23,694 | 0,001025 | UD-Q6_K_XL | 24,443 | 0,001361 |
| SQ8 | 26,124 | 0,000816 | Q8_0 | 27,579 | 0,000896 |

Se anuncia trabajo en curso para dar soporte a estas cuantizaciones en el motor de inferencia Shifter.

## Capacidades

- Generacion de texto de caracter conversacional, segun la etiqueta `conversational` de la ficha del modelo.
- Compatible con el esquema de endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Ejecucion mediante cuantizacion GGUF en llama.cpp y motores compatibles, incluido el soporte en preparacion para Shifter.
- Razonamiento, generacion de codigo, matematicas, capacidades multilingues, tool calling, agentes y vision: no disponibles.
- No se documentan capacidades especiales como modo de razonamiento o audio.

## Casos de uso

- Asistencia conversacional local: el modelo es de caracter conversacional y se distribuye en cuantizaciones de 11,8 GiB a 26,1 GiB, lo que permite desplegar una alternativa de ~28.000 millones de parametros en un PC con GPU de consumo sin depender de la nube.
- Prototipado de aplicaciones con limites de memoria: las variantes SQ2_K_XL (11,836 GiB) y SQ3_K_XL (13,387 GiB) facilitan pruebas en equipos con 16 GB de VRAM antes de subir a cuantizaciones mayores.
- Produccion local de baja latencia: SQ4_K_XL (14,775 GiB) con KL 0,016058 frente a SQ4_K_XL de Unsloth (0,054126) reduce la deriva respecto al modelo base sin regenerar pesos.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL publicados permiten a equipos de investigacion replicar el metodo `llama-perplexity --kl-divergence` y decidir el equilibro tamano-calidad.
- Integracion en endpoints: la etiqueta `endpoints_compatible` indica que el paquete se puede cargar en infraestructuras de inferencia gestionadas que acepten GGUF.
- Experimentacion con Shifter: el autor mantiene el repositorio de Shifter como destino previsto para inferencia con estas cuantizaciones.
- Uso comercial: la licencia Apache 2.0 autoriza uso comercial sin restricciones de atribucion adicionales, siempre que se cumplan sus terminos.

## Benchmarks y rendimiento

El autor solo publica medidas de divergencia KL frente al modelo sin cuantizar, no resultados de benchmarks academicos como MMLU, HumanEval o GSM8K:

| Cuantizacion | Tamano (GiB) | KL |
|---|---:|---:|
| SQ2_K_XL | 11,836 | 0,035780 |
| SQ3_K_XL | 13,387 | 0,021226 |
| SQ4_K_XL | 14,775 | 0,016058 |
| SQ5_K_XL | 20,180 | 0,002848 |
| SQ6_K_XL | 23,694 | 0,001025 |
| SQ8 | 26,124 | 0,000816 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de pesos en disco): SQ2_K_XL 11,836 GiB; SQ3_K_XL 13,387 GiB; SQ4_K_XL 14,775 GiB; SQ5_K_XL 20,180 GiB; SQ6_K_XL 23,694 GiB; SQ8 26,124 GiB. A esto hay que sumar la memoria de la cache KV, cuyo tamano no se puede calcular sin la longitud de contexto y la arquitectura, ambos no disponibles.
- GPU recomendadas: no disponibles por parte del autor. Por volumen de pesos, SQ2_K_XL y SQ3_K_XL encajan en GPUs de 16 GB, SQ4_K_XL en GPUs de 16-24 GB y SQ5_K_XL a SQ8 en GPUs de 24 GB o superiores.
- Cabe en GPU de consumo: las cuantizaciones SQ2_K_XL a SQ4_K_XL son las candidatas para RTX 4060 Ti 16 GB, RTX 4080, RTX 4090 y similares, siempre que la cache KV no supere el margen libre.
- Despliegue: llama.cpp (formato nativo GGUF y herramienta `llama-perplexity`), Ollama y otros motores compatibles con GGUF. Soporte anunciado para Shifter en preparacion. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput en tokens por segundo: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano (GiB) | KL | Licencia |
|---|---|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B SQ4_K_XL (hif1000) | 27.862.491.776 | SQ4_K_XL | 14,775 | 0,016058 | Apache 2.0 |
| Muse-Glimmer-1.5-30B UD-Q4_K_XL (Unsloth) | 27.862.491.776 | UD-Q4_K_XL | 14,609 | 0,054126 | Apache 2.0 |
| Muse-Glimmer-1.5-30B Q8_0 (Unsloth) | 27.862.491.776 | Q8_0 | 27,579 | 0,000896 | Apache 2.0 |
| Muse-Glimmer-1.5-30B SQ8 (hif1000) | 27.862.491.776 | SQ8 | 26,124 | 0,000816 | Apache 2.0 |

La comparativa solo puede hacerse frente a otras cuantizaciones del mismo modelo base, porque no se dispone de datos sobre modelos alternativos de la misma categoria (parametros, contexto, rendimiento) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No hay documentacion sobre sesgos del modelo base ni sobre la cuantizacion.
- Riesgo de alucinacion: no documentado. La divergencia KL creciente en SQ2_K_XL (0,035780) y SQ3_K_XL (0,021226) implica una deriva mayor respecto al modelo original en esas variantes, con el consiguiente aumento de riesgo de degradacion de la calidad.
- Limitaciones de contexto e idioma: no disponibles; ni la longitud de contexto ni los idiomas soportados aparecen en la ficha.
- Licencia: Apache 2.0, uso comercial permitido. No se indican restricciones adicionales en la model card.
- Caveat de produccion: las cuantizaciones SQ estan en soporte en desarrollo en Shifter; para uso en produccion conviene verificar el motor de inferencia elegido.
- Este repositorio es una cuantizacion de terceros (hif1000) sobre el modelo meta-models/Muse-Glimmer-1.5-30B; la responsabilidad sobre el modelo base recae en el autor original.
- El valor de KL de UD-Q4_K_XL aparece marcado como outlier por el autor (0,054126 frente a 0,016058 de SQ4_K_XL).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Shifter: https://github.com/yufenghuang/shifter
- Perfil del autor: https://huggingface.co/hif1000
