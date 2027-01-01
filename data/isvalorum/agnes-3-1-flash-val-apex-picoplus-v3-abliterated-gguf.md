# IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-Abliterated-GGUF

## Resumen

Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-Abliterated-GGUF es una cuantizacion GGUF de tipo quirurgico del modelo multimodal Agnes-3.1-Flash, desarrollado por el usuario IsValorum bajo la serie de cuantizaciones APEX. El modelo base pertenece a Agnes-AI y esta pensado para inferencia local con llama.cpp y con el agente de escritorio V-Agent del mismo autor.

El modelo es una mezcla de expertos (MoE) con capacidad image-text-to-text, e incluye componentes auxiliares como proyeccion multimodal (`mmproj`), decodificacion especulativa multitoken (MTP) y capas PLE segun las etiquetas del repositorio. La variante PicoPlus ocupa 10,77 GiB en disco y el repositorio completo pesa 14,3 GB, lo que la situa en el rango de GPU de consumo de gama alta y de servidores con 24 GB o mas de VRAM.

La publicacion resulta relevante porque ofrece una version "abliterated" con fuerza 2,75 declarada por el autor como 0% de rechazos, junto con una tabla auditada de cuantizacion por tensor, algo poco habitual entre cuantizaciones comunitarias. El snapshot actual (0 descargas, 0 likes, creado el 31 de diciembre de 2026) indica una publicacion muy reciente y sin traccion verificable en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `moe`), con PLE, MTP y modulos multimodales (`mmproj`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precisiones mixtas auditadas: `Q8_0` en atencion y gates (p. ej. `attn_k`), `Q6_K` en `output.weight`, `Q4_K` en `token_embd.weight`; el resto de la tabla por tensor esta en `tensor-map.tsv` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para vision e imatrix |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion de un modelo MoE multimodal. Las etiquetas del repositorio indican presencia de PLE (?), MTP (multitoken prediction, habitual en decodificacion especulativa) y `mmproj` para la torre de vision, ademas de la etiqueta `ngram` y `qwen4exp`, que sugieren componentes de prediccion n-grama y posible arquitectura inspirada en la familia Qwen. No se publican en la informacion disponible el numero de expertos, la dimension de las capas, los tokens de entrenamiento ni el proceso de alineamiento (RLHF, DPO) del modelo base Agnes-AI/Agnes-3.1-Flash.

La innovacion destacable del repositorio es la cuantizacion quirurgica por tensor con imatrix: los tensores sensibles (proyecciones de atencion y compuertas, peso de salida) se mantienen en Q8_0 o Q6_K, mientras que los embeddings y el resto del cuerpo bajan a Q4_K. Sobre el modelo base se aplica una edicion de tipo "abliterated" con fuerza declarada de 2,75, orientada a eliminar rechazos en la generacion; el autor informa de un 0% de rechazos, dato no verificado de forma independiente en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional (pipeline `image-text-to-text`).
- Comprension de imagenes: el repositorio incorpora `mmproj`, requisito para entrada de imagen en llama.cpp.
- Decodificacion multitoken (MTP) segun las etiquetas del modelo, orientada a decodificacion especulativa.
- Soporte de funcionamiento local con llama.cpp en CUDA, Vulkan y CPU mediante V-Agent.
- Integracion en flujos de agente con herramientas MCP a traves de V-Agent (ficheros, comandos, busqueda web, navegador, escritorio, descargas HTTP y Hugging Face).
- Comportamiento "abliterated" con rechazos declarados nulos, orientado a tareas sin filtros de seguridad conversacional.
- Contexto largo, cuantizacion adicional y soporte de tool calling a nivel de modelo: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes en local: procesar capturas, diagramas y paginas escaneadas con el `mmproj` incluido, sin enviar datos a terceros, en equipos con GPU de 16-24 GB.
- Agente de escritorio con herramientas: usar V-Agent para tareas de fichero, busqueda web y automatizacion de navegador, con aprobacion por accion y espacios aislados, aprovechando los siete servidores MCP integrados.
- Generacion de codigo asistida en en share local: integrar el GGUF en llama.cpp con CUDA o Vulkan para autocompletado y refactorizacion sin conexion a APIs remotas.
- Asistencia conversacional sin restricciones editoriales: el perfil abliterated y el 0% de rechazos declarado encajan en entornos de investigacion sobre seguridad, red-team o generacion de contenido adulto sujeto a responsabilidad del operador.
- Exploracion multimodal en investigacion: evaluar el impacto de la cuantizacion Y de la ablation sobre un MoE multimodal comparando PicoPlus (10,77 GiB) con MicroPlus (11,78 GiB), NanoPlus (13,74 GiB) y MiniPlus (17,08 GiB) de la misma familia.
- Catalogacion y clasificacion de imagenes en lote: uso en pipelines offline con V-Agent o llama.cpp para etiquetar bibliotecas de imagenes mediante prompts de texto-imagen.
- Prototipado de decodificacion especulativa: aprovechar las etiquetas MTP y ngram para experimentar con prediccion de tokens y medir el throughput frente al modelo BF16 de 78 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella en disco: 10,77 GiB para la variante PicoPlus; el repositorio completo ocupa 14,3 GB (incluye `mmproj` y ficheros auxiliares).
- VRAM estimada: en torno a 11-13 GB solo para pesos, mas la cache KV y la activacion de la torre de vision; con contexto largo se recomienda apuntar a 16 GB o mas.
- GPU de consumo: cabe en RTX 4080/4090 (16/24 GB) y en RTX 3090 (24 GB); en GPUs de 12 GB el margen es muy ajustado y puede requerir offload de capas a CPU.
- GPU profesionales: A100 40/80 GB, H100 y L40S sobradas para este tamano; del modelo base BF16 (78 GiB) se deduce que el modelo completo en precision alta requiere al menos dos A100 40 GB o una H100 80 GB.
- Motores de despliegue: llama.cpp (CUDA, Vulkan, CPU) y V-Agent con motores Strata/PolyStrata, Strata Rust (RustingStrata) y Project Maya opcional; Ollama o vLLM: no confirmados en la informacion disponible (GGUF con `mmproj` es compatible con llama.cpp).
- Latencia y throughput: no disponibles. Las etiquetas MTP y ngram sugieren que el autor busca decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Multimodal | Licencia | Notas |
|---|---|---|---|---|
| Agnes-3.1-Flash VAL-APEX PicoPlus (este) | GGUF, 10,77 GiB | Si (`mmproj`) | apache-2.0 | Abliterated fuerza 2,75; cuantizacion quirurgica |
| Agnes-3.1-Flash VAL-APEX MicroPlus | GGUF, 11,78 GiB | Si | apache-2.0 | Misma familia, mayor huella, version base y abliterated |
| Agnes-3.1-Flash VAL-APEX NanoPlus | GGUF, 13,74 GiB | Si | apache-2.0 | Mayor huella y presumiblemente mayor fidelidad al base |
| Agnes-3.1-Flash VAL-APEX MiniPlus | GGUF, 17,08 GiB | Si | apache-2.0 | Variante de mayor calidad y consumo de la familia |
| Agnes-AI/Agnes-3.1-Flash (BF16) | BF16, 78,0 GiB | Si | apache-2.0 | Modelo base upstream sin cuantizar |
| Modelos equivalentes de otras familias | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La ablation con fuerza 2,75 altera el comportamiento original del modelo y puede degradar razonamiento, coherencia o seguridad; el 0% de rechazos no esta verificado de forma independiente.
- La cuantizacion Q4_K en embeddings y capas internas introduce perdida respecto al BF16; el mapeo por tensor de `tensor-map.tsv` no se ha auditado desde fuera del repositorio.
- No hay datos publicados sobre sesgos, idiomas soportados, alucinacion ni longitud de contexto; hay que validarlo en la carga real antes de usar en produccion.
- La etiqueta `abliterated` implica ausencia de filtros de seguridad: no es apto para entornos orientados al publico sin moderacion adicional y traslada la responsabilidad al operador.
- Licencia apache-2.0 en el repositorio de cuantizacion, pero las condiciones del modelo base Agnes-AI/Agnes-3.1-Flash deben revisarse por separado antes de uso comercial.
- Con 0 descargas y 0 likes y fecha de publicacion de 31 de diciembre de 2026, se trata de un artefacto sin validacion comunitaria; su calidad no puede contrastarse.
- El repositorio esta ligado a V-Agent, aplicacion de escritorio Windows; usarlo en otros entornos requiere configurar manualmente llama.cpp, `mmproj` y los parametros de decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Familia base MiniPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-GGUF
- Familia abliterated MiniPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Familia base NanoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-GGUF
- Familia abliterated NanoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Familia base MicroPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-GGUF
- Familia abliterated MicroPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Familia base PicoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-GGUF
- Abliterated BF16: https://huggingface.co/IsValorum/Agnes-3.1-Flash-Abliterated-BF16-GGUF
- Mapa por tensor: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (y ultima release): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- V-Agent (licencia): https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
