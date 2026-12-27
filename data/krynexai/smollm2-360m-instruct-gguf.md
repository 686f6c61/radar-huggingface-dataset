# KrynexAI/SmolLM2-360M-Instruct-GGUF

## Resumen
SmolLM2-360M-Instruct-GGUF es el repositorio de cuantizaciones GGUF del modelo SmolLM2-360M-Instruct, publicado por KrynexLabs (KrynexAI). No es un modelo nuevo: recoge conversiones a formato GGUF del checkpoint instruct original de HuggingFaceTB, pensadas para ejecutarse en llama.cpp, LM Studio, Ollama y otros runtimes compatibles con GGUF. El modelo subyacente es un transformer decoder-only de 361.821.120 parametros (aproximadamente 360M), entrenado para tareas de generacion de texto conversacional e instrucciones.

La relevancia de esta publicacion radica en que ofrece 20 variantes de cuantizacion (desde IQ3_XS y Q2_K hasta Q8_0 y F16), generadas con un fichero de calibracion imatrix propio, lo que permite desplegar el modelo en hardware muy limitado, incluidos dispositivos de borde y navegadores mediante transformers.js. Al estar publicado bajo licencia Apache 2.0 y contar con pesos en formatos de baja precision, es util para prototipado rapido, entornos sin GPU y aplicaciones embebidas donde el presupuesto de memoria es minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ3_M, IQ3_XS, IQ4_XS, Q2_K, Q2_K_L, Q3_K_L, Q3_K_M, Q3_K_S, Q3_K_XL, Q4_0, Q4_0_4_4, Q4_K_L, Q4_K_M, Q4_K_S, Q5_K_L, Q5_K_S, Q6_K, Q6_K_L, Q8_0, F16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento
El modelo base SmolLM2-360M-Instruct es un transformer decoder-only de la familia SmolLM2, disponible en tres tamanos (135M, 360M y 1.7B). Segun la model card, la version de 360M se entreno sobre 4 billones de tokens con una combinacion de datasets: FineWeb-Edu, DCLM, The Stack y conjuntos filtrados adicionales. La version instruct se obtuvo mediante supervised fine-tuning (SFT) con datasets publicos y propios, seguido de Direct Preference Optimization (DPO) usando UltraFeedback.

El repositorio de KrynexAI no aporta entrenamiento adicional: solo contiene conversiones y cuantizaciones del checkpoint original, realizadas a partir del modelo SmolLM2-360M-Instruct y de un fichero de calibracion `SmolLM2-360M-Instruct.imatrix`. Las cuantizaciones incluyen metodos de la familia K-quant y i-quant de llama.cpp, disenados para reducir el tamano de los pesos con perdida acotada de calidad.

## Capacidades
- Generacion de texto conversacional en ingles, con soporte de plantillas de chat (`<|im_start|>` / `<|im_end|>`, segun el ejemplo de llama.cpp de la model card).
- Instrucciones generales: reescritura de texto, resumen y respuesta a preguntas, segun la model card del modelo base.
- Razonamiento basico y conocimiento general, con mejoras respecto a SmolLM1 en seguimiento de instrucciones, conocimiento y razonamiento (segun la model card).
- Soporte de function calling: la model card indica que la version instruct soporta function calling para el modelo de 1.7B; para el de 360M no se detalla explicitamente.
- Ejecucion en entornos ligeros: llama.cpp, LM Studio, Ollama y transformers.js.
- Capacidad multilingue limitada: el unico idioma declarado es ingles (`en`).

## Casos de uso
- Prototipado de asistentes conversacionales en local: permite validar prompts, plantillas de chat y flujos de dialogo con un modelo de 360M en CPU, sin necesidad de GPU ni de servicios externos.
- Inferencia en dispositivos de borde: las variantes Q2_K, Q3_K_S o IQ3_XS reducen el peso a cientos de megas, lo que permite ejecutar el modelo en Raspberry Pi, telefonos o portatiles antiguos para tareas de generacion de texto acotadas.
- Aplicaciones web en cliente con transformers.js: el tag `transformers.js` y el formato GGUF/quantizado permiten integrar generacion de texto en el navegador para asistentes o demos interactivas.
- Clasificacion y etiquetado ligero de texto en pipelines: con prompts cerrados de pocas lineas, el modelo puede usarse como generador de etiquetas o respuestas cortas en procesos batch sobre grandes volumenes de texto en ingles.
- Generacion de respuestas cortas para chatbots de bajo coste: en escenarios donde la latencia y el coste importan mas que la calidad, un modelo de 360M cuantizado a Q4_K_M ofrece respuestas rapidas en CPU con un consumo de memoria minimo.
- Base para fine-tuning experimental: al ser un modelo pequeno y con licencia Apache 2.0, sirve como punto de partida para experimentos de ajuste o para comparar tecnicas de cuantizacion (imatrix frente a cuantizacion estandar) en entornos academicos.
- Evaluacion de runtimes GGUF: el repositorio ofrece 20 variantes del mismo modelo, lo que permite medir el impacto de cada cuantizacion en calidad, latencia y memoria en llama.cpp o LM Studio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card se corta antes de la seccion de evaluacion, y no se incluyen tablas con metricas como MMLU, HumanEval o GSM8K para este repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano de pesos, el modelo tiene 361.821.120 parametros; las variantes Q2_K ocuparian del orden de 150-250 MB, Q4_K_M del orden de 250-400 MB, Q8_0 del orden de 400-500 MB y F16 del orden de 700-800 MB. Estas cifras son estimaciones basadas en el numero de parametros y no en datos publicados por el autor.
- GPU recomendadas: al ser un modelo de 360M, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) puede ejecutarlo con holgura; tambien es viable en CPU y en entornos Apple Silicon.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, y tambien en CPU.
- Opciones de despliegue: llama.cpp (el ejemplo de la model card usa `llama-cli`), LM Studio, Ollama, transformers.js y transformadores con los pesos originales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrynexAI/SmolLM2-360M-Instruct-GGUF (este repo) | 361.821.120 | no disponible | en | apache-2.0 | Hugging Face, 20 variantes GGUF |
| HuggingFaceTB/SmolLM2-360M-Instruct (modelo base) | 360M | no disponible | en | apache-2.0 | Hugging Face, safetensors |
| SmolLM2-135M-Instruct | 135M | no disponible | en | apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | no disponible | en | apache-2.0 | Hugging Face |

La comparativa se limita a la familia SmolLM2, ya que no se han proporcionado datos de otros modelos de tamano similar en la informacion disponible. El repositorio de KrynexAI se distingue del modelo base por ofrecer exclusivamente cuantizaciones GGUF con imatrix, mientras que el checkpoint original se distribuye en safetensors y con el pipeline completo de transformers.

## Limitaciones y advertencias
- Modelo de 360M parametros: la capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparacion con modelos de mayor tamano; es esperable una tasa alta de alucinaciones en preguntas factuales o de conocimiento abierto.
- Solo idioma ingles: el tag de idioma es `en`, por lo que el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sera pobre.
- Longitud de contexto no disponible: no se especifica en la informacion proporcionada, por lo que no debe asumirse una ventana amplia para conversaciones largas o documentos extensos.
- Function calling: la model card menciona soporte de function calling para la version de 1.7B, no para la de 360M; no debe asumirse que el modelo de 360M lo soporte de forma fiable.
- Cuantizaciones agresivas: las variantes Q2_K, Q3_K_S e IQ3_XS reducen el tamano a costa de calidad; para tareas sensibles conviene usar Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y de los datasets de entrenamiento (FineWeb-Edu, DCLM, The Stack, UltraFeedback, entre otros) para usos concretos.
- Repositorio de terceros: este repositorio no es la publicacion oficial de HuggingFaceTB; la arquitectura, el entrenamiento y las evaluaciones pertenecen a los autores originales de SmolLM2. Las cuantizaciones no han sido evaluadas en la informacion disponible.
- Fecha de creacion muy reciente (2026-12-27) con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/KrynexAI/SmolLM2-360M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio GitHub de SmolLM: https://github.com/huggingface/smollm
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Recetas de ajuste en alignment-handbook: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
