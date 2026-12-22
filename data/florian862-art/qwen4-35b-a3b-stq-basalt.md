# florian862-art/Qwen4-35B-A3B-STQ-Basalt

## Resumen

Qwen4-35B-A3B-STQ-Basalt es una cuantización de tipo STQ (structured trellis quantization) del modelo MoE Qwen4-35B-A3B, publicada por el usuario florian862-art bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text) y con soporte multilingüe en inglés, alemán y chino. La versión cuantizada emplea el esquema PAIR1 v8 de STQ con codificación trellis sobre bloques de pesos rotados con Hadamard y asignación de bits por experto.

La relevancia de esta ficha radica en que el autor distribuye varias ediciones empaquetadas para distintos presupuestos de VRAM (24, 16, 12, 8 y 6-8 GB), lo que permite ejecutar un modelo MoE de 35B en GPU de consumo. La versión v3 publicada en diciembre de 2026 reduce la divergencia KL respecto a BF16 entre un 13% y un 22% frente a la v2 a igual tamaño de fichero, y el pack de 4.000 bpw supera al NVFP4 oficial en KLD y Top-1 ocupando 1,7 GiB menos. El repositorio acumula más de 766.000 descargas y 67 likes, y requiere el motor Basalt v0.7.3 o superior para cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cuantizacion STQ PAIR1 v8 (trellis sobre bloques Hadamard) |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | ~3B (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ PAIR1 v8 en niveles 4.000, 3.000, 2.750, 2.500 y 2.000 bpw |
| Idiomas soportados | Ingles, aleman, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de Basalt (libreria `basalt`), no safetensors ni GGUF |
| Tamano del repositorio | 271,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Motor requerido | Basalt v0.7.3+ (soporte `qwen4exp` STQ-Trellis) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada. El pipeline declarado es image-text-to-text, lo que implica capacidades de visión además de generación de texto, y el autor indica que la visión y el uso paralelo de herramientas están verificados en la edición de 2.000 bpw.

La innovación principal de esta publicación es la cuantización STQ PAIR1 v8: codificación trellis estructurada sobre bloques de pesos rotados con Hadamard, asignación de precisión por experto (más bits para expertos de alto impacto y menos para los fríos) y compensación de error consciente de la activación. El autor afirma que el esquema opera cerca del límite teórico de Shannon y lo compara con un códec de vídeo moderno (AV1 frente a MPEG-2). Los kernels de decodificación son CUDA y AVX2 de decodificación ancha, con descompresión de pesos al vuelo, y se integraron en Basalt mediante los PR #1793, #1887, #2215 y #2422. La versión v3 se recalibró por completo y reduce el KLD BF16 hasta un 21,8% a igual tamaño de fichero respecto a la v2.

## Capacidades

- Generación de texto y razonamiento en inglés, alemán, chino y otros idiomas multilingües.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con visión verificada en la edición de 2.000 bpw.
- Generación de código y matemáticas, heredadas del modelo base (sin benchmarks publicados en la información disponible).
- Soporte de tool calling y uso paralelo de herramientas (parallel tools), verificado en la edición de 2.000 bpw.
- Capacidad de agente y razonamiento multi-paso, según la orientación del modelo base.
- Ejecución en GPU de consumo desde 6-8 GB de VRAM gracias a las ediciones cuantizadas.
- Estabilidad en bucles de contexto de 16k, según la métrica de "16k loop stability" citada por el autor.

## Casos de uso

- Asistente multimodal en estación de trabajo: el modelo acepta imagen y texto y responde en inglés, alemán o chino; con el pack de 4.000 bpw cabe íntegro en una GPU de 24 GB y permite consultas sobre capturas, documentos escaneados o diagramas sin salir del equipo local.
- Atención al cliente multilingüe: al soportar inglés, alemán y chino, puede gestionar conversaciones multi-turno en los tres idiomas; la ventana de contexto exacta no está publicada, pero el autor reporta estabilidad en bucles de 16k.
- Generación de código asistida en local: el soporte de tool calling y de herramientas en paralelo permite integrarlo en flujos de autocompletado o revisión de código con llamadas a funciones, ejecutándose en una RTX 4090 o similar con el pack de 16 GB.
- Agente autónomo de varios pasos: la combinación de razonamiento multi-paso y tool calling lo hace apto para agentes que consultan APIs o ejecutan herramientas en secuencia, con la ventaja de que el pack de 12 GB o 8 GB reduce el tráfico PCIe y mantiene los expertos en VRAM.
- Prototipado de investigación en hardware limitado: las ediciones de 6-8 GB y 8 GB permiten evaluar un MoE de 35B en GPU de gama media o en portátiles con 8 GB de VRAM, algo inviable con el modelo en BF16.
- Despliegue en estaciones con múltiples GPU: el soporte `--gpu-mode peer` de Basalt v0.7.3+ permite repartir el modelo entre varias GPU con slots peer compactos, útil para servidores con dos o más tarjetas de 12-16 GB.
- Procesamiento de documentos con visión: al ser image-text-to-text, puede extraer información de facturas, formularios o capturas y responder en texto, con el pack de 24 GB como opción de máxima fidelidad.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de cuantización (KLD respecto a BF16 y Top-1) por edición, no benchmarks estándar como MMLU o HumanEval.

| Edicion | BPW | KLD BF16 | Top-1 | Notas |
|---|---|---|---|---|
| 4.000bpw-24GB | 4.000 | 0,0628 | 94,03% | 1,7 GiB menos que NVFP4 oficial; 100% All-VRAM en 24 GB+ |
| NVFP4 oficial (referencia) | no disponible | 0,0721 | 93,71% | Referencia comparativa citada por el autor |
| 3.000bpw-16GB (v3) | 3.000 | 0,1117 | 91,95% | v2: 0,1330 / 91,22%; 100% All-VRAM en 16 GB |
| 2.750bpw-12GB (v3) | 2.750 | no disponible | no disponible | −21,8% KLD frente a v2; iguala al 3.000bpw v2 |
| 2.500bpw-8GB (v3) | 2.500 | no disponible | no disponible | −21,8% KLD frente a v2; supera al 2.750bpw v2 |
| 2.000bpw-6GB-8GB | 2.000 | 0,2624 | 87,32% | 7,65 GiB de expertos enrutados; vision y parallel tools verificados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para el pack de 4.000 bpw (100% All-VRAM en GPU de 24 GB+); 16 GB para el de 3.000 bpw (100% All-VRAM en 16 GB); 12 GB para el de 2.750 bpw; 8 GB para el de 2.500 bpw; 6-8 GB para el de 2.000 bpw (7,65 GiB de expertos enrutados).
- RAM del sistema: 32 GB suficientes para todos los packs v3 con `--ple-io direct` por defecto; el pack de 4.000 bpw funciona en GPU de 16 GB+ con 32 GB de RAM y sin derrame de expertos a NVMe.
- GPU recomendadas: RTX 4090 o A100/H100 de 24 GB+ para el pack de 4.000 bpw; RTX 4080/4070 Ti Super de 16 GB para el de 3.000 bpw; GPU de 12 GB (RTX 3060 12 GB, 4070) para el de 2.750 bpw; GPU de 8 GB (RTX 4060, 3070) para el de 2.500 bpw; GPU de 6-8 GB para el de 2.000 bpw.
- Cabe en GPU de consumo: sí, en todas las ediciones indicadas; el pack de 4.000 bpw también en GPU de 16 GB+ con 32 GB de RAM.
- Opciones de despliegue: exclusivamente Basalt v0.7.3 o superior (librería `basalt`); no hay pesos GGUF ni safetensors publicados, por lo que llama.cpp, Ollama, vLLM y TGI no son compatibles con estos ficheros.
- Latencia y throughput: no disponibles; el autor señala que el cuello de botella en MoE es el ancho de banda de memoria (VRAM/PCIe), no el cómputo, y que los kernels CUDA y AVX2 descomprimen pesos al vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD BF16 | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-STQ-Basalt 4.000bpw | 35B (A3B) | no disponible | 0,0628 | 94,03% | Apache 2.0 | HF, motor Basalt |
| NVFP4 oficial de Qwen4-35B-A3B | 35B (A3B) | no disponible | 0,0721 | 93,71% | Apache 2.0 | HF |
| Qwen4-35B-A3B-STQ-Basalt 3.000bpw | 35B (A3B) | no disponible | 0,1117 | 91,95% | Apache 2.0 | HF, motor Basalt |
| Qwen4-35B-A3B-STQ-Basalt 2.000bpw | 35B (A3B) | no disponible | 0,2624 | 87,32% | Apache 2.0 | HF, motor Basalt |

La comparativa se limita al modelo base y al pack NVFP4 oficial citado por el autor, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere Basalt v0.7.3 o superior; versiones anteriores (v0.7.2 o inferiores) no pueden cargar estos ficheros, lo que limita la portabilidad frente a GGUF o safetensors.
- No hay pesos en safetensors ni GGUF, por lo que no es desplegable en vLLM, llama.cpp, Ollama o TGI sin conversión previa no documentada.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Los datos de entrenamiento, composición del dataset y fases de alineación (RLHF/DPO) del modelo base no están disponibles, lo que impide evaluar sesgos conocidos.
- La longitud de contexto no está publicada; la única referencia es la métrica de estabilidad en bucles de 16k del autor.
- Las ediciones de menor bpw (2.000 y 2.500) degradan la calidad de forma medible (KLD 0,2624 y Top-1 87,32% en la de 2.000 bpw), por lo que no son adecuadas para tareas que exijan alta fidelidad.
- El autor recomienda comparar KLD, Top-1 y estabilidad en bucles de 16k en lugar del bpw nominal, ya que el mismo bpw no garantiza la misma calidad.
- El repositorio ocupa 271,5 GB, lo que exige espacio en disco considerable si se descargan varias ediciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los kernels de Basalt pueden tener condiciones adicionales no detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- PR #1887 (soporte STQ-Trellis): https://github.com/jesdga95/basalt/pull/1887
- PR #1793 (motor STQ PAIR1): https://github.com/jesdga95/basalt/pull/1793
- PR #2215 (multi-GPU peer mode): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (kernels AVX2 y tier sizing): https://github.com/jesdga95/basalt/pull/2422
- Tag v2 (packs archivados): https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/tree/v2
- Licencia: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
