# luxfi/zen6-nano-9b

## Resumen

Zen 6 Nano 9B Ternary GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal `zenlm/zen6-nano-9b`, publicada por luxfi como "Lux Network Edition" para nodos L0/L1 de Lux Network, atestacion post-cuantica e inferencia verificable on-chain. El paquete combina cuatro ficheros: el modelo de lenguaje en cuantizacion ternaria PTQ1_0 (1,75 bpw), dos proyectores de vision alternativos (BF16 y Q8_0) y un drafter especulativo DFlash2 en Q8_0.

El modelo base es un modelo de 9B con capacidad image-text-to-text, orientado a flujos conversacionales y agenticos con soporte de tool calling y MCP. La variante publicada reduce el peso del fichero de lenguaje a 1.997.487.200 bytes frente a los 9B nominales, gracias a que 202 de sus 427 tensores se almacenan en PTQ1_0 y los 225 restantes en FP32. La licencia es Apache-2.0 y el paquete completo ocupa 5.117.656.224 bytes.

Es relevante ahora porque demuestra un patron poco habitual: cuantizacion ternaria parcial sobre un modelo multimodal de ~9B con drafter especulativo incluido, todo con verificacion por SHA256SUMS y reporte de evaluacion adjunto, lo que facilita despliegues de bajo consumo de memoria en entornos donde el peso del artefacto es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de atencion no disponibles |
| Parametros totales | 9B nominales (metadatos del Hub: 1.470.621.184) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario a 1,75 bpw, FP32, Q8_0, BF16; variante MLX en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 ficheros: modelo de lenguaje, drafter y dos proyectores de vision) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (tipo de atencion, uso de atencion lineal, decodificacion especulativa nativa ni esquema de mezcla de expertos), por lo que no puede confirmarse si es un transformer denso estandar o una variante hibrida. Lo que si se documenta es la composicion del artefacto GGUF: 427 tensores en el modelo de lenguaje, de los cuales 202 usan el formato PTQ1_0 (ternario, 1,75 bits por peso) y 225 permanecen en FP32, lo que explica que el fichero de lenguaje pese unos 2 GB pese a partir de un modelo de 9B.

El paquete incorpora ademas dos proyectores de vision (`mmproj`) en BF16 y Q8_0, lo que confirma el soporte de entrada de imagenes, y un drafter especulativo DFlash2 en Q8_0 de 1.574.234.112 bytes para acelerar la generacion mediante decodificacion especulativa. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento. Tampoco se describe el procedimiento de PTQ ni el calibrado usado para la cuantizacion ternaria.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`, `image-text-to-text`).
- Comprension de imagenes mediante dos proyectores de vision alternativos (BF16 o Q8_0).
- Tool calling y function calling, segun las etiquetas `tool-calling` y `mcp`.
- Flujos agenticos con soporte declarado de MCP (Model Context Protocol).
- Decodificacion especulativa mediante el drafter DFlash2 en Q8_0.
- Ejecucion en entornos compatibles con endpoints (etiqueta `endpoints_compatible`).
- Cualquier capacidad adicional (razonamiento explicito, modo thinking, audio) no esta disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en nodos L0/L1 de Lux Network: el modelo esta empaquetado explicitamente para nodos ligeros con atestacion post-cuantica y verificabilidad on-chain; su peso de ~5,1 GB y la cuantizacion ternaria reducen el coste de almacenamiento y memoria por nodo.
- Atencion al cliente con entrada de imagenes: al admitir image-text-to-text, puede gestionar conversaciones en las que el usuario adjunta capturas, facturas o fotografias, usando el proyector Q8_0 cuando el presupuesto de memoria es ajustado y BF16 cuando prima la calidad.
- Agentes con tool calling sobre MCP: las etiquetas `mcp` y `tool-calling` lo hacen adecuado para pipelines agenticos que invocan herramientas externas; la decodificacion especulativa con DFlash2 reduce la latencia en ciclos con muchas llamadas cortas.
- Generacion asistida en entornos de recursos limitados: con el fichero de lenguaje en ~2 GB, cabe en GPUs de consumo y en CPU, util para prototipado local de asistentes multimodales.
- Evaluacion de cuantizacion ternaria en investigacion: el paquete incluye `eval_report.json` y SHA256SUMS, lo que permite reproducir mediciones de calidad frente al modelo base `zenlm/zen6-nano-9b` en FP16/BF16.
- Verificacion de integridad en distribucion de artefactos: el flujo documentado de descarga con `hf download` y comprobacion con `shasum -a 256 -c` sirve como referencia para publicar modelos con certificacion de ficheros en redes soberanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un `eval_report.json` adjunto al repositorio, pero no se reproducen sus cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM para el modelo de lenguaje: aproximadamente 2 GB para el fichero PTQ1_0 (1.997.487.200 bytes), mas overhead de contexto y estado KV; el total exacto depende de la longitud de contexto, que no esta disponible.
- Proyector de vision: ~0,62 GB en Q8_0 o ~0,92 GB en BF16.
- Drafter especulativo DFlash2 Q8_0: ~1,57 GB adicionales si se usa decodificacion especulativa.
- Conjunto completo de los cuatro ficheros: 5,12 GB en disco.
- GPU recomendadas: no hay recomendaciones del autor. Por tamano, cualquier GPU con 6-8 GB de VRAM deberia poder cargar el modelo de lenguaje con proyector; para el paquete completo con drafter se recomienda al menos 8-12 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; en tarjetas de 8 GB requeriria descartar el drafter o usar el proyector Q8_0.
- Opciones de despliegue: llama.cpp y Ollama si el runtime soporta el formato PTQ1_0; vLLM y TGI no estan confirmados para PTQ1_0 en la informacion disponible. Existe ademas un paquete MLX de 4 bits para Apple Silicon.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 deberia reducir la latencia de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| luxfi/zen6-nano-9b (esta ficha) | 9B nominales | no disponible | Si (image-text-to-text) | Apache-2.0 | GGUF (PTQ1_0 + FP32), drafter Q8_0 | Distribucion para nodos Lux Network |
| zenlm/zen6-nano-9b | 9B nominales | no disponible | Si | Apache-2.0 | no disponible | Modelo base canonico del que deriva esta ficha |
| zenlm/zen6-nano-9b-mlx | 9B nominales | no disponible | Si | Apache-2.0 | MLX 4 bits | Paquete separado para Apple Silicon |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria PTQ1_0 (1,75 bpw) sobre 202 de los 427 tensores introduce una degradacion de calidad frente al modelo base que no se cuantifica en el texto disponible; debe validarse con `eval_report.json` antes de usar en produccion.
- La model card advierte de que la certificacion de formato emparejado ("paired-format certification") permanece sin verificar.
- El runtime debe soportar explicitamente PTQ1_0; llama.cpp, Ollama y otros motores pueden fallar o requerir versiones concretas.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en contextos largos, por lo que el riesgo de alucinacion y las limitaciones linguisticas no pueden acotarse.
- El nombre del README ("Zen 6 Mini 9B") no coincide con el ID del repositorio ("zen6-nano-9b"), lo que puede generar confusion al referenciar el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que respalde su fiabilidad.
- Aunque la licencia es Apache-2.0, las attributions del proyecto remiten a Zen LM, Hanzo AI y Zoo Labs Foundation; conviene revisar NOTICE antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen6-nano-9b
- Modelo base: https://huggingface.co/zenlm/zen6-nano-9b
- Paquete MLX: https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Checksums: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/LICENSE
- Attributions: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
