# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF es un checkpoint cuantizado del modelo multimodal `google/gemma-4-12B-it` de Google (11,96 mil millones de parametros) redistribuido por el usuario abliter8-ai. El paquete contiene un unico archivo GGUF de 6,57 GiB (7.058.254.848 bytes) con los pesos nativos FITQ 2.0 del checkpoint de 3,5 bpw de Gemma 4 12B, empaquetados especificamente para el motor snapFIT en maquinas Qualcomm Snapdragon X. No es un archivo utilizable con llama.cpp de serie: requiere el motor snapFIT, que anade los kernels FITQ 2.0.

La relevancia de esta ficha no esta en el modelo base (el Gemma 4 12B de Google, ya conocido por su ventana de 262.144 tokens y su entrada de texto, imagen y audio), sino en la propuesta de despliegue: un empaquetado de bajos bits (3,5 bpw) con un pico de memoria medido de 15,82 GB y 24,34 tokens por segundo en un Snapdragon X X1-26-100 con 32 GB de memoria unificada usando un modelo borrador, frente a 9,58 tok/s sin el. Es un caso de cuantizacion agresiva orientada a portatiles ARM64 con NPU/CPU Oryon, no a GPU NVIDIA.

Este repositorio debe entenderse como un artefacto de inferencia especifico de plataforma: la calidad se degrada de forma apreciable respecto al original (KLD medio de 0,3646 frente a 0,0703 de la variante de 4,5 bpw) y el modelo de la card se describe como texto unicamente en el GGUF, aunque el pipeline declarado en el Hub sea `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma4` (familia Gemma 4 de Google); pesos cuantizados con formato FITQ 2.0 |
| Parametros totales | 12.913.983.536 (11,96 mil millones segun el autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 36.864 tokens en la ejecucion registrada |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (329 tensores FITQ 2.0, 338 en F32, 1 en Q8_0); embeddings y tensores auxiliares en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 declarada en metadatos del Hub; la card enlaza la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`), lo que supone una discrepancia a verificar |
| Formato de pesos | GGUF (un archivo, `gemma-4-12b-it-fitq2-3.5bpw-snap.gguf`, 6,57 GiB) |
| Tamano del repositorio | 20,8 GB (11 archivos, incluidos activos de la card) |
| Entrada en el modelo base | Texto, imagen y audio (la card indica que este GGUF es texto unicamente) |
| Motor de inferencia | snapFIT (llama.cpp 1.2.0-dev con kernels FITQ 2.0); llama.cpp estandar no puede cargarlo |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un transformer de 11,96 mil millones de parametros con ventana de contexto de 262.144 tokens y entrada multimodal de texto, imagen y audio. La ficha publica no aporta detalles sobre la composicion del dataset, el numero de tokens de entrenamiento ni el proceso de ajuste por instrucciones (RLHF, DPO u otros) del modelo original, por lo que estos datos no estan disponibles en la informacion proporcionada.

La innovacion de este repositorio es el formato de cuantizacion. FITQ (Fewest-Instruction Trellis Quantisation) es un formato y cuantizador abierto de Morrowmake; aqui se aplica como FITQ 2.0 sobre los pesos del checkpoint de 3,5 bpw, y el paquete anade los kernels necesarios al motor snapFIT. El empaquetado se verifico comparando las capas del archivo con una copia de 8 bits de los mismos pesos (coseno superior a 0,999) y comprobando que cuatro respuestas cortas en Snapdragon coincidian con decodificacion estandar. La decodificacion especulativa con modelo borrador esta soportada y es la responsable de la mejora de 9,58 a 24,34 tok/s.

## Capacidades

- Generacion de texto y razonamiento conversacional en modo instruct (`-it`).
- Capacidad multimodal en el modelo base (texto, imagen, audio); la card indica que este GGUF concreto es solo texto.
- Ventana de contexto amplia, hasta 262.144 tokens en el modelo base, con 36.864 tokens configurados en la prueba registrada.
- Inferencia cuantizada de bajos bits compatible con pesos FITQ 2.0 y decodificacion especulativa.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no confirmado en la informacion disponible (el modelo base no viene acompanado de esa documentacion en este repositorio).

## Casos de uso

- Despliegue en portatiles ARM64 con Snapdragon X: el paquete ocupa 6,57 GiB y registro un pico de 15,82 GB de memoria, por lo que encaja en equipos de 32 GB de memoria unificada sin GPU dedicada; es el escenario principal para el que se construyo.
- Asistentes locales con contexto largo: con la ventana de 36.864 tokens validada en la prueba registrada se puede mantener un historial de conversacion extenso o procesar documentos largos en local sin salida a la nube.
- Prototipado offline en entornos sin GPU: el motor snapFIT ofrece 9,58 tok/s incluso sin modelo borrador, suficiente para demos interactivas y validacion funcional en campo.
- Investigacion sobre cuantizacion extrema: el par de mediciones PPL (22,5146 frente a 20,88 en BF16) y KLD (0,3646 medio, 0,1779 mediana, 0,8523 p90) permite evaluar la curva de degradacion calidad/tamano frente a la variante de 4,5 bpw.
- Evaluacion de despliegue especulativo: la ganancia de 9,58 a 24,34 tok/s con modelo borrador sirve como caso de referencia para medir el impacto de la decodificacion especulativa en CPU ARM.
- Integracion en pipelines de texto: al ser un GGUF texto unicamente, puede usarse como generador de resumenes, clasificacion o extraccion en procesos por lotes en equipos Snapdragon X, siempre que se use el motor snapFIT.

## Benchmarks y rendimiento

| Metrica | Este checkpoint (3,5 bpw) | Referencia |
|---|---|---|
| PPL | 22,5146 | BF16: 20,8800 |
| KLD medio | 0,3646 | 4,5 bpw: 0,0703 |
| KLD mediana | 0,1779 | No disponible |
| KLD p90 | 0,8523 | No disponible |
| Consistencia tras empaquetado | Coseno superior a 0,999 frente a copia de 8 bits | No disponible |
| Tokens por segundo (Snapdragon X X1-26-100, 32 GB, con borrador) | 24,34 | 4,5 bpw: no disponible |
| Tokens por segundo (mismo equipo, sin borrador) | 9,58 | No disponible |
| Pico de memoria registrado | 15,82 GB | No disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica ejecucion registrada es una, en un dispositivo (Snapdragon X X1-26-100 Oryon, 32 GB, Ubuntu 26.04.1 LTS) y una compilacion del motor (`snapfit-build12-vk`).

## Requisitos de hardware

- Almacenamiento: 6,57 GiB para el archivo GGUF; el repositorio completo ocupa 20,8 GB.
- Memoria: el autor midio un pico de 15,82 GB en un Snapdragon X X1-26-100 con 32 GB de memoria unificada; la cache de contexto y los buffers del motor se suman al tamano del archivo.
- Plataforma probada: Snapdragon X (ARM64 Linux) con el motor snapFIT. La matriz de compatibilidad de la card indica que en NVIDIA de 16 GB hay que usar el hermano `-BASALT`, no este archivo.
- GPU consumer NVIDIA: no soportada por este paquete; llama.cpp estandar no carga los pesos FITQ 2.0.
- Opciones de despliegue: exclusivamente snapFIT (llama.cpp 1.2.0-dev con kernels FITQ 2.0, `-fno-schedule-insns`, repack CPU con filtro de prioridad y Vulkan KV gate). No es compatible con vLLM, TGI, Ollama ni llama.cpp de serie.
- Throughput: 24,34 tok/s con modelo borrador y 9,58 tok/s sin el, en una unica ejecucion registrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Plataforma |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF (este) | 11,96 B | 262.144 (36.864 en la prueba) | FITQ 2.0 3,5 bpw, 6,57 GiB | Apache-2.0 declarada / licencia Gemma 4 enlazada | Snapdragon X con snapFIT |
| abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw (modelo base) | 11,96 B | 262.144 | FITQ 2.0 3,5 bpw | Segun la card del base: no disponible | No disponible |
| Familia FITQ2 Gemma 4 a 4,5 bpw | 11,96 B | 262.144 | FITQ 2.0 4,5 bpw, mayor huella de memoria | No disponible | No disponible |
| google/gemma-4-12B-it (original) | 11,96 B | 262.144 | BF16 | Licencia de Gemma 4 de Google | GPUs convencionales |
| gemma-4-12b-it-fitq2-3.5bpw nativo para RTX 16 GB (variante -BASALT) | 11,96 B | No disponible | FITQ 2.0 3,5 bpw | No disponible | NVIDIA 16 GB |

Datos de rendimiento comparativo (MMLU y similares): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad: el KLD medio de 0,3646 es aproximadamente cinco veces el de la variante de 4,5 bpw (0,0703), y la perplejidad sube de 20,88 (BF16) a 22,5146. A 3,5 bpw la fidelidad al modelo original es limitada y conviene validar tareas concretas antes de produccion.
- Dependencia de motor: llama.cpp estandar no puede ejecutar el archivo; hace falta snapFIT. Esto invalida el uso con vLLM, TGI, Ollama y otras herramientas habituales.
- Plataforma restringida: solo se ha probado en Snapdragon X con Linux ARM64; otros hardware no estan probados (la card los declara "no soportados" en el caso de RTX 16 GB, donde remite a otro paquete).
- Multimodalidad: aunque el pipeline del Hub es `image-text-to-text` y el modelo base admite imagen y audio, la card especifica que este GGUF es texto unicamente; no se debe asumir entrada de imagen o audio.
- Discrepancia de licencia: los metadatos y la cabecera declaran Apache-2.0, mientras que `license_link` apunta a la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`). Las condiciones reales de uso comercial deben aclararse con el autor antes de desplegar.
- Evidencia empirica minima: una sola ejecucion registrada en un unico dispositivo; las cifras de rendimiento y memoria no son extrapolables a otras configuraciones.
- Riesgo de alucinacion y sesgos: no se aportan evaluaciones de seguridad, sesgo ni alucinacion para esta variante cuantizada.
- Idiomas y capacidades de agente: no documentados en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF
- Archivo GGUF: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF/blob/ac4de490e4bca9dd2bef9a7f63fdb36073322ba7/gemma-4-12b-it-fitq2-3.5bpw-snap.gguf
- Revision de archivos: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF/tree/ac4de490e4bca9dd2bef9a7f63fdb36073322ba7
- Modelo base (Google): https://huggingface.co/google/gemma-4-12B-it
- Modelo base FITQ 2.0 del autor: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Coleccion FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Cuantizador FITQ (Morrowmake): https://github.com/
- Documentacion de agentes del repositorio: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF/blob/main/AGENTS.md
