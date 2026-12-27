# ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct-GGUF

## Resumen

`ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct-GGUF` es una recodificación en formato GGUF de una copia publicada por el mismo autor de `Qwen2.5-7B-Instruct`, el modelo de lenguaje conversacional de 7.615.616.512 parámetros desarrollado originalmente por Qwen (Alibaba). El repositorio contiene un único archivo publicado, `qwen2.5-7b-instruct-q4_k_m.gguf`, de 4.683.073.632 bytes (4,36 GiB) y 4,9132 bits por peso, generado con el convertidor y la herramienta de cuantización de llama.cpp.

El interés de esta ficha es fundamentalmente técnico y de trazabilidad: el autor documenta con detalle el proceso de conversión y cuantización realizado en una máquina de 1 vCPU con 1.993 MB de RAM y sin swap, incluyendo los parches aplicados al convertidor para no materializar en memoria tensores grandes como el `token_embd` de 545 M de parámetros. Es relevante ahora porque ejemplifica cómo producir cuantizaciones GGUF de modelos de 7B en hardware muy limitado, pero también porque el propio autor advierte de que el archivo resultante nunca se ha ejecutado.

La model card contiene además una contradicción relevante en materia de licencia: el campo de licencia declara `proprietary-exclusive-movies-ltd`, mientras que el texto de la propia tarjeta afirma que el espejo conserva la licencia upstream Apache-2.0 de `Qwen/Qwen2.5-7B-Instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-7B-Instruct; no se detalla en la informacion disponible) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4,9132 BPW); intermedio F16 no publicado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Declarada como `proprietary-exclusive-movies-ltd` (campo `license: other`); el texto de la model card indica Apache-2.0 upstream |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen2.5-7B-Instruct`, un transformer de 7.615.616.512 parámetros. Esta ficha no aporta detalles sobre el número de capas, dimensión de atención, mecanismo de atención ni composición del dataset de entrenamiento; esa información corresponde a la model card del modelo base de Qwen y no está recogida en el repositorio descrito.

Lo que sí documenta el repositorio es el pipeline de conversión y cuantización. La fuente son cuatro archivos safetensors que suman 15.231.271.888 bytes, convertidos con `convert_hf_to_gguf.py` en modo `f16` usando `--use-temp-file` (15.237.853.280 bytes, 339 tensores) y posteriormente cuantizados con `llama-quantize` a Q4_K_M con `--max-buffer-size 256`, obteniendo 4.683.073.632 bytes en 820.800 ms de tiempo de pared. La innovación técnica destacable es operativa: el convertidor se ejecutó con un parche que envuelve los tensores de más de 256 MB en `gguf.LazyChunkedTensor`, de modo que el `token_embd` de 545 M de parámetros se convierte en 149 bloques de 1024 filas en lugar de materializarse en float32 (2,18 GB). El parche se validó convirtiendo phi-2 a F16 y comparando byte a byte con la salida del convertidor sin parchear (5.563.095.936 bytes, hash idéntico).

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Hereda las capacidades declaradas del modelo base `Qwen2.5-7B-Instruct`, aunque el repositorio no las detalla explicitamente.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con el ecosistema llama.cpp.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponible en la informacion proporcionada para esta cuantizacion concreta.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `en` del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- **Evaluacion de cuantizaciones GGUF**: el archivo sirve como referencia para medir el impacto de Q4_K_M (4,9132 BPW) frente al modelo base F16 en perplejidad y calidad de generacion, verificando los digests SHA-256 publicados.
- **Inferencia local en CPU**: al ser un GGUF de 4,36 GiB, se puede cargar con llama.cpp u Ollama en equipos sin GPU dedicada, gestionando conversaciones simples en ingles con un modelo de 7B.
- **Reproduccion de pipelines de conversion en hardware minimo**: el repositorio documenta comandos y parches exactos para convertir y cuantizar un 7B en una maquina de 1 vCPU y 2 GB de RAM, util para entornos de CI restringidos o servidores sin memoria.
- **Espejo de trazabilidad y auditoria**: los hashes SHA-256 de los archivos intermedios y finales permiten verificar la cadena de custodia desde los safetensors de origen hasta el GGUF publicado.
- **Prototipado de chatbots en ingles**: integrable en aplicaciones ligeras de atencion al cliente o asistentes conversacionales de un solo turno o multi-turno, siempre que se ejecute primero la validacion de calidad que el autor recomienda.
- **Benchmarking de despliegue con llama.cpp**: util para comparar latencia y memoria de Q4_K_M con otras cuantizaciones y formatos en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el archivo no se ha ejecutado nunca: a 4,36 GiB no cabia en aproximadamente 1,5 GB de memoria disponible en la maquina que lo produjo, por lo que no se ha observado ninguna salida de esta cuantizacion.

## Requisitos de hardware

- **VRAM/RAM para inferencia**: aproximadamente 4,36 GiB para los pesos Q4_K_M, mas el overhead de contexto KV cache; no se han publicado mediciones reales.
- **GPU recomendadas**: no disponibles; el proceso de creacion se realizo en CPU sin GPU.
- **GPU de consumo**: el archivo de 4,36 GiB es compatible en tamaño con GPUs de 8 GB o mas (por ejemplo RTX 3060 8 GB, RTX 4060, RTX 4090), pero no hay pruebas publicadas de ejecucion.
- **Opciones de despliegue**: llama.cpp (referencia del formato), Ollama y cualquier runtime compatible con GGUF; tambien aparece la etiqueta `endpoints_compatible` de Hugging Face.
- **Latencia y throughput**: no disponibles.
- **Nota de conversion**: las banderas `--use-temp-file` y `--max-buffer-size 256` responden a las limitaciones de la maquina de origen; con 16 GB o mas el autor recomienda omitir `--max-buffer-size`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Estado |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct-GGUF | 7.615.616.512 | no disponible | Q4_K_M GGUF | Declarada `proprietary-exclusive-movies-ltd`; texto indica Apache-2.0 upstream | Publicado, no ejecutado por el autor |
| Qwen/Qwen2.5-7B-Instruct (upstream) | 7.615.616.512 | no disponible en esta ficha | Safetensors FP16/BF16 | Apache-2.0 | Referencia oficial |
| ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct (copia del autor) | 7.615.616.512 | no disponible | Safetensors (4 archivos, 15,23 GB) | No disponible | Modelo base del GGUF |

No se dispone de datos comparativos de rendimiento con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- **Archivo no validado**: el autor declara que la cuantizacion nunca se ha ejecutado y recomienda probarla antes de usarla.
- **Contradiccion de licencia**: el campo de metadatos declara `proprietary-exclusive-movies-ltd` y `license: other`, mientras que el texto de la model card afirma que el espejo conserva Apache-2.0 de `Qwen/Qwen2.5-7B-Instruct` y que no se reclama licencia upstream sobre los archivos del repositorio. Esta inconsistencia debe resolverse antes de cualquier uso comercial.
- **Idioma unico**: solo ingles (`en`), sin soporte multilingue declarado.
- **Alucinaciones y sesgos**: no disponibles para esta cuantizacion; heredables del modelo base pero sin documentar aqui.
- **Contexto y tareas avanzadas**: sin datos sobre longitud de contexto, tool calling, agentes o rendimiento en codigo y matematicas.
- **Procedencia**: es una recodificacion no oficial realizada por un tercero (`ExclusiveMoviesOfficial`), no por Qwen; la calidad y fidelidad de los pesos depende del pipeline descrito y no de una verificacion independiente.
- **Tamaño del repo**: 19,9 GB en el Hub, muy superior al archivo publicado de 4,68 GB, lo que sugiere la existencia de otros objetos o revisiones no detallados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct-GGUF
- Modelo base del autor: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct
- Upstream Qwen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
