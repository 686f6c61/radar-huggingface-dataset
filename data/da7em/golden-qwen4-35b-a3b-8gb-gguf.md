# Da7em/Golden-Qwen4-35B-A3B-8GB-GGUF

## Resumen

Golden-Qwen4-35B-A3B-8GB-GGUF es una cuantización GGUF de 4 bits (4,852 bpw, 20,28 GiB) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario Da7em. Su objetivo es hacer viable la inferencia local de un MoE de 35,9 mil millones de parámetros en GPUs de consumo con solo 8 GB de VRAM, apoyándose en RAM del sistema y almacenamiento NVMe para los pesos que no caben en la GPU. Empaqueta los pesos calibrados junto con lanzadores, un vocabulario de borrador para decodificación especulativa y un proyector de visión opcional.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización por capas (precision-tiered) calibrada con una Super-Imatrix de 774.144 tokens en diez idiomas y código, manteniendo en mayor precisión las capas críticas (atención, SSM, Hyper-Connections, output) y comprimiendo los expertos enrutados del MoE. Incluye además decodificación especulativa MTP nativa y un mecanismo de "aparcamiento" de conversaciones en RAM para preservar cachés KV largas en sesiones de agente.

Se distribuye bajo licencia Apache 2.0, soporta diez idiomas (incluido el castellano) y está orientada a flujos de trabajo con agentes de código y pipelines multimodales. La información sobre benchmarks y arquitectura interna procede únicamente de la model card del autor y de los metadatos del repositorio; los datos no verificables se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM, Hyper-Connections e indexer (según tensores descritos en la model card); multimodal image-text-to-text |
| Parametros totales | 35.896.231.808 (35,9 B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3 B activos, no confirmado en la informacion) |
| Longitud de contexto | 262K (contexto NVFP4 citado en la model card) |
| Tipos de cuantizacion | GGUF 4-bit mixto: Q8_0, Q6_K, Q5_K, Q4_K, F32, BF16 según tensor; 4,852 bpw global |
| Idiomas soportados | en, ar, zh, es, fr, de, ja, ko, ru, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal, proyector de visión BF16, sidecar Engram IQ4_NL externo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35,9 mil millones de parámetros totales. La model card menciona explícitamente tensores de atención, SSM y Hyper-Connections, lo que apunta a una arquitectura híbrida que combina atención con componentes de espacio de estados. Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base; esa información no está disponible en el material proporcionado.

La contribución técnica principal del repositorio es la cuantización por capas calibrada en una NVIDIA A100 de 80 GB con una Super-Imatrix de 774.144 tokens (189 × 4.096) que cubre diez idiomas y código. Se mantienen 424 tensores densos, de atención, SSM y Hyper-Connections en Q8_0 (incluido `output.weight`), el `token_embd` y los expertos de borde de capas finales en Q6_K, 12 tensores en Q5_K, 45 tensores MoE enrutados en Q4_K, 335 normas y routers en F32 y 24 tensores de indexer/PLE en BF16. Se incluye un vocabulario de borrador MTP de 96.726 tokens para decodificación especulativa (cabeza de borrador 2,57 veces más ligera) y un sidecar Engram externo en IQ4_NL que se transmite desde NVMe.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con contexto largo (hasta 262K tokens).
- Procesamiento multimodal image-text-to-text mediante el proyector `mmproj-BF16.gguf` opcional (0 MiB de VRAM en reposo).
- Soporte de tool calling y function calling, con modo JSON estricto (GBNF) en el motor llama.cpp.
- Flujos de agente multi-paso con "aparcamiento" de conversación en RAM (`--park ram`) que preserva las cachés KV entre llamadas auxiliares cortas.
- Decodificación especulativa MTP nativa con vocabulario de borrador multilingüe.
- Capacidades multilingües en diez idiomas: inglés, árabe, chino, castellano, francés, alemán, japonés, coreano, ruso e hindi.
- Compatibilidad con endpoints OpenAI (`/v1`) a través de SlenderEngine y llama.cpp.

## Casos de uso

- Asistente de código en local: un agente como Hermes, Claude Code o Cursor puede conectarse al endpoint `/v1` del lanzador y usar tool calling para editar ficheros y ejecutar comandos, aprovechando el contexto de 262K para repositorios medianos.
- Atención al cliente multilingüe: el soporte de diez idiomas y el contexto largo permiten mantener conversaciones con historial extenso y documentación de referencia en una sola ventana.
- Análisis de documentos con imágenes: con el proyector de visión activo, el modelo puede responder preguntas sobre capturas, diagramas o PDF escaneados en un portátil con GPU de 8 GB.
- Automatización de pipelines de CI/CD: el modo JSON estricto (GBNF) y el tool calling permiten generar salidas estructuradas para validación automática en scripts de integración.
- Prototipado de agentes de investigación: el aparcamiento en RAM evita perder la caché KV en sesiones largas con muchas llamadas cortas a herramientas, algo habitual en flujos de búsqueda iterativa.
- Despliegue en estaciones de trabajo modestas: equipos con RTX 30/40 de 8 GB, 32 GB de RAM y NVMe pueden ejecutar un MoE de 35,9 B con velocidades de decodificación sostenidas de 60–80+ tok/s según el autor.
- Evaluación de modelos multimodales sin infraestructura cloud: investigadores pueden comparar respuestas texto-imagen en hardware de consumo manteniendo la licencia Apache 2.0.

## Benchmarks y rendimiento

La model card incluye métricas de rendimiento en hardware concreto (RTX 4070 Laptop 8 GB + 32 GB RAM + NVMe): decodificación sostenida de 60–80+ tok/s, uso de VRAM total de 8.188 MiB con 391 MiB reservados por el driver, y pico de memoria del sistema de 20,7–22,5 GiB PSS más 1,4–2,6 GiB de SwapPss. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion sostenida | 60–80+ tok/s | RTX 4070 Laptop 8 GB |
| VRAM total | 8.188 MiB (391 MiB driver) | RTX 4070 Laptop |
| Pico RAM sistema | 20,7–22,5 GiB PSS + 1,4–2,6 GiB SwapPss | Linux con zram |
| Contexto maximo | 262K tokens (NVFP4) | Configuracion del lanzador |
| Precisión media | 4,852 bpw | Pesos GGUF |

## Requisitos de hardware

- VRAM: mínimo 8 GB en GPU NVIDIA RTX 30/40; el proyector de visión ocupa 0 MiB en reposo y el modo `--vram-reserve-mib 1152` deja unos 489 MiB libres.
- RAM del sistema: mínimo 32 GB (16 GB no soportados); pico medido de 20,7–22,5 GiB más swap.
- Almacenamiento: al menos 40 GB libres en SSD NVMe para modelo, Engram, visión opcional y caché generada.
- GPU recomendadas: RTX 4070 Laptop (probada), RTX 30/40 de 8 GB o más; RTX 50 (sm_120a) requiere CUDA Toolkit 13.0 o superior y no ha sido probada en vivo.
- Opciones de despliegue: SlenderEngine 0.1.57 (compilación CUDA 12 incluida) y llama.cpp b13032+ con KV Q4_0 de 64K, JSON GBNF estricto y visión.
- Latencia y throughput: 60–80+ tok/s de decodificación sostenida en el hardware de referencia; no se dispone de datos de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Golden-Qwen4-35B-A3B-8GB (esta ficha) | 35,9 B (MoE) | 262K | Apache 2.0 | GGUF en HF, lanzadores Linux/Windows | Cuantización 4,852 bpw calibrada para 8 GB VRAM |
| Qwen/Qwen4-35B-A3B (base) | 35,9 B (MoE) | no disponible | Apache 2.0 | Pesos originales en HF | Sin cuantizar; requiere más VRAM |
| Qwen4-35B-A3B-GGUF (unsloth) | 35,9 B (MoE) | no disponible | Apache 2.0 | GGUF en HF | Origen del sidecar Engram IQ4_NL |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada. Las alternativas citadas son variantes del mismo modelo base, no modelos independientes.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente de la calidad de la cuantización.
- El autor solo ha verificado en vivo Linux; el lanzador de Windows PowerShell está revisado por código pero no probado en ejecución.
- RTX 50 (sm_120a) no ha sido probada y exige CUDA Toolkit 13.0 o superior.
- Requiere un sidecar Engram externo de 11,52 GB descargado de otro repositorio (unsloth) con commit fijado; sin él, el lanzador no funciona.
- El contexto de 262K depende de la configuración del lanzador y de la memoria disponible; no se garantiza en todos los entornos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo en la información disponible.
- El rendimiento de 60–80+ tok/s está medido en un portátil concreto (RTX 4070 Laptop); en GPUs de escritorio de 8 GB puede variar.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del sidecar Engram antes de uso comercial.
- El uso de decodificación especulativa y del modo de aparcamiento en RAM añade complejidad operativa y posibles fallos si no se respetan los tamaños de los ficheros auxiliares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Da7em/Golden-Qwen4-35B-A3B-8GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sidecar Engram (unsloth, commit fijado): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/9bf175881f7277a5721b020e78d42b0983b07cb1/engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file
- Ficheros de configuración del agente incluidos en el repo: `AGENT_SETUP.md`, `SKILL.md`, `hermes_provider_snippet.yaml`
- Lanzadores incluidos en el repo: `build_slender_cuda12.sh`, `run_golden_qwen4_8gb_linux.sh`, `run_golden_qwen4_8gb_windows.ps1`
