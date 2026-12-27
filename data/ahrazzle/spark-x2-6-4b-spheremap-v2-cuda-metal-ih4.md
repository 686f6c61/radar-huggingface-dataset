# ahrazzle/Spark-X2.6-4B-SphereMap-v2-CUDA-Metal-IH4

## Resumen

Spark-X2.6-4B-SphereMap-v2-CUDA-Metal-IH4 es una cuantizacion de 4 bits del modelo XHToken/Spark-X2.6-4B publicada por el usuario ahrazzle en Hugging Face. El checkpoint empaqueta las 180 matrices lineales W4 en bloques de 64 elementos rotados mediante una transformada de Hadamard (formato IH-4), reduciendo el payload a 2.193 GiB frente a los 7.659 GiB del tensor payload en BF16, es decir, una reduccion de 3.49x. La model card situa los parametros logicos en 4.112.079.360 y el tamaño del repositorio en 2.4 GB.

El objetivo es permitir la generacion de texto en GPU de consumo con una perdida de calidad medida frente a la referencia BF16: perplejidad de 42.17 frente a 40.26 (+4.75%), coincidencia top-1 del 84.02% en 244 predicciones y un SQNR medio de 22.47 dB. En una RTX 3080 Laptop GPU el decode greedy alcanza 9.96 tok/s frente a 3.53 tok/s del modelo BF16 de referencia (2.82x) y el pico de VRAM asignada baja de 5.880 MiB a 2.333 MiB.

Su relevancia ahora es acotada: es un checkpoint recien publicado (27 de diciembre de 2026), sin descargas ni likes, con licencia Apache 2.0 y destinado a entornos locales con PyTorch y un loader propio (`spark_spheremap`). No sustituye al modelo base para casos que exijan maxima fidelidad, pero reduce de forma medible los requisitos de memoria y mejora el throughput en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en transformer (inferido del modelo base Spark-X2.6-4B); detalles no disponibles |
| Parametros totales | 4.112.079.360 parametros logicos (metadatos del Hub: 2.288.867.840) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4 int4 por bloques rotados de 64 elementos (Hadamard, tier IH-4), embedding y head W8 empatados, 36 puertas sigmoid de head y todas las normalizaciones en BF16 (109 tensores), cuantizacion de 8 bits |
| Idiomas soportados | No disponible (la model card solo emplea pasajes de evaluacion en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en checkpoint empaquetado de 2.354.830.888 bytes (2.193 GiB de payload) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo XHToken/Spark-X2.6-4B fijado en la revision `12ccdad6047e5a42fc84915b73ec854b50b6cba5`. Se conservan 180 matrices lineales en W4, cada una particionada en bloques de 64 pesos sobre los que se aplica una transformada de Hadamard de 64 puntos antes de cuantizar; el loader decodifica una proyeccion cada vez a BF16. Todas las matrices W4 quedan dentro del rango 22.341-22.367 dB de SQNR. Los pesos de embedding y de la cabeza de salida se mantienen en W8 empatados, y 109 tensores (las 36 puertas sigmoid de la cabeza y todas las normalizaciones) permanecen en BF16.

La model card explica una decision de diseño relevante: una variante companion que almacenaba los mismos codigos de 4 bits mediante una tabla de lookup de 16 entradas y dejaba las `down_proj` sin rotar degradaba a 17.97 dB de SQNR en la capa 35, aumentaba la perplejidad un 62.13% sobre BF16 y producia muestras de prosa incoherentes; por eso solo se publica el tier con todas las proyecciones rotadas. La esfera de cuantizacion ("SphereMap") parte de una evaluacion offline de 244 predicciones de siguiente token sobre cuatro pasajes en ingles, comparando logits en bloques de 8 token contra una referencia BF16 en streaming, con reinicio de estado entre pasajes. No se documenta el dataset de preentrenamiento ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con cache KV (`past_key_values`), segun el ejemplo de codigo de la model card.
- Inferencia causal en un solo paso de siguiente token mediante `sp.project(model, out.last_hidden_state[:, -1])`, con seleccion greedy.
- Uso como modelo conversacional (etiqueta `conversational` en el Hub).
- Compatible con la interfaz de Transformers 4.57.1 y con el paquete propio `spark_spheremap`; requiere confianza y ejecucion de codigo personalizado (`custom_code`) al cargar.
- Resolucion basica de aritmetica y generacion de codigo: en tres prompts greedy (matematico, codigo y prosa) las completaciones de matematicas y codigo fueron identicas byte a byte a la referencia BF16.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento extendido. No disponible.

## Casos de uso

- Prototipado en portatil con GPU consumer de 8 GB: con 2.333 MiB de VRAM pico asignada y 2.877 MiB de memoria de placa, cabe holgadamente en una RTX 3080 Laptop y permite prescindir de servidores dedicados para pruebas de generacion de texto.
- Sustitucion economicamente ventajosa de la referencia BF16 en entornos locales: el checkpoint procesa 125.09 tok/s de prefill frente a 45.96 del BF16 (2.72x) y 9.96 tok/s de decode frente a 3.53 (2.82x), lo que habilita uso interactivo en hardware limitado.
- Despliegue con presupuesto de memoria y energia acotado: el checkpoint consume 7.86 J por token generado frente a 10.68 J de la referencia BF16 (26.4% menos) y 0.1047 Wh por ejecucion frente a 0.1423 Wh, util en entornos donde la energia por token es un criterio de diseño.
- Generacion local de textos tecnicos cortos y completado de codigo en sesiones de desarrollo: las completaciones de codigo de 16 token fueron identicas byte a byte al modelo original en las pruebas greedy publicadas.
- Verificacion de pipelines de cuantizacion y estudio de robustez: los ficheros `quant_manifest.json`, `eval_nvml_receipt.json` y `SHA256SUMS` permiten reproducir y auditar la cuantizacion, lo que resulta util a investigadores que comparan esquemas de cuantizacion rotada frente a tablas de lookup.
- Evaluacion comparativa de la familia Spark-X2.6-4B en entornos sin GPU de datacenter: permite medir la degradacion introducida por la cuantizacion (perplejidad +4.75%, coincidencia top-1 del 84.02%) antes de comprometer recursos en la version BF16.

## Benchmarks y rendimiento

Evaluacion de calidad frente a la referencia BF16 (244 predicciones de siguiente token, cuatro pasajes en ingles, logits comparados en bloques de 8 token):

| Metrica | Valor |
|---|---|
| Perplejidad (checkpoint) | 42.17 |
| Perplejidad (BF16 de referencia) | 40.26 |
| Incremento de perplejidad | +4.75% |
| Coincidencia top-1 exacta | 84.02% (205 de 244) |
| KL frente a BF16 | 0.0715 nats/token |
| RMSE de logits frente a BF16 | 0.519 |
| Logits NaN o Inf | 0 |

Metricas de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR por matriz W4 | 22.341-22.367 dB |
| SQNR medio de matrices W4 | 22.35 dB |
| SQNR medio global (con embedding y head W8) | 22.47 dB |
| Payload cuantizado | 2.354.754.560 bytes (2.193 GiB) |
| Payload BF16 | 8.224.158.720 bytes (7.659 GiB) |
| Reduccion frente a BF16 | 3.49x |

Rendimiento en NVIDIA GeForce RTX 3080 Laptop GPU (solo ruta CUDA):

| Metrica | BF16 de referencia | Este checkpoint |
|---|---:|---:|
| Throughput de prefill (tok/s) | 45.96 | 125.09 (2.72x) |
| Throughput de decode (tok/s) | 3.53 | 9.96 (2.82x) |
| VRAM pico asignada (MiB) | 5.880 | 2.333 |
| Memoria pico de placa (MiB) | 6.423 | 2.877 |
| Potencia media de placa (W) | 37.70 | 78.03 |
| Energia por token generado (J/tok) | 10.68 | 7.86 |
| Tokens por julio (tok/J) | 0.0937 | 0.1273 |
| Energia por ejecucion (Wh) | 0.1423 | 0.1047 |
| Temperatura pico de GPU (°C) | 62 | 70 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2.333 MiB de VRAM asignada en pico medidos en CUDA; el checkpoint ocupa 2.193 GiB en disco. Los 2.4 GB del repositorio incluyen el fichero de pesos y los artefactos de evaluacion.
- GPU recomendadas: los datos publicados son de una NVIDIA GeForce RTX 3080 Laptop GPU; tambien corresponde a configuraciones con 8 GB o mas de VRAM. Las rutas Metal y ANE se anuncian en el nombre del repositorio, pero solo se ha verificado la ruta CUDA: el rendimiento, el consumo y la salida en Metal y en Apple Neural Engine estan sin verificar.
- Cabe en GPU consumer: si, con aproximadamente 2,3 GB de VRAM asignada; con el margen medido en una RTX 3080 Laptop (8 GB) sobran varios gigabytes para el resto de la pila.
- Opciones de despliegue: el procedimiento documentado es `hf download` + verificacion `sha256sum -c SHA256SUMS`, con `torch`, `transformers==4.57.1`, `safetensors` y `tokenizers`, y carga con el modulo propio `spark_spheremap`. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI; el formato empaquetado con codes de cuantizacion y loader personalizado (`custom_code`) no es un GGUF estandar, por lo que herramientas genericas requieren adaptacion.
- Latencia y throughput estimados: prefill de 125.09 tok/s y decode de 9.96 tok/s (greedy) en RTX 3080 Laptop; el sampler de energia integra NVML a 98.78 Hz efectivos sobre ejecuciones de 16 token. La medicion es telemetria de portatil no controlada: la carga de la pantalla, el estado termico y los relojes de boost varian entre ejecuciones.

## Comparativa con modelos similares

| Criterio | Este checkpoint (IH-4, 4 bits) | Spark-X2.6-4B BF16 (`XHToken/Spark-X2.6-4B`, rev. 12ccdad6) | Tier companion con LUT16 y down_proj sin rotar (no publicado) |
|---|---|---|---|
| Parametros logicos | 4.112.079.360 | 4.112.079.360 (modelo base) | Los mismos |
| Contexto | No disponible | No disponible | No disponible |
| Perplejidad vs BF16 | +4.75% (42.17 vs 40.26) | Referencia (40.26) | +62.13% |
| SQNR minimo W4 | 22.341 dB | No aplica | 17.97 dB en capa 35 |
| Prefill (tok/s) | 125.09 | 45.96 | No medido |
| Decode (tok/s) | 9.96 | 3.53 | No medido |
| VRAM asignada pico (MiB) | 2.333 | 5.880 | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 (segun este repo) | No publicado |
| Disponibilidad | Publicado en el Hub (0 descargas) | Publicado en el Hub | No publicado |

## Limitaciones y advertencias

- Perdida de calidad no nula: incremento de perplejidad del 4.75%, coincidencia top-1 del 84.02% y KL de 0.0715 nats/token frente a la referencia BF16. No apto para tareas que requieran reproducir exactamente la distribucion original.
- Sesgos conocidos: no se documenta ninguna evaluacion de sesgo; el material de evaluacion es solo ingles y de cuatro pasajes, insuficiente para caracterizar sesgos.
- Riesgo de alucinacion: no se ha evaluado. Un modelo de 4B parametros en conversacion libre mantiene el riesgo habitual de fabricacion de datos, agravado por la degradacion medida en la distribucion de logits.
- Idiomas: no se declaran idiomas soportados en la informacion disponible; la evaluacion publicada usa unicamente pasajes en ingles. Se desconoce el comportamiento en castellano.
- Contexto y tarea: no se documenta la longitud de contexto ni los algoritmos de decodificacion mas alla de greedy; las mediciones son de tres ejecuciones de 16 token.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, con los deberes de atribucion y aviso correspondientes; el repositorio incluye `NOTICE_UPSTREAM_LICENSE.txt` con la informacion de licencia del modelo original, que conviene revisar. La licencia del modelo base debe confirmarse directamente en la ficha original.
- Ejecucion de codigo: la carga exige `trust_remote_code` y el modulo `spark_spheremap`, lo que supone ejecutar codigo de terceros en el entorno de produccion.
- Advertencia de rendimiento: las cifras de potencia y energia son telemetria de portatil no controlada y no se garantiza su reproducibilidad; el aumento de potencia media (78.03 W frente a 37.70 W) pese a la menor energia por token debe tenerse en cuenta en termica y bateria.
- Cobertura de plataformas: solo la ruta CUDA esta verificada; Metal y ANE figuran en el nombre del repositorio pero no hay resultados publicados.
- Madurez: checkpoint creado el 27 de diciembre de 2026, sin descargas ni likes, con revisiones y mantenedor unico; no hay historial de soporte investigado.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Spark-X2.6-4B-SphereMap-v2-CUDA-Metal-IH4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Licencia del repositorio: https://huggingface.co/ahrazzle/Spark-X2.6-4B-SphereMap-v2-CUDA-Metal-IH4/blob/main/LICENSE
- Aviso de licencia upstream: https://huggingface.co/ahrazzle/Spark-X2.6-4B-SphereMap-v2-CUDA-Metal-IH4/blob/main/NOTICE_UPSTREAM_LICENSE.txt
- Manifiesto de cuantizacion: https://huggingface.co/ahrazzle/Spark-X2.6-4B-SphereMap-v2-CUDA-Metal-IH4/blob/main/quant_manifest.json
- Recibo de evaluacion NVML: https://huggingface.co/ahrazzle/Spark-X2.6-4B-SphereMap-v2-CUDA-Metal-IH4/blob/main/eval_nvml_receipt.json
- Revision upstream fijada: `12ccdad6047e5a42fc84915b73ec854b50b6cba5`
- SHA-256 del checkpoint: `c4f277d3641f18db399a2f04814163026f6a0563661842ac4941a91b010eb9c9`
- Papers, blogs, repositorios y demos adicionales: no disponible.
