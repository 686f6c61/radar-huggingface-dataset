# johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-loom

## Resumen

Blackfrost-AI-Inkling-2-Mini-Derisked-loom es un paquete de despliegue para el motor Loom (ecosistema HRX/ROCm de AMD) que empaqueta el checkpoint cuantizado `Inkling-2-Mini-Derisked-UD-Q4_K_XL.gguf` del autor johnlockejrr, derivado a su vez del modelo base Blackfrost-AI/Inkling-2-Mini-Derisked. No es un modelo nuevo: es una ficha complementaria (programas `.loom` y un `model.json`) que permite servir el GGUF sin modificar en GPUs AMD, en concreto en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés del paquete es de rendimiento: el autor publica mediciones frente a llama.cpp ROCm sobre la misma máquina, con decodificación especulativa DFlash (profundidad 3) y espera activa de completions en GPU. Según esas cifras, Loom alcanza 48,1 tok/s en decodificación de prompt corto frente a 22,9 tok/s de llama.cpp (+110 %), y 2205,6 tok/s de prefill con un documento de 8k frente a 229,6 tok/s (+861 %).

Es relevante ahora porque documenta una alternativa de inferencia local para hardware AMD de consumo con memoria unificada, un nicho donde las pilas habituales (vLLM, TGI) tienen soporte limitado. La licencia del paquete es Apache 2.0, pero las especificaciones del modelo subyacente (parámetros, contexto, idiomas) no están publicadas en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens (contexto maximo usado en las pruebas de rendimiento; el limite del modelo no se especifica) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete usa el GGUF alineado de tipo UD |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (empaquetado como paquete Loom con programas `.loom` y `model.json`) |

Otros datos de la ficha: librería `loom`, pipeline `text-generation`, etiqueta `inference: false` (no se ejecuta con la librería estándar de Transformers), 662 descargas, 1 like, tamaño del repositorio 0,0 GB, creado el 2026-11-28 y actualizado el 2026-12-16.

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento del modelo base en la documentación disponible. La etiqueta `inkling2_loop` sugiere que el checkpoint pertenece a la familia Inkling-2 y que el motor Loom lo trata mediante un bucle de inferencia específico, pero no se detalla en qué consiste.

Lo que sí está documentado es la capa de optimización de inferencia: el paquete habilita decodificación especulativa con un drafter DFlash a profundidad 3 en las filas de un solo stream, y recomienda la opción `completion_spin_ns=4294967295` (espera activa de completions en GPU, con consumo de CPU mientras hay trabajo en vuelo) junto con `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elástica. En las pruebas de 4 streams la decodificación especulativa se desactiva en ambos motores.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions` en `127.0.0.1:8080`).
- Modo de razonamiento opcional: la plantilla de chat acepta `enable_thinking`, desactivado en el ejemplo de la ficha.
- Procesamiento de prompts largos: se han medido prefills de documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Servicio concurrente: 4 streams paralelos con decodificación agregada medida.
- Decodificación especulativa mediante drafter DFlash (profundidad 3).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni multilingüismo.

## Casos de uso

- Asistente conversacional local en un PC con APU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone una API compatible con OpenAI, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse sin adaptadores.
- Procesamiento de documentos largos en local: con 2205,6 tok/s de prefill en documentos de 8k y contexto de hasta 32k, resulta adecuado para resumir o extraer información de contratos, informes o transcripciones sin enviar datos a la nube.
- Servicio multiusuario de baja concurrencia: con 111,8 tok/s agregados en 4 streams, puede atender a un equipo pequeño de desarrollo o investigación que comparta una única máquina.
- Evaluación comparativa de motores de inferencia: el paquete incluye metodología reproducible frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para medir el impacto de la decodificación especulativa y de la espera activa en hardware AMD.
- Prototipado de aplicaciones de chat con modo de razonamiento conmutable: el parámetro `enable_thinking` permite activar o desactivar el razonamiento por petición, útil para alternar entre respuestas rápidas y respuestas más elaboradas.
- Inferencia en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/HRX en gfx1151, cubre despliegues donde CUDA no está disponible y las pilas habituales no ofrecen soporte.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, hrx-loom 0.3.0, frente a llama.cpp ROCm `strix-llama.cpp/b13602` con los mismos prompts y la misma sesión. Loom con DFlash profundidad 3 en las filas de un stream; llama.cpp sin drafting. Valores medianos de una sesión (4 streams: mediana de 4).

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,9 | 48,1 | +110 % | 98,5 | 49 % |
| Decode tok/s, contexto 2k | — | — | — | 93,8 | — |
| Decode tok/s, contexto 32k | — | — | — | 78,0 | — |
| Prefill tok/s, documento 1k | — | — | — | 9583,4 | — |
| Prefill tok/s, documento 2k | — | — | — | 9283,9 | — |
| Prefill tok/s, documento 8k | 229,6 | 2205,6 | +861 % | 8991,6 | 25 % |
| Prefill tok/s, documento 16k | — | — | — | 8642,8 | — |
| Prefill tok/s, documento 32k | — | — | — | 8020,5 | — |
| 4 streams, decode agregado tok/s | 49,3 | 111,8 | +127 % | 379,1 | 29 % |
| Tokens borrador aceptados (spec decoding) | — | — | — | n/a | n/a |

El roofline se calcula para este GGUF en Strix Halo (gfx1151) a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible. El modelo se ejecuta sobre memoria unificada de un APU AMD Ryzen AI Max+ 395 con gráficos Radeon 8060S; el tamaño exacto del GGUF UD-Q4_K_XL no se indica en la ficha.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es la única plataforma validada en las mediciones. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: sí, en el sentido de que corre en un APU de consumo con memoria unificada; no hay confirmación de funcionamiento en GPUs discretas de consumo.
- Despliegue: exclusivamente mediante `hrx-loom` (>=0.3.0) con `loom-fetch` y `loom-serve`; la ficha marca `inference: false` para la librería estándar. No se documenta soporte en vLLM, TGI, Ollama ni llama.cpp para este paquete concreto (llama.cpp solo aparece como referencia comparativa).
- Throughput medido: 48,1 tok/s de decodificación con prompt corto, 2205,6 tok/s de prefill con 8k y 111,8 tok/s agregados con 4 streams. No se publican latencias por petición.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`; en hrx-loom 0.3.x debe omitirse `--parameter_mode=preload`, que solo existe en 0.2.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación publicada es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo GGUF, no de modelos distintos.

| Aspecto | Este paquete (Loom) | llama.cpp ROCm (mismo GGUF) |
|---|---|---|
| Decode tok/s, prompt corto | 48,1 | 22,9 |
| Prefill tok/s, documento 8k | 2205,6 | 229,6 |
| 4 streams, decode agregado | 111,8 | 49,3 |
| Decodificacion especulativa | DFlash profundidad 3 | no activada en la comparacion |
| Contexto configurado | 32 768 | 32 768 (`-c 32768 -np 4 --kv-unified`) |

## Limitaciones y advertencias

- El paquete es específico del motor Loom y de AMD ROCm; no es portable a otras pilas de inferencia sin conversión.
- Las mediciones provienen de una única máquina y una única sesión (mediana de 1 sesión; 4 streams, mediana de 4), sin barrido de ajustes en ninguno de los dos motores.
- La comparación no es simétrica: Loom usa decodificación especulativa DFlash en las filas de un stream y llama.cpp no, por lo que parte del margen se debe a esa elección y no solo al motor.
- El margen se calcula frente al mejor backend de llama.cpp disponible (ROCm o Vulkan); en varias filas solo hay un backend válido y en otras no hay medición.
- No hay datos de parámetros, contexto nativo, idiomas ni calidad (benchmarks) del modelo base, lo que impide evaluar su idoneidad para tareas concretas.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Licencia Apache 2.0 en el paquete; no se detallan restricciones adicionales del modelo base Blackfrost-AI/Inkling-2-Mini-Derisked.
- El autor solicita donaciones y ofrece packs personalizados por correo; se trata de contenido promocional de la model card, no de una característica técnica.
- Las etiquetas `strix-halo`, `speculative-decoding` y `dflash` indican que el rendimiento publicado no es extrapolable a otras GPU AMD.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-loom
- Modelo base GGUF: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF
- Checkpoint original: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Motor Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Donaciones del autor: https://ko-fi.com/johnlockejrr
