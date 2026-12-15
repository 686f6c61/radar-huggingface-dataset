# naghs/Ergo-IQ2_XXS-GGUF

## Resumen

Ergo-IQ2_XXS-GGUF es una cuantizacion de tipo GGUF para llama.cpp del modelo base Amazon-FMR/Ergo, publicada por el usuario naghs. Se trata de una cuantizacion agresiva a 2,20 bits por peso (IQ2_XXS en todos los expertos enrutados y Q8_0 en el resto de tensores) que reduce el peso total del modelo a 304,5 GB, repartidos en ficheros de menos de 50 GB, frente a los pesos completos del release original.

El modelo subyacente, Ergo, es un transformer de mezcla de expertos (MoE) desarrollado por Amazon, con 1,1 billones de parametros totales y 63 capas MoE, segun los metadatos del Hub. Esta cuantizacion esta pensada para hacer viable la inferencia de un modelo de ese tamano en entornos con unos 284 GiB de VRAM mas RAM de sistema, a costa de una perdida de calidad notable que el propio autor documenta de forma explicita.

Es relevante ahora porque demuestra el estado actual de las tecnicas de cuantizacion extrema con matrices de importancia (imatrix) aplicadas a modelos MoE de escala frontera, y porque la model card publica metricas de degradacion medibles (perplejidad, coincidencia de top token, divergencia KL) que permiten evaluar el compromiso entre tamano y calidad antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 63 capas MoE; 16 capas de atencion completa y 48 capas de ventana deslizante de 512 tokens |
| Parametros totales | 1.105.550.933.760 (aprox. 1,1 billones), segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la nota de ejecucion menciona un ejemplo a 128K de contexto (cache KV de unos 8 GiB) |
| Tipos de cuantizacion | IQ2_XXS (126 tensores de expertos enrutados), Q8_0 (258 tensores de atencion, expertos compartidos, capa densa, embedding y cabeza de salida), F32 (765 tensores de routers, normas y escalas); media de 2,20 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (con Acceptable Use Policy) |
| Formato de pesos | GGUF, dividido en ficheros de menos de 50 GB; repo de 304,5 GB (283,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 63 capas con atencion hibrida: 16 capas de atencion completa y 48 capas de atencion con ventana deslizante de 512 tokens. Esta cuantizacion concreta no ha sido entrenada: es un proceso de conversion y cuantizacion. Los pesos del release de Amazon en la revision `6c3135eb` (expertos enrutados en MXFP4, resto en BF16) se convirtieron a GGUF con `convert_hf_to_gguf.py` de llama.cpp en el commit `1f48d0c2` con `--outtype bf16`, lo que reempaqueta los expertos MXFP4 bit a bit.

Posteriormente se cuantizo con `llama-quantize` del mismo commit usando la matriz de importancia `ergo-imatrix.gguf` y el mapa de tipos de HumanjavaEnterprises, con una modificacion: las 58 lineas de `ffn_up_exps` que el mapa asignaba a IQ1_M se cambiaron a IQ2_XXS, de modo que ningun tensor baja de 2 bits. Los tensores no listados en el mapa toman el tipo base Q8_0. El comando empleado fue `llama-quantize --allow-requantize --imatrix ergo-imatrix.gguf --tensor-type-file ergo-iq2xxs-typemap.txt Ergo-MXFP4-00001-of-00014.gguf Ergo-IQ2_XXS.gguf Q8_0 16`.

## Capacidades

- Generacion de texto conversacional (el pipeline declarado es text-generation y el tag incluye conversational).
- Razonamiento y conocimiento factual en el sentido del modelo base, aunque degradado por la cuantizacion (ver seccion de benchmarks y limitaciones).
- Soporte de inferencia con llama.cpp, incluida la carga de GGUF dividido en partes.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizaciones extremas en MoE: investigadores que quieran medir el impacto de IQ2_XXS con imatrix sobre un modelo de 1,1 billones de parametros pueden reproducir el pipeline documentado (convertir, aplicar imatrix, cuantizar con mapa de tipos) y comparar perplejidad y divergencia KL frente al release sin perdidas.
- Despliegue en clústeres con VRAM limitada: el modelo ocupa unos 284 GiB en VRAM mas RAM de sistema, por lo que cabe en configuraciones de 4 a 8 GPU de 80 GB (A100/H100) con offload parcial, algo inviable con los pesos completos en BF16.
- Experimentacion con contextos largos: las 16 capas de atencion completa consumen 64 KiB por token a 16 bits (unos 8 GiB a 128K de contexto) y las 48 capas de ventana deslizante anaden unos 96 MiB por secuencia, lo que permite probar ventanas de 128K en hardware moderado.
- Prototipado de pipelines de generacion de texto en llama.cpp: el formato GGUF dividido en partes de menos de 50 GB facilita la distribucion y la carga progresiva en entornos de investigacion.
- Servido con endpoints compatibles: el tag `endpoints_compatible` permite integrarlo en plataformas de inferencia que acepten GGUF, aunque con las reservas de calidad documentadas.
- Estudio de fallos factuales inducidos por cuantizacion: los ejemplos publicados (por ejemplo, "Tim Berners-" seguido de "Lee" con probabilidad 0,00 en la cuantizacion frente a 1,00 en el release) sirven como casos de prueba para analizar donde falla la cuantizacion a 2 bits.

## Benchmarks y rendimiento

Medido con llama.cpp (commit `1f48d0c2`, CPU) frente a un GGUF sin perdidas del release, sobre un texto de hechos generales de unas 870 palabras en 8 fragmentos de 128 tokens (504 posiciones evaluadas):

| Metrica | Release (sin perdidas) | Esta cuantizacion |
|---|---|---|
| Perplejidad | 1,99 ± 0,11 | 4,21 ± 0,40 |
| Probabilidad media del siguiente token correcto | 0,71 | 0,55 |
| Coincidencia de top token con el release | — | 74,0% |
| Divergencia KL (media / mediana / p90) | — | 0,71 / 0,26 / 2,09 |

En las 293 posiciones donde el release es confiado (top token por encima de 0,8), la cuantizacion coincide en 265. Prueba preliminar con `llama-perplexity` sobre 3 fragmentos de 512 tokens de documentacion de llama.cpp: PPL 4,49 ± 0,45, sin ejecucion comparable del release.

## Requisitos de hardware

- VRAM estimada: unos 284 GiB (283,6 GiB) de pesos, mas RAM de sistema; la cache KV anade unos 8 GiB a 128K de contexto en las capas de atencion completa y unos 96 MiB por secuencia en las de ventana deslizante.
- GPU recomendadas: configuraciones multi-GPU de 80 GB (A100, H100) o superiores; no cabe en una unica GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual; requeriria offload masivo a RAM de sistema con penalizacion severa de latencia.
- Opciones de despliegue: llama.cpp (commit `1f48d0c2` o posterior con soporte para Ergo); no se documentan otras opciones en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-IQ2_XXS-GGUF (esta ficha) | 1,1 billones totales (MoE) | no disponible (ejemplo a 128K) | GGUF IQ2_XXS/Q8_0, 304,5 GB | amazon-ergo-open-weights-license | Hugging Face (naghs) |
| Amazon-FMR/Ergo (release) | 1,1 billones totales (MoE) | no disponible | MXFP4/BF16 | amazon-ergo-open-weights-license | Hugging Face (Amazon-FMR) |
| HumanjavaEnterprises/Ergo-upstream-GGUF | 1,1 billones totales (MoE) | no disponible | GGUF con mapa de tipos original | amazon-ergo-open-weights-license | Hugging Face (HumanjavaEnterprises) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad severa: perplejidad 4,21 frente a 1,99 del release y solo un 74% de coincidencia de top token; el propio autor advierte que "pierde mucho" frente al release completo.
- Errores factuales concretos documentados: tras "Tim Berners-" el modelo prefiere "," en lugar de "Lee"; tras "In the northern hemisphere, the coldest" prefiere "place" en lugar de "season".
- La muestra de evaluacion es pequena (504 posiciones), aunque la diferencia queda fuera de los margenes de error.
- La causa de la degradacion es el almacenamiento de los expertos enrutados a 2 bits; la imatrix cubrio todos los tensores de expertos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: elevado en hechos factuales por la degradacion de la distribucion de probabilidad descrita.
- Idiomas soportados: no disponible.
- Restricciones de licencia: la Amazon Ergo Open Weights License incluye una Acceptable Use Policy y condiciones adicionales que aplican a cualquier uso de estos ficheros; revisar el LICENSE.md antes de uso comercial.
- Requiere una build de llama.cpp que soporte Ergo (probado con el commit `1f48d0c2`); versiones anteriores pueden no cargar el modelo.
- El modelo no cabe en hardware consumer; el despliegue exige infraestructura multi-GPU de 80 GB o superior.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/naghs/Ergo-IQ2_XXS-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Matriz de importancia y GGUF de referencia: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Receta de mapa de tipos: https://github.com/HumanjavaEnterprises/ergo-upstream
- llama.cpp: https://github.com/ggml-org/llama.cpp
