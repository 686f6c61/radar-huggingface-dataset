# 0xzknw/Ornith-1.5-9B-MTPLX-4bit

## Resumen

Ornith-1.5-9B-MTPLX-4bit es una cuantizacion de 4 bits del modelo ornith-ai/Ornith-1.5-9B, realizada por el desarrollador independiente 0xzknw y exportada con la herramienta MTPLX 2.12.2. El modelo base es un transformer de aproximadamente 8.950 millones de parametros orientado a generacion de texto conversacional, y esta version anade un cabezal MTP (multi-token prediction) nativo conservado en BF16 para habilitar decodificacion especulativa, ademas de una torre de vision tambien en BF16.

El objetivo de esta publicacion es ofrecer una version ligera y ejecutable en Apple Silicon mediante la libreria MLX, reduciendo el peso del modelo a unos 6,46 GB (6,01 GiB) repartidos en tres ficheros safetensors. La cuantizacion es afin de 4 bits con tamano de grupo 64, aplicada a las 250 matrices de pesos del modelo de lenguaje, mientras que el cabezal MTP y la torre de vision se mantienen sin cuantizar.

Es relevante porque combina cuantizacion agresiva, preservacion del cabezal de prediccion multi-token y soporte de vision en un unico paquete optimizado para hardware de Apple, con una licencia MIT que facilita su uso comercial. No obstante, el autor no aporta benchmarks propios de precision downstream para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5) con cabezal MTP nativo y torre de vision |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, group size 64; tensores no cuantizados en BF16; cabezal MTP en BF16; torre de vision en BF16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tres ficheros: model.safetensors, mtp.safetensors, model-vision.safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia de arquitecturas etiquetada como qwen3_5, un transformer denso de unos 8.950 millones de parametros. Esta version cuantizada incorpora un cabezal de prediccion multi-token (MTP) nativo de una capa, conservado en BF16, que permite decodificacion especulativa con profundidades de hasta 3 tokens. Tambien incluye una torre de vision en BF16 (333 tensores) que habilita entrada multimodal, aunque el autor indica que la inferencia de imagen y video no se probo especificamente en esta publicacion.

La cuantizacion se aplico con MTPLX 2.12.2 sobre la revision 489cb97981b8654bcfcf30ce1f94ed1b62e07b53 del modelo original, con la receta Forge `mtp_policy: keep_bf16`. Se verificaron 1.275 formas de tensores y rangos de bytes, incluidos 15 tensores MTP y 333 de vision, y las 1.260 entradas del indice principal de pesos coinciden con los ficheros de lenguaje y vision. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional en ingles.
- Decodificacion especulativa mediante cabezal MTP nativo, con profundidades de 1, 2 y 3 verificadas localmente.
- Procesamiento multimodal de imagenes y video segun la arquitectura del modelo base (torre de vision incluida), aunque no probado en esta publicacion.
- Generacion de codigo (el ejemplo de uso del autor solicita una funcion Python).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma declarada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta mediante MTPLX y MLX, con un peso total de 6,46 GB que cabe en la memoria unificada de equipos con 16 GB o mas, permitiendo asistentes conversacionales sin conexion.
- Generacion de codigo en el editor: el ejemplo oficial pide una funcion Python, por lo que encaja en tareas de autocompletado y generacion de fragmentos de codigo en flujos de desarrollo locales.
- Aceleracion mediante decodificacion especulativa: el cabezal MTP con profundidad 3 permite reducir el numero de pasos autorregresivos en cargas de generacion larga, util en aplicaciones interactivas donde la latencia importa.
- Prototipado de pipelines multimodales: la torre de vision en BF16 permite experimentar con entrada de imagen en local, siempre que se valide el comportamiento real antes de produccion.
- Chatbot conversacional de escritorio: con sampler por defecto (temperatura 0.6, top-p 0.95, top-k 20) y perfil `sustained`, sirve para asistentes personales en ingles sobre hardware de consumo.
- Evaluacion e investigacion de cuantizacion: al publicarse como primer export local de 4 bits con verificacion de formas y rangos de bytes, es util para estudiar el impacto de la cuantizacion afin group size 64 en modelos de ~9B.
- Integracion en la aplicacion MLXL3: el autor mantiene una app de codigo abierto para ejecutar modelos EXL3 en Apple Silicon y GPUs de Windows, lo que facilita su despliegue como backend de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor senala explicitamente que no reclama ninguna metrica de precision downstream independiente para esta cuantizacion y que las puntuaciones de benchmark upstream describen al modelo original, no a esta version. La verificacion local cubre generacion de texto autorregresiva y profundidades MTP 1, 2 y 3, con el registro detallado en `mtplx_runtime.json`, pero no se aportan cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 6,46 GB (6,01 GiB) de pesos mas overhead de runtime; en la practica se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips de Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; no se documenta soporte para A100, H100 ni RTX 4090 en esta publicacion, que esta orientada a MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama consumer con 16 GB o mas; en GPUs NVIDIA no se indica soporte para este formato MLX concreto.
- Opciones de despliegue: MTPLX (CLI `mtplx start cli` y `mtplx run`), libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles; el autor sugiere ejecutar `mtplx tune --model ... --retune` para medir el rendimiento en cada Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Orientacion |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MTPLX-4bit | 8,95B | no disponible | 4 bits afin + MTP BF16 | MIT | Apple Silicon (MLX) |
| ornith-ai/Ornith-1.5-9B (base) | 8,95B | no disponible | BF16 original | MIT | Uso general |
| Alternativas de ~9B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparacion cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, puede reflejar sesgos del corpus original.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad para esta cuantizacion.
- Limitacion de idioma: solo se declara soporte de ingles, sin garantias para castellano u otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar cargas con ventanas largas.
- Restricciones de licencia: MIT permite uso comercial, pero la atribucion del modelo original corresponde al equipo Ornith y el autor no ofrece garantias.
- Precision: la cuantizacion de 4 bits puede degradar la calidad respecto al modelo base; no se aportan metricas que cuantifiquen esa perdida.
- Vision sin validar: la inferencia de imagen y video no se probo en esta publicacion, por lo que no debe asumirse un comportamiento correcto en produccion.
- Dependencia de herramienta: requiere MTPLX 2.12.2 o compatible y la libreria MLX; no es portable directamente a otros runtimes sin conversion.
- Validacion limitada: la verificacion cubre formas de tensores y generacion de texto con MTP, pero no incluye evaluaciones downstream independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xzknw/Ornith-1.5-9B-MTPLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Revision del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Herramienta MTPLX: https://github.com/youssofal/MTPLX
- Aplicacion MLXL3 del autor: https://github.com/0xZKnw/mlxl3
