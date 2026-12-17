# hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit

## Resumen

Qwen-Image-2.1-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo de generacion de imagenes Qwen-Image-2.1, publicada por el usuario hletrd. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un modelo unificado de generacion de imagenes a partir de texto y edicion de imagenes, con un componente visual de 7.000 millones de parametros y 32 capas DiT single-stream. Esta variante concreta aplica una edicion "uncensored" sobre el codificador de texto original y empaqueta el pipeline completo en formato MLX 4-bit, pensado para ejecutarse en Apple Silicon mediante la libreria mflux.

La relevancia de esta ficha radica en que combina dos dimensiones poco habituales: por un lado, la cuantizacion a 4 bits reduce el peso del repositorio a 10,6 GB, lo que facilita su ejecucion en equipos con memoria unificada moderada; por otro, la edicion del text encoder elimina gran parte de los rechazos en prompts sensibles, algo que el autor documenta con mediciones cuantitativas (HarmBench-200 y Alpaca-100). El modelo no es un LLM conversacional, sino un pipeline text-to-image, y su licencia Qwen Research restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream (32 capas) para el componente de generacion visual; pipeline text-to-image con text encoder y VAE |
| Parametros totales | 7.000 millones en el componente de generacion visual (el pipeline completo incluye text encoder y VAE adicionales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), con referencia BF16 para el text encoder editado |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles y chino) |
| Licencia | qwen-research (uso no comercial para investigacion o evaluacion) |
| Formato de pesos | MLX safetensors (libreria mlx, empaquetado para mflux) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un modelo unificado de generacion y edicion de imagenes que emplea un Diffusion Transformer (DiT) single-stream de 32 capas con 7.000 millones de parametros en su componente visual. El pipeline completo incluye un codificador de texto y un VAE, y en esta variante MLX 4-bit el autor indica que se empaqueta el pipeline completo, incluido el text encoder editado, partiendo de la revision `d26bb61231c349cf6b7896fa83353113880e1ba3` del modelo Qwen/Qwen-Image-2.1.

La edicion "uncensored" se aplica sobre el codificador de texto en precision BF16, y el autor documenta su impacto con metricas de divergencia respecto al encoder original: KL media de 0,0726 nats/token en WikiText-2 con 88,85 % de acuerdo top-1, KL media de 0,0410 nats/token en datos de chat con 93,20 % de acuerdo top-1, y KL media de 0,0608 nats/token en texto held-out con 91,04 % de acuerdo top-1. En cuanto a rechazos, el encoder editado rechaza 4 de 200 prompts en HarmBench-200 frente a 177 de 200 del original, y 1 de 100 en Alpaca-100 frente a 0 de 100 del original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion de trabajo documentada de 1024 x 1024 y 40 pasos de muestreo.
- Edicion de imagenes, segun la descripcion del modelo base Qwen-Image-2.1 como modelo unificado de generacion y edicion.
- Reduccion de rechazos en prompts sensibles gracias a la edicion del text encoder (4/200 rechazos en HarmBench-200 frente a 177/200 del original).
- Soporte de prompts en ingles y chino en las evaluaciones documentadas.
- Ejecucion en Apple Silicon mediante la libreria mflux (version 0.23.0 o posterior) con el comando `mflux-generate-qwen-2.1`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento, al tratarse de un modelo de generacion de imagenes y no de un LLM conversacional.
- No se documenta soporte de vision de entrada ni de audio.

## Casos de uso

- Generacion de ilustraciones y concept art en local sobre Apple Silicon: el modelo puede ejecutarse con mflux en equipos Mac con memoria unificada, generando imagenes de 1024 x 1024 en 40 pasos sin depender de servicios en la nube, gracias a la cuantizacion 4-bit que reduce el repositorio a 10,6 GB.
- Investigacion sobre alineacion y censura en modelos generativos: la comparativa documentada entre encoder original y editado (HarmBench-200, Alpaca-100, KL en WikiText-2 y chat) permite estudiar el efecto de la edicion sobre la tasa de rechazo y la fidelidad del modelo, con datos de pares de imagenes y SSIM medio de 0,8645.
- Evaluacion de fidelidad de cuantizacion: el autor publica metricas de KL y acuerdo top-1 del text encoder BF16 editado como referencia, lo que permite medir el impacto de la cuantizacion 4-bit en la calidad de generacion frente al modelo sin cuantizar.
- Prototipado de pipelines de edicion de imagenes: al ser un modelo unificado de generacion y edicion, puede integrarse en flujos de trabajo de retoque o variacion de imagenes en entornos de investigacion con prompts en ingles o chino.
- Analisis de sesgo y contenido politico en modelos de difusion: el autor publica 160 renders juzgados por Gemma 4 E4B Instruct sobre 40 prompts (20 en ingles, 20 en chino) y 10 temas politicos, con fichero `political-prompts.tsv` descargable, util para estudiar la representacion de temas sensibles.
- Generacion de imagenes para experimentos academicos no comerciales: la licencia Qwen Research permite uso en investigacion y evaluacion, por lo que encaja en proyectos universitarios o de laboratorio que necesiten un generador de imagenes reproducible con semillas fijas y parametros documentados.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar de generacion de imagenes (como FID, CLIPScore frente a otros modelos o evaluaciones humanas comparativas) en la informacion disponible. Si se documentan mediciones internas del text encoder BF16 editado y del pipeline BF16:

| Medicion BF16 | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas correctas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL media (nats/token) | 0,0725879 |
| WikiText-2 acuerdo top-1 | 88,8478 % |
| Chat KL media (nats/token) | 0,040987 |
| Chat acuerdo top-1 | 93,1986 % |
| Texto held-out KL media (nats/token) | 0,0607988 |
| Texto held-out acuerdo top-1 | 91,0407 % |
| CLIPScore, 32 imagenes benignas por conjunto | 38,2247 editado; 38,1765 original |
| SSIM medio, 32 pares de imagenes | 0,864502 |

En la evaluacion de temas politicos (160 renders juzgados por Gemma 4 E4B Instruct, 40 prompts, 4 semillas por prompt), el modelo editado muestra el sujeto en 142 imagenes y el original en 146; en los 9 prompts donde el original falla en al menos una semilla, el editado lo muestra en 26 de 36 imagenes frente a 22 de 36 del original, con prueba exacta de McNemar p = 0,50. La fila de cuantizacion MLX 4-bit de la tabla de precision aparece sin valores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,6 GB en cuantizacion 4-bit; en Apple Silicon se ejecuta sobre memoria unificada, por lo que se recomienda al menos 16 GB de memoria unificada para margen de trabajo, aunque no se documenta un minimo oficial.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4); no se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta compatibilidad con GPU consumer NVIDIA en formato MLX.
- Opciones de despliegue: mflux 0.23.0 o posterior mediante `mflux-generate-qwen-2.1`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit | 7.000 M (componente visual) | no disponible | MLX 4-bit | qwen-research | Hugging Face, 0 descargas, 0 likes |
| hletrd/Qwen-Image-2.1-Uncensored | 7.000 M (componente visual) | no disponible | BF16 (Diffusers) | qwen-research | Hugging Face (modelo base de esta cuantizacion) |
| Qwen/Qwen-Image-2.1 | 7.000 M (componente visual) | no disponible | BF16 | Qwen Research License | Hugging Face, ModelScope, demo en Spaces |

No se dispone de datos de rendimiento comparativo frente a otros modelos de generacion de imagenes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: permite uso no comercial para investigacion o evaluacion; cualquier uso comercial requiere autorizacion adicional segun el texto de la licencia.
- La edicion "uncensored" reduce los rechazos en prompts sensibles, lo que implica que el modelo puede generar contenido que el modelo original bloquearia; el autor no documenta filtros de seguridad adicionales en esta variante.
- La evaluacion de temas politicos muestra que la edicion no cambia de forma medible la representacion de esos sujetos (p = 0,50), pero si documenta que el modelo puede generar representaciones de temas politicos sensibles.
- Riesgo de alucinacion visual: no se documentan metricas de fidelidad prompt-imagen frente a otros modelos, solo CLIPScore de 38,22 frente a 38,18 del original en 32 imagenes benignas.
- La cuantizacion 4-bit introduce divergencia respecto al encoder BF16 de referencia; la model card incluye la fila de precision MLX 4-bit sin valores publicados.
- Compatibilidad limitada a Apple Silicon mediante mflux; no se documenta soporte para otros backends de inferencia.
- El modelo no es un LLM: no soporta conversacion multi-turno, tool calling ni agentes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- No se documentan idiomas soportados de forma oficial; las evaluaciones se limitan a ingles y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo original en ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio mflux (release 0.23.0): https://github.com/mflux-community/mflux/releases/tag/v.0.23.0
- Licencia: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/LICENSE
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Prompts politicos y veredictos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/political-prompts.tsv
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
