# florian862-art/Hy4-flash-STQ-Basalt

## Resumen

Hy4-flash-STQ-Basalt (etiqueta `PAIR1` v8) es un paquete cuantizado del modelo multimodal tencent/Hy4-flash, publicado por el usuario florian862-art para el motor de inferencia Basalt. No es un modelo nuevo: es una cuantización STQ (Trellis) a 4.000 bits por peso (bpw) de todos los expertos enrutados de la arquitectura MoE del modelo original, pensada para ejecutarse en estaciones de trabajo con GPU NVIDIA y memoria de sistema moderada.

El paquete combina expertos cuantizados a 4.000 bpw, un tronco denso en Q8_0/BF16, el codificador visual SigLIP2 y un borrador especulativo DFly2, e incorpora un componente Engram de 59,01 GiB en formato F8_E4M3_RAW que se transmite desde NVMe sin ocupar RAM adicional. El objetivo es reducir el peso activo a unos 79,58 GiB (frente a 87,8 GiB del paquete NVFP4 de referencia) manteniendo la calidad cercana al BF16 original.

Es relevante para desarrolladores que quieran ejecutar localmente un modelo imagen-texto MoE de gran tamaño en hardware de 96-128 GB de RAM más una GPU de 16 GB o superior, con soporte nativo en la rama principal de Basalt y métricas de pérdida de calidad auditadas frente a otras cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal imagen-texto, con 41 expertos enrutados por capa (segun la model card); codificador visual SigLIP2; borrador especulativo DFly2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ Trellis `PAIR1` v8 a 4.000 bpw en expertos enrutados; tronco denso en Q8_0/BF16; Engram en F8_E4M3_RAW (lossless) |
| Idiomas soportados | en, zh, de, multilingual |
| Licencia | tencent-hy-license (licencia "other", Tencent Hy v1.0) |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt) |
| Tamano del repo | 297,6 GB |
| Tamano del paquete `.basalt` | 138,59 GiB en disco (incluye Engram de 59,01 GiB en NVMe) |
| Huella activa RAM+VRAM | 79,6 GiB (69,55 GiB expertos + 10,03 GiB tronco denso/vision/DFly2) |
| Libreria | basalt |
| Modelo base | tencent/Hy4-flash |

## Arquitectura y entrenamiento

La model card describe un modelo base de arquitectura MoE con 41 expertos enrutados por capa, acompañado de un codificador visual SigLIP2 y de un borrador especulativo DFly2 para decodificación especulativa. Esta ficha cubre específicamente la cuantización: los expertos enrutados se cuantizan directamente desde los pesos BF16 oficiales de tencent/Hy4-flash mediante un pipeline de calibración hessiana multidominio con compensación de error de activación de extremo a extremo, mientras que el tronco denso se mantiene en Q8_0/BF16. El componente Engram se almacena en formato F8_E4M3_RAW sin pérdida y se transfiere desde NVMe mediante la opción `--ple-io direct`.

No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). La model card indica que la cuantización se apoya en el motor STQ-Trellis integrado en la rama principal de Basalt, con kernels de decodificación optimizados para CUDA y AVX2, y que el paquete `v2` sustituye al `v1` archivado en la etiqueta Git `v1`.

## Capacidades

- Generación de texto e imagen-texto (pipeline `image-text-to-text`): el modelo acepta entradas de imagen y texto y genera texto.
- Razonamiento y generación de código y matemáticas: no se detallan capacidades específicas en la información disponible; se heredan las del modelo base tencent/Hy4-flash.
- Soporte multilingüe: inglés, chino, alemán y cobertura multilingüe general.
- Decodificación especulativa mediante el borrador DFly2 incluido en el paquete.
- Memoria extendida mediante el componente Engram (59,01 GiB en NVMe, transmisión directa con `--ple-io direct`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo imagen-texto MoE en una estación de trabajo con 96-128 GB de RAM y una GPU de 16 GB o 32 GB: el paquete reduce la huella activa a 79,6 GiB y evita el desbordamiento a disco, permitiendo ejecutar el modelo completo sin clúster.
- Despliegue en dos GPU de 16 GB con `--gpu-mode split` o multi-GPU con `--gpu-mode peer`: el paquete está optimizado para repartir la carga entre GPU y memoria de sistema.
- Análisis de documentos con imágenes (capturas, escaneos, diagramas): el pipeline imagen-texto con codificador SigLIP2 permite extraer y describir contenido visual, aunque la longitud de contexto no está documentada y debe validarse antes de uso en producción.
- Evaluación comparativa de cuantizaciones: las métricas KLD y Top-1 frente a BF16 publicadas en la model card lo convierten en una referencia para medir el impacto de distintos esquemas de cuantización sobre un mismo modelo base.
- Investigación sobre cuantización STQ/Trellis: el paquete documenta el pipeline de calibración hessiana y las contribuciones al motor Basalt, sirviendo como caso de estudio reproducible.
- Uso en entornos sin conexión con almacenamiento NVMe rápido: el Engram se transmite directamente desde disco, por lo que el rendimiento depende de la velocidad de lectura NVMe y puede ser adecuado para procesamiento por lotes.
- Generación asistida multilingüe (inglés, chino, alemán): útil para prototipos de procesamiento de contenido en esos idiomas, sujeto a revisión de la licencia.

## Benchmarks y rendimiento

Los datos de la model card son métricas de fidelidad de la cuantización frente a BF16 y de rendimiento del motor, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Paquete | Activo RAM+VRAM | Disco | BF16 KLD-100 (med / p99) | BF16 Top-1 | Multi-Domain KLD (Top-1) | Prefill pp8k / pp16k | Decode conv / struct / prose (DFly2) |
|---|---|---|---|---|---|---|---|
| Hy4-Flash-STQ-4.000bpw-v2 (`PAIR1` v8) | 79,6 GiB | 138,59 GiB | 0,1601 (0,0220 / 2,559) | 87,82% | 0,0135 (97,05%) | 1.441 / 1.801 t/s | 52,0 / 95,9 / 51,9 t/s |
| Hy4-Flash-STQ-4.000bpw-FullLDLQ (v1) | 79,6 GiB | 138,59 GiB | 0,1741 (0,0241 / 2,870) | 87,05% | 0,0155 (96,85%) | 1.266 / — t/s | 58,4 / 102,5 / 61,9 t/s |
| jesdga/Hy4-flash-Basalt (NVFP4) | 87,8 GiB | 147,8 GiB | 0,2090 | 86,14% | — | — | — |
| Hy4-flash-Hybrid-25L-Q5_K-16L-Q4_K-Q5_K | 100,7 GiB | 159,7 GiB | 0,1444 | 88,86% | — | — | — |

Según la model card, frente al paquete NVFP4 de referencia el KLD es un 24,2% menor (0,16082 frente a 0,21209, diferencia de -0,05127 ± 0,00605 con IC del 95% [-0,06284, -0,03928]), con +1,56 ± 0,25 puntos porcentuales de Top-1 (87,82% frente a 86,26%, +399 coincidencias). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM activa estimada: 79,6 GiB en total (69,55 GiB de expertos + 10,03 GiB de tronco denso, visión y DFly2), más 59,01 GiB de Engram transmitidos desde NVMe sin ocupar RAM.
- Configuración recomendada según la model card: 96-128 GB de RAM de sistema con 16 GB o 32 GB+ de GPU, en GPU única o en «2× 16 GB» con `--gpu-mode split`.
- Cabe en GPU de consumo: sí, con una RTX 4090 u otra GPU de 24 GB solo como parte de una configuración con suficiente RAM de sistema; no cabe íntegramente en una única GPU de consumo, ya que el peso activo supera los 79 GiB.
- Opciones de despliegue: motor Basalt (rama principal de jesdga95/basalt), con soporte nativo `hy4flash` STQ `PAIR1` v8; opciones `--ple-io direct` para la transmisión del Engram desde NVMe y `--gpu-mode peer` o `--gpu-mode split` para multi-GPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput (medidos en el entorno del autor): prefill de 1.441 t/s (pp8k) y 1.801 t/s (pp16k); decodificación con DFly2 de 52,0 t/s (conversación), 95,9 t/s (estructurado) y 51,9 t/s (prosa). El rendimiento del Engram depende de la lectura NVMe.
- Requiere almacenamiento libre de al menos 138,59 GiB en NVMe para el paquete `.basalt` (el repositorio ocupa 297,6 GB).

## Comparativa con modelos similares

| Modelo / paquete | Activo RAM+VRAM | Disco | BF16 Top-1 | KLD BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4-flash-STQ-Basalt v2 (4.000 bpw) | 79,6 GiB | 138,59 GiB | 87,82% | 0,1601 | tencent-hy-license | Hugging Face, formato `.basalt` |
| Hy4-flash-STQ-Basalt v1 (FullLDLQ) | 79,6 GiB | 138,59 GiB | 87,05% | 0,1741 | tencent-hy-license | Archivado en etiqueta `v1` |
| jesdga/Hy4-flash-Basalt (NVFP4) | 87,8 GiB | 147,8 GiB | 86,14% | 0,2090 | no disponible | Hugging Face, formato `.basalt` |
| Hy4-flash-Hybrid Q5_K/Q4_K | 100,7 GiB | 159,7 GiB | 88,86% | 0,1444 | no disponible | Referencia de la model card |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base tencent/Hy4-flash, por lo que la comparación se centra en calidad-frente-a-tamaño y no en capacidades distintas. No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos, la tasa de alucinación y las limitaciones literarias del modelo base tencent/Hy4-flash, que no se detallan en la información disponible.
- La cuantización introduce pérdida de calidad medible (KLD 0,1601 y Top-1 87,82% frente a BF16); la pérdida p99 de KLD es 2,559, lo que indica colas de error apreciables.
- La licencia tencent-hy-license (Tencent Hy v1.0) es «other»: antes de uso comercial o de redistribución debe revisarse el texto completo enlazado en el repositorio; no se resume en la información disponible.
- El paquete solo funciona con el motor Basalt; no hay artefactos GGUF ni safetensors documentados, lo que limita su portabilidad a otras herramientas.
- La longitud de contexto no está documentada; el uso en tareas de contexto largo requiere validación empírica.
- El rendimiento depende críticamente de la velocidad NVMe para el Engram y de disponer de 96-128 GB de RAM en el sistema; no debe asumirse que funcione en equipos con menos memoria.
- El repositorio ocupa 297,6 GB, muy por encima del tamaño del paquete activo; debe planificarse el almacenamiento.
- Idiomas documentados: inglés, chino y alemán; el soporte para castellano no está explícitamente confirmado en la información disponible.
- El soporte de agentes, tool calling y modo razonamiento no está documentado para este paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/blob/main/LICENSE
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Paquete NVFP4 de referencia: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Versión v1 archivada: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/tree/v1
- Línea Hy4.1-flash (DFly2.1): https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Pull requests del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Integración STQ en Basalt: https://github.com/jesdga95/basalt/pull/1793
- Layout de expertos v8: https://github.com/jesdga95/basalt/pull/1887
- Soporte Hy4 en Basalt: https://github.com/jesdga95/basalt/pull/2593
- Modo multi-GPU peer: https://github.com/jesdga95/basalt/pull/2215
- Kernels AVX2 y enrutamiento VRAM: https://github.com/jesdga95/basalt/pull/2422
- Auditoría emparejada NVFP4 frente a STQ: https://github.com/jesdga95/basalt/pull/2593#issuecomment-8077102822
- Apoyo al autor (Ko-fi): https://ko-fi.com/florian862art
