# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1 VAL-APEX MiniPlus V3 Abliterated GGUF es una cuantizacion en formato GGUF del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, realizada por IsValorum dentro de su serie APEX. El nombre indica que se trata de un modelo MoE (mixture of experts) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, fusionado por merge de 10 variantes y publicado en una variante "abliterated" (eliminacion quirurgica de mecanismos de rechazo).

El repositorio pesa 107,4 GB e incluye multiples niveles de cuantizacion de la familia VAL-APEX (MiniPlus, NanoPlus, MicroPlus, PicoPlus, con y sin ablacion), junto con fichero mmproj para el procesamiento de imagen, lo que confirma compatibilidad con la pipeline image-text-to-text en llama.cpp. La cuantizacion MiniPlus de referencia ocupa 14,39 GiB sin contar el fichero NGRAM opcional. La publicacion es de fecha muy reciente (diciembre de 2026) y cuenta con cuatro likes y ninguna descarga en el momento de la consulta.

Es relevante ahora porque representa un caso extremo de cuantizacion "quirurgica": el autor audita capa por capa la asignacion de precision (Q8_0 en proyecciones de atencion, Q6_K en embeddings y output, etc.) en lugar de aplicar un esquema uniforme. Para desarrolladores con hardware limitado es interesante evaluar como un MoE de 35B cabe en un techo de alrededor de 15 GiB y conserva multimodalidad, aunque la informacion publicada disponible es escasa y el modelo base tiene un nombre poco documentado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el nombre indica MoE (mixture of experts) compatible con la familia Qwen4; la model card menciona tags `ple`, `ngram`, `mtp` y `mmproj` |
| Parametros totales | ~35.000 millones (segun el nombre del modelo: 35B) |
| Parametros activos | ~3.000 millones (segun el nombre: A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Variantes VAL-APEX MiniPlus (14,39 GiB), NanoPlus (11,58 GiB), MicroPlus (9,94 GiB) y PicoPlus (8,75 GiB); precision por tensor auditada: Q8_0 en `attn_k.weight` de capas 3..39 cada 4, Q6_K en `token_embd.weight` y `output.weight` |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf/llama.cpp); incluye fichero `mmproj` para vision |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 mas alla del propio nombre y de los tags. El identificador indica un modelo MoE con 35.000 millones de parametros totales y unos 3.000 millones activos, resultado de un merge 10-en-1 (diez variantes combinadas) sobre la supuesta familia Qwen4. Los tags adicionales (`ple`, `ngram`, `mtp`, `strata`, `multimodal`, `mmproj`) sugieren soporte de prediccion auto-regresiva multimodal con proyector de imagen, capitulo de positional embeddings o prediccion especulativa tipo MTP, pero no hay detalle tecnico en la informacion disponible.

Sobre el entrenamiento no hay datos: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o cualquier etapa posterior. La variant "Abliterated" implica la modificacion de los pesos para reducir el comportamiento de rechazo (abliteration), pero la model card no documenta el metodo ni las capas afectadas. La innovacion destacable es la cuantizacion selective auditada: la asignacion de precision por tensor se publica en un mapa (`tensor-map.tsv`) que asigna Q8_0 a las proyecciones de atencion que se consideran sensibles y Q6_K a embeddings y output, mientras el resto del modelo se comprime mas agresivamente.

## Capacidades

- Generacion de texto multimodal: el tag `image-text-to-text` y la inclusion de fichero `mmproj` indican entrada de imagenes ademas de texto.
- Razonamiento y generacion textual general, segun el nombre General-10in1 (mezcla de diez variantes generalistas).
- Compatible con `llama.cpp`, por lo que hereda el soporte de chat templates, streaming y contextos variables del motor.
- La model card no detalla explicitamente tool calling, function calling, agentes o razonamiento multi-paso.
- No se confirma soporte multilingue ni capacidades de audio.
- No consta modo "thinking" ni etiquetas think documentadas.
- Integracion con el cliente V-Agent del autor, que aporta servidores MCP para archivos, comandos, busqueda web DuckDuckGo, navegador y descargas HTTP.

## Casos de uso

- Asistente multimodal local en escritorio: mediante `llama.cpp` y el fichero `mmproj`, el usuario puede enviar imagenes y preguntas sobre capturas, documentos escaneados o fotografias, todo con inferencia local sin servicio en la nube.
- Agente de escritorio con herramienta real: a traves del cliente V-Agent del autor (siete servidores MCP: archivos, comandos, busqueda DuckDuckGo, navegador autonomo, herramientas de escritorio, descargas HTTP y Hugging Face), el modelo ejecuta flujos multi-paso en Windows con aprobaciones por accion y espacios aislados.
- Asistente de programacion en equipos con 16-24 GB de VRAM: el cuantizado MiniPlus (14,39 GiB) o NanoPlus (11,58 GiB) cabe en GPUs consumer y permite autocompletado, revision y generacion de codigo sin enviar codigo a la nube.
- Analisis de documentos largos con imagen: usar el modelo para extraer informacion estructurada de PDFs, facturas o capturas, combinando vision y generacion textual, con la cuantizacion PicoPlus (8,75 GiB) en portatiles con 12 GB de VRAM.
- Chat generalista sobre contenido sensible sin restricciones corporativas: variante abliterated pensada para escenarios de investigacion donde los rechazos excesivos por seguridad impiden la tarea, siempre bajo responsabilidad del operador y con aviso de ausencia de filtros.
- Evaluacion comparativa de tecnicas de cuantizacion: el mapa de precision por tensor permite investigar el impacto de Q8_0 en proyecciones de atencion frente a Q4/Q5 uniforme en tareas de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones comparativas. Tampoco se han encontrado en la busqueda datos de rendimiento de la familia APEX frente a cuantizaciones convencionales.

## Requisitos de hardware

- VRAM estimada (fichero principal unicamente, mas overhead de contexto):
  - MiniPlus: 14,39 GiB.
  - NanoPlus: 11,58 GiB.
  - MicroPlus: 9,94 GiB.
  - PicoPlus: 8,75 GiB.
- Hay que sumar el fichero NGRAM opcional ("NGRAM of choice") y el overhead de KV cache segun longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para MiniPlus con margen amplio; RTX 4080/4070 Ti (16 GB) para MiniPlus ajustado o NanoPlus; RTX 4070/4060 Ti (12-16 GB) para NanoPlus/MicroPlus; tarjetas de 8-10 GB solo con PicoPlus y contexto corto.
- Cabe en GPU consumer en las variantes NanoPlus, MicroPlus y PicoPlus; MiniPlus requiere 16 GB o mas.
- Opciones de despliegue: `llama.cpp` (CUDA, Vulkan, CPU), Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya, a traves del cliente V-Agent del autor; tambien es posible cargar el GGUF directamente con llama.cpp server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1 VAL-APEX MiniPlus Abliterated (objeto de esta ficha) | 35B totales / 3B activos (segun nombre) | No disponible | No disponibles | Apache 2.0 | Hugging Face (IsValorum) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 VAL-APEX NanoPlus Abliterated | 35B totales / 3B activos | No disponible | No disponibles | Apache 2.0 | Hugging Face (IsValorum) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 VAL-APEX MicroPlus Abliterated | 35B totales / 3B activos | No disponible | No disponibles | Apache 2.0 | Hugging Face (IsValorum) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 VAL-APEX PicoPlus Abliterated | 35B totales / 3B activos | No disponible | No disponibles | Apache 2.0 | Hugging Face (IsValorum) |
| Modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (safetensors, sin cuantizar) | 35B totales / 3B activos | No disponible | No disponibles | No disponible en esta ficha | Hugging Face (inclusionAI) |

No se han identificado en la informacion disponible modelos externos comparables (misma arquitectura MoE y tamano) con datos publicados que permitan una comparativa numerica. Las variantes de la propia familia son los unicos puntos de referencia aqui.

## Limitaciones y advertencias

- Ausencia de datos de calidad: no se publican benchmarks, evaluaciones de alucinacion ni tasas de error por dominio; el rendimiento real de la cuantizacion MiniPlus frente a la base no esta documentado.
- Variante abliterated: la eliminacion de mecanismos de rechazo implica que el modelo puede producir contenido sensible, sesgado o potencialmente danino sin filtrar; el operador asume toda la responsabilidad.
- Sesgos no auditados: no hay informacion sobre composicion del dataset de entrenamiento ni evaluaciones de sesgo.
- Idiomas no declarados: el campo de idiomas figura como no disponible, por lo que no se garantiza calidad en castellano.
- Licencia: apache-2.0 declarada; el modelo base es de terceros (inclusionAI) y no se especifican restricciones adicionales, pero conviene verificar la licencia del repositorio original antes de uso comercial.
- La model card esta centrada en el cliente V-Agent y en el flujo de cuantizacion; no documenta el modelo base ni el template de chat, por lo que el integrador debe consultar la model card del modelo base.
- Cuantizacion selectiva no verificada en este analisis: la asignacion Q8_0/Q6_K por tensor proviene de un mapa generado por el autor; no se ha validado de forma independiente.
- Tamanos de fichero: el MiniPlus ocupa 14,39 GiB mas el fichero NGRAM opcional, lo que en practica excede el presupuesto de GPUs de 16 GB una vez anadido contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base (inclusionAI): https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Variante base MiniPlus (sin abliteracion): https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus abliterated: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus abliterated: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Variante PicoPlus abliterated: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Cliente V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- Instalador Windows de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Notas de version: https://github.com/IsValorum/V-Agent/releases
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
