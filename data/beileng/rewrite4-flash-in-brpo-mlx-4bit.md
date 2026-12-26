# beileng/rewrite4-flash-in-brpo-mlx-4bit

## Resumen

rewrite4-flash-in-brpo-mlx-4bit es un checkpoint intermedio (Wave 29) de la cuarta generacion de modelos de reescritura de texto en chino de beileng, obtenido mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito concreto es eliminar el "sabor a IA" (去八股) de novelas web, ficcion china y textos de rol, reescribiendo el texto conservando la trama pero eliminando las formulas repetitivas tipicas de los modelos generativos.

El modelo se distribuye en formato MLX 4-bit de cuantizacion afin con `group_size = 64`, pensado para Apple Silicon (Mac), con 7 ficheros safetensors y un repositorio de 32,2 GB. Forma parte de una familia que incluye variantes BF16, NVFP4 y GGUF (Q3_K_M y Q4_K_M), y se apoya en un backend de codigo abierto para localizar el cuerpo de texto y puntuar las frases con un modelo auxiliar.

Es relevante porque representa un caso poco comun de ajuste por refuerzo dedicado a una tarea estetica muy especifica (reduccion de estilomas generativos en chino), y porque publica documentacion tecnica sobre la ruta de entrenamiento, aunque el checkpoint concreto es intermedio y no definitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe), con encoder visual BF16 |
| Parametros totales | 35B (segun el modelo base Qwen4-35B-A3B; el conteo de parametros del repo no esta verificado) |
| Parametros activos | A3B, aproximadamente 3B activos por token (derivado del identificador del modelo base) |
| Longitud de contexto | 16K tokens recomendados; 8K-12K con 36 GB de memoria unificada |
| Tipos de cuantizacion | MLX 4-bit afin, group_size = 64; MoE router y vision encoder en BF16; sin cabecera MTP de decodificacion especulativa |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeto a las condiciones oficiales de Qwen) |
| Formato de pesos | MLX safetensors (7 shards, ~29,9 GiB / 32,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del base Qwen/Qwen4-35B-A3B: mezcla de expertos de 35B parametros totales con unos 3B activos por token, lo que da un coste de inferencia mas cercano a un modelo de 3B que a uno denso de 35B. El checkpoint esta cuantizado en MLX 4-bit afin (`group_size = 64`), manteniendo el router MoE y el encoder visual en BF16; no incluye la cabecera MTP de decodificacion especulativa. El repositorio se etiqueta con pipeline `image-text-to-text` por herencia del base, aunque el uso descrito es exclusivamente textual.

El entrenamiento parte de un modelo SFT y aplica aprendizaje por refuerzo en una fase en linea; las etiquetas `brpo` y `divpo` sugieren metodos de optimizacion de preferencias. Segun la model card, frente al checkpoint SFT el RL reduce los errores logicos y de coherencia de persona en mas de la mitad, refuerza la supresion de estilomas generativos y mejora la eficiencia de razonamiento. La alineacion se realizo con `temperature = 0.85` y `min_p = 0.08`. La ruta completa de entrenamiento y los datos de evaluacion a doble ciego se remiten al informe tecnico del repositorio.

## Capacidades

- Reescritura de texto en chino orientada a eliminar estilomas de IA ("去 AI 味"), sin pretension de creacion ni continuacion.
- Diagnostico de frases basado en marcadores de probabilidad de estilo IA: admite etiquetas `【0.000】`-`【1.000】` producidas por el clasificador jevnovel4/jevnovel3, o `【NA】` si no hay clasificador disponible.
- Procesamiento de parrafos de 800 a 3000 caracteres en una sola pasada, con segmentacion por escenas en capitulos largos.
- Modo conversacional de un solo turno `user`: no usa rol `system`; la instruccion se concatena desde `INSTRUCTION.txt`.
- Campos de razonamiento interno en la generacion, con etiquetas think gestionadas por la interfaz de `mlx-lm`.
- Capacidad multimodal declarada en metadatos (`image-text-to-text`) por herencia del base; no se documenta su uso en la model card.
- No se documenta soporte de tool calling, function calling ni flujos de agente multi-paso.

## Casos de uso

- Reescritura de capitulos de novela web: el modelo recibe capitulos segmentados de 800 a 3000 caracteres con marcadores de estilo por frase y devuelve versiones sin formulas repetitivas, adecuado para editoriales digitales y plataformas de ficcion serializada en chino.
- Limpieza de guiones de rol (SillyTavern): el backend oficial integra una conexion directa con SillyTavern, de modo que las respuestas generadas por otro modelo se pasan por rewrite4 para eliminar tics de estilo antes de mostrarlas al usuario.
- Servicio de reescritura por API: `mlx_lm.server` expone un endpoint compatible con OpenAI en local, util para integrar la reescritura en un pipeline de publicacion o en una aplicacion web que necesite un paso de postprocesado estilistico.
- Preprocesado de corpus para entrenamiento: textos generados sinteticamente se pasan por el modelo para reducir patrones de estilo que contaminarian un corpus de ajuste posterior.
- Evaluacion y filtrado editorial: combinado con el clasificador jevnovel, permite medir cuanto texto de un manuscrito tiene huella de generacion y reescribir solo los segmentos con puntuacion alta.
- Prototipado local en Mac: con 48 GB de memoria unificada se puede ejecutar con 16K de contexto sin GPU dedicada, lo que sirve para pruebas de investigacion sobre estilometria antes de desplegar la variante NVFP4 o GGUF en produccion.
- Comparativa de metodos de RL: al publicarse como checkpoint intermedio con informe tecnico y ejemplos lado a lado, es utilisable como referencia experimental en estudios sobre optimizacion de preferencias aplicada a estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card refiere unicamente evaluaciones a doble ciego comparando el checkpoint RL con el SFT, con afirmaciones cualitativas (reduccion de errores logicos y de coherencia de persona en mas de la mitad), sin cifras concretas en los datos suministrados. El informe tecnico del repositorio puede contenerlas.

## Requisitos de hardware

- Memoria: el repositorio ocupa 32,2 GB (7 shards, ~29,9 GiB); se recomienda un Mac con 48 GB o mas de memoria unificada para cargar el modelo con 16K de contexto.
- Con 36 GB de memoria unificada el modelo funciona con ventanas de 8K a 12K tokens.
- Hardware objetivo: Apple Silicon (series M); no es un formato para GPU NVIDIA, donde corresponden las variantes NVFP4 o GGUF.
- Para NVIDIA y consumo general, las variantes GGUF Q4_K_M y Q3_K_M estan orientadas a hardware de consumo, y NVFP4 a despliegues de alta concurrencia con mucha VRAM.
- Despliegue: `mlx-lm` (version con soporte `qwen4_moe`, instalacion desde el PR 2141 si la version de PyPI no lo incluye), LM Studio y oMLX. No se menciona vLLM, TGI ni Ollama para este formato.
- Parametros de muestreo recomendados para reproducir el rendimiento de entrenamiento: `temperature = 0.85`, `min_p = 0.08`, `top_p = 1.0`, `top_k = -1`, `repetition_penalty = 1.0`, `max_tokens = 10240`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-mlx-4bit | 35B MoE, ~3B activos | 16K recomendado | MLX 4-bit, Apple Silicon | Apache-2.0 | Checkpoint RL intermedio, solo chino |
| rewrite4-flash-in-brpo-bf16 | 35B MoE, ~3B activos | no disponible | BF16, para re-microajuste y cuantizacion propia | Apache-2.0 | Mismo base, sin cuantizar |
| rewrite4-flash-in-brpo-nvfp4 | 35B MoE, ~3B activos | no disponible | NVFP4, GPU con VRAM alta | Apache-2.0 | Orientado a concurrencia alta |
| rewrite4-flash-in-brpo-q4km / q3km | 35B MoE, ~3B activos | no disponible | GGUF, GPU de consumo | Apache-2.0 | Alternativas para hardware no Apple |
| Qwen/Qwen4-35B-A3B | 35B MoE, ~3B activos | no disponible | Base generalista | Apache-2.0 | Modelo base sin el ajuste de reescritura |

Comparativa con modelos externos de reescritura en chino: no disponible en la informacion suministrada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (Wave 29) de una fase de RL en curso, no una version final; la calidad puede variar respecto a checkpoints anteriores o posteriores de la coleccion.
- Uso previsto exclusivamente en chino; otros idiomas no estan soportados ni evaluados.
- La model card prohibe explicitamente usos ilegales o contrarios a normas; el modelo se presenta como herramienta de investigacion.
- Los pesos siguen Apache-2.0, pero el texto indica que las condiciones especificas se rigen por la politica oficial de Qwen, lo que debe revisarse antes de uso comercial.
- Es un modelo de reescritura, no de creacion ni de continuacion: forzarlo a tareas generativas fuera de dominio no esta evaluado.
- La temperatura baja es obligatoria para reproducir la alineacion; subirla provoca incoherencia de persona y reaparicion de formulas generativas.
- No usa rol `system`; concatenar mal `INSTRUCTION.txt` (que ya termina con la marca de inicio de texto original) degrada el resultado.
- Los marcadores de estilo por frase dependen de un clasificador externo (jevnovel4/3); si no esta desplegado, hay que usar `【NA】`, con menor calidad de diagnostico.
- Riesgo de alucinacion y de alteracion de detalles de la trama no medido con cifras en la informacion disponible; conviene revisar los capitulos reescritos antes de publicar.
- No se documenta soporte de tool calling ni capacidad de agente; no es adecuado para flujos instrumentados.
- El pipeline declarado es `image-text-to-text`, pero no hay documentacion de uso multimodal en la model card; tratarlo como modelo de texto.
- El conteo total de parametros del repositorio figura como no verificado, por lo que las estimaciones de VRAM deben derivarse del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit
- Informe tecnico: https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit/blob/main/EXAMPLES.md
- Backend de reescritura en GitHub: https://github.com/bei-leng/rewrite
- Coleccion de checkpoints intermedios: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante BF16: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Clasificador jevnovel4: https://huggingface.co/beileng/jev-novel-4-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
