# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantizacion en 4 bits para MLX del checkpoint MiMo-V2.6-Distill-Qwen-9B, publicado por el usuario divinetribe. El modelo original lo desarrolla el equipo MiMo de Xiaomi mediante ajuste supervisado (SFT) sobre Qwen3.5-9B, entrenado con datos generados por MiMo que cubren codigo, tareas de agente, codigo visual y ciberseguridad. Esta version concreta es un trabajo de conversion: mantiene el torre de vision intacto y comprime los pesos para que el modelo quepa en equipos Apple Silicon de 8 GB.

Arquitectura `Qwen3_5ForConditionalGeneration`, con un torre de vision `qwen3_5_vision` conectado a un decodificador de texto `qwen3_5_text`. Son 9.409.813.744 parametros (9,4B) y el repositorio ocupa 6,0 GB con pesos safetensors en formato MLX (5,059 bits por peso en media, precision mixta y group size 64).

Es relevante porque permite ejecutar localmente, en hardware de consumo Apple, un modelo multimodal capaz de leer imagenes y escribir codigo, con licencia MIT. La model card cita 61,1 (avg@3) en SWE-bench Verified para el checkpoint SFT de origen, por encima del 60,0 de su base Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (torre de vision `qwen3_5_vision` + decodificador de texto `qwen3_5_text`) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX, precision mixta, group size 64, 5,059 bits por peso; existen builds bf16 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria mlx-vlm |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal denso. La torre de vision `qwen3_5_vision` procesa imagenes y alimenta al decodificador de texto `qwen3_5_text` de la familia Qwen3.5. El checkpoint original se construyo por ajuste supervisado de Qwen3.5-9B sobre datos generados por el propio equipo MiMo, con cobertura de codigo, tareas generales de agente, codigo visual y ciberseguridad. El informe tecnico citado en la model card se titula *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement* (equipo MiMo de Xiaomi, 2026), aunque la model card no detalla el volumen de tokens ni la composicion exacta del dataset.

La innovacion de esta ficha concreta es la cuantizacion: el autor mantiene las capas sensibles a mayor precision dentro de un esquema mixto de 4 bits, conserva el torre de vision y valida el resultado con una prueba de lectura de pose sobre una imagen real. El modelo sigue leyendo correctamente la translucidez, el numero de extremidades y la postura, lo que indica que la compresion no degrada la ruta visual de forma apreciable en esa prueba. No se documentan tecnicas como decodificacion especulativa ni attention lineal.

## Capacidades

- Generacion de texto y razonamiento general sobre la base Qwen3.5-9B.
- Generacion de codigo y resolucion de tareas de ingenieria de software reales (el checkpoint de origen se evalua en SWE-bench Verified).
- Vision: descripcion de imagenes, lectura de figuras y poses, generacion de alt-text para imagenes de producto e interfaz.
- Lectura de capturas de pantalla y conversion a codigo.
- Soporte de tareas de agente y razonamiento multi-paso (etiquetado agentic en el modelo de origen).
- Capacidades de ciberseguridad, segun los datos de entrenamiento del checkpoint original.
- Entrada image-text-to-text mediante `mlx-vlm`; modo solo texto con `num_images=0`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking explicito ni soporte de audio.

## Casos de uso

- Desarrollo asistido en local sobre Mac: el modelo escribe y revisa codigo directamente en el portatil, sin enviar el codigo a un servicio externo, gracias a su licencia MIT y a su tamano de 6 GB.
- Correccion de issues de repositorios: con el rendimiento de referencia en SWE-bench Verified (61,1 avg@3 en el checkpoint de origen), es adecuado para flujos de agente que leen un issue, localizan el fallo y proponen un parche.
- Control de calidad de vision por pose: tal como documenta la model card, puede verificar si una figura dibujada sobre una escena de camara tiene el numero correcto de extremidades y una postura anatomicamente plausible, util en videojuegos de movimiento o entrenamiento fisico.
- Generacion de alt-text accesible: procesa imagenes de producto e interfaz y produce descripciones textuales para catalogos o paneles de accesibilidad.
- Conversion de capturas de pantalla a codigo: lee una UI capturada y devuelve el marcado o los componentes correspondientes, util para prototipado rapido.
- Asistente de codigo integrado en el IDE en equipos de 8 GB: el build de 4 bits es el mas pequeno del autor y esta pensado expresamente para maquinas con esa memoria.
- Analisis de seguridad de codigo: los datos de entrenamiento del checkpoint original incluyen ciberseguridad, por lo que puede apoyar revisiones de vulnerabilidades en pipelines locales.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe tecnico de MiMo-V2.6 citado en la model card. El resto de cifras del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluacion internos del autor y no leaderboards externos. La cuantizacion a 4 bits puede desplazar ligeramente estos resultados; no se han publicado mediciones del build de 4 bits en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 6 GB de pesos, mas overhead de ejecucion; el autor indica que este build esta pensado para maquinas de 8 GB.
- Hardware objetivo: Apple Silicon con MLX (Mac con memoria unificada de 8 GB o superior). No hay soporte documentado para CUDA en este repositorio.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este build; requeriria otra conversion de pesos.
- Cabe en GPU de consumo Apple; en GPU dedicada de consumo no se documenta.
- Despliegue: libreria `mlx-vlm` (carga con `mlx_vlm.load` y generacion con `mlx_vlm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (esta ficha) | 9,4B | no disponible | SWE-bench Verified 61,1 (checkpoint de origen) | MIT | Hugging Face, MLX |
| MiMo-V2.6-Distill-Qwen-9B (bf16) | 9,4B | no disponible | SWE-bench Verified 61,1 | MIT | Hugging Face |
| MiMo-V2.6-9B-MLX-8bit (mismo autor) | 9,4B | no disponible | no disponible | MIT | Hugging Face, MLX |
| MiMo-V2.6-9B-MLX-bf16 (mismo autor) | 9,4B | no disponible | no disponible | MIT | Hugging Face, MLX |

Las alternativas mas directas son los otros dos builds del mismo autor: el de 8 bits como opcion intermedia y el bf16 como version de maxima calidad. No se dispone de datos de contexto ni de benchmarks especificos de los builds cuantizados.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision; el autor advierte de que las puntuaciones exactas pueden variar respecto al checkpoint original.
- La model card senala un sesgo concreto del modelo: tiende a colocar los brazos bajos en lugar de en guardia alta al leer poses, comportamiento presente tambien en bf16 y 8 bits, por lo que es un rasgo del modelo y no de la cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas.
- Idiomas soportados y longitud de contexto no disponibles: conviene verificar ambos antes de usarlo en produccion multilingue o con documentos largos.
- Las cifras de benchmarks internos del informe (MiMo Code, MiMo Visual Coding) no son evaluaciones externas y deben tratarse con cautela.
- El repositorio solo ofrece pesos MLX; no hay conversion a GGUF ni soporte CUDA documentado, lo que limita el despliegue fuera de Apple Silicon.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el modelo; la responsabilidad del uso recae en el integrador.
- El modelo pertenece al proyecto Claude Code Local del autor; conviene revisar ese contexto antes de integrarlo en un pipeline propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Build bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Build 8 bits: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Checkpoint de origen: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
