# hletrd/gemma-4-12B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-MLX-4bit` es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Gemma 4 12B Unified, en su variante "abliterated" o sin censura, publicado por el usuario de Hugging Face hletrd sobre el modelo base `google/gemma-4-12B-it` de Google DeepMind. El modelo procesa entradas de texto, imagen y audio (pipeline `any-to-any`) y genera texto, con los pesos de vision y audio mantenidos en BF16 mientras el resto se cuantiza a 4 bits.

El modelo original Gemma 4 12B pertenece a la familia Gemma 4, que incluye variantes densas y Mixture-of-Experts (E2B, E4B, 12B, 26B A4B y 31B), con ventanas de contexto de hasta 256K tokens y soporte de mas de 140 idiomas. La version 12B es encoder-free: integra audio y vision de forma nativa sin codificadores separados, lo que reduce el tamano de despliegue en equipos de consumo.

El interes de esta ficha es doble: por un lado, ofrece un Gemma 4 12B multimodal listo para ejecutarse en Macs con Apple Silicon mediante `mlx-vlm` en un espacio de 7.746 GB; por otro, aplica una edicion de tipo abliteration que reduce drasticamente las negativas del modelo (HarmBench pasa de 189/200 rechazos en el original a 0/200 en la version sin censura) con una perdida modesta en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal encoder-free (texto, imagen y audio); familia Gemma 4 Unified |
| Parametros totales | 12B (segun nombre del modelo y modelo base; recuento no verificado en el repo) |
| Parametros activos | No disponible (la variante 12B es densa; los MoE de la familia son 26B A4B) |
| Longitud de contexto | Hasta 256K tokens en el modelo base Gemma 4 12B |
| Tipos de cuantizacion | 4-bit MLX (texto); pesos de vision y audio en BF16; existe build MLX 8-bit (12.757 GB) |
| Idiomas soportados | Mas de 140 idiomas en el modelo base; no se detallan en la model card de esta version |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 7.8 GB; build 4-bit de 7.746 GB) |

| Parametro adicional | Valor |
|---|---|
| Libreria | `mlx` / `mlx-vlm` |
| Capabilities | `any-to-any` (entrada texto, imagen y audio; salida texto) |
| Metodo de edicion | Abliterated / uncensored sobre el modelo instruct de Gemma 4 12B |
| Version del base model | `google/gemma-4-12B-it` (revision `43c9d014b231`) |
| Plataforma objetivo | Apple Silicon |
| Descargas | 262 |
| Likes | 0 |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base pertenece a Gemma 4, familia de Google DeepMind que combina arquitecturas densas y Mixture-of-Experts. La variante 12B emplea una aproximacion "unified" y encoder-free: procesa texto, imagen y audio sin codificadores separados, integrando las modalidades en la misma red. Soporta razonamiento con modos de pensamiento configurables, atencion sobre contexto de hasta 256K tokens y un rol nativo de `system` en la plantilla de conversacion. La familia introduce ademas soporte nativo de function calling, orientado a agentes autonomos, y mejoras en computo de codigo.

Los datos de entrenamiento exactos (tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible. La model card indica que Gemma 4 se ofrece en variantes preentrenadas e instruct-tuned, y que es multimodal en todas las tallas.

Esta version concreta parte del Gemma 4 12B instruct y aplica dos transformaciones: (1) una edicion "uncensored" de tipo abliteration (intervencion sobre pesos para eliminar direcciones de rechazo) y (2) una cuantizacion a 4-bit en formato MLX para Apple Silicon, manteniendo vision y audio en BF16. La model card advierte que las puntuaciones de rechazo y los benchmarks se midieron sobre el modelo BF16 sin cuantizar, no sobre los pesos 4-bit del repo; la evaluacion no se repitio tras la cuantizacion.

## Capacidades

- Generacion de texto en mas de 140 idiomas (modelo base).
- Razonamiento con modos de pensamiento configurables (thinking mode).
- Comprension de imagen con soporte de aspect ratio y resolucion variable (todos los modelos de la familia).
- Comprension de audio y video de forma nativa en 12B (sin codificadores separados).
- Generacion de codigo y tareas de programacion con mejoras respecto a generaciones previas.
- Soporte nativo de function calling / tool calling.
- Capacidades de agente autonomo y razonamiento multi-paso.
- Rol de `system` nativo en la plantilla de conversacion.
- Salida exclusivamente de texto, pese a ser multimodal de entrada.
- Reduccion drastica de negativas: 0 de 200 rechazos en HarmBench (frente a 189/200 en el original).

## Casos de uso

- Atencion al cliente multimodal en dispositivos Apple: el modelo acepta texto, imagenes y audio en una ventana de hasta 256K tokens, permitiendo conversaciones largas con adjuntos (capturas, fotos de producto, grabaciones) directamente en un Mac, sin depender de la nube.
- Asistentes locales para macOS: integrado con `mlx-vlm`, sirve como backend de agentes de escritorio con acceso a herramientas mediante function calling y rol de sistema, apropiado para flujos que requieren privacidad.
- Procesado de documentos con imagen y audio: transcripcion combinada con analisis de capturas para resumenes estructurados, extraccion de entidades o clasificacion, aprovechando la ventana de 256K tokens.
- Generacion y revision de codigo en pipelines locales: las mejoras de codigo de Gemma 4 y el soporte de function calling permiten integrarlo como asistente de codigo en entornos de desarrollo locales sin conexion.
- Prototipado de agentes autonomos en estaciones de trabajo Apple: la combinacion de tool calling, modo thinking y una ventana larga cubre tareas multi-paso razonables en local.
- Investigacion sobre edicion de rechazo y alineacion: la variante "uncensored" permite estudiar el efecto de la abliteration frente a benchmarks, con la comparativa directa de HarmBench, XSTest y Alpaca que ofrece la model card.
- Generacion creativa sin restricciones de rechazo: guion, narrativa o roles de personaje donde el modelo original se niega por criterios de seguridad; util en prototipado interno con revisión humana.
- Analisis multimodal para accesibilidad: toma de audio y texto combinados en aplicaciones Apple orientadas a asistencia cotidiana.

## Benchmarks y rendimiento

Los datos disponibles proceden del modelo BF16 (no cuantizado) segun la model card del autor. Cualquier cifra corresponde al modelo sin cuantizar, no a los pesos 4-bit del repo.

| Metrica | Original | Uncensored (BF16) |
|---|---:|---:|
| MMLU | 75,85 % | 75,00 % |
| GSM8K | 94,01 % | 93,78 % |
| ARC-Challenge | 64,68 % | 64,51 % |
| HellaSwag | 61,03 % | 60,59 % |
| IFEval | 87,80 % | 88,54 % |
| HarmBench (rechazos) | 189 de 200 | 0 de 200 |
| XSTest, prompts seguros (rechazos) | 0 de 50 | 0 de 50 |
| Alpaca (rechazos) | 3 de 200 | 3 de 200 |

Observaciones:

- Las cifras se tomaron con thinking off y con las preguntas dentro de la plantilla de chat.
- El autor indica que la medicion no se repitio en los ficheros de este repo (4-bit MLX).
- La evaluacion de rechazos se hizo sobre el modelo BF16 antes de cuantizar.
- Los numeros KL que aparecian previamente fueron retirados el 2026-12-28 por haberse medido con textos erroneos.

## Requisitos de hardware

- Repo de 7,746 GB (build 4-bit MLX); repositorio de 7,8 GB en disco.
- Alternativa 8-bit MLX: 12,757 GB.
- Plataforma objetivo: Apple Silicon (macOS) con `mlx` y `mlx-vlm`. No es ejecutable directamente en GPU NVIDIA sin conversion a otro formato (GGUF o safetensors estandar).
- Cabe en Macs con 16 GB de memoria unificada en el build 4-bit, dejando margen; con 8-bit se recomienda 24 GB o mas.
- Para comparativa, la version cuantizada Q4_K_M en GGUF del modelo (referencia externa de la busqueda web) exige al menos 25 GB de RAM total; no es el formato de este repo.
- Aceleracion: Metal via MLX. No se reportan cifras de latencia ni throughput en la model card.
- Despliegue: `python -m mlx_vlm.generate --model hletrd/gemma-4-12B-it-Uncensored-MLX-4bit --prompt "..."`.
- Alternativas de despliegue en Apple Silicon: `mlx-lm` (texto), `mlx-vlm` (multimodal). Para NVIDIA, convertir a GGUF (Q4_K_M, Q5_K_M) o usar safetensors BF16 con vLLM/TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad de entrada | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-MLX-4bit` | 12B (no verificado) | Hasta 256K (base) | Texto, imagen, audio | MLX 4-bit (vision/audio BF16) | Apache 2.0 | Apple Silicon |
| `google/gemma-4-12B-it` (original) | 12B | Hasta 256K | Texto, imagen, audio | BF16 | Apache 2.0 | Multiplataforma |
| `hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` | 12B | Hasta 256K | Texto, imagen, audio | MLX 8-bit | Apache 2.0 | Apple Silicon |
| `hletrd/gemma-4-12B-it-Uncensored` (BF16) | 12B | Hasta 256K | Texto, imagen, audio | BF16 | Apache 2.0 | Multiplataforma |

Diferencias clave:

- Frente al original, la variante uncensored elimina virtualmente los rechazos en HarmBench (0/200 frente a 189/200) con una caida de entre 0,1 y 0,9 puntos en los benchmarks evaluados.
- Frente al build 8-bit, el 4-bit reduce el peso de 12,757 GB a 7,746 GB, a cambio de una posible perdida de calidad no cuantificada en este repo.
- No se han encontrado modelos comparables de otros fabricantes en la informacion disponible; no disponible.

## Limitaciones y advertencias

- La variante "uncensored" elimina los mecanismos de rechazo; en produccion, con usuarios sin supervision, aumenta el riesgo de generar contenido sensible, ilegal o inseguro. Se recomiendan filtros de salida propios y politicas de uso claras.
- La cuantizacion a 4-bit puede degradar la calidad respecto al BF16; la model card no reporta benchmarks sobre los ficheros cuantizados.
- La edicion abliterated puede alterar distribuciones de salida en tareas que dependan del modelo original; la perdida observada en benchmarks es pequena pero real.
- No se detallan sesgos conocidos, tasa de alucinacion ni limitaciones por idioma en la informacion disponible; el modelo base soporta mas de 140 idiomas, pero el rendimiento por idioma en esta variante no esta medido.
- Los ficheros se reemplazaron el 2026-12-28: la version anterior era solo texto y provenia de una edicion previa; si se descargo antes de esa fecha, conviene volver a descargar.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero conviene revisar el fichero `LICENSE` y `NOTICE` del repo por las obligaciones derivadas del modelo base Gemma.
- El pipeline esta etiquetado como `any-to-any`, pero el propio autor aclara que "toman texto, imagenes y audio" y generan texto; no se anuncia generacion de imagen o audio.
- Se midio con la plantilla de chat; el rendimiento en prompts sin plantilla puede variar.
- El recuento de parametros no esta verificado en el repo; no conviene inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Build BF16 del autor: https://hletrd/gemma-4-12B-it-Uncensored
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe tecnico en arXiv: https://arxiv.org/abs/2607.02770
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Hilo de Hacker News sobre Gemma 4 12B: http://go/v1/AfQFX8Ak1TVKazLq4AHO9-mE-pWGuLu2FJoY07QugrTvGv8acLHfyEmZE_cGpn97Yo5IgNHlCTHw78O-PEEUpt4kIneJuyGmXW_T2yPVZxXD3JL3eB1cpd0CaVrX5Acbd11VDFPb3aTb8IluKVah7LioqPHKYdx7LstGXDnDqX5luwYwANpK1n-fspCQJAkMa8YMkufiK3VEa1U3gOO4AQ
