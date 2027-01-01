# IsValorum/Agnes-3.1-Flash-Abliterated-BF16-GGUF

## Resumen
Agnes-3.1-Flash-Abliterated-BF16-GGUF es una cuantizacion en formato GGUF de la serie APEX publicada por IsValorum sobre el modelo multimodal Agnes-3.1-Flash de Agnes-AI. Se ha sometido al modelo base a una modificacion denominada "abliteration" (anulacion de las direcciones de representacion asociadas a los rechazos) con una intensidad de 2,75, que el autor describe como 0 % de rechazos. El resultado es un fine-tune derivado del modelo base que mantiene el pipeline `image-text-to-text` y se distribuye en BF16 con pesos proyectados en llama.cpp.

La principal relevancia practica es que ofrece la arquitectura MoE de Agnes-3.1-Flash (con capas PLE, decodificacion especulativa mediante MTP y soporte multimodal con `mmproj`) en un unico repositorio de 175,7 GB apto para llama.cpp, junto con variantes mas ligeras de la misma familia (MiniPlus, NanoPlus, MicroPlus y PicoPlus) para hardware con menos VRAM. La licencia declarada es Apache 2.0.

Dado que el modelo base es de fecha reciente y el repositorio apenas acumula descargas y likes, faltan datos esenciales de arquitectura, longitud de contexto, idiomas y benchmarks en la informacion disponible; esta ficha los marca explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), etiquetada con PLE, MTP y n-gram en los metadatos del repositorio; detalle de capas no disponible |
| Parametros totales | No disponible (el repo pesa 175,7 GB con pesos en BF16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repositorio) y variantes de la familia VAL-APEX V3 (MiniPlus, NanoPlus, MicroPlus, PicoPlus) en formato GGUF; niveles de precisión por tensor en el mapa de tensores del autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal `mmproj` |

Datos adicionales de distribucion: repositorio `IsValorum/Agnes-3.1-Flash-Abliterated-BF16-GGUF`, libreria `gguf`, pipeline `image-text-to-text`, modelo base `Agnes-AI/Agnes-3.1-Flash` (relacion finetune), creado el 31 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
Los metadatos y las etiquetas del repositorio describen un transformer de tipo MoE con PLE (probablemente positional or parallel layer embeddings, no confirmado), decodificacion especulativa mediante MTP (Multi-Token Prediction), soporte de n-gram y capacidad multimodal gestionada por un proyector separado (`mmproj`). El autor publica un mapa de tensores auditado del GGUF, en el que `output.weight`, `token_embd.weight` y las proyecciones de atencion de determinadas capas (`blk.{3..47:4}.attn_k.weight`, 12 tensores) se mantienen en BF16 para preservar la fidelidad numerica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otra tecnica de alineamiento.

La modificacion respecto al modelo base es la abliteration con fuerza 2,75, aplicada por IsValorum para eliminar los mecanismos de rechazo en inferencia. El repositorio incluye tambien el termino "qwen4exp" en las etiquetas, lo que sugiere una experimentacion basada en una arquitectura de la familia Qwen, pero no se explicita de manera suficiente. Este repositorio no se ha entrenado desde cero, sino que es una cuantizacion y modificacion del fine-tune de Agnes-AI.

## Capacidades
- Generacion de texto multimodal: el pipeline `image-text-to-text` indica que acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo: capacidad esperada por el tipo de modelo, sin datos verificados en la informacion disponible.
- Tool calling y function calling: soporte no documentado en la model card.
- Modo agente y razonamiento multi-paso: el autor promueve su cliente V-Agent para ejecutar el modelo en flujos con herramientas MCP, aunque no detalla las capacidades agenticas nativas del modelo.
- Multilingue: no disponible.
- Decodificacion especulativa mediante MTP para acelerar la generacion (citado en las etiquetas).
- Vision a traves de `mmproj`.
- Etiquetas `apex` y `val-apex` indican que se distribuye dentro de la serie APEX del cuantizador.

## Casos de uso
- Asistente multimodal local en escritorio: usando V-Agent, el usuario puede cargar este GGUF en un PC Windows con llama.cpp y procesar imagenes y texto sin enviar datos a la nube; la presencia de `mmproj` permite consultar capturas y documentos escaneados.
- Analisis de imagenes en preproduccion: el pipeline `image-text-to-text` permite describir o extraer informacion de imagenes en un entorno controlado con Apache 2.0, sin depender de APIs externas.
- Entorno de investigacion sobre abliteration: la fuerza 2,75 y el reporte de "0 % de rechazos" convierten al modelo en un objeto de estudio para medir el efecto de la ablacion de direcciones de rechazo sobre calidad y seguridad.
- Inferencia con llama.cpp en GPU profesional: disponible como GGUF en BF16 con llama.cpp (CUDA y Vulkan), adecuado para servidores con memoria suficiente para el archivo integro.
- Despliegue ligero en hardware modesto: las variantes de la familia VAL-APEX V3 (MiniPlus 17,08 GiB, NanoPlus 13,74 GiB, MicroPlus 11,78 GiB, PicoPlus 10,77 GiB) permiten elegir un compromiso de calidad/memoria.
- Agente de escritorio con herramientas MCP: combinado con V-Agent, el modelo puede utilizarse con servidores de busqueda DuckDuckGo, comandos, navegador autonomo y lectura de archivos, con aprobaciones por accion.
- Evaluacion comparativa de cuantizaciones: el mapa de tensores por capa permite reproducir y auditar experimentos sobre que proyecciones mantienen BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio GGUF en BF16 ocupa 175,7 GB en disco, por lo que requiere al menos ~180 GB de VRAM para cargar el archivo integro en GPU.
- GPU recomendadas para BF16: configuraciones de 8 GPU de 24 GB, 4 de 48 GB o 2 de 80 GB (A100/H100); un unico A100/H100 de 80 GB no es suficiente para el BF16 completo.
- Variantes ligeras para consumer: PicoPlus (10,77 GiB), MicroPlus (11,78 GiB), NanoPlus (13,74 GiB) y MiniPlus (17,08 GiB); las dos primeras podrian caber en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti 12 GB, RTX 4060 Ti 16 GB), y las otras requieren 16-24 GB (RTX 4080, RTX 4090, 3090).
- El BF16 completo no cabe en GPU de consumo; se requiere offload CPU/VRAM o descarga a disco con llama.cpp.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan y CPU segun el cliente V-Agent), V-Agent en Windows 10/11; Strata/PolyStrata y Strata Rust mencionados por el autor; vLLM, Ollama y TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Agnes-3.1-Flash (Agnes-AI) | No disponible | No disponible | No disponible | Hugging Face (Agnes-AI) | Modelo base BF16 sin abliteration |
| Agnes-3.1-Flash-Abliterated-BF16-GGUF (IsValorum) | No disponible | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Este repo; abliterated fuerza 2,75, GGUF BF16 |
| Variantes VAL-APEX V3 (IsValorum) | No disponible | No disponible | Apache 2.0 | Hugging Face | Misma familia, cuantizaciones de 10,77 a 17,08 GiB |
| Otros modelos MoE multimodales comparables | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas concretas en la informacion disponible |

## Limitaciones y advertencias
- La abliteration con fuerza 2,75 puede degradar la fiabilidad y aumentar el riesgo de contenido inapropiado; la afirmacion del autor de "0 % de rechazos" no viene respaldada con evaluaciones publicas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- No se dispone de informacion sobre idiomas soportados, por lo que el comportamiento en castellano no esta verificado.
- La longitud de contexto y el numero de parametros no se han hecho publicos en esta ficha, lo que dificulta dimensionar despliegues.
- Licencia Apache 2.0 declarada, sin restricciones explicitas conocidas, pero el autor no publica terminos adicionales; conviene revisar el README del modelo base para condiciones heredadas.
- El repositorio es de creacion reciente y no tiene descargas ni likes; madurez y soporte comunitario por confirmar.
- El tamano de 175,7 GB limita seriamente la inferencia en local; las cuantizaciones de la familia VAL-APEX son la alternativa practica.
- Algunas capacidades citadas (PLE, MTP, n-gram, qwen4exp) aparecen solo como etiquetas y no se detallan en la documentacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/IsValorum/Agnes-3.1-Flash-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Variante MiniPlus Base: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus Abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus Base: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus Abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus Base: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus Abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Variante PicoPlus Base: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-GGUF
- Variante PicoPlus Abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/Agnes-3.1-Flash-Abliterated-BF16-GGUF/blob/main/tensor-map.tsv
- Cliente V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
