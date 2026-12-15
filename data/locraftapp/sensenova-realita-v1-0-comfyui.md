# locraftapp/SenseNova-Realita-V1.0-Comfyui

## Resumen

SenseNova-Realita-V1.0-Comfyui es un paquete de checkpoints cuantizados publicado por locraftapp que empaqueta los modelos SenseNova-Realita V1.0 y MiniMax-H3 (junto con Pi-H3 1.5) en una disposicion de directorios compatible con ComfyUI y con el runtime nativo C++20/CUDA de LocAvatar. El modelo resuelve la generacion de avatares parlantes en tiempo real a partir de una imagen de retrato y audio de conduccion (RefA2V) o una voz de referencia (RefA2VA), produciendo video a 24 fps con decodificacion causal de KV-cache de 17 fotogramas.

El paquete esta orientado a GPU Blackwell y Ada Lovelace, con variantes NVFP4 (SVDQuant y ConvRot-256) para RTX 5090 (`sm_120`) y RTX 4090 (`sm_89`), e incluye VAEs de video FP8+Sage en tres configuraciones (FAST8 de 8 capas, Sol-H3 de 24 capas y Full de 36 capas), un codificador multimodal Qwen3-VL-32B cuantizado a 4 bits y superresolucion opcional NanoVSR 2x/4x. La relevancia actual radica en que permite ejecutar generacion de video avatar de alta fidelidad en GPUs de consumo, algo que los modelos base en precision completa no permiten.

El repositorio ocupa 92,5 GB y acumula mas de 10.000 descargas. La licencia es la MiniMax H3 Community License Agreement, distinta de la licencia Apache-2.0 del codigo upstream de OpenSenseNova.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para video, con codificador multimodal Qwen3-VL-32B y VAE de video/audio |
| Parametros totales | no disponible (checkpoints cuantizados de 11,67-12,27 GiB para el DiT; 15,33 GiB el text encoder NVFP4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana causal de 17 fotogramas en decodificacion) |
| Tipos de cuantizacion | NVFP4 (W4A4 FP4 en Blackwell, W4A8 INT8 en Ada), SVDQuant con SmoothQuant + Hadamard-16 + rango-32 BF16, ConvRot-256, INT8 ConvRot, FP8+Sage en VAEs |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete combina un DiT de difusion para generacion de video con un codificador de texto multimodal Qwen3-VL-32B y una jerarquia de VAEs de video y audio. La variante principal para RTX 5090 aplica SVDQuant NVFP4 con calibracion SmoothQuant, transformada de Hadamard de orden 16 y un componente de rango 32 en BF16, ejecutandose sobre Tensor Cores FP4 de cuarta generacion (W4A4). Para RTX 4090 se ofrece una variante ConvRot-256 NVFP4 (`nvfp4-base`) que evita el sobrecoste del rango 32 y opera sobre Tensor Cores INT8 en modo W4A8. El checkpoint original de MiniMax-H3 Ref2VA junto con Pi-H3 1.5 se pliega offline en ConvRot-256 NVFP4 y soporta generacion Ref2VA/RefA2V en dos pasos mediante Pi-Flow.

En el lado de decodificacion, el sistema emplea KV-cache causal de 17 fotogramas para streaming a 24 fps, y ofrece tres opciones de VAE: FAST8 de 8 capas destilado (el mas rapido, con CAS de FidelityFX a 0,42), Sol-H3 de 24 capas no causal convertido a BF16 (2,0-2,4x mas rapido que el de 36 capas, +22% mas nitido que FAST8 y 64,19 dB de PSNR frente a la referencia en PyTorch) y Full de 36 capas. La superresolucion opcional NanoVSR permite escalar de 480x640 a 960x1280 con factores 2x o 4x. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video avatar parlante en tiempo real a 24 fps a partir de una imagen de retrato y audio de conduccion (RefA2V) o voz de referencia (RefA2VA).
- Decodificacion causal con KV-cache de 17 fotogramas, adecuada para streaming continuo.
- Acondicionamiento multimodal mediante Qwen3-VL-32B, que acepta imagen y texto como entrada.
- Tres modos de VAE de video seleccionables (FAST8, Sol-H3 24L, Full 36L) con distinto equilibrio entre velocidad y calidad.
- Superresolucion opcional NanoVSR 2x y 4x.
- Soporte bilingue de prompts en ingles y chino.
- Integracion nativa con ComfyUI y con el runtime C++20/CUDA de LocAvatar.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso, al no tratarse de un modelo de lenguaje general.

## Casos de uso

- Avatares virtuales en atencion al cliente: el modelo genera un avatar parlante en tiempo real a 24 fps sincronizado con la voz del agente, lo que permite sustituir locuciones pregrabadas por respuestas dinamicas con contexto de conversacion.
- Presentadores digitales para formacion y e-learning: a partir de un retrato y un guion en audio, se produce video explicativo en ingles o chino con la opcion de superresolucion 2x para contenido en 960x1280.
- Streaming interactivo en aplicaciones de compania o asistencia: la decodificacion causal de 17 fotogramas y el VAE FAST8 permiten baja latencia en respuestas habladas consecutivas.
- Prototipado rapido de contenido audiovisual en ComfyUI: los checkpoints se cargan en la disposicion estandar de ComfyUI, lo que facilita iterar prompts y seleccionar entre las tres variantes de VAE sin reconfigurar el pipeline.
- Doblaje y localizacion de video: usando RefA2VA con una voz de referencia, se puede reemplear un mismo avatar con distintas voces en ingles y chino.
- Demos comerciales en GPUs de consumo: las variantes NVFP4 caben en RTX 4090 y RTX 5090, lo que permite desplegar demostraciones de avatar en tiempo real sin infraestructura de centro de datos.
- Integracion en pipelines de produccion de video con LocAvatar: el runtime C++20/CUDA expone generacion Ref2VA/RefA2V en dos pasos con Pi-Flow, adecuada para renderizado por lotes de clips cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de calidad y velocidad del VAE Sol-H3 de 24 capas (64,19 dB de PSNR frente a la referencia en PyTorch, 2,0-2,4x mas rapido que el VAE de 36 capas y +22% de nitidez frente a FAST8), asi como una reduccion de aproximadamente 44% en el tiempo de codificacion de condiciones al usar el text encoder NVFP4 frente a INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: el DiT cuantizado ocupa 11,67-12,27 GiB en disco; el text encoder Qwen3-VL-32B NVFP4 ocupa 15,33 GiB (frente a 25,28 GiB en INT8); los VAEs suman entre 1,02 GiB (FAST8) y 4,85 GiB (video VAE FP16 de referencia). El total en ejecucion depende de la combinacion de VAE y del modo de superresolucion, pero se situa por encima de 25-30 GiB en el caso completo.
- GPU recomendadas: RTX 5090 (`sm_120`) para las variantes W4A4 FP4 con SVDQuant; RTX 4090 (`sm_89`) para las variantes ConvRot-256 W4A8 INT8. No se documenta soporte para A100, H100 ni GPUs anteriores a Ada Lovelace.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090, que son los objetivos declarados del paquete.
- Opciones de despliegue: runtime nativo C++20/CUDA de LocAvatar y ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 24 fps en streaming con decodificacion causal de 17 fotogramas; el VAE Sol-H3 de 24 capas es 2,0-2,4x mas rapido que el de 36 capas. No se proporcionan cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Realita-V1.0-Comfyui (este) | no disponible (DiT de ~12 GiB cuantizado) | ventana causal de 17 fotogramas | 24 fps en streaming; PSNR 64,19 dB del VAE Sol-24L | MiniMax H3 Community License | Hugging Face, ComfyUI, LocAvatar |
| SenseNova-Realita V1.0 (upstream) | no disponible | no disponible | referencia de calidad; sin cuantizacion NVFP4 | Apache-2.0 en el codigo upstream | Hugging Face |
| MiniMax-H3 (upstream) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Pi-H3 1.5 (upstream) | no disponible | no disponible | generacion en 2 pasos con Pi-Flow | no disponible | Hugging Face |

La comparativa se limita a los modelos base citados en la model card, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License Agreement no es Apache-2.0; es necesario revisar sus terminos antes de cualquier uso comercial, especialmente porque el codigo upstream de OpenSenseNova si es Apache-2.0 pero los pesos no.
- El paquete esta restringido a GPUs Ada Lovelace y Blackwell; no funciona en A100, H100 ni generaciones anteriores sin recompilar o reconvertir los checkpoints.
- Los prompts solo estan soportados en ingles y chino; no se documenta cobertura de otros idiomas.
- Al tratarse de un modelo de generacion de video avatar, existe riesgo de sintetizar rostros y voces de forma realista; conviene aplicar controles de consentimiento y marcado de contenido sintetico.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinacion o artefactos en condiciones fuera de distribucion.
- El repositorio ocupa 92,5 GB, lo que exige espacio en disco considerable y descarga selectiva de checkpoints (por ejemplo, excluir el text encoder INT8 de 25,28 GiB).
- La decodificacion causal de 17 fotogramas limita la coherencia temporal a ventanas cortas; clips largos pueden requerir estrategias de continuidad adicionales.
- No se documentan requisitos de audio de entrada (muestreo, duracion maxima) ni limites de resolucion distintos de los ejemplos 480x640 y 960x1280.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/locraftapp/SenseNova-Realita-V1.0-Comfyui
- Pagina de producto LocAvatar: https://locraft.app/locavatar
- Repositorio GitHub de LocAvatar: https://github.com/locraftapp/locavatar
- SenseNova-Realita V1.0 (upstream): https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Codigo OpenSenseNova (Apache-2.0): https://github.com/OpenSenseNova/SenseNova-Realita
- MiniMax-H3 (upstream): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pi-H3 1.5 (upstream): https://huggingface.co/Lakonik/pi-H3
- Sol-H3-VAE (24L): https://huggingface.co/Efficient-Large-Model/Sol-H3-VAE
- Demos en video: https://huggingface.co/locraftapp/h3-realtime/resolve/main/demos/char01_compare_3in1_en_480x2.mp4 y https://huggingface.co/locraftapp/h3-realtime/resolve/main/demos/char01_compare_3in1_zh_480x2.mp4
