# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit es una conversion cuantizada a 6 bits, en formato MLX, del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicado por el usuario divinetribe. El objetivo de esta publicacion no es entrenar un modelo nuevo, sino ofrecer una version optimizada para Apple Silicon que conserva intacta la torre de vision del modelo original, de modo que pueda ejecutarse en Macs con memoria unificada de 16 GB o mas mediante mlx-vlm o LM Studio.

El modelo subyacente emplea la arquitectura Qwen3_5ForConditionalGeneration (familia qwen3_5) con 9.700 millones de parametros y una tarea declarada de image-text-to-text, es decir, comprension conjunta de imagen y texto. La cuantizacion aplicada es de 6 bits con tamano de grupo 64, lo que reduce el peso del repositorio a 8,2 GB repartidos en dos shards y 1260 tensores, manteniendo, segun el autor, una calidad cercana a 8 bits.

Su relevancia actual reside en que permite desplegar localmente un modelo multimodal de casi 10.000 millones de parametros en hardware de consumo de Apple sin depender de la nube, con un rendimiento medido de aproximadamente 75 tokens por segundo y un pico de memoria de 9,1 GB en un MacBook Pro M5 de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (familia qwen3_5), multimodal con torre de vision |
| Parametros totales | 9,7B (segun la model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (MLX); existe build GGUF del mismo autor para otras plataformas |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | safetensors en formato MLX, 1260 tensores, 8,2 GB en 2 shards |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, una arquitectura de la familia qwen3_5 orientada a generacion condicional multimodal. El repositorio es una conversion de pesos, no un entrenamiento: se ha transformado el modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 a formato MLX y se ha cuantizado a 6 bits con tamano de grupo 64, manteniendo la torre de vision sin modificar. La conversion se realizo con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas del modelo base (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. El sufijo del nombre del modelo base (lgb6a0-2n-12-04-2026) sugiere un identificador interno de experimento, pero no se detalla su significado.

## Capacidades

- Generacion de texto y comprension de imagenes en un unico pipeline image-text-to-text.
- Razonamiento aritmetico basico: en la prueba del autor, respondio correctamente a "17 x 23" con el resultado 391.
- Descripcion de imagenes: identifico formas, colores y texto en una imagen de prueba (circulo rojo, cuadrado azul y texto), aunque cometio un error menor de transcripcion ("MX42" en lugar de "MLX 42").
- Modo solo texto: funciona con `num_images=0` y sin argumento de imagen.
- Conversacional: etiquetado como conversational en los tags del repositorio.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar preguntas sobre imagenes directamente en un Apple Silicon con 16 GB o mas de memoria unificada, sin conexion a internet ni costes de API, usando mlx-vlm o LM Studio con motor MLX.
- Descripcion y etiquetado de imagenes en flujos personales o de pequeno equipo: con 75,1 tokens/s incluso con imagen y un pico de 9,1 GB, es viable procesar lotes moderados de imagenes para generar descripciones o metadatos en un portatil.
- Prototipado de aplicaciones de vision-lenguaje: al ser un modelo de 9,7B en 6 bits, permite iterar sobre prompts y pipelines multimodales en local antes de escalar a un despliegue en servidor.
- Analisis de capturas de pantalla y documentos con texto: la prueba del autor muestra que el modelo transcribe y describe texto presente en imagenes, util para extraer informacion de capturas o diagramas sencillos.
- Chat conversacional con soporte de imagen: el tag conversational y el pipeline image-text-to-text permiten construir un asistente que alterna turnos de texto e imagen con `apply_chat_template`.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de la cuantizacion a 6 bits (group size 64) frente al modelo base o a builds GGUF en tareas de texto y vision.
- Uso en entornos sin GPU Nvidia: al estar en formato MLX, cubre el nicho de Macs donde las alternativas GGUF o CUDA no son la via natural de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta pruebas cualitativas y metricas de velocidad en un MacBook Pro M5 de 128 GB con decodificacion greedy:

| Prueba | Resultado | Estado |
|---|---|---|
| Texto: "17 x 23" | 391 | Correcto |
| Vision: descripcion de formas y texto | Descripcion correcta con error menor de transcripcion ("MX42" por "MLX 42") | Parcial |
| Velocidad solo texto | 75,2 tokens/s | Medido |
| Velocidad con imagen | 75,1 tokens/s | Medido |
| Memoria pico | 9,1 GB | Medido |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor indica Mac Apple Silicon (M1 o posterior) con 16 GB o mas de memoria unificada; el pico medido durante la prueba fue de 9,1 GB.
- GPU recomendadas: Apple Silicon M1 o superior; la prueba de referencia se ejecuto en un MacBook Pro M5 de 128 GB.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con 16 GB o mas. Para Windows, Linux, Nvidia o AMD el autor recomienda el build GGUF del mismo modelo.
- Opciones de despliegue: mlx-vlm (Python, `pip install -U mlx-vlm`) y LM Studio con motor MLX en Mac. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: 75,2 tokens/s en texto y 75,1 tokens/s con imagen, en decodificacion greedy sobre el M5 de 128 GB de la prueba.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica alternativa documentada es el propio build GGUF del mismo autor (divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF), orientado a Windows, Linux, Nvidia y AMD, frente a este repositorio MLX-6bit orientado a Apple Silicon; no se detallan sus parametros de cuantizacion ni su rendimiento.

| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento |
|---|---|---|---|---|---|
| Este repositorio (MLX 6-bit) | 9,7B | no disponible | other | Apple Silicon (mlx-vlm, LM Studio) | 75,2 tok/s texto, 75,1 tok/s con imagen; 9,1 GB pico |
| Build GGUF del mismo autor | no disponible | no disponible | other | Windows, Linux, Nvidia, AMD | no disponible |
| Modelo base allenai/LitAgent-Single-SFT-9B | 9,7B (segun model card) | no disponible | other | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parametros (9,7B) figura como no verificado en la informacion de Hugging Face; no debe usarse para inferir el tamano exacto de pesos o VRAM.
- La licencia es "other" heredada del modelo base allenai; no se detallan las condiciones, por lo que el uso comercial requiere revisar los terminos del modelo base antes de desplegar.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion documentado.
- La longitud de contexto no esta disponible, lo que impide planificar cargas con ventanas largas.
- En la prueba de vision el modelo transcribio "MLX 42" como "MX42", lo que indica que la lectura precisa de texto en imagenes puede fallar; conviene validar en tareas de OCR.
- El modelo esta disenado para Apple Silicon; en otras plataformas debe usarse el build GGUF, con caracteristicas y rendimiento no documentados aqui.
- La cuantizacion a 6 bits (group size 64) implica una perdida de calidad frente al modelo base no cuantificado, aunque el autor la describe como cercana a 8 bits; no hay benchmarks que lo cuantifiquen.
- El modelo tiene solo 135 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No hay evidencia documentada de soporte de tool calling ni de uso en agentes, pese al nombre "LitAgent" del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
