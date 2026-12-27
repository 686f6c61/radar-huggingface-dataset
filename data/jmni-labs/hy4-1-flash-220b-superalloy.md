# JMNI-Labs/Hy4.1-Flash-220B-Superalloy

## Resumen

Hy4.1-Flash-220B-Superalloy es un paquete de despliegue nativo para Apple Metal 4 / MSL 4.1 creado por JMNI-Labs a partir del modelo base `tencent/Hy4.1-flash-INT4`. El modelo subyacente es un transformer híbrido de mezcla de expertos (MoE) con 220.000 millones de parámetros totales y 11.300 millones activos, orientado a tareas de texto e imagen (pipeline `image-text-to-text`).

La aportación del paquete no es un entrenamiento nuevo, sino una reempaquetado (ingot) optimizado para Apple Silicon, en concreto para el chip M5 Ultra con 96 GB o más de memoria unificada. Incluye pesos MoE en INT4 nativo (`g=128`), tronco denso en W8A8 INT8, compresión sin pérdidas BF16-ExpPairHuff, tablas Engram en BF16 transmitidas desde SSD por capas y decodificación especulativa DFly2.1 adaptativa.

Es relevante porque permite ejecutar un modelo de 220B con contexto de hasta 1M tokens en un Mac Studio de 96 GB, con 78,45 GiB de pesos residentes en UMA y 118,02 GiB de tablas Engram en SSD, algo que en un portátil o sobremesa convencional con GPU de consumo no sería viable en esas condiciones. El repositorio ocupa 211 GB y la licencia derivada es Tencent Hy License 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con MLA: 42 capas (30× Sliding-Window Gated-MLA + 12× Compressed Sparse DSA-2048 MLA), 41 capas LatentMoE, 4 capas Engram, ViT SigLIP2 de 27 capas |
| Parámetros totales | 220B (220.000 millones; cifra de caso, no verificada por el recuento del repositorio) |
| Parámetros activos | 11,3B |
| Longitud de contexto | 1M tokens (contexto nativo; 814.272 tokens KV FP8 en vivo sobre 96 GB) |
| Tipos de cuantización | INT4 nativo `g=128` en expertos MoE, INT8 W8A8 por canal en tronco denso y proyecciones SWA, `Q8_0` en `lm_head`, KV cache FP8, compresión sin pérdidas BF16-ExpPairHuff en proyecciones densas BF16 |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license-1.0`) |
| Formato de pesos | Repositorio safetensors; ingot nativo Superalloy para Metal 4 con PSOs MSL 4.1 precompilados y tablas Engram `.ple` en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido denso-MoE con atención latente (MLA). De las 42 capas, 30 utilizan Sliding-Window Gated-MLA y 12 utilizan Compressed Sparse DSA-2048 MLA con un único *gather* `bh32` en FP8 durante la decodificación. Treinta y una capas son LatentMoE con 512 expertos enrutados, 16 seleccionados por token (`k=16`) y SQL `512E/k=16`. Cuatro capas (`1, 11, 21 y 31`) alojan tablas Engram de n-gramas en BF16 que suman 118,02 GiB y se transmiten por capas desde NVMe mediante `MTLSharedEvent`.

El componente multimodal es un ViT SigLIP2 de 27 capas con 4.096 parches y `PATCH_MERGE`. Para acelerar la generación se emplea decodificación especulativa DFly2.1 con profundidad dual adaptativa (`d0/d3/d7`) y verificación MTP con 7 tokens borrador. El paquete Superalloy añade 138 PSOs MSL 4.1 sin JIT, precarga de prefijo, cache de filas Engram de 512 MiB protegida por frecuencia y decodificación agrupada Sub8. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO u otros ajustes posteriores del modelo base.

## Capacidades

- Generación de texto, razonamiento y matemáticas (evaluaciones internas `math` 4/4 y `code` 4/4 en el informe del autor).
- Generación de código con soporte de *tool calling* y protocolo de API (`19/19` pruebas de humo de API y protocolo superadas).
- Comprensión de imágenes a través del ViT SigLIP2 de 27 capas, con imagen de entrada y texto de salida (`image-text-to-text`).
- Manejo de contexto largo de hasta 1M tokens en el caso del autor, con recuperación de agujas verificado en 16/16 pruebas entre 512 y 128K.
- Decodificación especulativa adaptativa DFly2.1 con hasta 7 tokens borrador y verificación por profundidad dual.
- Ejecución concurrente sostenida de hasta 16 peticiones simultáneas (`--max-concurrency 16`).
- Almacenamiento de memoria de n-gramas Engram en disco con *gather* superpuesto a la generación.
- No se indica en la información disponible soporte de audio, vídeo, agentes multi-paso explícitos ni modo de razonamiento visible con etiquetas think.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede mantener conversaciones de turnos múltiples apoyándose en una ventana de hasta 1M tokens, lo que permite arrastrar historial, documentación y base de conocimiento sin resumir y perder detalle.
- Analítica de documentos técnicos en local: procesado de manuales extensos en un Mac Studio sin salida de datos a la nube; la ventana de 1M tokens y la recuperación verificada de 16/16 agujas permiten consultar manuales completos en una sola pasada.
- Generación de código asistida con herramientas: el soporte de *tool calling* y las pruebas de API y protocolo permiten integrarlo en un servicio local tipo endpoint HTTP (`127.0.0.1:8000`) para autocompletado y llamadas a funciones en el editor.
- Revisión de capturas o diagramas con instrucciones: la entrada multimodal con SigLIP2 permite describir, resumir o extraer información de imágenes y capturas de pantalla en flujos de accesibilidad o análisis de documentación visual.
- Razonamiento matemático y verificación de hojas de cálculo: las evaluaciones `math 4/4` y `needle-checksum 4/4` indican capacidad para tareas de cálculo estructurado y comprobación de integridad de referencias en documentos.
- Servicio multiusuario en una estación de trabajo: con `C=16` sostenido y 272,7 tok/s agregados, el modelo puede servir a un pequeño equipo de desarrollo desde un único equipo Apple Silicon sin infraestructura cloud.
- Prototipado e investigación con memoria Engram persistente: la separación entre pesos residentes en UMA (78,45 GiB) y tablas Engram en SSD (118,02 GiB) permite experimentar con modelos de 220B en equipos con 96 GB de memoria unificada.

## Benchmarks y rendimiento

Los datos son internos del autor, medidos en un Mac Studio M5 Ultra con GPU de 80 núcleos, `--memory-limit 87G` y 0,00 MB de crecimiento de swap.

### Prefill en frío y decodificación en contexto largo

| Contexto | Tasa de prefill en frío | TTFT | Decodificación en contexto largo (`C=1`, DFly2.1) |
|---|---:|---:|---:|
| 4K | 4.144 tok/s | 0,99 s (prefijo caliente 105,6 ms) | — |
| 8K | 4.352 tok/s | 1,89 s | 81,8 tok/s |
| 16K | 4.587 tok/s | 3,58 s | — |
| 32K | 4.578 tok/s | 7,16 s | 63,5 tok/s |
| 64K | 4.374 tok/s | 14,95 s | 62,2 tok/s |
| 128K | 4.086 tok/s | 32,10 s | 57,0 tok/s |

### Decodificación y concurrencia sostenida

| Régimen | Rendimiento agregado | Por petición | Notas |
|---|---:|---:|---|
| `C=1` sin especulación (`--mtp-draft-tokens 0`) | 60,3–60,7 tok/s | 60,7 tok/s | 16,5 ms de ITL |
| `C=1` DFly2.1 adaptativo (`d0/d3/d7`) | 82,1 rápido / 67,1 estándar | 98,4 tok/s pico (`K=7`) | Secuencias: 83,9 / 62,3 / 91,3 / 91,0 |
| `C=2` sostenido | 73,8 tok/s | 36,9 tok/s | Multistream estándar |
| `C=4` sostenido | 141,9 tok/s | 35,5 tok/s | Multistream estándar |
| `C=8` sostenido | 204,6 tok/s | 25,6 tok/s | Multistream estándar |
| `C=16` sostenido | 272,7 tok/s | 17,1 tok/s | `max_active=16` |

### Calidad y multimodal

| Prueba | Resultado |
|---|---:|
| Pruebas de humo de API y protocolo | 19/19 |
| Agujas en prefill en frío 512 → 128K | 16/16 |
| Evaluaciones de razonamiento (`needle-checksum`, `math`, `code`) | 12/12 (4/4 en cada una) |
| Visión con SigLIP2 27L ViT (hasta 4.096 parches) | Verificada en imagen en vivo |
| Higiene de memoria (export, arranque, prefill 128K, C16) | 0,00 MB de swap |

No hay tablas comparativas frente a modelos similares en la información disponible; los resultados comparan el paquete Superalloy consigo mismo en distintos modos de ejecución.

## Requisitos de hardware

- Memoria unificada: 96 GB o más en Apple Silicon (M5 Ultra). En el Mac Studio de 96 GB debe elevarse el límite de memoria conectada de la GPU a 88 GiB con `sudo sysctl iogpu.wired_limit_mb=90112`, dejando 8 GiB para el sistema operativo.
- Reparto de memoria: 78,45 GiB de pesos residentes en UMA y 118,02 GiB de tablas Engram en SSD, accedidas por *gather* superpuesto.
- GPU recomendadas: exclusivamente Apple Silicon con Metal 4 y MSL 4.1 (chip M5 Ultra con NVIDIA NAX, macOS 27.x, plataforma Apple10). No se indican opciones para GPU NVIDIA ni AMD en la información disponible.
- Cabe en GPU de consumo: no en el sentido habitual; solo en Apple Silicon con al menos 96 GB de memoria unificada. No hay datos para RTX 4090, A100 ni H100 en el paquete.
- Despliegue: el único runtime documentado es Superalloy (`superalloy run`), con `ulimit -n 8192`, `--memory-limit 87G`, `--kv-cache-limit memory`, `--max-concurrency 16`, `--embedding-table-cache-size 512M`, `--embedding-table-workers 32`, `--mtp-draft-tokens 7` y `--mtp-adaptive-verification`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 0,99 s de TTFT en 4K, 32,10 s en 128K; 60,7 tok/s sin especulación y 98,4 tok/s de pico con DFly2.1; ITL de 16,5 ms en `C=1`.
- Arranque: 10–11 s para los 138 PSOs precompilados sin JIT; 0,00 MB de crecimiento de swap en las pruebas declaradas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-Flash-220B-Superalloy (este) | 220B totales / 11,3B activos | 1M | Tencent Hy License 1.0 | Ingot para Metal 4 de Apple Silicon vía Superalloy |
| `tencent/Hy4.1-flash-INT4` | 220B totales / 11,3B activos (base) | 1M | Tencent Hy License 1.0 | Pesos INT4 en Hugging Face, sin empaquetado Metal |
| Otros modelos de la misma categoría (MoE 200B+ con visión y contexto 1M) | No disponible | No disponible | No disponible | No disponible |

| Aspecto | Este paquete | Modelo base `tencent/Hy4.1-flash-INT4` |
|---|---|---|
| Arquitectura | Idéntica, híbrida MLA + MoE + Engram + SigLIP2 | Idéntica |
| Formato de pesos | Ingot Superalloy con PSOs MSL 4.1 y BF16-ExpPairHuff | Safetensors INT4 |
| Aceleración | DFly2.1 adaptativa, NAX Apple10, W8A8 INT8 | No informada en la ficha |
| Rendimiento publicado | Tablas de prefill, decodificación y concurrencia en M5 Ultra | No disponible en esta ficha |
| Hardware objetivo | Apple Silicon M5 Ultra 96 GB+ | No restringido en la ficha |

## Limitaciones y advertencias

- Dependencia de plataforma: solo se documenta ejecución en Apple Silicon M5 Ultra con macOS 27.x y Metal 4; no hay soporte declarado para CUDA ni para GPUs de consumo de NVIDIA.
- El requisito de memoria unificada baja el umbral real a 96 GB como mínimo en la práctica, dejando un margen de 8 GiB para el sistema operativo y obligando a ajustar `iogpu.wired_limit_mb`.
- La memoria Engram de 118,02 GiB reside en SSD: el rendimiento depende de la latencia sostenida y de la aleatoriedad de lectura NVMe, con una cache de filas de 512 MiB. Conviene validar throughput en discos externos lentos.
- El modelo base tiene licencia Tencent Hy License 1.0: es una licencia `other` con condiciones que deben revisarse antes de uso comercial. La ficha no detalla los términos concretos.
- El recuento de parámetros y el tamaño del repositorio no están verificados por el autor y el paquete no debe tomarse como métrica directa de calidad del modelo.
- No se dispone de datos sobre idiomas soportados más allá del inglés implícito en las etiquetas, ni sobre sesgos, ni sobre tasas de alucinación medidas con benchmarks estándar como MMLU o HumanEval.
- Los benchmarks son internos del autor y se refieren a cargas concretas (agujas, math, code), no a evaluaciones públicas independientes.
- El repositorio no registra descargas ni *likes* en la fecha de consulta, y no hay evidencia de revisión por terceros del ingot ni de las firmas de publicación declaradas (`publisher.json`).
- Las pruebas de imagen se limitan a "comprensión de imagen en vivo" con `PATCH_MERGE` hasta 4.096 parches; no hay métricas cuantitativas de calidad multimodal.

## Enlaces

- [Hugging Face — JMNI-Labs/Hy4.1-Flash-220B-Superalloy](https://huggingface.co/JMNI-Labs/Hy4.1-Flash-220B-Superalloy)
- [Modelo base — tencent/Hy4.1-flash-INT4](https://huggingface.co/tencent/Hy4.1-flash-INT4)
- [Repositorio de Superalloy](https://github.com/nero-/superalloy)
- Licencia: `LICENSE.md` dentro del repositorio de Hugging Face
