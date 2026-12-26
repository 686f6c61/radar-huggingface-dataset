# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental

## Resumen

Este repositorio contiene un pack experimental cuantizado en formato Basalt del modelo multimodal DeepSeek-V4.1-Flash-1214 (base de `deepseek-ai`), elaborado por el usuario `florian862-art`. Está diseñado específicamente para caber en una única NVIDIA DGX Spark con 128 GB de memoria unificada (UMA), reduciendo el consumo activo a 109,4 GiB (107,04 GiB sin decodificador especulativo) frente a los 122,1 GiB de la variante de producción `STQ-1.750bpw-v2`.

El pack aplica cuantización híbrida ponderada por expertos (STQ, *Pair1*/trellis) con una tasa media de 1,55 bits por peso (bpw), bajando hasta 1,125 bpw en expertos considerados de baja prioridad (idiomas CJK, español, francés, ruso y trivia enciclopédica rara), mientras preserva a mayor precisión el código, las matemáticas, el razonamiento y las llamadas a herramientas. Es un artefacto en estado beta/experimental, orientado a probadores con el hardware mencionado, y requiere compilar Basalt desde `main`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con backbone denso nativo MXFP8/BF16; 40 capas × 384 expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 1,550 bpw (rango 1,125–2,625 bpw por experto); backbone MXFP8/BF16; drafter Q8_0; proyector de visión BF16; tabla Engram Q6_K |
| Idiomas soportados | Inglés y chino (oficiales, según el campo `language`); la model card menciona además alemán, japonés, coreano, español, francés y ruso |
| Licencia | MIT |
| Formato de pesos | Contenedor `.basalt` v2 (librería Basalt); 286,5 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214 de `deepseek-ai`, un MoE multimodal con pipeline de imagen-texto a texto y 40 capas × 384 expertos. Sobre el backbone nativo (atención, expertos compartidos, embeddings y `lm_head`, conservados en MXFP8/BF16 con 8,32 GiB de RAM activa) se aplica una cuantización STQ de 1,550 bpw con asignación de bitrate por experto. Los 128 expertos con mayor impacto se mantienen en precisiones altas (hasta 2,625 bpw) y los expertos dominantes en lenguas no prioritarias se comprimen hasta 1,125 bpw. Los pesos cuantizados se empaquetan con codificación trellis/Pair1.

El pack incluye además un decodificador especulativo DSpark en Q8_0 de 2,40 GiB (opcional, desactivable con `--spec 0` para bajar el consumo a 107,04 GiB), un proyector de visión BF16 de 0,91 GiB que se carga dinámicamente solo al codificar imágenes y una tabla Engram Q6_K de 768 millones de filas (150,21 GiB en disco) que se transmite directamente desde SSD NVMe mediante `--ple-io direct`, sin ocupar RAM. No hay información en la model card sobre dataset de entrenamiento, tokens, RLHF/DPO o innovaciones de atención.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Generación de código y razonamiento matemático y lógico.
- Llamada a herramientas y *function calling* de múltiples pasos (orientado a agentes).
- Salida estructurada y JSON.
- Procesamiento de imágenes (pipeline `image-text-to-text` mediante proyector mmproj dinámico).
- Capacidades multilingües: inglés y chino oficiales; también alemán, japonés, coreano, español, francés y ruso, aunque estos últimos cuentan con expertos más comprimidos en este pack.
- Decodificación especulativa integrada (DSpark, opcional).
- No se menciona soporte de audio ni etiquetas think.

## Casos de uso

- **Ejecución local en DGX Spark**: despliegue de un modelo multimodal de gran escala en un único equipo con 128 GB de memoria unificada, usando el pack de 109,4 GiB de RAM activa y la tabla Engram transmisida desde NVMe.
- **Asistente de código**: preservación de alta precisión en expertos de programación, apto para autocompletado y refactorización en el propio equipo sin depender de la nube.
- **Agentes multi-paso**: las pruebas del autor validan llamadas a herramientas multi-turno y salida JSON, lo que permite integrar el modelo en flujos agénticos.
- **Análisis de imágenes con texto**: aprovechando el pipeline `image-text-to-text`, con el proyector de visión cargado dinámicamente solo al codificar una imagen.
- **Evaluación y validación de cuantizaciones**: útil para investigadores que quieran medir KLD y degradación de calidad entre niveles bpw sobre un modelo base concreto.
- **Procesamiento de documentos y trivia**: aunque con mayor degradación en conocimiento enciclopédico raro, el pack mantiene coherencia y fluidez según la model card.

## Benchmarks y rendimiento

El autor publica comparativas de KLD (divergencia de Kullback-Leibler) frente a la variante `STQ-1.750bpw-v2` de 122,1 GiB, medida con el mismo scorer y conjuntos de tokens.

| Sector de evaluacion | STQ-1.750bpw-v2 (122,1 GiB) | STQ-1.550bpw-Core (109,4 GiB) | Delta |
|---|---:|---:|---:|
| Núcleo prioritario (84 conversaciones multidominio) | 0,0647 (93,41 % Top-1) | 0,0742 (92,95 % Top-1) | 1,15× KLD (−0,47 pp) |
| Panel multidominio completo (96 conversaciones, 6 dominios) | 0,0735 (93,11 % Top-1) | 0,0923 (92,35 % Top-1) | 1,25× KLD |
| WikiText-2 KLD-100 (89 fragmentos no CJK) | 0,1861 (85,99 % Top-1) | 0,2901 (81,67 %) | no disponible |

El autor indica que el pack de 1,550 bpw obtiene un KLD 1,94 veces menor que un pack EXL3 de 1,55 bpw del mismo tamaño (0,1789 / 89,79 % Top-1), ganando en 6 de 6 dominios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- **Memoria**: 109,44 GiB de RAM/UMA activos con DSpark; 107,04 GiB con `--spec 0`.
- **Hardware objetivo**: una única NVIDIA DGX Spark (GB10, 128 GB UMA, ~121,7 GiB visibles en Linux). El autor recomienda una máquina con 128 GiB de RAM y GPU dedicada de 16–32 GB para la variante de producción `STQ-1.750bpw-v2`.
- **Almacenamiento**: 266,828 GiB en disco para el contenedor `.basalt` v2 completo; el tamaño del repo en Hugging Face es de 286,5 GB. La tabla Engram (150,21 GiB) se transmite desde SSD NVMe, por lo que se recomendable un SSD rápido con al menos ese espacio libre.
- **GPU**: no se especifican A100, H100 ni RTX 4090 como compatibles; el pack está orientado exclusivamente a DGX Spark según la model card.
- **Despliegue**: requiere una build de Basalt desde `main` (o la siguiente release oficial; el soporte de Pair1 sub-24 está en el PR #4270). Binarios más antiguos no pueden cargarlo.
- **Latencia y throughput**: no disponible.
- **Visión**: el proyector ocupa 0 GiB en reposo y 0,91 GiB en disco; se activa con `--vision dynamic`.

## Comparativa con modelos similares

| Modelo | Tamaño activo | Formato | Licencia | Observaciones |
|---|---|---:|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-Basalt (1.750 bpw v2) | 122,1 GiB | Basalt | MIT (según la model card) | Variante de producción; KLD 0,0735 en el panel multidominio |
| DeepSeek-V4.1-Flash-1214 pack EXL3 1,55 bpw | 109,4 GiB | ExLlamaV3 | no disponible | KLD 0,1789 / 89,79 % Top-1 según el autor |
| DeepSeek-V4.1-Flash-1214-STQ-Experimental (este) | 109,4 GiB | Basalt | MIT | KLD 0,0923 / 92,35 % Top-1 |

## Limitaciones y advertencias

- **Estado experimental/beta**: el autor recomienda usar la variante de producción si se dispone de 128 GiB de RAM más una GPU discreta de 16–32 GB; puede haber una revisión `v2` antes de una release estable.
- **Dependencia de build**: sin una compilación actual de Basalt desde `main`, el pack no carga.
- **Degradación controlada**: los expertos de CJK, español, francés, ruso y trivia enciclopédica rara están notablemente más comprimidos; el KLD es mayor que en la variante 1.750 bpw, especialmente en WikiText-2 no CJK (0,2901 frente a 0,1861).
- **Riesgo de alucinación**: mayor en conocimiento enciclopédico raro y lenguas no prioritarias, según la propia descripción de las concesiones del pack.
- **Licencia**: MIT, sin restricciones conocidas de uso comercial derivadas del pack; no se detalla la licencia del modelo base en la información proporcionada.
- **Idiomas oficiales**: solo inglés y chino figuran en el campo `language`; los demás idiomas mencionados se ofrecen con calidad degradada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental
- Repositorio de producción (1.750 bpw v2): https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Discusiones del autor: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp/discussions
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #4270 (soporte Pair1 sub-24): https://github.com/jesdga95/basalt/pull/4270
- Licencia: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
