# MichaelAnthony/radiance-qwen4-r9700-kvdisk

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un fork no oficial del motor de inferencia Radiance, empaquetado como árbol de código fuente completo. Lo publica el usuario MichaelAnthony en Hugging Face y su propósito es servir el modelo Qwen4-35B-A3B sobre una única GPU AMD Radeon AI PRO R9700 (arquitectura gfx1201, RDNA4) mediante ROCm. El paquete incluye los seis parches de rendimiento publicados previamente por Spizzerp más tres parches experimentales propios orientados a la gestión de caché KV respaldada por fichero.

La relevancia del artefacto es doble: por un lado documenta una ruta de despliegue de un modelo de 41.472 millones de parámetros en hardware de consumo profesional AMD, con decodificación especulativa y ventanas de verificación ampliadas; por otro, introduce dos parámetros de capacidad optativos (`prefix-cache-disk-mib` y `checkpoint-disk-slots`) que permiten evacuar conversaciones largas de la VRAM a memoria de host o disco y restaurarlas sin re-prefijar el contexto. Las mediciones publicadas son de una sola máquina y un solo día de pruebas, por lo que deben tratarse como indicativas y no como garantías.

El repositorio pesa 0,1 GB, no incluye pesos y se distribuye bajo Apache 2.0 conservando los ficheros LICENSE y NOTICE del proyecto original. Los pesos que consume están publicados aparte en `rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4`. Es, por tanto, un artefacto de ingeniería de despliegue, no una ficha de modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fork del motor de inferencia Radiance v2.5.0 (commit upstream `e96d7d3f0f510e583c915d0cf1e2752199064b24`); el modelo servido es Qwen4-35B-A3B (MoE, según la nomenclatura A3B) |
| Parametros totales | 41.472 millones (dato de safetensors del modelo referenciado) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | no disponible como cifra nominal; las pruebas documentadas alcanzan 76.111 tokens de prompt |
| Tipos de cuantizacion | IQ4R (según el nombre del artefacto de pesos referenciado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (upstream Radiance y este fork) |
| Formato de pesos | no incluido en este repositorio; los pesos referenciados se publican como contenedor `.rad` (DFlash2) e IQ4R |

## Arquitectura y entrenamiento

El repositorio es un árbol de código fuente modificado del motor Radiance, con los directorios `core/`, `arch/`, `libr4d/`, `lib*/`, `plugin/`, `docker/`, `deploy/` y `tests/`. Los parches 0001-0006, obra de Spizzerp, adaptan el motor al ancho de Qwen4: instancian las formas rápidas de lectura de hyper-connection con `n=2048` y rango bajo 256, mantienen DFlash2 en su bloque entrenado de 8 filas ampliando la ventana de verificación, conservan la actualización fusionada conv/recurrente de GDN en los pasos que lo permiten y aplican drafting por prompt-lookup solo cuando el drafter coincide en el primer token. Los parches 0007 y 0009, experimentales y autoría del espacio de trabajo, añaden el desbordamiento de caché KV a fichero disperso y ranuras adicionales de checkpoint de estado lineal y ventana deslizante. El parche 0008 es un atajo de build que compila únicamente el plugin de arquitectura `qwen4exp_fp8` y desactiva los binarios de test de host en la imagen de producción.

No hay información sobre el entrenamiento del modelo Qwen4-35B-A3B en los materiales proporcionados: no se detallan tokens, composición del dataset ni fases de RLHF o DPO. Las innovaciones documentadas pertenecen al plano de la inferencia (decodificación especulativa con prompt-lookup, ventana de verificación ampliada, checkpointing de estado lineal), no al del entrenamiento.

## Capacidades

- Servicio de inferencia para Qwen4-35B-A3B con decodificación especulativa y ventana de verificación ampliada.
- Soporte de tool calling en formato OpenAI, validado en el smoke test de producción.
- Soporte de visión, también cubierto por el smoke test.
- Compatibilidad con el endpoint Anthropic `/v1/messages`, además de la API estilo OpenAI.
- Gestión de contexto largo mediante caché KV respaldada por fichero: evacuación a host y disco y restauración sin re-prefijar.
- Checkpoints de estado lineal y ventana deslizante en la capa de fichero para conversaciones de agente.
- Aritmética exacta verificada en las pruebas de humo.
- No se documentan capacidades multilingües, de audio ni modos de razonamiento explícitos más allá de lo que aporte el modelo servido.

## Casos de uso

- Edición de código en producción: las mediciones publicadas reportan unos 625 tok/s en edición de ficheros frente a 458 tok/s del motor sin parchear, lo que hace viable integrar el motor en pipelines de CI/CD con iteraciones rápidas sobre ficheros.
- Rework de código con contexto largo: con 29K tokens de contexto se midieron unos 582 tok/s frente a 332 tok/s en stock, escenario típico de refactorizaciones sobre repositorios medianos.
- Agentes multi-turno con tool calling: el primer token de un turno de agente con 29K de contexto baja a unos 0,14 s frente a 0,35 s, lo que reduce la latencia percibida en bucles de agente.
- Conversaciones de larga duración con evicción a disco: una conversación de 75.832 tokens se restauró en 3,38 s reutilizando 75.776 tokens, adecuado para asistentes que mantienen hilos extensos sin re-prefijar.
- Recuperación tras presión de memoria: con la caché de página forzada a vaciarse, un prompt de 76.111 tokens se completó en 5,67 s leyendo unos 913,9 MiB de disco, frente a 12-14 s en frío; útil en hosts con VRAM limitada.
- Despliegue en una sola GPU AMD de gama profesional: el fork está orientado a Radeon AI PRO R9700 con ROCm, lo que permite servir un MoE de 41B en hardware no NVIDIA.
- Integración con clientes compatibles con OpenAI y Anthropic: el soporte de ambos formatos de API simplifica conectar herramientas existentes sin adaptadores.

## Benchmarks y rendimiento

Mediciones publicadas por el autor del release original, en una R9700 en reposo y con el contenedor DFlash2 `.rad`:

| Carga de trabajo | Build parcheada | Radiance 2.5.0 stock |
|---|---:|---:|
| Escritura de código nuevo | ~365 tok/s | ~344 tok/s |
| Edición de ficheros | ~625 tok/s | ~458 tok/s |
| Turnos con tool call | ~353 tok/s | ~325 tok/s |
| Rework de código con contexto de 29K | ~582 tok/s | ~332 tok/s |
| Primer token de turno de agente, 29K | ~0,14 s | ~0,35 s |

Validación de la capa de disco documentada en `KV_DISK_TIER.md`:

| Escenario | Resultado |
|---|---|
| Evicción de conversación de 75.832 tokens | 5 de 18.958 entradas KV permanecen en GPU |
| Restauración de la misma conversación | 18.952 entradas en 3,38 s, 75.776 tokens reutilizados |
| Prompt de 76.111 tokens tras vaciar page cache | 75.776 tokens reutilizados, 19.022 entradas restauradas, ~913,9 MiB leídos, 5,67 s frente a 12-14 s en frío |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU objetivo: una AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm; el fork está ajustado a ese silicio.
- VRAM: no se especifica una cifra mínima; las pruebas demuestran funcionamiento con evicción de KV a host y disco, lo que sugiere que el modelo IQ4R no cabe holgadamente con contextos largos en la VRAM de una sola R9700.
- Almacenamiento: se requiere espacio para el fichero disperso de desbordamiento de KV, cuyo tamaño crece con la longitud de las conversaciones retenidas.
- Memoria de host: la capa intermedia es memoria de host fijada (pinned), por lo que conviene dimensionarla junto con la VRAM.
- Despliegue: build mediante los scripts de `qwen4-r9700-examples/`, configuración YAML de Radiance, launcher y unidad systemd de ejemplo incluidos.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el motor es Radiance con plugins de arquitectura propios.
- Throughput y latencia: los de la tabla de benchmarks, medidos en una única máquina.

## Comparativa con modelos similares

| Aspecto | Este fork (Radiance + Qwen4-35B-A3B) | Radiance 2.5.0 stock | Repositorio de parches Spizzerp |
|---|---|---|---|
| Naturaleza | Árbol de código fuente modificado | Motor upstream | Parches 0001-0006 |
| Parámetros del modelo servido | 41.472 M | Depende del modelo cargado | Qwen4-35B-A3B |
| Contexto práctico | Hasta 76.111 tokens validados con evicción a disco | Limitado por VRAM y caché de host | No documentado |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Hugging Face, 0 descargas | Codeberg | Hugging Face |
| Extras | Parches 0007-0009 de KV en disco y checkpoints | No | No |

No se dispone de datos para comparar con otros motores de inferencia (vLLM, TGI, llama.cpp) en esta GPU concreta.

## Limitaciones y advertencias

- Fork no oficial y experimental: no está respaldado por Radiance upstream, Alibaba/Qwen ni AMD.
- No contiene pesos; requiere descargar por separado `rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4`.
- El parche 0008 desactiva los tests de host en la imagen de producción, por lo que el marcador de test de esa imagen no equivale a una suite upstream completa.
- Los resultados de rendimiento y de la capa de disco provienen de un solo host, una sola GPU y un día de pruebas; no son extrapolables.
- La capa de KV en disco aporta capacidad, no corrección ni ausencia de pérdidas; no debe interpretarse como garantía de fidelidad.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del modelo servido.
- La licencia Apache 2.0 permite uso comercial del código, pero la redistribución exige conservar LICENSE y NOTICE y revisar `MODIFICATIONS.md`.
- Dependencia fuerte de ROCm y de la arquitectura gfx1201; no hay evidencia de funcionamiento en otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MichaelAnthony/radiance-qwen4-r9700-kvdisk
- Pesos referenciados: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4
- Release de parches de Spizzerp: https://huggingface.co/spizzerp/qwen4-35b-a3b-r9700-radiance
- Motor upstream Radiance: https://codeberg.org/StillDeadcode/radiance
