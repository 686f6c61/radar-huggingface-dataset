# goldnode/LFM2.5-1.2B-Instruct-LowBit-GGUF

## Resumen

LFM2.5-1.2B-Instruct-LowBit-GGUF es un repositorio de cuantizaciones GGUF de baja precision (17 tipos distintos, entre 1,6 y 4,5 bits por peso) del modelo LFM2.5-1.2B-Instruct de LiquidAI, publicado por el usuario goldnode. El modelo base es un transformer de 1.170.340.608 parametros (aproximadamente 1,17 B) orientado a generacion de texto conversacional. Este repositorio no entrena ni modifica el modelo: solo convierte los pesos originales a BF16 con `convert_hf_to_gguf.py` y los cuantiza con `llama-quantize` usando una matriz de importancia (imatrix) calculada con `llama-imatrix`.

El interes del repositorio es doble. Por un lado, ofrece todos los tipos low-bit de llama.cpp con metricas de calidad medidas (KLD medio, KLD del percentil 99, coincidencia del token mas probable y perplejidad) frente a los pesos originales en BF16, lo que permite evaluar el coste real de cada nivel de cuantizacion. Por otro lado, el propio autor advierte de que los ficheros se crearon como banco de pruebas para desarrollar `tenslib` y `tensrun`, y que en bits muy bajos la salida se aleja mucho del modelo original: para uso diario recomienda un GGUF de 4 bits o mas de otro repositorio.

El modelo base pertenece a la familia LFM2.5 de LiquidAI y se distribuye bajo licencia lfm1.0. El repositorio ocupa 8,5 GB en total y acumula 2.393 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de LiquidAI; el repositorio solo contiene pesos cuantizados) |
| Parametros totales | 1.170.340.608 (aproximadamente 1,17 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (entre 2,08 y 4,75 bits por peso efectivos) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia del modelo base, aplicable a estos ficheros) |
| Formato de pesos | GGUF (generado con llama.cpp; incluye fichero imatrix) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base: no se indica si es un transformer denso, hibrido o MoE, ni el numero de capas, cabezas de atencion o dimensiones del modelo. Lo unico verificable es el recuento de parametros del Hub (1.170.340.608) y que el modelo base es LFM2.5-1.2B-Instruct de LiquidAI, una variante instructiva orientada a conversacion.

El proceso de cuantizacion esta documentado con precision. Se parte del commit `b9d816ab510f9a28dca37cb182e9da8b0226e13c` del modelo base, convertido a BF16 con `convert_hf_to_gguf.py`. La matriz de importancia (`LFM2.5-1.2B-Instruct.imatrix.gguf`, incluida en el repositorio) se calcula con `llama-imatrix` sobre 200 fragmentos de 512 tokens de un extracto fijo de WikiText-103 (primeros 600 KB de `wikitext-103-raw-v1`, CC BY-SA 4.0). Cada fichero se genera con `llama-quantize` aplicando la mezcla estandar de llama.cpp para su tipo, sin ningun otro ajuste sobre los pesos. La calidad se mide con `llama-perplexity` frente al fichero BF16 sobre 100 fragmentos de 512 tokens del conjunto de test de WikiText-2, disjunto del texto de calibracion. Todo se ejecuto con llama.cpp en el commit `7bcbc04fbf47`, compilado para CPU.

## Capacidades

- Generacion de texto conversacional en formato instructivo (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con el ecosistema GGUF: funciona en llama.cpp y en las herramientas construidas sobre el, ademas de `tensrun`.
- Uso como banco de pruebas: permite verificar que cada tipo de cuantizacion low-bit carga y se ejecuta correctamente.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingueismo en la informacion disponible.
- No se documenta soporte de function calling ni de razonamiento multi-paso.
- La cuantizacion degrada progresivamente la fidelidad de la distribucion de siguiente token: con IQ1_S solo coincide el token mas probable en un 22,7 % de los casos, mientras que con IQ4_NL la coincidencia sube al 84,7 %.

## Casos de uso

- Evaluacion de cuantizaciones low-bit: el repositorio incluye un fichero de cada tipo con metricas KLD y perplejidad medidas contra BF16, lo que permite comparar el coste de calidad de cada nivel de compresion antes de elegir un GGUF para produccion.
- Pruebas de compatibilidad de runtimes: sirve para validar que una implementacion de llama.cpp o un runtime propio (`tensrun`) carga y ejecuta correctamente todos los tipos low-bit, incluidos IQ1 e IQ2.
- Desarrollo de herramientas de cuantizacion: el fichero imatrix incluido y el procedimiento documentado permiten reproducir exactamente las cuantizaciones y comparar resultados con `SHA256SUMS`.
- Despliegue en entornos con memoria muy limitada: los ficheros de 0,30 a 0,70 GB caben en dispositivos con poca RAM o VRAM, aunque con una perdida de calidad considerable en los tipos mas bajos.
- Experimentos de investigacion sobre degradacion por cuantizacion: la tabla de KLD medio, KLD del percentil 99 y perplejidad por tipo ofrece datos cuantitativos para estudiar como se distribuye el error en modelos de 1,2 B.
- Generacion de texto en CPU: al estar construidos con llama.cpp compilado para CPU, los ficheros pueden ejecutarse en equipos sin GPU, con la salvedad de la calidad reducida en los tipos de menos bits.
- No se recomienda su uso en produccion conversacional: el propio autor indica que, fuera de pruebas, un GGUF de 4 bits o mas de otro repositorio es mejor opcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona metricas de fidelidad de la cuantizacion frente al modelo original en BF16 (perplejidad del original: 19,347 sobre el mismo texto):

| Fichero | Tipo | Tamano | Bits/peso | KLD medio | KLD p99 | Mismo token top | Perplejidad |
|---|---|---:|---:|---:|---:|---:|---:|
| IQ1_S | IQ1_S | 0,30 GB | 2,08 | 3,3215 | 10,125 | 22,7 % | 353,610 |
| IQ1_M | IQ1_M | 0,33 GB | 2,23 | 2,3758 | 8,743 | 33,0 % | 137,688 |
| IQ2_XXS | IQ2_XXS | 0,37 GB | 2,49 | 1,3957 | 6,223 | 46,9 % | 51,877 |
| IQ2_XS | IQ2_XS | 0,40 GB | 2,71 | 1,0388 | 4,964 | 52,8 % | 36,711 |
| IQ2_S | IQ2_S | 0,40 GB | 2,76 | 0,8675 | 4,480 | 56,7 % | 30,838 |
| IQ2_M | IQ2_M | 0,43 GB | 2,96 | 0,6919 | 3,852 | 61,1 % | 25,679 |
| Q2_K_S | Q2_K_S | 0,46 GB | 3,15 | 0,8279 | 4,207 | 57,3 % | 30,786 |
| Q2_K | Q2_K | 0,48 GB | 3,30 | 0,6809 | 3,801 | 60,9 % | 26,879 |
| IQ3_XXS | IQ3_XXS | 0,49 GB | 3,35 | 0,3979 | 2,530 | 69,5 % | 22,493 |
| IQ3_XS | IQ3_XS | 0,54 GB | 3,67 | 0,3307 | 2,061 | 72,1 % | 21,308 |
| IQ3_S | IQ3_S | 0,56 GB | 3,81 | 0,2916 | 1,926 | 73,4 % | 21,522 |
| Q3_K_S | Q3_K_S | 0,56 GB | 3,81 | 0,3685 | 2,416 | 70,7 % | 23,831 |
| IQ3_M | IQ3_M | 0,57 GB | 3,87 | 0,2632 | 1,743 | 75,1 % | 21,144 |
| Q3_K_M | Q3_K_M | 0,60 GB | 4,10 | 0,2364 | 1,688 | 76,3 % | 20,755 |
| Q3_K_L | Q3_K_L | 0,64 GB | 4,34 | 0,2139 | 1,525 | 77,2 % | 20,664 |
| IQ4_XS | IQ4_XS | 0,66 GB | 4,53 | 0,0959 | 0,703 | 84,2 % | 19,714 |
| IQ4_NL | IQ4_NL | 0,70 GB | 4,75 | 0,0911 | 0,657 | 84,7 % | 20,082 |

Los bits por peso efectivos superan el nominal del tipo porque la mezcla de llama.cpp mantiene los embeddings y algunos tensores sensibles en mayor precision; en un modelo de 1,17 B esa proporcion es mayor que en modelos grandes.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,30 GB (IQ1_S) y 0,70 GB (IQ4_NL) solo para los pesos; hay que sumar la memoria de la cache KV y el overhead del runtime, que dependen del contexto configurado (no disponible).
- GPU recomendadas: al ser un modelo de 1,17 B en GGUF, cualquier GPU consumer reciente puede ejecutarlo; no se publican recomendaciones especificas de A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM libre, y tambien en CPU.
- Opciones de despliegue: llama.cpp y las herramientas construidas sobre el (tag `llama.cpp`, `endpoints_compatible`), ademas de `tensrun`, el runtime del autor.
- Latencia y throughput estimados: no disponible. Las mediciones se hicieron con llama.cpp compilado para CPU, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-LowBit-GGUF (este) | 1,17 B | no disponible | GGUF (17 tipos low-bit) | lfm1.0 | Hugging Face, 2.393 descargas |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1,17 B | no disponible | pesos originales (BF16) | lfm1.0 | Hugging Face, modelo oficial |
| Otros GGUF de 4 bits o mas de LFM2.5-1.2B-Instruct | 1,17 B | no disponible | GGUF | lfm1.0 | citados por el autor como alternativa recomendada para uso diario |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria (por ejemplo, otras familias de 1-2 B) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad degradada: el propio autor advierte de que en estos niveles de bits la salida se aleja mucho del modelo original, y "muy lejos" en el extremo bajo. Con IQ1_S la perplejidad pasa de 19,347 a 353,610 y solo coincide el token mas probable en el 22,7 % de los casos.
- No apto para uso diario: el autor recomienda explicitamente un GGUF de 4 bits o mas de otro repositorio para uso cotidiano.
- Riesgo de alucinacion elevado en los tipos de menos bits, derivado de la divergencia de la distribucion de siguiente token (KLD medio de hasta 3,3215 en IQ1_S).
- Licencia lfm1.0: es una licencia "other" con nombre propio; hay que leer `LICENSE` antes de cualquier uso comercial, ya que no se detallan aqui sus restricciones.
- Idiomas soportados: no disponibles; no se puede asumir multilingueismo.
- Longitud de contexto: no disponible; no se puede planificar el uso en conversaciones largas sin consultar la model card del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.
- Los ficheros se generaron con una version concreta de llama.cpp (commit `7bcbc04fbf47`); versiones mas antiguas del runtime podrian no soportar todos los tipos IQ.
- El repositorio ocupa 8,5 GB en total por incluir los 17 ficheros y la imatrix; descargar el repo completo no es necesario si solo se quiere un tipo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/LFM2.5-1.2B-Instruct-LowBit-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Commit del modelo base usado: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- tenslib: https://github.com/tenslib/tenslib
- tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext
