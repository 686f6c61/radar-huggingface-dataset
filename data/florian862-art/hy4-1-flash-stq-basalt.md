# florian862-art/Hy4.1-flash-STQ-Basalt

## Resumen

Hy4.1-flash-STQ-Basalt es una cuantización de tercera generación (STQ, esquema `PAIR1` v8 con codificación trellis) del modelo multimodal `tencent/Hy4.1-flash`, publicada por el usuario `florian862-art`. El modelo base es un transformer de mezcla de expertos (MoE) con 41 capas MoE y 20.992 expertos enrutados, capacidad de visión (`SigLIP2`) y un borrador especulativo `DFly2.1` integrado. La cuantización se realizó directamente desde los pesos BF16 oficiales de Tencent, sin pasar por GGUF ni repacks de terceros.

El paquete se distribuye en un único fichero `.basalt` para el motor Basalt (repo `jesdga95/basalt`), con tres niveles de bitrate: 4.000, 3.500 y 3.000 bpw. Incluye el tronco denso en Q8_0/BF16, el codificador de visión SigLIP2, el borrador especulativo DFly2.1 y un módulo Engram de 59,01 GiB en formato `F8_E4M3_RAW` que puede cargarse desde NVMe sin consumir RAM (`--ple-io direct`).

Su relevancia radica en que reduce el uso de memoria activa hasta unos 60,9-78,2 GiB manteniendo una fidelidad BF16 medida (KLD de 0,196 a 0,290) que, según el autor, supera a NVFP4 en los niveles de 4.000 y 3.500 bpw. Esto permite ejecutar un MoE multimodal de gran tamaño en estaciones de trabajo con 64-96 GB de RAM o VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (41 capas MoE, 20.992 expertos enrutados) + torre de visión SigLIP2 + borrador especulativo DFly2.1 + módulo Engram |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | STQ `PAIR1` v8 en tres niveles: 4.000 bpw, 3.500 bpw y 3.000 bpw; tronco denso Q8_0/BF16; Engram F8_E4M3_RAW |
| Idiomas soportados | inglés, chino, alemán, multilingüe |
| Licencia | Tencent Hy License v1.0 (`tencent-hy-license`, etiqueta `other`) |
| Formato de pesos | `.basalt` (empaquetado propio del motor Basalt) |
| Tamaño del repositorio | 421,7 GB |
| Memoria activa (RAM+VRAM) | 78,2 GiB (4.000 bpw), 69,5 GiB (3.500 bpw), 60,9 GiB (3.000 bpw) |
| Engram | 59,01 GiB en NVMe, 0 GiB de RAM con `--ple-io direct` |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un transformer de mezcla de expertos con 41 capas MoE y 20.992 expertos enrutados, complementado con un codificador de visión SigLIP2 para tareas image-text-to-text. Sobre esa base, el paquete añade un borrador especulativo DFly2.1 (decodificación especulativa) y un módulo Engram de 59,01 GiB que se carga desde disco sin ocupar RAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación del paquete está en el esquema de cuantización STQ `PAIR1` v8: codificación trellis estructurada sobre baldosas de pesos rotadas con Hadamard, asignación adaptativa de bits por experto (más precisión en expertos de alto impacto y menos en los fríos) y compensación de error sensible a las activaciones. La calibración se realiza con matrices Hessian directamente sobre los pesos BF16 oficiales del checkpoint `e08355106a4203e212bc512c809912a28d2509ff`. El autor reporta métricas de fidelidad frente a BF16: 0,19599 KLD y 87,36 % de Top-1 a 4.000 bpw; 0,22329 KLD y 86,32 % a 3.500 bpw; 0,28973 KLD y 83,79 % a 3.000 bpw (93,65 % en predicciones con `base_nll ≤ 1,0`).

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text.
- Comprensión de imágenes mediante el codificador SigLIP2 (`--vision dynamic`).
- Decodificación especulativa con el borrador DFly2.1 para reducir la latencia de generación.
- Soporte multilingüe: inglés, chino, alemán y otros idiomas.
- Despliegue en el motor Basalt con soporte nativo del runtime STQ `PAIR1` v8 para `hy4flash`.
- Carga del módulo Engram desde NVMe sin consumo de RAM.
- Ejecución en modo multi-GPU con `--gpu-mode peer` y prefill paralelo `StqPeerPrefill`.
- No se documenta en la información disponible soporte explícito de tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar conversaciones con imágenes adjuntas (capturas, fotos de producto, documentos escaneados) gracias a la torre SigLIP2, y la decodificación especulativa DFly2.1 reduce la latencia percibida en respuestas interactivas.
- Análisis documental con imágenes: extracción y resumen de información de documentos escaneados o diagramas en inglés, chino o alemán, aprovechando el pipeline image-text-to-text y el soporte multilingüe.
- Asistentes de escritorio locales para estaciones de trabajo: con 60,9-78,2 GiB de memoria activa y el Engram descargado a NVMe, el modelo cabe en equipos con 64-96 GB de RAM o en una sola GPU de 96 GB, lo que permite despliegue local sin depender de la nube.
- Investigación sobre cuantización: los tres niveles de bpw con métricas KLD y Top-1 publicadas permiten estudiar la relación entre bitrate, fidelidad BF16 y memoria activa en modelos MoE multimodales.
- Evaluación comparativa de decodificación especulativa: el borrador DFly2.1 integrado permite medir ganancias de throughput en el motor Basalt frente a decodificación autoregresiva estándar.
- Prototipado de pipelines multilingües: el soporte de inglés, chino y alemán con capacidad visual facilita prototipos de moderación de contenido, descripción automática de imágenes o generación de alt-text en varios idiomas.
- Despliegue en clústeres multigpu: el modo `--gpu-mode peer` y `StqPeerPrefill` permiten repartir el modelo entre varias GPU para servir cargas de trabajo con prefill largo.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización frente a BF16 reportadas por el autor:

| Nivel | Memoria activa | BF16 KLD | Top-1 |
|---|---|---|---|
| 4.000 bpw | ~78,2 GiB | 0,19599 | 87,36 % |
| 3.500 bpw | ~69,5 GiB | 0,22329 | 86,32 % |
| 3.000 bpw | ~60,9 GiB | 0,28973 | 83,79 % (93,65 % con `base_nll ≤ 1,0`) |
| NVFP4 (referencia) | ~7-8 GiB más que 4.000 bpw | 0,22734 | 85,97 % |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria activa RAM+VRAM estimada: 78,2 GiB (4.000 bpw), 69,5 GiB (3.500 bpw) y 60,9 GiB (3.000 bpw), más 59,01 GiB de Engram en NVMe con 0 GiB de RAM si se usa `--ple-io direct`.
- Encaje en GPU consumer: no cabe en GPU consumer (24 GB); el nivel de 3.000 bpw requiere del orden de 64-96 GB de RAM o VRAM.
- GPU recomendadas: una GPU de 96 GB (el autor indica ~35 GiB de margen en una tarjeta de 96 GB para el nivel de 3.000 bpw), o configuraciones multi-GPU con `--gpu-mode peer`.
- Hosts de CPU: estaciones de trabajo con 96 GB de RAM, usando kernels AVX2 de decodificación ancha incluidos en Basalt.
- Opciones de despliegue: motor Basalt (`jesdga95/basalt`, rama `main` upstream); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible (solo se indica de forma cualitativa el uso de decodificación especulativa DFly2.1 para acelerar la decodificación).

## Comparativa con modelos similares

| Modelo | Formato | Memoria activa | KLD BF16 | Top-1 | Licencia |
|---|---|---|---|---|---|
| Hy4.1-flash-STQ 4.000 bpw | `.basalt` STQ | ~78,2 GiB | 0,19599 | 87,36 % | Tencent Hy v1.0 |
| Hy4.1-flash-STQ 3.500 bpw | `.basalt` STQ | ~69,5 GiB | 0,22329 | 86,32 % | Tencent Hy v1.0 |
| Hy4.1-flash-STQ 3.000 bpw | `.basalt` STQ | ~60,9 GiB | 0,28973 | 83,79 % | Tencent Hy v1.0 |
| Hy4.1-flash NVFP4 | NVFP4 | ~7-8 GiB más que 4.000 bpw | 0,22734 | 85,97 % | Tencent Hy v1.0 |
| Hy4.1-flash Q6_K/Q5_K | GGUF-like | ~32 GiB más que 4.000 bpw | no disponible | no disponible | Tencent Hy v1.0 |

La comparativa se limita a variantes de cuantización del mismo modelo base; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia `tencent-hy-license` (Tencent Hy v1.0): es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinación: al tratarse de una cuantización del modelo base, hereda los riesgos de alucinación y sesgos de `tencent/Hy4.1-flash`; la pérdida de fidelidad frente a BF16 (KLD de 0,196 a 0,290) puede agravar errores en tareas sensibles.
- El nivel de 3.000 bpw presenta la mayor degradación de calidad (83,79 % Top-1 frente al 87,36 % de 4.000 bpw); conviene reservarlo para escenarios donde la memoria sea la restricción principal.
- Idiomas soportados documentados: inglés, chino, alemán y multilingüe; el rendimiento en castellano no se ha medido en la información disponible.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en ventanas largas.
- Dependencia de un runtime específico: los pesos solo son utilizables con el motor Basalt; no hay conversión publicada a GGUF u otros formatos.
- El Engram de 59,01 GiB requiere almacenamiento NVMe rápido y una ruta de lectura directa (`--ple-io direct`); sin ella, ocuparía RAM adicional.
- Los benchmarks publicados son métricas de fidelidad de cuantización (KLD, Top-1 frente a BF16), no resultados de tareas estándar; no permiten comparar directamente con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de integración MoE STQ: https://github.com/jesdga95/basalt/pull/1793
- PR de integración MoE STQ (2): https://github.com/jesdga95/basalt/pull/1887
- PR Hy4/Hy4.1: https://github.com/jesdga95/basalt/pull/2593
- PR kernels densos STQ: https://github.com/jesdga95/basalt/pull/3637
- PR multi-GPU peer mode: https://github.com/jesdga95/basalt/pull/2215
- PR kernels AVX2 y routing de VRAM: https://github.com/jesdga95/basalt/pull/2422
- Perfil del autor: https://huggingface.co/florian862-art
- Contribuciones del autor a Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Ko-fi del autor: https://ko-fi.com/florian862art
