# banks20001/JoyAI-Video-Edit

## Resumen

JoyAI-Video-Edit es un sistema de edicion de video en tiempo real guiado por instrucciones en lenguaje natural, desarrollado por el equipo de codigo abierto de JD (JD Open Source) y publicado bajo licencia Apache 2.0. El modelo resuelve el problema de la edicion de video de extremo abierto: dado un flujo de camara en directo o un video subido, edita los fotogramas de forma causal a medida que llegan, sin esperar a tener la secuencia completa ni requerir una longitud de video predefinida. En su benchmark de despliegue, la pipeline completa alcanza 30 FPS a 720 × 1248, lo que traslada la edicion de video del procesamiento por lotes offline a la generacion interactiva en streaming.

La arquitectura combina tres componentes: un codificador de condiciones basado en un MLLM, un VAE de video causal y un transformer de difusion multimodal (MMDiT) de 16 mil millones de parametros (16B). El sistema se entrena y despliega como un editor de difusion autorregresivo y se acelera mediante destilacion por coincidencia de distribuciones autorregresivas alineadas, optimizacion de horizonte largo, inferencia con estado KV acotado y planificacion orientada al despliegue. El repositorio ocupa 131,6 GB e incluye pesos DiT en formato `.pth` y el VAE en safetensors.

Es relevante ahora porque representa uno de los primeros sistemas abiertos que llevan la edicion de video interactiva a hardware de consumo: desde la version del 24 de agosto de 2026 es posible editar video en streaming en una unica GeForce RTX 5090 (32 GB) a 840 × 480 y 24 FPS. La version 1.1 (noviembre de 2026) mejora el reemplazo de personajes guiado por imagen de referencia preservando el movimiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion autorregresiva con backbone MMDiT (transformer de difusion multimodal), codificador de condiciones MLLM y VAE de video causal |
| Parametros totales | 16B (backbone DiT); el sistema completo incluye ademas MLLM y VAE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming causal de longitud abierta, sin ventana fija declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | DiT en `.pth`; VAE en safetensors (config + safetensors) |

## Arquitectura y entrenamiento

JoyAI-Video-Edit es un editor de difusion autorregresivo disenado para flujos de video continuos. La entrada se procesa fotograma a fotograma de forma causal: cada fragmento se edita en funcion de la instruccion de texto y del estado acumulado, sin revisitar fotogramas futuros ni exigir la longitud total del video. El sistema integra un codificador de condiciones basado en un MLLM que interpreta la instruccion en lenguaje natural, un VAE de video causal que comprime y reconstruye la senal temporal, y un transformer de difusion multimodal de 16B parametros como generador principal.

El entrenamiento se plantea como difusion autorregresiva y se acelera con varias tecnicas: destilacion por coincidencia de distribuciones autorregresivas alineadas (aligned autoregressive distribution matching distillation), optimizacion de horizonte largo para mitigar la deriva temporal acumulada, inferencia con estado KV acotado y planificacion orientada al despliegue para mantener un coste de computo por fragmento estable. El objetivo declarado es reducir el desajuste entre entrenamiento e inferencia y sostener alto throughput a 720p. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque el modelo soporta edicion de sujeto, edicion local, cambios de fondo, transferencia de estilo, cambios de movimiento y edicion guiada por referencia.

## Capacidades

- Edicion de video en tiempo real sobre flujos en directo o videos subidos, procesando fotogramas de forma causal a medida que llegan.
- Edicion guiada por instrucciones en lenguaje natural: edicion de sujeto, edicion local, cambio de fondo, transferencia de estilo y cambios de movimiento.
- Edicion guiada por imagen de referencia (RV2V), con reemplazo de personajes preservando el movimiento original (mejorado en la version 1.1).
- Edicion de extremo abierto: no requiere una longitud de video predefinida ni espera a la secuencia completa.
- Procesamiento multimodal: combina texto (instruccion) y video como entradas.
- Capacidades multilingues limitadas a ingles y chino.
- Despliegue en streaming con estado KV acotado y computo por fragmento estable.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso basado en agentes en la informacion disponible.

## Casos de uso

- Edicion de video en directo para creadores de contenido: el modelo edita el flujo de camara en tiempo real a 24-30 FPS, permitiendo aplicar estilos o cambios de fondo durante una retransmision sin postproduccion.
- Reemplazo de personajes en produccion audiovisual: gracias a la edicion guiada por imagen de referencia (RV2V) de la version 1.1, se puede sustituir un personaje preservando el movimiento original del actor, util en doblaje, prototipado o correccion de reparto.
- Transferencia de estilo interactiva: un disenador puede aplicar un estilo visual a un video mientras lo revisa, ajustando la instruccion en lenguaje natural y viendo el resultado al instante.
- Edicion de fondo en videoconferencia o retransmision: el procesamiento causal por fotograma permite sustituir o modificar el fondo de un flujo de camara en tiempo real sin requerir la secuencia completa.
- Prototipado rapido en estudios de postproduccion: la inferencia en streaming sobre una RTX 5090 permite iterar sobre variaciones de edicion sin costes de render por lotes.
- Investigacion en generacion de video autorregresiva: el modelo, sus scripts de entrenamiento y el benchmark LongV2VBench sirven como base reproducible para estudiar difusion autorregresiva y deriva temporal en videos largos.
- Evaluacion de sistemas de edicion de video larga: LongV2VBench permite medir la consistencia temporal en secuencias extensas, un caso de uso directo para equipos que comparan editores de video.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de despliegue, no de benchmarks academicos estandar:

| Metrica | Valor |
|---|---|
| Throughput end-to-end (720 × 1248) | 30 FPS |
| RTX PRO 6000 (Blackwell) | 840 × 480 a 24 FPS; 720p a 16 FPS |
| GeForce RTX 5090 (32 GB) | 840 × 480 a 24 FPS |
| Benchmark de evaluacion | LongV2VBench (video-to-video de formato largo) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de edicion de video.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el sistema completo incluye un backbone DiT de 16B, un MLLM y un VAE, y el repo pesa 131,6 GB, por lo que se requiere almacenamiento amplio y VRAM considerable.
- GPU recomendadas: RTX PRO 6000 (Blackwell) para 720p a 16 FPS o 840 × 480 a 24 FPS; GeForce RTX 5090 (32 GB) para 840 × 480 a 24 FPS.
- Cabe en GPU de consumo: si, en una RTX 5090 de 32 GB segun la guia de despliegue oficial (soporte anadido el 2026.08.24).
- Opciones de despliegue: repositorio oficial con codigo de despliegue (`deploy/deps/checkpoints/JoyAI-Video-Edit/`), descarga via `hf download`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 30 FPS a 720 × 1248 en el benchmark de despliegue; 24 FPS a 840 × 480 y 16 FPS a 720p en RTX PRO 6000.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con otros sistemas de edicion de video, por lo que la comparativa se considera no disponible.

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino como idiomas de instruccion; el resto de idiomas no estan cubiertos.
- Al ser un sistema autorregresivo de horizonte largo, existe riesgo de deriva temporal acumulada, aunque el entrenamiento incluye optimizacion de horizonte largo para mitigarla.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; como modelo generativo de video, puede producir ediciones inconsistentes o no fieles a la instruccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio para confirmar condiciones de los pesos y dependencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- El modelo requiere hardware de gama alta (RTX 5090 o superior) para el rendimiento en tiempo real declarado; en GPUs menores el throughput no esta documentado.
- Los pesos DiT se distribuyen en `.pth`, formato menos portable que safetensors, lo que puede complicar su integracion en pipelines estandar.

## Enlaces

- Hugging Face: https://huggingface.co/banks20001/JoyAI-Video-Edit
- Repositorio oficial (JD Open Source): https://github.com/jd-opensource/JoyAI-Video-Edit
- Paper (arXiv): https://arxiv.org/abs/2608.03974
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/wxDai/joyai-video-edit
- Guia de despliegue: https://github.com/jd-opensource/JoyAI-Video-Edit/blob/main/DEPLOYMENT.md
- Scripts de entrenamiento: https://github.com/jd-opensource/JoyAI-Video-Edit/blob/main/training/README.md
- Dataset LongV2VBench: https://huggingface.co/datasets/EasonXiao-888/LongV2VBench
- Licencia: https://github.com/jd-opensource/JoyAI-Video-Edit/blob/main/LICENSE
- Pesos DiT 1.1: https://huggingface.co/jdopensource/JoyAI-Video-Edit/blob/main/dit/joyai_video_edit_dit_1101_face%2B%2B.pth
- Pesos DiT RV2V (0811): https://huggingface.co/jdopensource/JoyAI-Video-Edit/blob/main/dit/joyai_video_edit_dit_0811.pth
