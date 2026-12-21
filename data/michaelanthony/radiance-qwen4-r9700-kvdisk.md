# MichaelAnthony/radiance-qwen4-r9700-kvdisk

## Resumen

`MichaelAnthony/radiance-qwen4-r9700-kvdisk` no es un modelo de pesos, sino un fork de código fuente del motor de inferencia Radiance v2.5.0 (Apache-2.0) que empaqueta los parches necesarios para servir el modelo Qwen4-35B-A3B en una única GPU AMD Radeon AI PRO R9700 (arquitectura gfx1201, RDNA4) bajo ROCm. El repositorio incluye seis parches de rendimiento ya publicados por Spizzerp, tres parches experimentales propios para volcado de caché KV a disco, y la documentación de compilación, despliegue y validación.

El objetivo es doble: acelerar la decodificación especulativa de Qwen4-35B-A3B en RDNA4 y añadir una capa de capacidad respaldada por fichero (`prefix-cache-disk-mib`, `checkpoint-disk-slots`) que permite expulsar de VRAM conversaciones largas y restaurarlas desde memoria de host o disco, evitando el re-prefill. Los pesos del modelo no se incluyen: se sirven desde `rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4`.

Es relevante porque documenta con cifras concretas el servicio de un modelo MoE de ~41.472 millones de parámetros totales en una GPU de consumo profesional AMD, un escenario poco cubierto frente al ecosistema NVIDIA, y valida un mecanismo de gestión de contexto largo (75.000-76.000 tokens) con métricas de restauración desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo, es un fork del motor de inferencia Radiance v2.5.0 (commit upstream `e96d7d3f0f510e583c915d0cf1e2752199064b24`); el modelo servido es Qwen4-35B-A3B, MoE con hiper-conexiones (ancho n=2048, rango bajo 256) y decodificación especulativa DFlash2 |
| Parametros totales | 41.472 millones (metadatos del Hub para el modelo servido) |
| Parametros activos | No disponible (el nombre del modelo indica 35B-A3B, sin desglose publicado en la información proporcionada) |
| Longitud de contexto | No disponible como cifra oficial; se validan conversaciones de 75.832 y 76.111 tokens con la capa de KV en disco |
| Tipos de cuantizacion | IQ4R v4 (según el artefacto de pesos referenciado `rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4`); plugin `qwen4exp_fp8` en la build de producción |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con `LICENSE` y `NOTICE` upstream preservados; ver `MODIFICATIONS.md`) |
| Formato de pesos | No incluidos en este repositorio; el contenedor de pesos referenciado es `.rad` (formato nativo de Radiance) |

## Arquitectura y entrenamiento

El repositorio es un árbol de código fuente modificado del motor Radiance (directorios `core/`, `arch/`, `libr4d/`, `lib*/`, `plugin/`, `docker/`, `deploy/`, `tests/`). Los parches `0001`-`0006`, de Spizzerp, optimizan el servicio de Qwen4-35B-A3B en RDNA4: instancian las formas rápidas de lectura de hiper-conexiones al ancho de Qwen4 (`n=2048`, rango bajo 256), mantienen DFlash2 en su bloque entrenado de 8 filas con una ventana de verificación más amplia, conservan la actualización fusionada GDN conv/recurrente en los pasos que lo permiten, y aplican prompt-lookup drafting solo cuando el drafter coincide en el primer token.

Los parches `0007` y `0009`, experimentales y opt-in, añaden capacidad respaldada por fichero: `prefix-cache-disk-mib` para volcado disperso en fichero del KV de conversaciones finalizadas más allá del nivel fijado en memoria de host, y `checkpoint-disk-slots` para instantáneas adicionales de estado lineal/ventana deslizante en ese mismo nivel. El parche `0008` es un atajo de build: compila solo el plugin `qwen4exp_fp8` y desactiva los binarios de test de host en la imagen de producción. No hay información sobre datos de entrenamiento, tokens, RLHF o DPO del modelo Qwen4-35B-A3B en la documentación proporcionada.

## Capacidades

- Servicio de inferencia de Qwen4-35B-A3B con decodificación especulativa (DFlash2) y prompt-lookup drafting condicionado.
- Gestión de contexto largo mediante caché de prefijos en memoria de host y volcado disperso a disco, con restauración sin re-prefill.
- Soporte de tool calling en formato OpenAI, validado en el smoke test de producción.
- Soporte de visión, validado en el smoke test de producción.
- Compatibilidad con la API Anthropic `/v1/messages`, validada en el smoke test de producción.
- Turnos de agente con contexto de 29.000 tokens y latencia de primer token documentada.
- Ejecución sobre una única GPU AMD Radeon AI PRO R9700 (gfx1201) con ROCm.
- No se documentan capacidades multilingües, modo de razonamiento explícito ni audio en la información disponible.

## Casos de uso

- Edición de código en producción: el build parcheado alcanza unos 625 tok/s en ediciones de fichero frente a 458 tok/s de Radiance 2.5.0 stock, lo que lo hace adecuado para asistentes de edición iterativa en IDE o pipelines de revisión automática.
- Reworking de código con contexto largo: con 29.000 tokens de contexto se miden unos 582 tok/s frente a 332 tok/s stock, útil para refactorizaciones que requieren arrastrar un repositorio grande en la ventana.
- Agentes multi-turno con tool calling: los turnos de llamada a herramienta rinden unos 353 tok/s y el primer token de un turno de agente con 29K de contexto tarda unos 0,14 s, adecuado para bucles de agente interactivos.
- Conversaciones largas con evicción a disco: una conversación de 75.832 tokens se expulsó hasta dejar solo 5 de 18.958 entradas KV en GPU y se restauró en 3,38 s reutilizando 75.776 tokens, lo que permite sesiones de atención al cliente o análisis documental de decenas de miles de tokens en una sola GPU.
- Recuperación tras presión de memoria: con la página expulsada de caché, un prompt de 76.111 tokens reutilizó 75.776 tokens, leyó unos 913,9 MiB de disco y completó en 5,67 s frente a 12-14 s en frío, útil para servidores con memoria de host limitada.
- Despliegue en infraestructura AMD: el repositorio incluye script de build, YAML de Radiance, lanzador y unidad systemd, lo que facilita montar un servidor de inferencia sobre Radeon AI PRO R9700 sin depender de CUDA.
- Evaluación de motores de inferencia alternativos: al ser un fork con parches y benchmarks reproducibles, sirve como base para comparar Radiance stock frente a parcheado en cargas de código y agente.

## Benchmarks y rendimiento

Mediciones del autor en una R9700 en reposo con el contenedor DFlash2 `.rad`:

| Carga de trabajo | Build parcheado | Radiance 2.5.0 stock |
|---|---:|---:|
| Escritura de código nuevo | ~365 tok/s | ~344 tok/s |
| Edición de ficheros | ~625 tok/s | ~458 tok/s |
| Turnos de tool call | ~353 tok/s | ~325 tok/s |
| Reworking de código con contexto de 29K tokens | ~582 tok/s | ~332 tok/s |
| Primer token de turno de agente, contexto 29K | ~0,14 s | ~0,35 s |

Validación de la capa KV en disco:

| Escenario | Resultado |
|---|---|
| Evicción de conversación de 75.832 tokens | 5 de 18.958 entradas KV permanecen en GPU |
| Restauración de la conversación anterior | 18.952 entradas en 3,38 s; 75.776 tokens reutilizados |
| Prompt de 76.111 tokens con página expulsada | 75.776 tokens reutilizados, 19.022 entradas restauradas, ~913,9 MiB leídos de disco, 5,67 s frente a 12-14 s en frío |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: una AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm; el despliegue documentado usa una sola tarjeta.
- VRAM: no se publica cifra exacta; el modelo servido es de 41.472 millones de parámetros en cuantización IQ4R v4, y la capa de KV en disco permite expulsar entradas KV de la GPU (en la validación quedaron 5 de 18.958 entradas).
- Memoria de host: necesaria para el nivel fijado de caché de prefijos y para el fichero disperso de desbordamiento; no se especifica el mínimo.
- Almacenamiento: se observaron lecturas de unos 913,9 MiB de disco en la restauración de un prompt de 76.111 tokens.
- No cabe en GPU de consumo NVIDIA convencionales según la documentación, que solo cubre RDNA4/R9700.
- Opciones de despliegue: motor Radiance v2.5.0 parcheado, con imagen Docker de producción, YAML de configuración, lanzador y unidad systemd incluidos en `qwen4-r9700-examples/`.
- Latencia y throughput: primer token de agente con 29K de contexto ~0,14 s; throughput de 353 a 625 tok/s según carga; restauración de contexto largo desde disco en 3,38-5,67 s.

## Comparativa con modelos similares

| Aspecto | Este fork (Radiance parcheado + Qwen4-35B-A3B) | Radiance 2.5.0 stock | Repositorio de parches de Spizzerp |
|---|---|---|---|
| Naturaleza | Fork de código fuente con 9 parches | Motor upstream sin parches | Repositorio de parches 0001-0006 |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Rendimiento en edición de ficheros | ~625 tok/s | ~458 tok/s | ~625 tok/s (misma medición) |
| KV en disco | Sí (parches 0007 y 0009) | No | No |
| Pesos incluidos | No | No | No |
| Estado | Experimental, no oficial | Estable upstream | Público |

## Limitaciones y advertencias

- Fork no oficial y experimental: no está respaldado por Radiance, Alibaba/Qwen ni AMD.
- Los resultados de rendimiento y de KV en disco provienen de un único host, una única GPU, un único despliegue y un día de pruebas; el propio autor advierte que no son resultados garantizados.
- El parche `0008` desactiva los binarios de test de host en la imagen de producción, por lo que el marcador de test de esa imagen no equivale a una suite completa de tests upstream.
- La capa de KV en disco aporta capacidad, no corrección ni ausencia de pérdidas; el beneficio es evitar el re-prefill, no mejorar la calidad de las respuestas.
- Los pesos no se incluyen en el repositorio; hay que obtenerlos por separado desde `rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4`.
- No hay información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni evaluación de calidad del modelo Qwen4-35B-A3B en la documentación proporcionada.
- Antes de redistribuir o modificar el fork debe consultarse `MODIFICATIONS.md`, que detalla la procedencia de cada parche.
- Dependencia fuerte de hardware AMD RDNA4 y ROCm; no se documenta compatibilidad con otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MichaelAnthony/radiance-qwen4-r9700-kvdisk
- Motor upstream Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio de parches de Spizzerp: https://huggingface.co/spizzerp/qwen4-35b-a3b-r9700-radiance
- Pesos del modelo servido: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4
