# Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF es una cuantización GGUF de muy bajo bit (entre 1,73 y 1,75 bits) del modelo MoE DeepSeek-V4.1-Flash-1017, publicada por el usuario Harsha001. Su objetivo es ejecutar un modelo de gran tamaño en un único sistema AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, manteniendo unos 97,3 GiB en memoria de GPU y dejando la tabla Engram de 110,6 GB en SSD con lectura bajo demanda.

La versión 1017 (17 de octubre) es la antigua: el autor recomienda migrar a la versión 1214, que añade entrada de visión, un drafter MTP más pequeño (4,0 GB frente a 4,8 GB) y mejor fidelidad respecto al modelo completo (divergencia KL de 0,478 frente a 0,524). La build destacada de esta página, `IQ1_S_ROCMIQ-E312`, conserva 312 de los 384 expertos por capa y requiere el fork ROCmFPX de llama.cpp, ya que el llama.cpp upstream no soporta todavía DeepSeek-V4.1.

El modelo está orientado a un nicho muy concreto: inferencia local de un MoE grande con cuantización extrema, decodificación especulativa y poda de expertos en hardware AMD con memoria unificada. No es una cuantización de propósito general ni está pensada para servidores con GPU discretas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con tabla Engram; familia DeepSeek-V4.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K, objetivo de la build) |
| Tipos de cuantizacion | IQ1_S_ROCMIQ (1,73 bit), IQ1_M (1,75 bit), IQ2_XXS_ROCMIQ, Q4_0_STRIX, Q8_0_ROCMFPX (drafter) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards por build; shard 4 = tabla Engram de 110,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia DeepSeek-V4.1, con una tabla Engram de 110,6 GB que actúa como memoria de consulta externa. Esta cuantización aplica poda de expertos: conserva los 312 (build E312) o 320 (build E320) expertos más útiles de los 384 existentes por capa, y cuantiza las puertas y proyecciones hacia arriba a ~1 bit y las proyecciones hacia abajo a ~2 bits mediante los tipos ROCmIQ, diseñados para ejecutarse en GPU vía Vulkan.

Incluye un drafter opcional de decodificación especulativa (MTP, `DStrix`) en tres variantes: IQ2_XXS_ROCMIQ (4,8 GB, recomendada), Q4_0_STRIX (8,3 GB) y Q8_0_ROCMFPX (14,7 GB). Según el autor, el drafter acepta entre el 55,5 % y el 56,1 % de los tokens propuestos, con unos 2,65 tokens por pasada del modelo principal. La build también aplica abliteration (eliminación de rechazos) sobre el modelo base. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación del modelo original.

## Capacidades

- Generación de texto en el pipeline `text-generation`.
- Razonamiento con modo de pensamiento (etiquetas think); el autor advierte que con el pensamiento activado el modelo puede planificar extensamente antes de responder.
- Decodificación especulativa mediante el drafter MTP opcional (`DStrix`).
- Ejecución local en memoria unificada de GPU con tabla Engram en SSD y lectura bajo demanda (`-lzm on`).
- Modelo "uncensored" por abliteration: se han eliminado los rechazos del modelo base.
- En la versión 1017 no hay entrada de visión; la versión 1214 sí la incluye.
- Soporte de tool calling y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en un Strix Halo: el caso principal. Con 128 GB de memoria unificada y unos 97,3 GiB en GPU, permite ejecutar un modelo que de otro modo requeriría hardware de servidor, a costa de una cuantización de ~1,7 bits.
- Asistentes de programación locales sin conexión: el modelo puede usarse como backend de `llama-server` con contexto de 64K para autocompletado y edición de código en un equipo personal, siempre que se acepte la pérdida de calidad de la cuantización extrema.
- Experimentación con decodificación especulativa: el drafter `DStrix` permite medir la tasa de aceptación y el rendimiento en tokens por segundo con `--spec-type draft-dspark`, útil para investigación en optimización de inferencia.
- Evaluación de poda de expertos y cuantización de muy bajo bit: los datos de divergencia KL (0,524 para E312, 0,550 para E320 frente a 2,28 de perplejidad del modelo completo) sirven como referencia para estudios de compresión de MoE.
- Procesamiento de documentos largos en local: la ventana de 64K permite resumir o consultar documentos extensos en un equipo de escritorio con GPU integrada AMD.
- Investigación sobre alineación y rechazos: al ser una versión abliterated, puede usarse para estudiar el comportamiento de modelos sin mecanismos de rechazo, con las advertencias de seguridad correspondientes.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, es adecuado para datos que no pueden salir del equipo, siempre que el hardware cumpla los requisitos.

## Benchmarks y rendimiento

Datos de calidad publicados por el autor (wikitext-2, 32 fragmentos de 2048 tokens, CPU; la divergencia KL menor es mejor):

| Build | Divergencia KL | Mismo token top | Perplejidad |
|---|---|---|---|
| `IQ1_S_ROCMIQ-E312` | 0,524 ± 0,006 | 78,4 % | 3,43 |
| `IQ1_M-E320` | 0,550 ± 0,006 | 77,7 % | 3,54 |
| Modelo completo (Infatoshi, MXFP4 nativo) | - | - | 2,28 |

Rendimiento del drafter `DStrix` con `IQ1_S_ROCMIQ-E312` como modelo principal (6 prompts fijos, greedy, CPU): las tres variantes aceptan entre el 55,5 % y el 56,1 % de los tokens redactados (frente al 56,0 % del drafter original), unos 2,65 tokens por pasada del modelo principal.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 97,3 GiB para el modelo en GPU; unos 102 GiB con el drafter IQ2_XXS_ROCMIQ (4,4 GiB adicionales). La tabla Engram (110,6 GB) permanece en SSD.
- GPU recomendada: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. Es el único hardware para el que está diseñada la cuantización.
- No cabe en GPU de consumo discretas (RTX 4090, etc.) por el tamaño de la memoria requerida.
- Es necesario configurar al menos ~100 GiB de memoria de gráficos en BIOS (Windows) o elevar el límite GTT en Linux.
- Almacenamiento: NVMe rápido obligatorio, ya que la tabla Engram se lee bajo demanda desde SSD.
- Despliegue: fork ROCmFPX de llama.cpp (compilación con `-DGGML_VULKAN=ON`), ejecutando `llama-server` con `-ngl 99 -lm dio -lzm on -c 65536 --jinja`. No usar `-lm mmap` en builds anteriores al commit `1901e9d51`.
- Latencia y throughput: no disponibles. El autor indica que los tipos ROCmIQ están pensados para GPU (Vulkan) y que en CPU funcionan, pero lentamente.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF (esta ficha) | Cuantización GGUF ~1,7 bit, MoE con poda de expertos | 64K | MIT | Hugging Face, 51.560 descargas |
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF | Versión nueva del mismo autor, con visión y KL 0,478 | 64K | MIT (según tags) | Hugging Face |
| Modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 | Modelo original sin cuantizar | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es la versión antigua (1017); el autor recomienda usar la 1214, que incluye visión y mejor fidelidad.
- La cuantización a ~1,7 bits degrada notablemente la calidad: perplejidad de 3,43 frente a 2,28 del modelo completo, y solo el 78,4 % de coincidencia en el token top.
- La poda de expertos descarta 64 o 72 de los 384 expertos por capa, lo que puede afectar a dominios poco representados.
- Ninguna de las builds E312 ha sido confirmada todavía en una GPU Strix Halo según el autor.
- Requiere un fork específico de llama.cpp (ROCmFPX); upstream no soporta DeepSeek-V4.1.
- El uso de `-lm mmap` en builds anteriores al commit `1901e9d51` puede provocar un cuelgue del driver de GPU en GPU integradas.
- El modelo está abliterated (sin rechazos); con el pensamiento activado puede planificar extensamente antes de responder a peticiones que el original rechazaría. Requiere presupuestos de tokens mayores y controles de contenido propios.
- Los tipos ROCmIQ son lentos en CPU.
- El repositorio ocupa 875 GB en total, aunque solo se descarga una build (~215 GB).
- Idiomas soportados: no disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF
- Versión nueva (1214): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Papers referenciados en los tags: arxiv:2604.18556, arxiv:2605.00649
