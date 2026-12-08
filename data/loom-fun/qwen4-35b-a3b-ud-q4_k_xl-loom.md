# loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que envuelve el checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF` en su cuantizacion `UD-Q4_K_XL`. Lo publica el usuario `loom-fun` y esta pensado para ejecutar el modelo Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura A3B del identificador) sobre hardware AMD, concretamente en un Ryzen AI Max+ 395 "Strix Halo" con memoria unificada.

El paquete no contiene pesos nuevos ni un fine-tuning: es una receta de empaquetado generada con el flujo `loom-skills` para el runtime Loom (parte del ecosistema HRX/ROCm), con presets que ajustan capacidad de prefill, granularidad de cache de prefijo y decodificacion especulativa mediante MTP (multi-token prediction). Su interes practico es que ofrece un servidor compatible con la API de chat de OpenAI (`/v1/chat/completions`) optimizado para iGPU AMD, con mejoras medidas frente a llama.cpp en el mismo equipo.

La relevancia es acotada pero clara: demuestra como servir un modelo multimodal (image-text-to-text) de 35B en un equipo de sobremesa con memoria unificada de 96 o 128 GB, alcanzando velocidades de decodificacion cercanas al 76-86 % del limite roofline en Strix Halo. No es un modelo nuevo, sino una distribucion de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura A3B del identificador); detalles internos no disponibles |
| Parametros totales | 35B (inferido del identificador) |
| Parametros activos | 3B (inferido del identificador A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens en el preset por defecto (`vision-mtp`); presets reducidos de 524.288, 262.144, 131.072 y 32.768 |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (Unsloth Dynamic, ~4 bits); MTP draft en Q8_0 (`mtp-Qwen4-35B-A3B-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y siguientes) empaquetado como `.loom` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, distribuido por Unsloth en GGUF. Esta ficha no dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen4-35B-A3B, que no se ha proporcionado.

La innovacion del paquete reside en la capa de inferencia. Loom implementa decodificacion especulativa con MTP (multi-token prediction) usando un cabezal draft Q8_0, con profundidad de borrador 3 y tasas de aceptacion medidas del 53 % (prompt corto), 59 % (contexto de 2k) y 60 % (contexto de 32k), y un 77 % de tokens aceptados en la prueba agregada de decodificacion especulativa. Ademas, el preset fija `prefill_capacity = 16384`, lo que eleva la memoria scratch en unos 16 GiB respecto a 4096 pero permite prefill de unos 4.000 tok/s en contextos largos y establece la granularidad de checkpoint de la cache de prefijo en 16.384 tokens. El runtime usa IREE con fallback a proactor POSIX cuando io_uring no esta disponible (hosts con memlock de 8 MiB).

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI.
- Razonamiento con modo thinking opcional, desactivable mediante `chat_template_kwargs.enable_thinking`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), es decir, entrada multimodal.
- Decodificacion especulativa integrada mediante MTP para acelerar la generacion.
- Cache de prefijo con checkpoints de 16.384 tokens, util para conversaciones largas y RAG.
- Servicio concurrente: el paquete reporta pruebas con 4 streams paralelos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local con contexto muy largo: el preset por defecto admite hasta 1.048.576 tokens, lo que permite mantener historiales extensos o documentos completos en memoria sin truncar; el checkpoint de prefijo de 16k evita reprocesar el prompt en cada turno.
- Procesamiento de documentos e imagenes en un solo paso: al ser image-text-to-text, se puede enviar una captura o pagina escaneada junto con una pregunta y obtener la respuesta en la misma llamada a `/v1/chat/completions`.
- Despliegue en estaciones de trabajo con memoria unificada: sobre un Ryzen AI Max+ 395 con 96 o 128 GB, el preset `vision-mtp-128k` o `vision-mtp-256k` cabe en memoria fija (46,75 y 49,59 GiB respectivamente tras `pf8k`), lo que permite tener el modelo residente de forma permanente.
- Servicio de inferencia para equipos pequenos: con 88-95 tok/s de decodificacion en un solo stream y 202,8 tok/s agregados con 4 streams y drafting activo, sirve para prototipos internos y herramientas de desarrollo sin GPU dedicada.
- Analisis de codigo o textos largos por lotes: el prefill de 3.952-3.997 tok/s en documentos de 16k a 32k hace viable procesar lotes de documentos medianos en tiempos razonables.
- Evaluacion comparativa de runtimes: el paquete incluye una metodologia reproducible frente a llama.cpp ROCm y Vulkan, util para equipos que deciden que motor desplegar en hardware AMD.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (Ryzen AI Max+ 395) con el mismo GGUF, comparando Loom frente a llama.cpp ROCm b1397 y llama.cpp Vulkan b12973:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---:|---:|---:|---:|---:|
| Decode tok/s, prompt corto | 55,9 | 88,5 (aceptacion 53 %) | +50 % | 116,3 | 76 % |
| Decode tok/s, contexto 2k | 50,7 | 90,2 (aceptacion 59 %) | +57 % | 122,8 | 73 % |
| Decode tok/s, contexto 32k | 49,7 | 95,6 (aceptacion 60 %) | +71 % | 111,0 | 86 % |
| Prefill tok/s, documento 1k | 1013,1 | 2989,9 | +195 % | 8249,6 | 36 % |
| Prefill tok/s, documento 2k | 1072,6 | 3438,0 | +221 % | 8136,0 | 42 % |
| Prefill tok/s, documento 8k | 1114,7 | 3994,2 | +258 % | 7515,0 | 53 % |
| Prefill tok/s, documento 16k | 1045,8 | 3952,7 | +278 % | 6821,0 | 58 % |
| Prefill tok/s, documento 32k | 927,9 | 3997,6 | +331 % | 5757,5 | 69 % |
| 4 streams, tok/s agregados (sin drafting) | 118,7 | 148,3 | +25 % | 286,6 | 52 % |
| 4 streams, tok/s agregados (con drafting) | 114,2 | 202,8 (aceptacion 56 %) | +78 % | n/a | n/a |
| Tokens borrador aceptados (speculative decoding) | — | 77 % | — | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- Objetivo principal: AMD Ryzen AI Max+ 395 "Strix Halo" con 96 o 128 GB de memoria unificada. El preset por defecto consume 48,92 GiB en modo elastico tras prefill de 8k y 66,61 GiB en modo fijo.
- 64 GB en Linux: viable con contexto reducido en modo elastico; el preset de 512k requiere 55,26 GiB en fijo.
- 48 GB en Windows (VGM): solo caben los presets de 128k y 32k con `--pool_backing=fixed` y en modo solo texto; el preset por defecto no cabe.
- AMD Radeon AI PRO R9700 (gfx1201, 32 GB): no soportada en esta version; las variantes de kernel RDNA4 estan en desarrollo y sin validar.
- GPU dedicadas tipo A100, H100 o RTX 4090: no disponible; el paquete esta construido para el backend AMD Loom/IREE sobre iGPU.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve`; servidor HTTP en el puerto 8080 con API compatible con OpenAI. En hosts con memlock de 8 MiB hay que lanzar bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: ver tabla de benchmarks (88,5-95,6 tok/s de decodificacion en un stream, 2.990-3.998 tok/s de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B totales / 3B activos | hasta 1.048.576 | 88,5-95,6 tok/s decode en Strix Halo | Apache 2.0 | Hugging Face (502 descargas) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | mismo modelo, sin optimizaciones Loom | Apache 2.0 (heredada) | Hugging Face |
| llama.cpp ROCm b1397 (mismo GGUF) | 35B totales / 3B activos | configurable | 49,7-55,9 tok/s decode en Strix Halo | MIT (runtime) | GitHub |
| llama.cpp Vulkan b12973 (mismo GGUF) | 35B totales / 3B activos | configurable | 55,9-59,0 tok/s decode en Strix Halo | MIT (runtime) | GitHub |

La comparacion con otras familias de modelos (por ejemplo, alternativas MoE de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es especifico de hardware: solo esta validado en Strix Halo; la R9700 no funciona y no hay datos para GPUs dedicadas.
- En Windows con 48 GB de memoria virtual grafica, el preset por defecto no cabe; hay que usar presets reducidos y modo solo texto.
- El preset por defecto reserva unos 48,9 GiB tras el prefill en modo elastico y 66,6 GiB en modo fijo, lo que deja poco margen en equipos de 64 GB.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; las cifras de rendimiento se obtuvieron con esa configuracion.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado evaluaciones de calidad, sesgo o seguridad para este paquete.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Soporte de tool calling y comportamiento agentico: no documentado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones de la model card original de Qwen4-35B-A3B antes de desplegar en produccion.
- El repositorio figura con 0,0 GB, lo que sugiere que los pesos se materializan al hacer `loom-fetch`; hay que prever espacio en disco equivalente al GGUF completo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom (ROCm/HRX): https://github.com/ROCm/hrx-system
- Flujo de empaquetado loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
