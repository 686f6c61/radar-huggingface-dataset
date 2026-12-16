# GEHIRNS/melchior-1.0-1.7B-MLX

## Resumen

melchior-1.0-1.7B-MLX es un modelo de generacion de texto de 1,73 mil millones de parametros reales desarrollado por GEHIRNS, publicado en formato MLX para Apple Silicon. Se trata de un fine-tuning por destilacion de Triolet-1.7B (a su vez un reentrenamiento ternario de LFM3-1.7B de Liquid AI) en el que GEHIRNS almacena los embeddings de tokens en forma ternaria, reajusta las escalas y los pesos en coma flotante pequenos, y ensena al modelo su nombre. Es el primer modelo de la linea MAGI de GEHIRNS, orientada a modelos diminutos de alta densidad.

Su relevancia radica en la eficiencia: con pesos ternarios (codigos de 2 bits, 16 por cada U32) y una cache KV de 4 bits, el modelo ocupa 697 MiB (0,68 GiB) en un contexto de 32K, frente a los 3,73 GiB de LFM3-1.7B en BF16, lo que supone 5,5 veces menos memoria y una densidad de capacidad de 2,419 por GiB. El fichero de pesos pesa 462,1 MB y el repositorio completo 0,5 GB.

La arquitectura es de tipo transformer con 24 capas y un vocabulario de 128K tokens. El modelo esta orientado a generacion de texto conversacional en ingles y su licencia es LFM Open v1.0 (lfm1.0), con etiqueta de licencia "other" en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, linea Liquid AI), pesos ternarios |
| Parametros totales | 1.728.801.536 (1,73B reales; el widget del Hub muestra ~0,1B por el empaquetado ternario) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (evaluado a 32K en la model card) |
| Tipos de cuantizacion | Ternaria nativa (-1, 0, +1, una escala por cada 128); cache KV opcional de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open v1.0 (lfm1.0), etiquetada como "other" |
| Formato de pesos | MLX safetensors (libreria mlx, mlx-lm) |
| Modelo base | LISNlab/Triolet-1.7B |
| Tamano del fichero de pesos | 462,1 MB |
| Capas | 24 |
| Vocabulario | 128K tokens |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B de Liquid AI y pasa por Triolet-1.7B de LISN, un reentrenamiento con pesos ternarios (-1, 0, +1 con una escala unica por cada grupo de 128 pesos). GEHIRNS toma los codigos ternarios de Triolet y los conserva, pero almacena tambien el token embedding en la misma forma ternaria, reajusta las escalas y los pesos en coma flotante pequenos mediante destilacion, y ensena al modelo su nombre. Los codigos ternarios son los de Triolet.

El empaquetado ternario usa codigos de 2 bits almacenados 16 por cada entero de 32 bits (U32), lo que explica que el recuento de parametros del Hub (~0,1B) no coincida con el recuento real (1,73B). La model card menciona un modo de razonamiento con etiquetas think, con un maximo de 4.096 tokens de pensamiento antes de forzar la respuesta (hasta 1.536 tokens adicionales). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento (etiquetas think), limitado a 4.096 tokens de pensamiento en la evaluacion.
- Capacidad de codigo y matematicas inferida de los benchmarks evaluados (12 suites del benchmark de GEHIRNS, 42 tareas por suite), aunque no se detallan los nombres de las suites.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.
- Ejecucion en Apple Silicon mediante MLX y mlx-lm.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo cabe en 697 MiB con cache KV de 4 bits a 32K de contexto, lo que permite mantener conversaciones multi-turno largas en equipos Apple Silicon de 16 GB sin competir por memoria con otras aplicaciones.
- Aplicaciones de escritorio con IA embebida: al ocupar menos de 1 GiB en inferencia, puede integrarse en apps nativas de macOS que necesiten generacion de texto sin depender de la nube ni de GPU dedicadas.
- Prototipado rapido de pipelines de generacion: con MLX y mlx-lm, los desarrolladores pueden iterar sobre prompts y flujos conversacionales en un portatil con M2 Pro sin infraestructura adicional.
- Razonamiento con modo think para tareas de analisis breve: el modelo puede dedicar hasta 4.096 tokens a razonar antes de responder, util para clasificacion, extraccion de datos o resumen en ingles.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como caso de estudio de pesos ternarios y cache KV de 4 bits, con metricas publicadas de memoria y rendimiento frente a BF16.
- Despliegue en entornos con restricciones de memoria: escenarios de edge computing en Apple Silicon donde el presupuesto de RAM es inferior a 1 GiB y se requiere un contexto de 32K.
- Fine-tuning ligero o destilacion sobre el modelo base: al estar bajo licencia LFM Open v1.0 y derivar de Triolet, puede servir de punto de partida para adaptaciones especificas en ingles.

## Benchmarks y rendimiento

La model card publica resultados sobre 504 tareas (42 por cada una de las 12 suites del benchmark de GEHIRNS) ejecutadas en un Apple M2 Pro de 16 GB con MLX 0.32.4 y mlx-lm 0.32.2, con modo think activado (maximo 4.096 tokens de pensamiento), decodificacion greedy y sin system prompt.

| Metrica | LFM3-1.7B BF16 (3,73 GiB) | Triolet-1.7B MLX (3,02 GiB) | melchior-1.0-1.7B (1,63 GiB) | melchior-1.0-1.7B + KV 4 bits (0,68 GiB) |
|---|---|---|---|---|
| Memoria a 32K de contexto (GiB) | 3,73 | 3,02 | 1,63 | 0,68 |
| Puntuacion relativa frente a LFM3 BF16 | 100% | no disponible | 71,2% | 82% |
| Densidad de capacidad (por GiB) | 0,674 | 0,602 | 1,100 | 2,419 |
| Velocidad de decodificacion relativa | 1x | no disponible | no disponible | 3,4x (o 3,6x segun el texto) |

La model card indica ademas que con cache KV de 4 bits el modelo es 3,4 veces mas rapido decodificando y ofrece 3,6 veces la capacidad por GiB de LFM3-1.7B BF16. No se publican puntuaciones absolutas por suite (MMLU, HumanEval, GSM8K u otras) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,63 GiB con cache por defecto a 32K de contexto; 0,68 GiB (697 MiB) con cache KV de 4 bits a 32K; el fichero de pesos ocupa 462,1 MB.
- GPU recomendadas: Apple Silicon (el modelo esta en formato MLX y la evaluacion se hizo en un Apple M2 Pro de 16 GB). No hay soporte nativo para CUDA en la informacion disponible.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 16 GB unificados; no se reportan pruebas en GPUs NVIDIA.
- Opciones de despliegue: MLX y mlx-lm (Apple Silicon). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: la model card reporta 3,4 veces mas velocidad de decodificacion que LFM3-1.7B BF16 con cache KV de 4 bits, pero no da tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria a 32K | Puntuacion relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| melchior-1.0-1.7B + KV 4 bits | 1,73B (ternario) | 32K | 0,68 GiB | 82% (base LFM3 BF16) | LFM Open v1.0 | MLX (Apple Silicon) |
| melchior-1.0-1.7B | 1,73B (ternario) | 32K | 1,63 GiB | 71,2% | LFM Open v1.0 | MLX (Apple Silicon) |
| Triolet-1.7B (MLX) | 1,7B (ternario) | no disponible | 3,02 GiB | no disponible | no disponible | MLX |
| LFM3-1.7B BF16 | 1,7B | no disponible | 3,73 GiB | 100% (referencia) | no disponible | BF16 |

La comparativa se limita a los tres modelos referenciados en la model card; no se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El rendimiento relativo es del 82% frente a LFM3-1.7B BF16 incluso en la configuracion optimizada, y del 71,2% con cache por defecto: hay una perdida de calidad medible frente al modelo original.
- Los benchmarks publicados son propietarios (12 suites del benchmark de GEHIRNS) y no equivalen a MMLU, HumanEval o GSM8K, por lo que no son comparables directamente con resultados estandar de la literatura.
- La licencia LFM Open v1.0 (lfm1.0) impone restricciones que deben revisarse antes de uso comercial; el Hub la etiqueta como "other".
- El modelo esta empaquetado en formato MLX y depende de Apple Silicon y mlx-lm; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- El recuento de parametros del Hub (~0,1B) no refleja el tamano real (1,73B) por el empaquetado ternario, lo que puede confundir en herramientas que lean metadatos.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinacion en la informacion disponible.
- El modelo tiene solo 141 descargas y 1 like en el Hub, lo que indica una validacion comunitaria muy limitada.
- La model card menciona etiquetas think para el modo de razonamiento; el comportamiento exacto del formato de salida no esta detallado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GEHIRNS/melchior-1.0-1.7B-MLX
- Modelo base (Triolet-1.7B): https://huggingface.co/LISNlab/Triolet-1.7B
- Modelo original (LFM3-1.7B de Liquid AI): https://huggingface.co/LiquidAI/LFM3-1.7B
- Perfil de GEHIRNS en Hugging Face: https://huggingface.co/GEHIRNS
- Sitio web de GEHIRNS: https://gehirns.pages.dev/
- Licencia: https://huggingface.co/GEHIRNS/melchior-1.0-1.7B-MLX/blob/main/LICENSE
