# mlboydaisuke/MiniCPM5-1B-MLX-w4h8

## Resumen

MiniCPM5-1B-MLX-w4h8 es una version cuantizada en formato MLX del modelo openbmb/MiniCPM5-1B, publicada por el usuario mlboydaisuke. Se trata de un modelo de generacion de texto de aproximadamente 1.000 millones de parametros (segun el nombre del modelo base) convertido a pesos de 4 bits para las capas lineales del cuerpo y 8 bits para el embedding de tokens y la cabeza de salida, con el objetivo de ejecutarse en Macs con Apple Silicon mediante mlx-lm.

Su relevancia radica en que forma parte del banco de pruebas edge-llm-bench, que compara distintos runtimes (MLX, LiteRT-LM, llama.cpp) ejecutando el mismo modelo con anchos de cuantizacion identicos por grupo de pesos. Esto permite aislar el rendimiento del runtime frente al de la cuantizacion. La licencia es Apache-2.0 y el repositorio ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: llama; base MiniCPM5-1B) |
| Parametros totales | aproximadamente 1.000 millones (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine: 4 bits (group_size 32) en capas lineales del cuerpo, 8 bits (group_size 32) en token embedding y output head, bfloat16 en tensores pequenos (49, como normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base MiniCPM5-1B en la informacion proporcionada. La etiqueta de arquitectura del repositorio es "llama", lo que sugiere una arquitectura transformer de tipo Llama, pero no se confirma en la model card. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: se partio de los archivos de openbmb/MiniCPM5-1B en la revision ac83f813ba7da263c51a9f3ec37c2072597e54af y se aplico `mlx_lm.convert` con cuantizacion afin, usando una regla que asigna 8 bits (group_size 32) a `embed_tokens` y `lm_head`, y 4 bits (group_size 32) al resto de modulos cuantizables. Los anchos de cuantizacion coinciden con los de `minicpm_wi4b32_wi8_afp32.litertlm` de litert-community/MiniCPM5-1B y con los del GGUF `MiniCPM5-1B-Q4_0-head-emb-Q8_0.gguf` de mlboydaisuke/edge-llm-bench-files, lo que permite comparaciones justas entre runtimes.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation, etiqueta conversational).
- Ejecucion en Apple Silicon mediante mlx-lm (version 0.32.2 recomendada).
- Ejecucion en CPU Linux x86_64 con mlx-lm 0.32.2, segun la model card (supero una comprobacion funcional basica de cuatro preguntas cortas).
- Compatible con el banco de pruebas edge-llm-bench para comparar runtimes.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de runtimes en Apple Silicon: el modelo esta disenado especificamente para edge-llm-bench, de modo que un desarrollador puede medir latencia y throughput de MLX frente a LiteRT-LM y llama.cpp con cuantizaciones equivalentes, aislando el efecto del runtime.
- Prototipado local en Mac: con `mlx_lm.generate` se pueden generar hasta 256 tokens por peticion en un Mac con Apple Silicon sin depender de la nube, adecuado para pruebas rapidas de prompts y generacion de texto.
- Aplicaciones de texto conversacional de baja huella: al ocupar 0,9 GB y usar 4 bits en el cuerpo, es viable en equipos con memoria unificada limitada para tareas de chat sencillo o generacion de texto breve.
- Validacion de pipelines de cuantizacion: la receta de cuantizacion (4 bits cuerpo, 8 bits embedding y cabeza) sirve como referencia reproducible para equiparar modelos entre formatos y verificar que las metricas de calidad no se degradan.
- Despliegue en CPU Linux x86_64: segun la model card, funciona con mlx-lm 0.32.2 en Linux x86_64 para comprobaciones funcionales basicas, util en entornos de CI o servidores sin GPU.
- Base para experimentos de investigacion sobre cuantizacion mixta: comparar el impacto de 8 bits en embedding y output head frente a cuantizaciones uniformes de 4 bits en modelos de 1.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion funcional basica en la que el modelo respondio correctamente a cuatro preguntas cortas con mlx-lm 0.32.2 en CPU Linux x86_64.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,9 GB, por lo que la inferencia requiere aproximadamente 1 GB de memoria mas el espacio de trabajo del runtime (no cuantificado en la informacion disponible).
- GPU recomendadas: Apple Silicon (Macs con chip M) es el objetivo principal, al usar MLX; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible para GPU NVIDIA/AMD; el formato MLX esta orientado a Apple Silicon, aunque la model card indica ejecucion en CPU Linux x86_64 con mlx-lm.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`); el modelo base tiene equivalentes en LiteRT-LM (litert-community/MiniCPM5-1B) y GGUF (mlboydaisuke/edge-llm-bench-files), pero no se indica soporte de vLLM, Ollama o TGI para esta version.
- Latencia y throughput: no disponibles; el proposito del modelo es precisamente medirlos en edge-llm-bench.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| MiniCPM5-1B-MLX-w4h8 (este) | ~1.000 M (segun nombre) | 4 bits cuerpo, 8 bits embedding/cabeza | no disponible | Apache-2.0 | MLX |
| MiniCPM5-1B (openbmb) | ~1.000 M (segun nombre) | pesos originales | no disponible | Apache-2.0 | no disponible |
| minicpm_wi4b32_wi8_afp32.litertlm (litert-community) | ~1.000 M (segun nombre) | 4 bits cuerpo, 8 bits embedding/cabeza | no disponible | no disponible | LiteRT-LM |
| MiniCPM5-1B-Q4_0-head-emb-Q8_0.gguf (edge-llm-bench-files) | ~1.000 M (segun nombre) | 4 bits cuerpo, 8 bits embedding/cabeza | no disponible | no disponible | llama.cpp |

Los tres formatos cuantizados comparten exactamente los mismos anchos de cuantizacion, lo que los hace directamente comparables en rendimiento de runtime.

## Limitaciones y advertencias

- La model card advierte de que el repositorio fuente no tenia archivo de licencia; la licencia Apache-2.0 se toma del texto del README del modelo base, no de un archivo LICENSE del origen.
- El modelo esta cuantizado a 4/8 bits, lo que puede degradar la calidad respecto al modelo base en tareas complejas; no se aportan mediciones de esa degradacion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre.
- No hay informacion sobre idiomas soportados, longitud de contexto, sesgos ni tasas de alucinacion.
- El formato MLX limita el despliegue a entornos con soporte de MLX; para otros runtimes debe usarse el modelo base o los equivalentes LiteRT-LM/GGUF.
- Solo se ha validado una comprobacion funcional de cuatro preguntas; no hay evidencia publicada de robustez en produccion.
- El repositorio tiene 41 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-1B-MLX-w4h8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Banco de pruebas edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Equivalente LiteRT-LM: https://huggingface.co/litert-community/MiniCPM5-1B
- Archivos GGUF de comparacion: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
