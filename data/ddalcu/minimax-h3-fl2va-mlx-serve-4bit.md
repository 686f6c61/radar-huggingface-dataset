# ddalcu/MiniMax-H3-FL2VA-MLX-Serve-4bit

## Resumen
MiniMax-H3-FL2VA-MLX-Serve-4bit es una conversion cuantizada a 4 bits de los pesos del checkpoint FL2VA del modelo MiniMax-H3, un modelo de difusion (DiT) que genera video y audio de forma conjunta a partir de texto. El paquete lo publica ddalcu para su runtime mlx-serve, orientado a ejecucion nativa en Apple Silicon. Sobre MiniMaxAI/MiniMax-H3 tambien se han publicado pesos alternativos, pero este paquete integra una serie de dependencias que el autor desglosa: los pesos, los dos VAE y el tokenizador en un unico repositorio.

El modelo utiliza un DiT (Diffusion Transformer) que elimina ruido de una secuencia que contiene video y audio estereo de forma conjunta. Solo el modelo DiT y el codificador de texto estan cuantizados (4 bits afines, tamano de grupo 64); los VAE, tablas de embeddings y capas fp32 se mantienen sin cuantizar. El reducer indica que la cuantizacion reduce el espacio ocupado y no la velocidad de inferencia, ya que la carga de computo es de unas 192 000 FLOPs por byte de peso.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) que modela video y audio estereo en secuencia conjunta; VAE de video y VAE de audio por separado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afines, tamano de grupo 64 (solo DiT y text encoder) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (con restriccion territorial) |
| Formato de pesos | safetensors (formato nativo MLX), repo total 42,7 GB |

## Arquitectura y entrenamiento
Se trata de un DiT (Diffusion Transformer) de generacion de video y audio combinados: dada una entrada de texto (y opcionalmente imagen), el DiT elimina ruido sobre una secuencia empaquetada en la que conviven los tokens de video y los tokens de audio estereo. El pipeline es, por tanto, text-to-video y text-plus-image-to-video con generacion de audio sincronizado. Este paquete cuantiza a 4 bits solo las matrices de multiplicacion del DiT y del codificador de texto, mientras que mantiene sin cuantizar las tablas de embeddings, el codificador de tiempo, las proyecciones de salida y ambos VAE.

El paquete incluye tambien el LoRA Turbo v4 (larryvrh, step 600 EMA) como `turbo_lora.safetensors`, que se aplica en tiempo de ejecucion para reducir el numero de pasos de denoising. Segun el autor del adaptador, conviene usarlo con 4 pasos para conversacion y movimientos suaves, y 6-8 pasos en accion rapida para evitar desertado y fantasmagoria. No se dispone de datos sobre el numero de tokens, composicion del dataset ni si se empleo RLHF/DPO en el entrenamiento del modelo base.

## Capacidades
- Generacion de video a partir de texto (text-to-video), con sincronizacion de audio estereo.
- Generacion de video a partir de texto e imagen (image-text-to-video).
- Generacion cinematografica conjunta de video y audio en una sola secuencia.
- Aplicacion de LoRA de estilo en tiempo de ejecucion y de LoRA Turbo para muestreo reducido (4-8 pasos).
- Capacidades de agente y function calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision y audio como entrada: no disponibles; la generacion de audio es como salida.

## Casos de uso
- Creacion de cortometrajes y clips con audio sincronizado: el modelo genera video y audio estereo en la misma pasada, lo que simplifica el flujo para prototipado de escenas dialogadas en un Mac con Apple Silicon.
- Prototipado de imagenes con prompt de texto e imagen (image-text-to-video) para marketing y producto, aprovechando la entrada de imagen de referencia.
- Generacion de fondos y transiciones animadas con sonido ambiental para contenido digital, aplicando LoRA de estilo junto al LoRA Turbo en mlx-serve.
- Desarrollo de herramientas de edicion de video generativa integradas en aplicaciones nativas de macOS, con el pipeline de inferencia embebido en el proyecto.
- Evaluacion e investigacion en generacion conjunta de video y audio sobre hardware de escritorio (Apple Silicon) sin GPU dedicada.
- Creacion de material didactico y demostraciones con dialogos para fines de divulgacion, usando 4 pasos de denoising para escenas de poco movimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Requiere Apple Silicon para ejecucion nativa con el runtime MLX; no esta pensado para GPU NVIDIA.
- Tamano del repositorio: 42,7 GB, por lo que la instalacion ocupa entre 43 y cerca de 50 GB si no se eliminan los pesos sin cuantizar (VAE y tablas de embeddings).
- VRAM/memoria unificada estimada: no disponible; al menos debe caber el paquete en memoria durante la carga.
- GPU recomendadas: no disponibles; solo MLX en Apple Silicon.
- Cabe en GPU de consumo: no aplicable (Apple Silicon, sin CUDA); cabe en Mac con suficiente memoria unificada.
- Despliegue: exclusivamente via mlx-serve (mlx-serve/Apple MLX). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que la cuantizacion reduce el espacio y no es una optimizacion de velocidad (el trabajo es compute-bound, ~192 000 FLOPs por byte de peso).

## Comparativa con modelos similares
No disponible.

## Limitaciones y advertencias
- Restriccion territorial de la licencia: el MiniMax H3 Community License Agreement define el territorio aplicable como todo el mundo excluyendo la Union Europea, el Reino Unido, la Republica de Corea y Estados Unidos, y la seccion V.4 prohibe su uso, reproduccion, modificacion, distribucion y exhibicion fuera de ese territorio. Antes de descargar hay que comprobar si la jurisdiccion aplicable lo permite.
- Uso comercial sujeto a los terminos de la MiniMax H3 Community License Agreement; no se despliega en el paquete una autorizacion generica.
- Requiere Apple Silicon: la ejecucion nativa es solo por MLX; no hay soporte CUDA publicado.
- La cuantizacion a 4 bits puede afectar la fidelidad de la salida; el autor no publica metricas comparativas con el modelo base de precision completa.
- Cuando se usa el LoRA Turbo con 4 pasos conviene revisar las escenas de movimientos rapidos: el autor recomienda 6-8 pasos para evitar efectos de desertado y fantasmagoria.
- No hay informacion sobre idiomas, sesgos, riesgos de alucinacion ni calidad esperada en textos en castellano.
- El paquete contiene modificaciones (DiT y text encoder cuantizados) y copias sin modificar (VAE y tokenizador); hay que distinguirlas al redistribuir.

## Enlaces
- Hugging Face: https://huggingface.co/ddalcu/MiniMax-H3-FL2VA-MLX-Serve-4bit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Runtime: https://github.com/ddalcu/mlx-serve
- LoRA Turbo: https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora
- LoRA Turbo (step 600 EMA): https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora/blob/43a74557ac3f6539db8e0f2a959d03feb7a81480/minimax_h3_turbo_v4_step600_ema.safetensors
- Repositorio relacionado citado: Comfy-Org/MiniMax-H3
