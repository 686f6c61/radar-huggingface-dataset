# litert-community/granite-4.0-h-350m

## Resumen

Granite-4.0-h-350m en formato LiteRT-LM es la conversion de `ibm-granite/granite-4.0-h-350m` al formato `.litertlm` para inferencia on-device con el runtime LiteRT-LM de Google, publicada por la comunidad `litert-community`. El modelo original lo desarrolla IBM y emplea una arquitectura hibrida propia de Granite 4.0: 28 bloques Mamba2 (selective scan) intercalados con 4 bloques de atencion grouped-query. Con aproximadamente 350 millones de parametros, esta pensado para ejecutarse en moviles Android, iPhone, Raspberry Pi y CPUs de Mac sin acelerador dedicado.

La relevancia de esta conversion radica en que los bloques Mamba2 mantienen un estado recurrente (conv + SSM) por capa en lugar de una KV cache creciente, por lo que el uso de memoria permanece casi constante independientemente de la longitud de contexto; solo las 4 capas de atencion acumulan KV. El repositorio ofrece tres artefactos: `fp16` (723 MB), `int8` (436 MB) e `int8_gpu` (481 MB, reexportado con selective scan de rango ≤4 y activaciones fp32 para poder ejecutarse en GPU). La verificacion logit a logit frente a la referencia de PyTorch muestra coincidencia exacta en todos los pasos de decodificacion (max|diff| ≤ 3.9e-4, correlacion 1.000000, top-1 identico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 28 bloques Mamba2 (selective scan) + 4 bloques grouped-query attention |
| Parametros totales | ~350 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente en la informacion proporcionada (el estado recurrente Mamba2 permite contexto largo con memoria casi constante) |
| Tipos de cuantizacion | fp16 (lineales y embedding en fp16, conv/SSM en fp32); int8 dynamic weight-only (lineales + embedding; conv/SSM en float); int8_gpu (mismos pesos int8 con scan de rango ≤4 y activaciones fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en `ibm-granite/granite-4.0-h-350m` |
| Libreria de inferencia | litert-lm (compatible con versiones 0.15.0, 0.16.1, 0.17.1, 0.18.0 y 0.19.2) |
| Ficheros y tamanos | fp16 723 MB; int8 436 MB; int8_gpu 481 MB |
| Tamano del repo | 5.8 GB |
| Descargas / likes | 1272 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Granite 4.0-h de IBM: una pila hibrida que combina 28 bloques Mamba2 (selective-state-space) con 4 bloques de atencion grouped-query intercalados. Los bloques Mamba2 portan estado recurrente propio (convolucion + SSM) en lugar de una KV cache que crece con el contexto, reduciendo la huella de memoria en secuencias largas. La conversion a LiteRT-LM reproduce la matematica de la referencia de PyTorch tanto en la ruta de prefill por chunks como en la de decodificacion paso a paso (ventana de convolucion desplazada y recurrencia de estado SSM).

La reexportacion `_int8_gpu` reescribe el selective scan de Mamba2 como matmuls por lotes de rango ≤4 y declara `prefer_activation_type = "fp32"`; como contrapartida, los prefills cortos se rellenan hasta un chunk completo de 256 tokens con una constante almacenada (sin operador `PAD`), lo que anade 45 MB y permite ejecutar el grafo en GPU. El fichero no antepone BOS por defecto, siguiendo la plantilla de chat oficial de Granite: en el modelo de 350 M, anteponer `<|end_of_text|>` degrada mediblemente las respuestas greedy. No se dispone en la informacion facilitada de datos sobre corpus de entrenamiento, numero de tokens ni proceso de alineacion (RLHF/DPO) del modelo original.

## Capacidades

- Generacion de texto autoregresiva para tareas generales de lenguaje en 350 M de parametros.
- Conversaciones de chat mediante plantilla oficial de Granite (no aplica BOS por defecto).
- Prefill por chunks y decodificacion incremental con estado recurrente Mamba2, permitiendo ventanas largas con memoria casi constante.
- Ejecucion on-device en CPU de Android, iPhone, Raspberry Pi y Mac, y en GPU de Mac (con el fichero `_int8_gpu`).
- Compatibilidad con LiteRT-LM 0.15.0, 0.16.1, 0.17.1, 0.18.0 y 0.19.2.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades multimodales (vision/audio): no disponibles.

## Casos de uso

- **Asistente local en moviles Android**: el fichero `_int8` (436 MB) se ejecuta en CPU de un Galaxy S26 a unos 11,5 tok/s de decodificacion, adecuado para respuestas cortas y sugerencias de texto sin enviar datos a la nube.
- **Autocompletado y redaccion en Raspberry Pi 5**: con 4 hilos de CPU se obtienen unos 3,8 tok/s de decodificacion, suficiente para generacion de frases cortas o resumenes locales en escenarios de domotica o kioscos.
- **Chat en Mac con la GPU**: usando `_int8_gpu` en GPU de Mac (soportado en LiteRT-LM 0.19.2), se obtiene una ruta de ejecucion nativa en escritorio para prototipos y pruebas de integracion de la plantilla de chat.
- **Componente de razonamiento ligero en pipelines embebidos**: con estado recurrente Mamba2 y solo 4 capas de atencion, el modelo mantiene memoria estable al alargar el contexto, idoneo para transcripcion clasificada o etiquetado de texto largos con memoria acotada.
- **Tests de verificacion de infraestructura de despliegue**: los ficheros se validan logit a logit contra la referencia de PyTorch (8/8 en prueba de 8 preguntas), por lo que sirven como referencia de integracion para despliegues LiteRT-LM en produccion.
- **Generacion de texto offline en dispositivos sin red**: su licencia Apache 2.0 permite redistribuir el modelo junto con aplicaciones locales para casos de accesibilidad, lectura asistida o resumenes precargados.
- **Aplicaciones de voz/IA en el borde con TTFT aceptable**: aunque los tiempos medidos muestran TTFT de 21-30 s en moviles y Raspberry, el modelo puede emplearse en flujos donde la latencia de inicio no es critica (sugerencias en segundo plano, generacion diferida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Mediciones on-device registradas por el autor (edge-compat, `granite-4.0-h-350m-int8`, LiteRT-LM 0.16.0, 2026-09-05):

| Plataforma | Modo | Decode | Prefill | TTFT | Estado |
|---|---|---|---|---|---|
| Galaxy S26 | CPU | 11,5 tok/s | 11 tok/s | 21,39 s | OK |
| Galaxy S26 | GPU | - | - | - | Fallo `engine_create_failed` (2026-08-24) |
| Pixel 8a | CPU | - | - | - | Ejecutado (datos no publicados en la informacion) |

La variante `fp16` en Galaxy S26 CPU reporta 9,5 tok/s de decode, 9 tok/s de prefill y 25,05 s de TTFT; en Raspberry Pi 5 (4 hilos, LiteRT-LM 0.16.1) 3,8 tok/s de decode, 8 tok/s de prefill y 30,43 s de TTFT.

## Requisitos de hardware

- **Memoria**: el fichero `int8` ocupa 436 MB en disco; el consumo en RAM es aproximadamente 2,1 GB en iPhone durante la inferencia. El `fp16` ocupa 723 MB en disco y el runtime descomprime los pesos a fp32 en RAM, alcanzando ~3,7 GB de pico en iPhone.
- **Plataformas recomendadas**: moviles Android (CPU), iPhone (CPU), Raspberry Pi 5 (CPU, 4 hilos) y Mac (CPU o GPU).
- **GPU**: el fichero `_int8_gpu` es el indicado para GPU de Mac (soportado en LiteRT-LM 0.19.2). En Galaxy S26 la ruta GPU fallo con `engine_create_failed` en LiteRT-LM 0.16.0; no hay evidencia en la informacion de que este resuelto en versiones posteriores.
- **No cabe en GPU consumer dedicada** en este formato: el artefacto es `.litertlm` y esta orientado al runtime LiteRT-LM, no a vLLM, TGI, llama.cpp o Ollama.
- **Despliegue**: unicamente con LiteRT-LM (versiones verificadas 0.15.0, 0.16.1, 0.17.1, 0.18.0 y 0.19.2).
- **Throughput y latencia** (medidos por el autor): 11,5 tok/s de decode en Galaxy S26 CPU con int8, 9,5 tok/s con fp16 y 3,8 tok/s en Raspberry Pi 5; TTFT entre 21 y 30 segundos.
- **Requisito de version**: LiteRT-LM 0.14 no puede enlazar los estados conv/SSM (el binding generalizado de estado se introdujo en 0.15 via `ExecutorMetadata`).
- **Requisito de memoria**: estados de convolucion y SSM en fp32 siempre, independientemente de si los pesos son int8 o fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion on-device |
|---|---|---|---|---|---|
| litert-community/granite-4.0-h-350m | ~350 M | No disponible | `.litertlm` | Apache 2.0 | Si (LiteRT-LM) |
| ibm-granite/granite-4.0-h-350m (original) | ~350 M | No disponible | safetensors | Apache 2.0 | Requiere conversion o runtime propio |
| litert-community/granite-4.0-h-1b | No disponible en la informacion | No disponible | `.litertlm` | No disponible en la informacion | Si (LiteRT-LM), companion |

Alternativas de tamano similar en formato LiteRT-LM o en modelo base: no hay datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- **Problema de reutilizacion de motor**: al reutilizar el mismo objeto `Engine` en muchas conversaciones cuya plantilla de chat longa prefijo comun, la respuesta puede detenerse a los pocos tokens. Aparece en el fichero int8 en longitudes 33-37 y en `_int8_gpu` en 37-41; el fichero fp16 lo tolera. Solucion recomendada: crear un `Engine` nuevo por conversacion. La causa es el runtime (LiteRT-LM#3165), no los pesos; se corrigio en `main` el 2026-11-03 (commit e1f86b05).
- **Sin BOS por defecto**: el fichero no antepone `<|end_of_text|>`, a diferencia de `generate()` de HF; anteponerlo degrada las respuestas greedy a 350 M.
- **Capacidades de chat/agentes**: no se documentan soporte de tool calling, function calling ni razonamiento multi-paso en la informacion proporcionada; no asumir esas capacidades.
- **Idiomas y contexto**: no disponibles; conviene tratar la informacion sobre ventana de contexto con cautela.
- **Alucinaciones**: tarea comun en modelos de 350 M; no hay evaluacion publicada de factualidad.
- **Sesgos**: no hay informacion sobre sesgos en la informacion proporcionada.
- **Licencia**: Apache 2.0 permite uso comercial y redistribucion; no hay restricciones adicionales documentadas para esta conversion.
- **Compatibilidad**: no ejecuta en LiteRT-LM 0.14 (fallo de enlace de estados), ni en runtimes que no sean LiteRT-LM.
- **Rendimiento de GPU Android**: el intento en Galaxy S26 GPU fallo en LiteRT-LM 0.16.0; verificar en la version de runtime actual antes de asumir soporte.
- **Fichero equivocado para GPU**: usar `_int8_gpu` (no `_int8`) para GPU; el segundo funciona en CPU pero no esta reexportado para GPU.
- **Prefill lento en dispositivos pequenos**: TTFT de 21-30 s en Galaxy S26 y Raspberry Pi 5 limitan su uso interactivo.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/granite-4.0-h-350m
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Companion 1B: https://huggingface.co/litert-community/granite-4.0-h-1b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue de estado recurrentes (LiteRT-LM#3165): https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Fix en LiteRT-LM main (2026-11-03): https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release v0.20.0 de LiteRT-LM: https://github.com/google-ai-edge (enlace parcial en la informacion; verificar URL exacta del release)
- Ficha edge-compat fp16: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.0-h-350m-fp16/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.0-h-350m-int8/CARD.md
- Ficheros en el repo: `granite-4.0-h-350m_int8_gpu.litertlm` (481 MB), `granite-4.0-h-350m_int8.litertlm` (436 MB), `granite-4.0-h-350m_fp16.litertlm` (723 MB)
