# goodmai/Qwen3.8-27B-4bit

## Resumen

Qwen3.8-27B-4bit (repositorio `goodmai/Qwen3.8-27B-4bit`) es una cuantizacion en 4 bits en formato MLX del modelo multimodal Qwen3.8-27B de Qwen, convertida por el usuario goodmai a partir de la version `mlx-community/Qwen3.8-27B-4bit`, que a su vez deriva de `Qwen/Qwen3.8-27B`. El pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes y texto como entrada y genera texto como salida.

La relevancia de esta publicacion no esta en el modelo base, sino en el empaquetado: pesos MLX de 4 bits orientados a Apple Silicon, con integracion directa en Basalt, un runtime en Swift/MLX para macOS sin dependencias de Python, que expone una API compatible con OpenAI, con Anthropic y con MCP. El repositorio ocupa 16,1 GB y acumula 46 descargas y 0 likes en el momento de la consulta.

La model card del repositorio no documenta datos propios del modelo base: la mayoria de especificaciones (contexto, parametros activos, composicion del entrenamiento, benchmarks) remiten a la model card original de Qwen/Qwen3.8-27B, no incluida en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de familia `qwen3_5`; multimodal image-text-to-text; detalles de arquitectura no especificados) |
| Parametros totales | 27B segun el nombre del modelo; alcance del recuento de parametros sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); no se detallan esquemas adicionales (grupo, bits por componente) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`) |
| Tamano del repositorio | 16,1 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Herramienta de conversion | mlx-vlm 0.6.8 |
| Plataforma objetivo | Apple Silicon (macOS 27+, Swift 6.4) |
| Fecha de creacion / actualizacion | 2026-11-15 / 2026-12-22 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: la model card del repositorio cuantizado solo indica que se deriva de Qwen/Qwen3.8-27B mediante mlx-vlm 0.6.8 y que el pipeline es image-text-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje. El tamano nominal es de 27B parametros, aunque el autor advierte que el recuento de parametros no esta verificado.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO), sobre innovaciones tecnicas del modelo base ni sobre el procedimiento de cuantizacion aplicado (tipos de grupo, calibracion, precision de componentes). Toda esta informacion queda remitida a la model card original de Qwen/Qwen3.8-27B, que no forma parte de la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat (`pipeline_tag: image-text-to-text`, etiqueta `conversational`).
- Procesamiento de imagenes combinadas con texto: descripcion de imagenes, preguntas sobre imagenes y generacion condicionada por imagen.
- Ejecucion local en Apple Silicon mediante MLX, sin Python si se usa Basalt.
- Exposicion como servidor con APIs compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Capacidades de agente mediante MCP, segun la documentacion de Basalt incluida en la model card.
- Razonamiento, codigo, matematicas, tool calling y cobertura multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo acepta imagen y texto y puede generar descripciones o etiquetas; es adecuado para flujos de trabajo donde las imagenes no deben salir del equipo, al ejecutarse con MLX en Apple Silicon.
- Asistente conversacional de escritorio en macOS: mediante `basalt serve --model goodmai/Qwen3.8-27B-4bit --rest`, el modelo queda expuesto como endpoint compatible con OpenAI, lo que permite conectarlo a clientes de chat existentes sin escribir integracion a medida.
- Integracion con clientes compatibles con la API de Anthropic: el endpoint `/v1/messages` permite reutilizar herramientas que ya hablan el protocolo de mensajes de Anthropic apuntando al servidor local.
- Automatizacion de agentes con MCP: el modo `basalt serve --mcp` expone el modelo como backend para agentes que consumen herramientas mediante Model Context Protocol, con todo el procesamiento en local.
- Analisis de documentos con imagenes: capturas de pantalla, diagramas o figuras pueden procesarse con `mlx_vlm.generate` indicando ruta de imagen y prompt, util para extraer informacion de material grafico.
- Prototipado e investigacion reproducible: la cuantizacion de 4 bits reduce el peso del repositorio a 16,1 GB, lo que facilita pruebas de modelos multimodales de 27B en un portatil con Apple Silicon sin depender de GPU dedicada.
- Evaluacion comparativa de cuantizaciones: al existir la variante upstream `mlx-community/Qwen3.8-27B-4bit` y el original en precision completa, este repositorio sirve para medir el impacto de la cadena de conversion y del runtime Basalt frente a `mlx-vlm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (macOS 27+ segun la documentacion de Basalt). No hay soporte documentado para GPU NVIDIA, CUDA ni ROCm en la model card.
- Memoria: el repositorio de pesos ocupa 16,1 GB en 4 bits; se requiere memoria unificada de Apple Silicon suficiente para los pesos mas la cache KV, que no se puede calcular sin conocer la longitud de contexto. No se ha verificado el recuento de parametros, por lo que la cifra de VRAM no debe inferirse a partir del nombre del modelo.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); por la naturaleza MLX del formato, el destino es hardware de Apple Silicon.
- Opciones de despliegue: `basalt serve --model goodmai/Qwen3.8-27B-4bit --rest` (y `--mcp` para MCP); `python -m mlx_vlm.generate --model mlx-community/Qwen3.8-27B-4bit --max-tokens 100 --temperature 0.0 --prompt ... --image <ruta>` tras `pip install -U mlx-vlm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-4bit | 27B (sin verificar) | No disponible | MLX safetensors 4 bits | Apache 2.0 | Empaquetado con integracion Basalt; 16,1 GB; 46 descargas, 0 likes |
| mlx-community/Qwen3.8-27B-4bit | 27B (sin verificar) | No disponible | MLX safetensors 4 bits | No disponible en la informacion dada | Fuente upstream de la conversion citada en la model card |
| Qwen/Qwen3.8-27B | 27B (sin verificar) | No disponible | No disponible | No disponible en la informacion dada | Modelo base original; referencia para precision completa |
| Alternativas de otras familias del mismo tamano | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion comparable en el material proporcionado |

No se dispone de datos de rendimiento de ninguno de los tres modelos en la informacion proporcionada, por lo que la comparativa se limita a trazabilidad, formato, empaquetado y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; no hay benchmarks ni evaluaciones de calidad que cuantifiquen este riesgo.
- Longitud de contexto, idiomas soportados y rendimiento: no disponibles, lo que impide dimensionar casos de uso que dependan de ventanas largas o de cobertura linguistica concreta.
- El alcance del recuento de parametros esta sin verificar; el nombre indica 27B, pero no hay confirmacion de que todos los tensores (por ejemplo, el codificador visual) esten incluidos con esa cifra.
- Licencia: el repositorio declara Apache 2.0. La model card advierte, no obstante, que cada repositorio de modelo lleva su propia licencia de pesos, por lo que conviene verificar la del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- El modelo solo se puede ejecutar en Apple Silicon con MLX/Basalt segun la documentacion; no es una distribucion portable a CUDA ni a llama.cpp.
- Los repositorios de este tipo son cuantizaciones de terceros, no oficiales del autor del modelo base, y la calidad puede diferir de la version en precision completa.
- Advertencia operativa: la model card incluye enlaces de lanzamiento a un ejecutable externo (Basalt, releases en GitHub) y a un servicio alojado en hf.space; se deben evaluar esos binarios antes de ejecutarlos en un equipo.
- El repositorio tiene un nivel muy bajo de adopcion (46 descargas, 0 likes, creado el 2026-11-15 y actualizado el 2026-12-22), lo que desaconseja su uso en produccion sin una evaluacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-4bit
- Conversion upstream MLX: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Basalt v0.11.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Sitio de Basalt: https://bas-alt.vercel.app
- Parametros para agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-4bit&role=chat
- Indice de modelos en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
