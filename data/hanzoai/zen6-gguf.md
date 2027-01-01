# hanzoai/zen6-gguf

## Resumen

Zen 6 Mini 27B (edición Hanzo AI) es una distribución GGUF ternaria del modelo Zen 6 27B, empaquetada en formato `PTQ1_0` a 1,75 bits por peso para su uso en GPU de consumo. La publica Hanzo AI, Inc. (San Francisco) junto con Zoo Labs Foundation sobre el modelo maestro `zenlm/zen6-gguf`, y está pensada para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. El repositorio incluye, además del modelo de lenguaje, un borrador especulativo DFlash2 en Q8_0 y dos proyectores de visión (BF16 y Q8_0).

El modelo resuelve el problema de ejecutar un modelo multimodal de escala 27B en hardware con menos de 8 GB de VRAM, mediante cuantización ternaria nativa en `hanzo-engine` (CUDA, ROCm, Metal y CPU SIMD). Los metadatos del Hub declaran 1.924.404.480 parámetros de pesos completos, mientras que la model card se refiere al modelo como "Zen 6 Mini 27B"; esta discrepancia entre el nombre y el recuento de parámetros no está aclarada en la información disponible. El pipeline declarado es `image-text-to-text` y la licencia es Apache 2.0.

Es relevante ahora porque combina tres piezas poco habituales en un mismo paquete: cuantización ternaria de 1,75 bpw, decodificación especulativa y capacidades multimodales con soporte declarado de MCP, tool calling y flujos agénticos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + proyector de visión); detalles internos no disponibles |
| Parametros totales | 1.924.404.480 según metadatos del Hub; la model card lo denomina "27B" (dato no conciliado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw) para 402 tensores; FP32 (353 tensores) y BF16 (96 tensores); Q8_0 para el borrador DFlash2; BF16 y Q8_0 para los proyectores de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 ficheros, 9.563.457.696 bytes en total) |

Desglose de ficheros:

| Fichero | Rol | Bytes |
|---|---|---|
| `zen6-27b-PTQ1_0.gguf` | Modelo de lenguaje (PTQ1_0) | 5.946.649.120 |
| `zen6-27b-DFlash2-Q8_0.gguf` | Borrador especulativo (Q8_0) | 2.056.415.360 |
| `zen6-27b-mmproj-BF16.gguf` | Proyector de visión (BF16) | 931.146.048 |
| `zen6-27b-mmproj-Q8_0.gguf` | Proyector de visión (Q8_0) | 629.247.168 |

## Arquitectura y entrenamiento

La model card describe un GGUF de 851 tensores, de los cuales 402 están en formato ternario `PTQ1_0`, 353 en FP32 y 96 en BF16. El runtime debe soportar `PTQ1_0`, que `hanzo-engine` implementa de forma nativa en CUDA, ROCm, Metal y CPU SIMD. Se acompaña de un borrador especulativo DFlash2 cuantizado en Q8_0, lo que indica decodificación especulativa como mecanismo de aceleración, y de dos proyectores multimodales (BF16 y Q8_0) para entrada de imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre innovaciones de atención o arquitectura más allá de lo indicado. El modelo es un fine-tune de `zenlm/zen6-gguf` según los metadatos del Hub (`base_model_relation: finetune`). Existen ediciones complementarias: `zenlm/zen6` (NVIDIA NVFP4/FP8) y `zenlm/zen6-mlx` (Apple Silicon MLX).

## Capacidades

- Generación de texto conversacional, con pipeline `image-text-to-text`.
- Entrada de imagen mediante proyectores de visión separados (BF16 o Q8_0).
- Soporte de tool calling y function calling, según las etiquetas del repositorio.
- Soporte de MCP (Model Context Protocol) y flujos agénticos, según las etiquetas.
- Decodificación especulativa con el borrador DFlash2 incluido.
- Capacidades multilingües: no disponible.
- Razonamiento, código, matemáticas y modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Asistentes agénticos locales con MCP: el paquete incluye las etiquetas `mcp`, `tool-calling` y `agentic`, de modo que puede ejecutarse como servidor local (`hanzo-engine serve`) y conectarse a herramientas externas vía MCP en estaciones de trabajo sin GPU de datacenter.
- Procesamiento de documentos con imagen en equipos de consumo: el proyector Q8_0 (629 MB) permite añadir entrada visual a un flujo de extracción de información de capturas, formularios o gráficos dentro de un presupuesto de VRAM inferior a 8 GB.
- Aceleración de inferencia interactiva con decodificación especulativa: el borrador DFlash2 en Q8_0 (2,05 GB) está pensado para reducir la latencia de generación en el despliegue con `hanzo-engine`.
- Despliegue en Apple Silicon o equipos sin CUDA: `hanzo-engine` soporta Metal y CPU SIMD con `PTQ1_0`, y existe además la edición `zenlm/zen6-mlx` para MLX.
- Integración en pipelines de CI/CD con verificación de integridad: el repositorio publica `SHA256SUMS` y permite fijar una revisión concreta (`--revision <commit-sha>`), lo que facilita descargas reproducibles en automatizaciones.
- Prototipado de agentes multimodales en I+D: al ser Apache 2.0 y caber en GPU de consumo, permite iterar sobre flujos de visión más razonamiento más llamadas a herramientas sin coste de licencia ni infraestructura dedicada.
- Servicio compatible con API de endpoints: la etiqueta `endpoints_compatible` sugiere exposición mediante una API compatible con endpoints estándar, útil para sustituir un backend remoto por uno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 8 GB según la model card, ejecutando con `hanzo-engine`. Solo el fichero de lenguaje ocupa 5,95 GB; añadir el proyector Q8_0 (0,63 GB) suma unos 6,58 GB, y el borrador DFlash2 Q8_0 (2,06 GB) eleva el total a unos 8,64 GB si se carga completo.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. El soporte declarado abarca CUDA, ROCm, Metal y CPU SIMD.
- GPU de consumo: sí, según el autor, en GPU con menos de 8 GB de VRAM usando `hanzo-engine`; no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `hanzo-engine serve -m ./zen6-gguf/zen6-27b-PTQ1_0.gguf --port 36900`. El requisito de soporte de `PTQ1_0` limita el uso de otros runtimes GGUF que no implementen ese tipo de tensor; no se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni especificaciones de modelos comparables en la información disponible. La única comparación documentada es interna a la familia Zen 6:

| Edición | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|
| `hanzoai/zen6-gguf` (esta ficha) | GGUF ternario PTQ1_0, `hanzo-engine` (CUDA, ROCm, Metal, CPU SIMD) | Apache 2.0 | Hugging Face, 0 descargas |
| `zenlm/zen6` | NVIDIA NVFP4 / FP8 | No disponible | Hugging Face |
| `zenlm/zen6-mlx` | Apple Silicon MLX | No disponible | Hugging Face |
| `zenlm/zen6-gguf` | GGUF maestro (modelo base) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Discrepancia entre el nombre "Zen 6 Mini 27B" y los metadatos del Hub, que declaran 1.924.404.480 parámetros de pesos completos; conviene verificar el tamaño real antes de planificar hardware.
- El runtime debe soportar `PTQ1_0`; los motores GGUF que no implementen este tipo de tensor no podrán cargar el fichero de lenguaje.
- La cuantización ternaria a 1,75 bpw implica una pérdida de precisión frente a las ediciones NVFP4/FP8 o MLX; no hay benchmarks publicados que cuantifiquen esa degradación.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma o de longitud de contexto: todos esos datos figuran como no disponibles.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta; no hay evidencia de uso en producción ni de validación externa.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones de `NOTICE` (Hanzo AI, Inc. y Zoo Labs Foundation) y las de terceros.
- Al ser un fine-tune de `zenlm/zen6-gguf`, las limitaciones del modelo base aplican igualmente; no se detallan en la información disponible.
- El paquete completo suma 9.563.457.696 bytes; hay que prever espacio en disco y VRAM adicional si se cargan simultáneamente el borrador especulativo y el proyector de visión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanzoai/zen6-gguf
- Modelo base: https://huggingface.co/zenlm/zen6-gguf
- Edición NVIDIA NVFP4/FP8: https://huggingface.co/zenlm/zen6
- Edición Apple Silicon MLX: https://huggingface.co/zenlm/zen6-mlx
- Sumas de verificación SHA256: https://huggingface.co/zenlm/zen6-gguf/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-gguf/raw/main/LICENSE
- Avisos y atribuciones: https://huggingface.co/zenlm/zen6-gguf/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- LinkedIn de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- LinkedIn de Zach Kelling (Founding CTO): https://www.linkedin.com/in/zeekay/
