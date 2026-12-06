# doth4580/Qwen3.8-27B-NVFP4-FULL

## Resumen

Qwen3.8-27B-NVFP4-FULL es una cuantización NVFP4 del modelo Qwen3.8-27B, desarrollado originalmente por el equipo Qwen de Alibaba. El artefacto lo publica el usuario doth4580 y su propósito principal es servir como empaquetado de pesos optimizado para el motor de inferencia veloGB10 sobre sistemas NVIDIA DGX Spark con GPU GB10. No se trata de un modelo nuevo, sino de una versión modificada (pesos cuantizados) del modelo base, manteniendo tokenizador y plantilla de chat sin cambios.

El modelo base emplea una arquitectura híbrida densa de la familia Qwen3.5, combinando 48 capas GatedDeltaNet (atención lineal con estado recurrente de tamaño fijo) con 16 capas de atención completa GQA, con dimensión oculta de 5120, 24 cabezas Q y 4 cabezas KV con head_dim de 256. Incluye una cabeza nativa de predicción multi-token (MTP) que habilita decodificación especulativa. El contexto alcanza los 262.144 tokens y el vocabulario es de 248.320 entradas.

La relevancia de este artefacto es doble: por un lado, demuestra un flujo de cuantización NVFP4 completo sobre un modelo de 27B con licencia Apache-2.0; por otro, valida dicho formato con un motor concreto (veloGB10), incluyendo decodificación especulativa sin pérdida voraz y servicio multi-nodo con paralelismo tensorial TP=2 y TP=4. El checkpoint incluye una torre de visión (`Qwen3_5ForConditionalGeneration`), pero el autor indica que la parte multimodal sigue en desarrollo y no está validada de extremo a extremo; la ruta de producción probada es la mitad lingüística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida densa Qwen3.5: 48 capas GatedDeltaNet (atención lineal) + 16 capas full GQA |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4 (`nvfp4-full`, recipe: all; todas las GEMM en NVFP4) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `nvfp4-pack-quantized` (compatible con compressed-tensors), safetensors |

Datos adicionales de la arquitectura: hidden 5120, 24 cabezas Q / 4 cabezas KV, head_dim 256, intervalo de atención completa cada 4 capas, vocabulario 248.320, cabeza MTP nativa, tamaño en disco aproximado de 16 GB, repo de 16,3 GB.

## Arquitectura y entrenamiento

La arquitectura es una pila híbrida de 64 capas efectivas: 48 capas de GatedDeltaNet, un mecanismo de atención lineal con estado recurrente de tamaño fijo que evita el crecimiento cuadrático del coste con la longitud de secuencia, intercaladas con 16 capas de atención completa GQA cada cuatro capas. Esta combinación busca mantener la calidad de la atención completa en puntos estratégicos de la red mientras reduce el coste computacional y de memoria en contextos largos. La cabeza MTP nativa permite decodificación especulativa, usada por veloGB10 con el modo `--mtp=auto`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. Respecto a este artefacto concreto, los pesos se generaron con el cuantizador offline de veloGB10 (`nvfp4-full`), que aplica NVFP4 a todas las GEMM; el tokenizador y la plantilla de chat se conservan del original. El autor declara que el artefacto supera la suite de corrección del motor y funciona con decodificación especulativa voraz sin pérdida y con servicio TP=2 en dos nodos.

## Capacidades

- Generación de texto y razonamiento en la mitad lingüística del modelo, que es la ruta validada y probada en producción.
- Modo de razonamiento (thinking) activado en las mediciones del autor; las muestras de producción se ejecutan con thinking on.
- Decodificación especulativa mediante la cabeza MTP nativa, con modo `--mtp=auto` en veloGB10.
- Decodificación especulativa adicional con drafters externos DFlash2, tanto en bf16 como en NVFP4 RTNcal FIXED, configurables con `--spec-source dflash2` y `--df2-block 16`.
- Servicio multi-nodo con paralelismo tensorial TP=1, TP=2 y TP=4, con reparto de pesos desde el nodo cabeza y caché local en los nodos.
- Caché de prefijos (`--prefix-cache on`) para reutilización de contexto en conversaciones multi-turno.
- Capacidad multimodal latente: el checkpoint incluye torre de visión (`Qwen3_5ForConditionalGeneration`), pero el autor indica que imagen y vídeo aún no están validados de extremo a extremo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia en DGX Spark: desplegar el modelo con veloGB10 en un único GB10 mediante `--server` con `--max-seq-len 262144`, obteniendo una API compatible con OpenAI en el puerto 9000. Es el escenario para el que el artefacto fue producido y validado.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o bases de código completas en una sola petición sin técnicas de troceado, aprovechando además la caché de prefijos para consultas repetidas sobre el mismo documento.
- Asistentes conversacionales multi-turno: la combinación de contexto largo y `--prefix-cache on` reduce el coste de reprocesar el historial en cada turno, adecuado para atención al cliente o asistentes internos con sesiones extensas.
- Escalado horizontal en clústeres pequeños: con TP=2 o TP=4 entre varias máquinas GB10, el cabeza reparte los pesos a los nodos sin copia previa del modelo y con caché local, lo que simplifica el despliegue de un 27B en entornos de dos a cuatro nodos.
- Aceleración de latencia con drafters: añadir el drafter DFlash2 en bf16 o NVFP4 con `--df2-block 16` para aumentar los tokens por segundo en decodificación, útil en aplicaciones interactivas donde la latencia de generación es crítica.
- Evaluación de cuantización NVFP4: al usar el layout estándar `compressed-tensors` (`nvfp4-pack-quantized`), el artefacto sirve para medir la degradación de calidad de NVFP4 sobre un 27B denso en cualquier framework que lea el formato, no solo en veloGB10.
- Prototipado de pipelines agénticos con razonamiento: el modo thinking y la decodificación especulativa permiten cadenas de razonamiento multi-paso con mayor throughput, aunque la ausencia de datos sobre tool calling obliga a validar esa integración por cuenta propia.

## Benchmarks y rendimiento

El autor publica mediciones con VeloBench contra la API servida en máquinas GB10 clase DGX Spark (2026-11-08, builds de desarrollo de veloGB10 0.7.7), con muestreo de producción, thinking activado y una petición a la vez en las columnas de petición única. La decodificación se mide en tokens de salida por segundo e incluye decodificación especulativa. Cada celda corresponde a una sola ejecución, con variación aproximada de ±10 % en ejecuciones muestreadas.

| Topología | Fuente de draft | Decode en turno de código |
|---|---|---|
| No disponible (tabla truncada en la información) | No disponible | No disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La tabla de rendimiento del autor aparece truncada, por lo que no se pueden reproducir los valores numéricos de throughput.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa aproximadamente 16 GB en disco en NVFP4; la VRAM necesaria para inferencia no está detallada en la información disponible, pero el diseño apunta a un único GB10 con memoria unificada.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) como plataforma objetivo; el motor veloGB10 está producido, validado y ajustado para sus kernels.
- Cabe en GPU de consumo: no disponible. El artefacto está orientado a GB10; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: veloGB10 (`gb10_inference`) es el motor probado, con servidor compatible con OpenAI, modos TP=1, TP=2 y TP=4, `--max-batch 2`, `--max-tokens 65536`, `--default-presence-penalty 0`, `--prefix-cache on` y `--mtp=auto`. Al usar el layout estándar compressed-tensors, el autor indica que puede emplearse con cualquier framework que lea el formato, aunque sin validación declarada.
- Red: en TP=2 y TP=4 los nodos no necesitan copia del modelo; el cabeza envía a cada nodo su parte de los pesos y la conserva en caché local. En máquinas con dos pares de puertos RoCE activos se selecciona el par con `--rdma-dev <rail1>,<rail2>`; con un solo par la detección es automática.
- Latencia y throughput: no disponible (tabla de mediciones truncada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4-FULL (este artefacto) | 27,78 B | 262.144 | NVFP4 (`nvfp4-full`) | Apache-2.0 | Hugging Face, 91 descargas, 2 likes |
| Qwen/Qwen3.8-27B (base) | 27,78 B | 262.144 | bf16 original (no confirmado en la información) | Apache-2.0 | Hugging Face |
| doth4580/Qwen3.8-27B-DFlash2 | No disponible | No disponible | bf16 (drafter) | No disponible | Hugging Face |
| doth4580/Qwen3.8-27B-DFlash2-NVFP4-RTNcal-FIXED | No disponible | No disponible | NVFP4 RTN calibrado (drafter) | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La parte de visión (imagen y vídeo) del checkpoint no está validada de extremo a extremo; el artefacto debe tratarse como modelo de texto/lenguaje.
- El artefacto está producido y ajustado para veloGB10; su uso con otros frameworks es posible por el formato compressed-tensors, pero no está validado por el autor.
- Los pesos están modificados respecto al original por la cuantización NVFP4; no se documenta en la información disponible la degradación de calidad frente al modelo en bf16.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe específico de este artefacto.
- Las mediciones de rendimiento publicadas son de una sola ejecución por celda, con variación de ±10 %, y sobre builds de desarrollo del motor (0.7.7), por lo que no deben tomarse como cifras estables de producción.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright y la licencia original del modelo base incluidos en el repositorio.
- El número de descargas (91) y likes (2) es bajo, lo que sugiere poca validación por parte de la comunidad.
- No se dispone de información sobre soporte de tool calling, agentes o idiomas, lo que limita la evaluación para esos casos de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Qwen3.8-27B-NVFP4-FULL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Motor veloGB10: https://github.com/sf-stav/veloGB10
- Drafter DFlash2 (bf16): https://huggingface.co/doth4580/Qwen3.8-27B-DFlash2
- Drafter DFlash2 (NVFP4 RTNcal FIXED): https://huggingface.co/doth4580/Qwen3.8-27B-DFlash2-NVFP4-RTNcal-FIXED
