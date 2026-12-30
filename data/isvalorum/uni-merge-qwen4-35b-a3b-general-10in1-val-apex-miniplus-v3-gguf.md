# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF

## Resumen
Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF es una cuantizacion GGUF realizada por IsValorum del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1. El modelo original es una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos, pensada para tareas generales y con soporte multimodal (pipeline image-text-to-text).

Esta publicacion concreta forma parte de la serie APEX del autor y corresponde al tier MiniPlus, con un peso aproximado de 25,12 GiB. El proceso de cuantizacion emplea tecnicas de imatrix y una asignacion quirurgica de precisiones por tensor (Q8_0 en proyecciones de atencion criticas, Q6_K en embeddings y salida, Q4_K en proyecciones qkv_gate, BF16 en parametros recurrentes del bloque SSM/PLE) para preservar calidad en las capas sensibles.

La relevancia radica en que permite ejecutar un modelo MoE de 35B con vision en hardware de consumo mediante llama.cpp y el proyecto V-Agent del mismo autor, a costa de una licencia Apache 2.0 y con soporte para especificacion MTP y parametros recurrentes tipo SSM. El repositorio ocupa 107,4 GB en total, lo que indica la existencia de multiples variantes o ficheros adicionales ademas del GGUF principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con componentes SSM/recurrentes (PLE) y soporte multimodal |
| Parametros totales | 35B (segun nombre del modelo; no confirmado en model card) |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: Q8_0, Q6_K, Q5_K, Q4_K, BF16 (asignacion por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj para vision |

Otras especificaciones inferidas del material:

| Parametro | Valor |
|---|---|
| Tamano de la publicacion MiniPlus | 25,12 GiB |
| Tamano total del repositorio | 107,4 GB |
| Familia de cuantizaciones | APEX: MiniPlus (25,12 GiB), NanoPlus (22,31 GiB), MicroPlus (20,67 GiB), PicoPlus (19,48 GiB) |
| Metodo de cuantizacion | imatrix + asignacion quirurgica de precision por tensor |
| Modelo base | inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura MoE de 35B parametros totales con 3B activos, combinada con modulos recurrentes de tipo SSM: el mapa de tensores auditado muestra parametros `ple_conv1d.weight`, `ple_key.weight` y `ple_value.weight` en BF16 y tensores `ssm_a` en 30 capas, junto con capas de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`) y una proyeccion combinada `attn_qkv_gate`. Esta mezcla sugiere un diseno hibrido transformer/SSM con estado recurrente, aunque la model card no detalla la arquitectura exacta ni la composicion del entrenamiento. La etiqueta `mtp` indica soporte para multi-token prediction (decodificacion especulativa).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion empleada por IsValorum combina imatrix (matriz de importancia para ponderar errores) con precisiones heterogeneas por tipo de tensor, con especial enfasis en mantener alta precision (Q8_0) en atencion q/k/v/output de capas seleccionadas y BF16 en los parametros recurrentes del camino SSM, factores tipicamente sensibles en modelos hibridos.

## Capacidades
- Generacion de texto y razonamiento general en multiples dominios.
- Capacidad multimodal entrada imagen-texto-salida texto (pipeline image-text-to-text, tag `mmproj`).
- Soporte de mezcla de expertos (MoE) con 3B parametros activos para eficiencia por token.
- Componentes SSM/recurrentes con estado para procesamiento de secuencias.
- Multi-token prediction (MTP) para acelerar generacion.
- Integracion nativa con llama.cpp (CUDA, Vulkan, CPU) y con el motor Strata/PolyStrata del proyecto V-Agent.
- Flujos de agente con tool calling indirecto mediante los 7 servidores MCP de V-Agent (ficheros, comandos, busqueda web, navegador, escritorio, descargas HTTP, Hugging Face).
- Capacidad de ejecucion local sin cuenta ni telemetria en V-Agent.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente multimodal local en escritorio: el modelo puede recibir imagenes y texto, ejecutarse mediante V-Agent en Windows 10/11 sobre llama.cpp y actuar como agente con acceso a ficheros y comandos a traves de los servidores MCP integrados.
- Automatizacion de tareas de escritorio: el agente puede invocar los MCP de comandos, sistema de ficheros y herramientas de escritorio para ejecutar scripts o manipular documentos locales sin enviar datos a la nube.
- Busqueda y sintesis web asistida: con los MCP de DuckDuckGo y lectura de paginas, el modelo puede orquestar consultas y resumir resultados conservando el estado conversacional en local.
- Descarga y gestion de modelos: mediante el MCP de Hugging Face y el de descargas HTTP, el agente puede localizar, descargar y verificar con SHA-256 modelos GGUF adicionales.
- Desarrollo de codigo asistido con contexto largo: aprovechando el soporte de llama.cpp y los controles de sintaxis y HTML runtime de V-Agent para validar propuestas de codigo antes de aplicarlas.
- Prototipado de pipelines mixtos vision-lenguaje: la capacidad image-text-to-text permite clasificar imagenes o responder preguntas sobre capturas en entornos de investigacion sin GPU de datacenter, usando la variante cuantizada MiniPlus (25,12 GiB).
- Inferencia hibrida con estado recurrente: interesante para evaluar modelos SSM+MoE en escenarios de memoria limitada frente a transformers densos equivalentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero GGUF MiniPlus pesa 25,12 GiB; cargandolo completamente en GPU requiere ~26-30 GiB de VRAM (dependiendo de overhead de KV cache y mmproj). Las variantes NanoPlus (22,31 GiB), MicroPlus (20,67 GiB) y PicoPlus (19,48 GiB) reducen este requisito.
- Con 3B parametros activos por token, el modelo es candidato adecuado para offload parcial de capas a CPU y mantener los expertos activos en GPU.
- GPU recomendadas: por tamano del fichero, encajan completos en A100 40GB, H100 80GB, L40S 48GB, RTX 6000 Ada 48GB o RTX A6000 48GB. Con cuantizaciones menores y offload podria ejecutarse en RTX 4090 (24GB) con swapping parcial.
- En consumer GPU de 24GB se recomienda al menos la variante NanoPlus/MicroPlus con offload para la capa mmproj y algunos bloques.
- En 16GB o menos, solo con cuantizaciones de menor precision adicionales o offload extensivo, no disponibles en esta publicacion.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), motor Strata/PolyStrata, Strata Rust (RustingStrata) y Project Maya, todos soportados por V-Agent; tambien puede ejecutarse con el binario original de llama.cpp.
- Latencia y throughput: no disponibles; con 3B parametros activos y MoE, el throughput por token depende mucho del ancho de banda de memoria y del ratio de expertos en cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF | 35B totales / 3B activos (MoE + SSM) | no disponible | Apache 2.0 | Hugging Face, GGUF |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 (base) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF | 35B / 3B | no disponible | Apache 2.0 | Hugging Face (22,31 GiB) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF | 35B / 3B | no disponible | Apache 2.0 | Hugging Face (20,67 GiB) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF | 35B / 3B | no disponible | Apache 2.0 | Hugging Face (19,48 GiB) |

No se dispone de benchmarks ni de modelos alternativos de otros autores en la informacion suministrada para una comparativa cuantitativa; las variantes APEX comparten base y difieren en tamano de fichero y precision.

## Limitaciones y advertencias
- Es una cuantizacion, no un modelo nuevo: la calidad final depende del modelo base y de la asignacion de precision; las capas en Q4_K y menores pueden introducir degradacion perceptible en tareas sensibles.
- La model card no documenta datos de entrenamiento, sesgos ni evaluaciones de alucinacion; no hay garantias de robustez factual.
- Soporte de idiomas no documentado; no se puede asegurar comportamiento consistente en castellano u otros idiomas distintos del entrenado por el base.
- No se ha publicado longitud de contexto; el uso en tareas de contexto largo debe validarse empiricamente.
- El repositorio ocupa 107,4 GB: la descarga completa es costosa; seleccionar unicamente el fichero de la variante deseada.
- La licencia Apache 2.0 del modelo cuantizado proviene del base; verificar la licencia del modelo original inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 antes de uso comercial.
- La integracion MCP de V-Agent puede ejecutar comandos y acceder a ficheros; requiere revision de los modos de acceso y aprobaciones antes de exponerlo a datos productivos.
- El autor indica que las cuantizaciones se realizaron en clusters cloud financiados de su bolsillo; no hay garantia de mantenimiento continuo del repositorio.
- El nombre del modelo puede inducir a asumir capacidades Qwen4 oficiales; se trata de un modelo derivado por la comunidad inclusionAI/IsValorum, no de un lanzamiento oficial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (referenciado en la model card como base_model)
- Variante NanoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- Proyecto V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Notas de version de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Soporte al autor: https://ko-fi.com/isvalorum
