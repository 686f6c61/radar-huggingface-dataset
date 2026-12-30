# Feyd89/Qwen3.8-27B-QUASAR-QAT-nvfp4-NInfer

## Resumen
Artefactos de inferencia en formato `.ninfer` v3 para Qwen3.8-27B cuantizado en NVFP4 mediante QAT, publicados por Feyd89 para el runtime tensor-parallel `capy-flash` (antes `ninfer-tp2`), fork de NInfer. El objetivo es ejecutar un modelo de 27B con una ventana de contexto de hasta 262.144 tokens sobre dos GPU de 16 GB (verificado en 2× RTX 5070 Ti por PCIe sin P2P), algo inviable con un checkpoint NVFP4 estándar que ocupa 20,9 GiB de pesos. El artefacto reduce el peso a 17,0 GiB y, con visión y MTP activos a 196.608 tokens, consume 13.083 / 12.743 MiB por tarjeta.

Se distribuyen dos ficheros con los mismos pesos: `qwen3_8_27b_quasar_nvfp4.ninfer` (17,4 GB, sin drafter, decodifica con MTP de 3 borradores) y `qwen3_8_27b_quasar_nvfp4_dflash2.ninfer` (19,2 GB, añade el drafter DFlash2 de 7 borradores con cabeza de propuesta optimizada). La relevancia radica en combinar cuantización NVFP4 de todas las proyecciones con decodificación especulativa y particionado tensorial, obteniendo entre 140 y 520 tok/s en un solo request según la tarea.

La arquitectura subyacente es la de Qwen3.8-27B (transformer con capas GDN), de la que esta ficha solo documenta la conversión y las mediciones; la cuantización es obra del equipo de QUASAR-QAT y el drafter de z-lab/dflash. No se detalla tamaño de contexto nativo ni composición del dataset de entrenamiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (transformer con proyecciones GDN); artefacto de cuantización NVFP4 para NInfer v3 |
| Parámetros totales | 27.000 millones (según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (verificado con visión y 8 slots de estado de dispositivo en 2× 16 GB); 196.608 tokens con visión y MTP a 13.083 / 12.743 MiB por tarjeta |
| Tipos de cuantización | NVFP4 en 512 proyecciones (QAT); `lm_head` y embedding en FP8; proyecciones GDN `a`/`b` en BF16; torre de visión y cabeza MTP en Q4-Q8; MLP gate/up del drafter en NVFP4 y resto Q8 |
| Idiomas soportados | no disponible (mediciones con conversación, JSON, código, ensayo en italiano y prompts de 30K tokens) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (17,4 GB sin drafter; 19,2 GB con drafter DFlash2) |

## Arquitectura y entrenamiento
El checkpoint base es `QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4`, entrenado con quantization-aware training para que todas las proyecciones de cada capa operen en NVFP4. Esta conversión importa las proyecciones NVFP4 tal como las codifica QUASAR (códigos, escalas de bloque y escala global), sin recuantizar; el `lm_head` y las filas de embedding se mantienen en FP8 según el método oficial, y las proyecciones `a`/`b` de las capas GDN se decodifican de NVFP4 a BF16 porque el runtime las exige sin cuantizar. Las normas se conservan tal cual.

La torre de visión y la cabeza MTP se leen de las copias BF16 del checkpoint QUASAR y se cuantizan con las opciones oficiales `_optional` (Q4-Q8). El fichero `_dflash2` añade el drafter DFlash2 de `incoai/Qwen3.8-27B-DFlash2`: su MLP gate/up se cuantiza a NVFP4 desde el drafter BF16 y el resto a Q8. La decodificación especulativa se configura con 7 borradores y cabeza de propuesta optimizada (`--profile 27b`), frente a los 3 borradores del modo MTP. No se proporcionan datos sobre tokens de entrenamiento, mezcla del dataset ni etapas de RLHF/DPO.

## Capacidades
- Generación de texto con conversaciones multi-turno verificadas, incluyendo repetición de agentes de hasta 53 turnos y hasta 81K tokens.
- Generación de código y edición de ficheros: verificado editando un fichero de 206 líneas y citando 3 funciones localizadas en 30K tokens de contexto.
- Salida estructurada JSON: medición con 200 objetos en una sola generación.
- Razonamiento con modo thinking (desactivado en las mediciones de velocidad; se cita modo de razonamiento "LocalMaxxing reasoning-v1").
- Capacidades multimodales: torre de visión incluida en ambos ficheros.
- Decodificación especulativa: MTP de 3 borradores o DFlash2 de 7 borradores con cabeza de propuesta optimizada.
- Ejecución en paralelo tensorial de 2 GPU (`--tp 2`) mediante capy-flash; experimental con 8 slots de estado de dispositivo.
- Soporte de concurrencia: 4 requests simultáneos a 1.026 tok/s y 8 requests a 1.274 tok/s en el mismo sistema.
- Caché de prompt: primer token en 25 ms con el prompt ya cacheado frente a 0,72 s con un prompt de 6.8K tokens leído desde cero.
- No se indica soporte de tool calling, agentes con llamadas a funciones ni audio en la información disponible.

## Casos de uso
- Despliegue local de un modelo de 27B en dos GPU de 16 GB: el artefacto ocupa 17,0 GiB de pesos y 13.083 / 12.743 MiB por tarjeta a 196.608 tokens con visión, de modo que cabe en 2× RTX 5070 Ti por PCIe sin P2P.
- Edición de código en ficheros largos: verificado devolviendo un fichero de 206 líneas a 520 tok/s con DFlash2, útil para refactorizaciones y parches en pipelines de desarrollo local.
- Procesamiento de repositorios grandes: la ventana de 262.144 tokens permite cargar documentación o código extenso, y el test de citación de 3 funciones en 30K tokens a 385 tok/s cubre tareas de recuperación y referencia dentro del contexto.
- Servicio JSON estructurado de alto rendimiento: 415 tok/s generando 200 objetos JSON en una sola pasada, adecuado para extracción de datos y rellenado de formularios en lotes.
- Atención al cliente o agentes multi-turno: la repetición de un agente de 53 turnos (hasta 81K tokens) a 234 tok/s y la caché de prompt de 25 ms reducen la latencia por turno.
- Razonamiento con modo thinking para preguntas complejas: medido a 439 tok/s (one request, LocalMaxxing reasoning-v1, 512 tokens) con DFlash2, permitiendo iteraciones de razonamiento extenso en local.
- Procesamiento de documentos e imágenes con visión activa: la torre de visión funciona dentro del presupuesto de 196.608 tokens y 13.083 MiB por tarjeta, sin sacrificar el contexto.
- Servir varios usuarios concurrentes en un nodo de escritorio: con `--max-concurrency 8` y `--kv-capacity 131072` el sistema alcanza 1.274 tok/s agregados con 11 GiB de RAM de servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aparecen). Las mediciones disponibles son de velocidad y memoria en 2× RTX 5070 Ti 16 GB (Ryzen 9 9900X, 96 GB DDR5-5600, PCIe 5.0 x8+x8 sin P2P, temperatura 0, capy-flash v0.22.1):

| Tarea (un request, greedy, thinking off) | MTP 3 (sin drafter) | DFlash2 7 (con drafter) |
|---|---|---|
| Conversación | 181 tok/s | 277 tok/s |
| JSON (200 objetos) | 249 tok/s | 415 tok/s |
| Edición de código (fichero de 206 líneas) | 263 tok/s | 520 tok/s |
| Ensayo en italiano | 150 tok/s | 140 tok/s |
| Citar 3 funciones desde 30K tokens | 250 tok/s | 385 tok/s |
| Repetición de agente de 53 turnos (hasta 81K tokens) | 205,0 tok/s | 234,3 tok/s |

| Métrica con drafter y `--profile 27b`, `--max-concurrency 8 --max-context 32768 --kv-capacity 131072 --no-vision` | Dos GPU |
|---|---|
| Decode, un request (LocalMaxxing reasoning-v1, 512 tokens) | 439 tok/s |
| Escena corta (LocalMaxxing prose-v1, hasta 1.024 tokens) | 256 tok/s |
| Python tool (LocalMaxxing code-v1, hasta 1.024 tokens) | 305 tok/s |
| Objeto JSON (LocalMaxxing json-v1, hasta 1.024 tokens) | 374 tok/s |
| 4 requests juntos, total | 1.026 tok/s |
| 8 requests juntos, total | 1.274 tok/s |
| Primer token de un prompt de 6.8K tokens desde cero | 0,72 s |
| Primer token con prompt en caché | 25 ms |

| Memoria (--tp 2, 196.608 tokens, visión y MTP) | Por tarjeta |
|---|---|
| Artefacto QUASAR-QAT NInfer | 13.083 / 12.743 MiB |
| Artefacto NVFP4 oficial (referencia) | 15.035 / 14.695 MiB |

## Requisitos de hardware
- VRAM: 17,0 GiB de pesos frente a 20,9 GiB del NVFP4 oficial; mediciones reales de 13.083 / 12.743 MiB por tarjeta a `--tp 2` con 196.608 tokens, visión y MTP.
- Configuración verificada: 2× RTX 5070 Ti de 16 GB conectadas por PCIe (sin P2P), Ryzen 9 9900X, 96 GB DDR5-5600; 11 GiB de RAM para el servidor.
- Consumo del fichero con drafter a 196.608 tokens con visión: 13.957 / 13.915 MiB por tablero (frente a los 13.083 / 12.743 sin drafter).
- No cabe en una única GPU de 16 GB; requiere tensor-parallel de 2 GPU (`--tp 2`) mediante capy-flash.
- Opciones de despliegue: runtime capy-flash (NInfer TP2) a partir del commit `d24b`; el repositorio incluye `serve-tp2.sh` (perfil `27b`) e `install.sh --model 27b`, que descarga el fichero con drafter. NInfer upstream es el runtime de una sola GPU y el conversor del formato.
- Latencia y throughput: 439 tok/s en decode a un request de razonamiento, 256-374 tok/s en prosa/código/JSON, 1.274 tok/s agregados con 8 requests concurrentes, 0,72 s de TTFT para un prompt de 6.8K tokens y 25 ms con caché de prompt.
- No se publican estimaciones de VRAM por cuantización alternativa ni latencias en A100/H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pesos en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (`qwen3_8_27b_quasar_nvfp4_dflash2.ninfer`) | 27B | Hasta 262.144 tokens | 19,2 GB (17,4 GB sin drafter) | Apache-2.0 | Hugging Face, 2.179 descargas, 11 likes |
| Artefacto NVFP4 oficial de Qwen3.8-27B | 27B | 196.608 tokens con visión y MTP en 2× 16 GB | 20,9 GiB de pesos | Apache-2.0 | Disponible desde el mismo proyecto |
| MirkoCovizzi/Qwen3.8-27B-QUASAR-NVFP4-NInfer | 27B | Con drafter, MTP y visión | no disponible | Apache-2.0 | Publicado el 2026-08-26; construido desde BF16 + checkpoint QUASAR con el conversor upstream |
| Checkpoint base `QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4` | 27B | no disponible | no disponible | Apache-2.0 | Hugging Face (revisión `15d2e47b`) |

## Limitaciones y advertencias
- Los datos de rendimiento provienen de una configuración doméstica específica (2× RTX 5070 Ti, PCIe sin P2P, `--profile 27b`, un request greedy, thinking desactivado con `--max-concurrency 8`); no son extrapolables a otros hardware o a concurrencia mayor.
- En el fichero con drafter, el ensayo en italiano cae de 150 a 140 tok/s respecto al fichero sin drafter; la ganancia de DFlash2 es mayor en JSON, código y recuperación en contexto que en prosa.
- La decodificación especulativa tiene límites por tarea: las cifras de MTP y DFlash2 no se han validado con `thinking` activado ni con sampling estocástico.
- Solo se ha verificado en Blackwell (RTX 5070 Ti) con `--tp 2`; no hay datos de compatibilidad con GPU Ampere, Hopper o de una sola GPU.
- La conversión depende de commits concretos de capy-flash (`d24b`) y de la revisión `15d2e47b` del checkpoint QUASAR; la reproducibilidad fuera de esas versiones no está documentada.
- La información disponible no incluye resultados de benchmarks de calidad ni evaluación de sesgos o alucinación, por lo que no se puede cuantificar el impacto del QAT NVFP4 en precisión frente al modelo en BF16.
- Aunque la licencia es Apache-2.0, se recomienda revisar las licencias y restricciones de los modelos upstream (Qwen3.8-27B, DFlash2) antes de uso comercial; el autor adjudica todo el crédito de la cuantización a QUASAR-QAT y del drafter a z-lab/dflash.
- No se detallan los idiomas oficialmente soportados ni restricciones de contexto por idioma.

## Enlaces
- https://huggingface.co/Feyd89/Qwen3.8-27B-QUASAR-QAT-nvfp4-NInfer
- https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- https://huggingface.co/Qwen/Qwen3.8-27B
- https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- https://huggingface.co/MirkoCovizzi/Qwen3.8-27B-QUASAR-NVFP4-NInfer
- https://github.com/ValerioDolci/capy-flash
- https://github.com/Neroued/ninfer
- https://github.com/z-lab/dflash
