# luxfi/zen6-nano-2b

## Resumen

Zen 6 Nano 2B (edición Lux Network) es una distribucion cuantizada en formato GGUF de un modelo multimodal de 1.881.825.088 parametros derivado por fine-tuning de `zenlm/zen6-nano-2b`, publicado por el usuario `luxfi` para nodos L0/L1 de Lux Network con enfasis en inferencia verificable on-chain. El paquete incluye el modelo de lenguaje en una cuantizacion ternaria propietaria denominada PTQ1_0 (1.75 bits por peso) mas dos proyectores de vision alternativos en BF16 y Q8_0, lo que permite ejecutar tareas image-text-to-text con un consumo de disco total de 1,5 GB.

La relevancia practica del modelo reside en su combinacion de tamano reducido, licencia Apache-2.0, soporte declarado de tool calling y flujos agénticos (MCP) y una huella de memoria que permite despliegue en GPU de consumo. El modelo de lenguaje ocupa 429 MB y los proyectores de vision 671 MB (BF16) o 364 MB (Q8_0), de modo que el conjunto completo cabe en tarjetas con 4 GB de VRAM o incluso en CPU con llama.cpp.

No obstante, la informacion publicada es escasa: no se documentan idiomas soportados, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la model card proporcionada, y la propia ficha advierte de que la certificacion de formato emparejado permanece sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text con proyector de vision independiente) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PTQ1_0 (ternaria, 1.75 bpw) para el LLM; BF16 y Q8_0 para los proyectores de vision; MLX 4-bit en el paquete separado `zenlm/zen6-nano-2b-mlx` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

Detalles adicionales del paquete de archivos:

| Archivo | Rol | Tamano (bytes) |
|---|---|---|
| `zen6-nano-2b-PTQ1_0.gguf` | Modelo de lenguaje | 429.183.680 |
| `zen6-nano-2b-mmproj-BF16.gguf` | Proyector de vision (BF16) | 671.372.992 |
| `zen6-nano-2b-mmproj-Q8_0.gguf` | Proyector de vision (Q8_0) | 364.664.512 |
| Total | 3 archivos | 1.465.221.184 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del transformer ni los datos de entrenamiento. Lo unico documentado es que el modelo parte de `zenlm/zen6-nano-2b` mediante fine-tuning y que el LLM tiene 320 tensores, de los cuales 151 se almacenan en formato PTQ1_0 y los otros 169 en FP32. Esta mezcla explica el ratio de 1,75 bits por peso efectivo y que el archivo de lenguaje ocupe solo 429 MB para casi 1.900 millones de parametros.

La parte multimodal se resuelve con proyectores de vision (`mmproj`) separados que se cargan junto al LLM en runtimes compatibles con la arquitectura GGUF multimodal. El modelo no documenta si hubo RLHF, DPO u otras fases de alineamiento, ni el numero de tokens de entrenamiento o la composicion del dataset. Tampoco se indica que tecnicas de atencion o decodificacion especulativa se emplean.

## Capacidades

- Generacion de texto conversacional (`conversational` en los tags).
- Procesamiento de imagenes y texto (`image-text-to-text`), mediante los proyectores de vision BF16 o Q8_0.
- Tool calling y function calling, segun los tags `tool-calling` y `mcp`.
- Flujos agénticos y razonamiento multi-paso, segun el tag `agentic`.
- Integracion con el protocolo MCP (Model Context Protocol), segun el tag `mcp`.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Agentes ligeros en el borde (edge): el modelo completo cabe en 1,5 GB de disco y puede ejecutarse en nodos con poca memoria gracias a los 429 MB del LLM cuantizado. Encaja en agentes que llaman a herramientas via MCP sin depender de la nube.
- Atencion al cliente con entrada de imagen: al soportar image-text-to-text y conversacion multi-turno (longitud de contexto no documentada, a verificar), puede atender consultas que incluyan capturas o fotos de producto.
- Clasificacion y extraccion de informacion de documentos escaneados: la combinacion de vision y tool calling permite extraer campos estructurados y devolverlos como llamadas a funciones en lugar de texto libre.
- Pipelines de CI/CD con verificacion de integridad: la publicacion incluye `SHA256SUMS` y un `eval_report.json`, por lo que el modelo puede incorporarse a entornos donde se exija comprobacion criptografica de los artefactos antes de la inferencia.
- Prototipado local en portatiles o equipos sin GPU dedicada: con llama.cpp u Ollama y cuantizacion PTQ1_0 el LLM ocupa menos de 0,5 GB, lo que permite iterar rapido en desarrollos de agentes antes de escalar a un modelo mayor.
- Inferencia verificable on-chain en nodos Lux: el paquete esta orientado explicitamente a nodos L0/L1 de Lux Network con atestacion post-cuantica, de modo que su uso principal declarado es servir como componente de inferencia en esa red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un archivo `eval_report.json` incluido en el repositorio, pero su contenido no se ha facilitado y no se puede citar ningun numero.

## Requisitos de hardware

- VRAM estimada (LLM solo, PTQ1_0): en torno a 0,5 GB de pesos, mas overhead de contexto y runtime; cabe con holgura en cualquier GPU con 2-4 GB.
- VRAM estimada (multimodal completo): alrededor de 1,1 GB con el proyector Q8_0 y 1,5 GB con el BF16, mas el coste de las imagenes de entrada y la cache KV.
- GPU recomendadas: cualquier GPU de consumo reciente (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) es sobrada para este tamano; en数据中心 no requiere A100 ni H100, bastaria una T4 o L4.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 4 GB o mas, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) son la via natural para GGUF con soporte PTQ1_0 y `mmproj`. No se documenta soporte en vLLM ni TGI, que requeririan conversiones adicionales del formato ternario.
- Latencia y throughput estimados: no disponibles. Dependeran del runtime que implemente la de-cuantizacion PTQ1_0, que no es un formato estandar de llama.cpp y puede requerir un fork especifico.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas publicadas.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| luxfi/zen6-nano-2b | 1.881.825.088 | No disponible | Si (proyector mmproj) | Apache-2.0 | PTQ1_0 1,75 bpw, requiere runtime compatible |
| zenlm/zen6-nano-2b | No disponible | No disponible | Si | Apache-2.0 | Modelo base canonico del que deriva este fine-tuning |
| zenlm/zen6-nano-2b-mlx | No disponible | No disponible | Si | Apache-2.0 | Variante MLX en 4 bits para Apple Silicon |

No se dispone de informacion sobre otros modelos comparables de terceros en el material proporcionado.

## Limitaciones y advertencias

- Formato no estandar: el archivo principal usa PTQ1_0, que solo aplica a 151 de los 320 tensores y exige un runtime con soporte explicito. llama.cpp upstream puede no reconocerlo sin adaptaciones.
- La propia model card advierte de que la certificacion de formato emparejado ("paired-format certification") permanece sin verificar.
- Riesgo de alucinacion: no disponible en la documentacion; en modelos de 2B es esperable un riesgo elevado, pero no hay datos publicados que lo cuantifiquen.
- Idioma: no se declaran idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no documentada, lo que impide planificar casos de uso que dependan de ventanas largas sin verificacion previa.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0: permite uso comercial y modificaciones, siempre que se conserven avisos de copyright y atribucion segun el archivo NOTICE del repositorio base.
- El paquete se distribuye bajo la marca Lux Network y con orientacion a atestacion post-cuantica; conviene revisar el NOTICE y el eval_report.json antes de integrarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen6-nano-2b
- Modelo base: https://huggingface.co/zenlm/zen6-nano-2b
- Variante MLX: https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Sumas de verificacion: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Lux Network: https://lux.network
- Zoo Labs Foundation: https://zoo.ngo
