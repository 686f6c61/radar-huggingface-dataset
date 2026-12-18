# hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-6bit es una cuantizacion de 6 bits en formato MLX, publicada por el usuario hletrd, del modelo hletrd/kanana-2-o-1.3b-Uncensored, una variante "uncensored" de la familia Kanana 2 de 1.300 millones de parametros. El modelo es solo de texto: la model card indica que los codificadores de vision y audio han sido omitidos en esta cuantizacion, y que la arquitectura subyacente se etiqueta como step3p5.

La cuantizacion emplea 6 bits con group_size=64, con embed_tokens y lm_head mantenidos en 8 bits, y requiere mlx-lm >= 0.31.3. El repositorio ocupa 1,3 GB y esta pensado para ejecutar el modelo en Apple Silicon mediante el framework MLX, con un equilibrio entre tamano y fidelidad numerica: frente al build de 8 bits (1,55 GB) la perdida media de KL pasa de 0,001771 a 0,004932, mientras que el build de 4 bits sube a 0,044819.

Es relevante para desarrolladores que quieran desplegar en local un modelo conversacional bilingue coreano-ingles de tamano pequeno, con licencia abierta Kanana Open License, y que necesiten una variante sin filtros de contenido para investigacion o aplicaciones donde el modelo base resulta demasiado restrictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta step3p5); solo texto, sin codificadores de vision ni audio en esta cuantizacion |
| Parametros totales | 1.300 millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (group_size=64), embed_tokens y lm_head en 8-bit |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (license_name: kanana-open-license, license: other) |
| Formato de pesos | safetensors (formato MLX), repositorio de 1,3 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta step3p5 y de indicar que el modelo base incluye codificadores de vision y audio que aqui se omiten, de modo que esta build es estrictamente de texto. El modelo base es hletrd/kanana-2-o-1.3b-Uncensored, una variante "uncensored" de la familia Kanana 2 de 1.300 millones de parametros, con soporte para coreano e ingles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. La unica informacion tecnica concreta de esta build es el proceso de cuantizacion: 6 bits con group_size=64 y capas de embedding y salida en 8 bits, validada con mlx-lm 0.31.3 contra una referencia MLX BF16 sobre tres conjuntos de evaluacion (WikiText-2, Chat y un conjunto bilingue Held-out).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y generacion de codigo: no hay documentacion especifica en la model card, no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a coreano e ingles.
- Variante "uncensored": el autor la presenta como una version sin los filtros de contenido del modelo original.
- Sin capacidades de vision ni audio en esta cuantizacion (codificadores omitidos).

## Casos de uso

- Despliegue local en Apple Silicon: el formato MLX y el tamano de 1,3 GB permiten ejecutar el modelo en un Mac con mlx-lm >= 0.31.3 mediante un unico comando de generacion, sin GPU dedicada ni servicios en la nube.
- Prototipado de chatbots bilingues coreano-ingles: el modelo esta entrenado para ambos idiomas y su tamano reducido permite iterar rapidamente en entornos de desarrollo con poca memoria.
- Investigacion sobre alineacion y censura: al tratarse de una variante uncensored, es util para estudiar el comportamiento de modelos sin filtros de contenido y comparar respuestas frente al modelo original.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye datos de KL y top-1 frente a BF16 para los builds de 3, 4, 6 y 8 bits, lo que lo convierte en un caso practico para medir el impacto de la cuantizacion en modelos pequenos.
- Generacion de texto en aplicaciones con restricciones de memoria: el build de 6 bits (1,27 GB) ofrece una perdida media de KL de 0,004932, muy inferior a la del build de 4 bits (0,044819), lo que lo hace adecuado cuando se necesita fidelidad sin renunciar a un tamano reducido.
- Educacion y demos offline: al ejecutarse localmente sin dependencias de red, sirve para demostraciones de inferencia en entornos sin conexion o con requisitos de privacidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a MLX BF16 (KL y top-1) sobre WikiText-2 (80x512), Chat (33x512) y un conjunto bilingue Held-out (39x512), medidas con mlx-lm 0.31.3:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio | Respuestas |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1,55 GB | 0,002152 / 97,51% | 0,001334 / 98,17% | 0,001827 / 97,69% | 0,001771 | 6/7 |
| MLX 6-bit | 1,27 GB | 0,005247 / 95,83% | 0,004215 / 96,86% | 0,005333 / 96,11% | 0,004932 | 6/7 |
| MLX 4-bit | 0,98 GB | 0,042427 / 88,96% | 0,039666 / 90,67% | 0,052364 / 88,43% | 0,044819 | 6/7 |
| MLX 3-bit | 0,84 GB | 0,229463 / 75,38% | 0,226546 / 77,77% | 0,296489 / 74,37% | 0,250833 | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,3 GB en disco y la build de 6 bits pesa 1,27 GB, por lo que el modelo cabe holgadamente en memoria unificada de equipos Apple Silicon.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips de la serie M); no hay soporte documentado para GPU NVIDIA en esta build.
- Cabe en consumer GPU: no aplica en el sentido habitual; esta pensado para Mac con memoria unificada, no para GPU dedicadas.
- Opciones de despliegue: mlx-lm >= 0.31.3, con el comando `python -m mlx_lm generate --model hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit --prompt "..."`. No hay builds GGUF, vLLM, TGI u Ollama documentadas en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-6bit | 1.300 M | No disponible | MLX 6-bit (safetensors) | Kanana Open License | Hugging Face (64 descargas) |
| kanana-2-o-1.3b-Uncensored-MLX-8bit | 1.300 M | No disponible | MLX 8-bit (safetensors) | Kanana Open License | Hugging Face |
| kanana-2-o-1.3b-Uncensored-MLX-4bit | 1.300 M | No disponible | MLX 4-bit (safetensors) | Kanana Open License | Hugging Face |
| kanana-2-o-1.3b-Uncensored (base) | 1.300 M | No disponible | No disponible | Kanana Open License | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina los filtros de contenido del modelo original, por lo que puede generar respuestas inapropiadas, ofensivas o peligrosas; no es adecuada para produccion orientada al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no hay datos especificos en la model card, pero al tratarse de un modelo de 1.300 millones de parametros el riesgo es alto en tareas de conocimiento factual.
- Cobertura linguistica limitada a coreano e ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La cuantizacion de 6 bits introduce una perdida media de KL de 0,004932 frente a BF16, con un top-1 de 95,83% en WikiText-2; aceptable para uso general pero no identica al modelo original.
- Restricciones de licencia: la Kanana Open License Agreement (license: other) puede imponer condiciones al uso comercial; es necesario revisar LICENSE, AIHUB_DATASETS.md y NOTICE antes de desplegar.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No hay soporte documentado para vision ni audio en esta build, aunque el modelo base pudiera incluirlos.
- El modelo tiene un uso muy reducido (64 descargas, 0 likes), por lo que no hay validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Build MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Benchmarks: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Precisión por tamano: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/LICENSE
- Datasets AIHUB: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/AIHUB_DATASETS.md
- Aviso legal: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/NOTICE
