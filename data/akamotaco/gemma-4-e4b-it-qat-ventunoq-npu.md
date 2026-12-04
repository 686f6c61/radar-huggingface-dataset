# akamotaco/gemma-4-E4B-it-qat-ventunoq-npu

## Resumen

Gemma-4-E4B-it-qat-ventunoq-npu es un paquete de binarios de contexto precompilados para el acelerador Qualcomm QNN HTP v75 (SoC QCS8275) junto con un runtime C++/Python de copia cero, que permite ejecutar el modelo Google Gemma-4-E4B-it QAT en la placa Arduino Ventuno Q. Lo publica el usuario akamotaco y combina el modelo objetivo con el asistente oficial de Google para decodificacion especulativa por prediccion multi-token (MTP). El resultado es una solucion de inferencia en el borde (edge AI) optimizada para un SoC concreto con 14 GiB de LPDDR5-6400, no un modelo de pesos generico.

El modelo base es Gemma-4-E4B-it cuantizado con QAT en formato W4A16 (pesos de 4 bits, activaciones de 16 bits), con `mlp_down_proj` y `lm_head` mantenidos en INT8 y cache KV tambien en INT8. Se distribuyen dos variantes de contexto, 4K (`cl4096`) y 8K (`cl8192`), cada una con tres grafos que comparten pesos: prefill `AR-128`, verificacion MTP `AR-8` y respaldo `AR-1`. La relevancia actual reside en que demuestra decodificacion especulativa sin perdida matematica (coincidencia exacta token a token) sobre una NPU Hexagon de gama edge, con velocidades de decodificacion muy superiores al decodificado de un solo token.

El repositorio es de licencia Apache-2.0 y no redistribuye binarios ni cabeceras del SDK de Qualcomm: el runtime se compila contra el QAIRT SDK local de la placa. Los pesos y el codigo del runtime son lo unico publicado, lo que simplifica el cumplimiento de licencias en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma-4-E4B) con decodificacion especulativa MTP; binarios QNN HTP v75 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (variante 4K) y 8.192 tokens (variante 8K) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); `mlp_down_proj` y `lm_head` en INT8; cache KV en INT8 |
| Idiomas soportados | ingles, coreano, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN precompilados (12 partes, 3 grafos) y runtime C++/Python; no safetensors ni GGUF |
| SoC objetivo | Qualcomm QCS8275 (`soc_model=82`, `dsp_arch=v75`, `vtcm_mb=4`) |
| Memoria de la placa | 14 GiB LPDDR5-6400 |
| Tamano del repo | 11.0 GB |
| Modelo base | google/gemma-4-E4B-it-qat-q4_0-unquantized y su asistente MTP |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma-4-E4B-it, un transformer de Google cuantizado mediante Quantization-Aware Training (QAT) en el checkpoint `q4_0-unquantized`. Sobre esa base, el autor ha generado binarios de contexto para el Hexagon HTP v75 con tres grafos que comparten pesos, embeddings, pesos del drafter MTP y tokenizer: un grafo de prefill `AR-128`, un grafo de verificacion `AR-8` para la decodificacion especulativa y un grafo de respaldo `AR-1`. La innovacion principal es la integracion del asistente oficial de Google para prediccion multi-token, que genera borradores de 7 tokens en los cuatro nucleos Cortex-A78C (ARM64 NEON `SDOT` + OpenMP, aproximadamente 7,2-8,0 ms por borrador) mientras la NPU verifica 8 tokens en un solo paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada; esos datos pertenecen a la model card original de Google, no a este repositorio. Tecnicamente destacan la decodificacion especulativa verificada como sin perdida (4/4 coincidencia exacta token a token en EN QA, KO QA, codigo Python y matematicas, tanto en 4K como en 8K), la comparticion de buffers DMA-BUF para la cache KV de ventana deslizante (346 buffers), un cargador equilibrado en 3 PD que resuelve el limite de VA FastRPC de 2,0 GB por PD del QCS8275, y un diseno de copia cero sin fugas de memoria verificadas (1,1 GiB antes y despues de ejecuciones consecutivas).

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas multilingues.
- Razonamiento de sentido comun y respuesta a preguntas (EN QA, KO QA).
- Generacion de codigo Python y explicaciones tecnicas.
- Razonamiento matematico paso a paso.
- Generacion de JSON estructurado.
- Decodificacion especulativa con asistente MTP oficial de Google, con verificacion sin perdida.
- Prefill de contexto largo: probado con exito en pruebas needle-in-a-haystack de mas de 512 tokens (SWA) y de mas de 4.096 tokens en la variante 8K.
- Soporte de contexto de 4K y 8K en la misma placa, con bundles separados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistentes de voz o chat en dispositivos empotrados: el modelo corre integramente en la NPU Hexagon del QCS8275 con 6,08-6,75 GB de RAM pico sobre 14 GiB, lo que permite desplegar un asistente conversacional local sin conexion en una placa Arduino Ventuno Q.
- Generacion de codigo en herramientas de borde: con 50,45 tok/s en muro (56,52 tok/s en NPU pura) para Python en 4K, es viable integrar autocompletado o generacion de scripts en un IDE local o en un dispositivo de campo.
- Razonamiento matematico en asistentes educativos: alcanza 56,47 tok/s en muro en tareas de matematicas paso a paso en 4K, adecuado para tutoria interactiva con baja latencia.
- Generacion de JSON para integracion con APIs: con 33,07 tok/s en muro y factor de aceleracion 3,32, sirve para producir respuestas estructuradas en pipelines de automatizacion local.
- Procesamiento de documentos largos en el borde: la variante 8K permite resumir o extraer informacion de documentos de hasta 8.192 tokens, con prefill de 1.216,4 tok/s en la prueba needle de 4.491 tokens.
- Despliegue en robotica o IoT industrial: el consumo de 11,2-18,5 W y la temperatura maxima de 39,0 grados centigrados permiten operacion continua en entornos con restricciones termicas y energeticas.
- Evaluacion de decodificacion especulativa en hardware edge: util como referencia reproducible para investigadores que quieran medir el impacto de MTP en NPUs Hexagon con el suite `runtime/qa_suite.py`.

## Benchmarks y rendimiento

Resultados medidos en Arduino Ventuno Q (QCS8275, HTP v75 en modo BURST, 14 GiB LPDDR5-6400, QAIRT 2.49.0.260730, `OMP_NUM_THREADS=4`, nucleos Cortex-A78C 0-3):

| Tarea | 4K single-token (AR-8 k=0) | 4K MTP (AR-8 K=7) muro | 4K MTP NPU pura | 8K MTP muro | 8K MTP NPU pura | Coincidencia sin perdida |
|---|---:|---:|---:|---:|---:|---:|
| EN QA | 10,89 tok/s | 24,59 tok/s | 27,70 tok/s | 18,79 tok/s | 20,31 tok/s | 100% exacta |
| KO QA | 10,99 tok/s | 23,57 tok/s | 26,60 tok/s | 19,10 tok/s | 20,64 tok/s | 100% exacta |
| Explicacion tecnica | no disponible | 24,64 tok/s | 27,56 tok/s | 20,68 tok/s | 22,36 tok/s | no disponible |
| Generacion JSON | no disponible | 33,07 tok/s | 36,84 tok/s | 29,12 tok/s | 31,48 tok/s | no disponible |
| Codigo Python | 11,08 tok/s | 50,45 tok/s | 56,52 tok/s | 36,69 tok/s | 39,63 tok/s | 100% exacta |
| Matematicas paso a paso | 11,14 tok/s | 56,47 tok/s | 62,74 tok/s | 48,61 tok/s | 52,47 tok/s | 100% exacta |
| Media 6 dominios | 11,03 tok/s | 35,47 tok/s | 39,66 tok/s | 28,83 tok/s | 31,15 tok/s | 4/4 PASS |

Metricas de sistema y prefill:

| Metrica | 4K | 8K |
|---|---:|---:|
| Binarios de contexto (12 partes, 3 grafos) | 3,339 GB | 3,342 GB |
| Carga en frio / en caliente | 8,1 s / 2,0-5,9 s | 7,3 s / 5,8 s |
| Buffers DMA-BUF compartidos | 346 (167,4 MB) | 346 (235,6 MB) |
| RAM pico usada / disponible | 6,08 GB / 8,84 GB | 6,75 GB / 8,18 GB |
| RAM tras salida | 1,1 GiB (0 MB fuga) | 1,1 GiB (0 MB fuga) |
| Prefill corto (30 tok, 1x AR-128) | 171-177 ms NPU pura | 211-217 ms NPU pura |
| Needle SWA >512 (643 tok) | 561,3 ms (1.145,6 tok/s, PASS) | 708,7 ms (907,4 tok/s, PASS) |
| Needle 8K >4.096 (4.491 tok) | no aplica | 3.691,9 ms (1.216,4 tok/s, PASS) |
| Potencia de placa / temperatura maxima | 11,2-18,5 W / 39,0 grados C | 11,7-17,5 W / 39,7 grados C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- SoC obligatorio: Qualcomm QCS8275 con Hexagon HTP v75 (`soc_model=82`, `dsp_arch=v75`, `vtcm_mb=4`); no es portable a otras NPU sin recompilar los binarios de contexto.
- Placa de referencia: Arduino Ventuno Q con 14 GiB LPDDR5-6400 y Linux 6.8.0-1090-qcom.
- RAM necesaria: 6,08 GB (4K) o 6,75 GB (8K) de pico, con 8,84 GB y 8,18 GB libres respectivamente.
- Almacenamiento: aproximadamente 3,34 GB de binarios de contexto por variante, sobre un repo de 11,0 GB.
- SDK: QAIRT 2.49.0.260730 (las cabeceras locales son necesarias para compilar `runtime/build.sh`).
- Despliegue: runtime C++/Python propio del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) porque los binarios estan compilados para la NPU Hexagon del QCS8275, no para CUDA.
- Latencia y throughput: 88,8 ms por paso de verificacion de 8 tokens en 4K y 113,6 ms en 8K; 7,2-8,0 ms por borrador MTP de 7 tokens en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| akamotaco/gemma-4-E4B-it-qat-ventunoq-npu | no disponible | 4K / 8K | Apache-2.0 | QNN HTP v75 (QCS8275) | MTP sin perdida, 35,47 tok/s medios en 4K |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | Apache-2.0 (Gemma) | Multiples (GPU/CPU) | Modelo base sin binarios QNN; no incluye MTP ni runtime edge |
| google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant | no disponible | no disponible | Apache-2.0 (Gemma) | Multiples | Asistente MTP oficial de Google; usado como drafter en este repo |
| Alternativas edge en NPU Hexagon de otros autores | no disponible | no disponible | no disponible | QNN HTP | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Acoplamiento total al hardware: los binarios de contexto solo funcionan en QCS8275 con HTP v75; no son portables a otras NPU ni a GPU.
- Idiomas: la model card solo declara ingles, coreano y multilingue; el rendimiento en castellano no esta verificado en los benchmarks publicados.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de sesgo; como modelo de 4B en el borde, la tasa de alucinacion puede ser relevante en produccion.
- Contexto limitado a 4K u 8K segun la variante; no hay soporte de contextos mayores en este paquete.
- Dependencia del SDK QAIRT 2.49.0.260730 y de las cabeceras locales de Qualcomm para compilar el runtime; no se redistribuyen binarios del SDK.
- El repositorio no incluye pesos en safetensors ni GGUF, por lo que no se puede reutilizar fuera del runtime QNN proporcionado.
- Sin datos de benchmarks academicos estandar (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion con otros modelos de la misma categoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad independiente del autor.
- La licencia Apache-2.0 del repositorio no exime de cumplir las condiciones de uso del modelo base Gemma de Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akamotaco/gemma-4-E4B-it-qat-ventunoq-npu
- README en coreano: https://huggingface.co/akamotaco/gemma-4-E4B-it-qat-ventunoq-npu/blob/main/README_ko.md
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Asistente MTP oficial: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- Suite de evaluacion: runtime/qa_suite.py (incluido en el repositorio)
- Script de compilacion del runtime: runtime/build.sh (incluido en el repositorio)
