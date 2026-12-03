# mlx-community/HunyuanVideo-Foley-XXL-mlx-8bit

## Resumen

HunyuanVideo-Foley-XXL-mlx-8bit es la conversion a Apple Silicon (framework MLX) del modelo HunyuanVideo-Foley de Tencent, un sistema video-a-audio que genera efectos de sonido sincronizados con la imagen a partir de un video silencioso y, opcionalmente, un prompt de texto. El modelo original lo desarrolla Tencent Hunyuan y esta publicado en Hugging Face como `tencent/HunyuanVideo-Foley`; esta version concreta la mantiene la comunidad `mlx-community` a partir del port de realAllenSong.

El paquete incluye la pipeline completa: el generador XXL cuantizado a 8 bits, el decodificador de audio DAC (VAE que convierte latentes de 50 Hz a audio de 48 kHz mono), el vision tower SigLIP2, el encoder visual Synchformer y el encoder de texto CLAP. No requiere PyTorch: todo el grafo se ejecuta sobre MLX en chips Apple.

Es relevante porque permite ejecutar un modelo de generacion de foley de gran tamano en hardware de consumo Apple (M-series) con un pico de memoria medido de 8,6 GB y latencias de 35-60 segundos para clips de 8 segundos, frente a los 116 segundos que tarda solo el generador PyTorch en MPS. Los pesos suman 5.134.014.848 parametros y el repositorio ocupa 7,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline generativa video-a-audio: generador de difusion (XXL) + decodificador DAC VAE + encoders SigLIP2, Synchformer y CLAP |
| Parametros totales | 5.134.014.848 (pesos safetensors del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con group size 64; timestep embedder y capa final en bf16; decodificador DAC y encoders en sus precisiones originales |
| Idiomas soportados | no disponible (el prompt de texto se codifica con CLAP; no se documenta cobertura linguistica) |
| Licencia | tencent-hunyuan-community (Model Derivative); no aplica en Union Europea, Reino Unido ni Corea del Sur |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La pipeline es modular. El generador XXL es un modelo de difusion que produce latentes de audio a 50 Hz condicionados por tres vias: caracteristicas visuales de SigLIP2 (vision tower `google/siglip2-base-patch16-512`), caracteristicas de sincronizacion de Synchformer y un embedding de texto de CLAP (`laion/larger_clap_general`). El decodificador DAC VAE transforma esos latentes en audio a 48 kHz mono. La conversion MLX replica fielmente los modulos originales: los errores relativos en float32 frente al codigo PyTorch son 6,5e-6 para el generador, 2,1e-6 para DAC, 3e-6 para CLAP, 2,4e-6 para SigLIP2 y 1,2e-6 para Synchformer.

La cuantizacion a 8 bits del generador se mantiene dentro del 2 % del resultado en bf16 de PyTorch con las mismas caracteristicas y ruido, y conserva las mismas puntuaciones de calidad. El muestreo por defecto usa 50 pasos; existe un modo `--fast` con sampler de segundo orden, 30 pasos y guidance aplicado solo al primer 80 % del proceso, que reduce el computo a la mitad. En la evaluacion del autor (4 clips, 2 semillas, metricas DeSync, CLAP y Audiobox PQ) el modo rapido queda dentro de la dispersion entre semillas del modo de 50 pasos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de efectos de sonido (foley) sincronizados con video silencioso.
- Control mediante prompt de texto opcional para dirigir el tipo de sonido (por ejemplo, "footsteps on gravel").
- Sincronizacion audio-imagen mediante el encoder visual Synchformer.
- Salida de audio a 48 kHz mono.
- Empaquetado del audio generado en el video original (`--mux`) para producir un MP4 con sonido.
- Ejecucion nativa en Apple Silicon sin PyTorch, mediante MLX y `mlx-audio`.
- API Python (`mlx_audio.v2a.load` + `model.generate`) y CLI (`python -m mlx_audio.v2a.generate`).
- No se documentan capacidades de tool calling, agentes, vision general, matematicas ni thinking mode; el modelo esta especializado en video-a-audio.

## Casos de uso

- Postproduccion de video: generar la pista de efectos de un clip mudo (pasos, golpes, ambiente) y mezclarla con `--mux` en el MP4 final, sin salir de un Mac.
- Prototipado rapido de foley en estudios pequenos: con 35-60 segundos por clip de 8 segundos en un M3 Max, se pueden iterar varias versiones de un efecto antes de fijarlo en la mezcla final.
- Doblaje y localizacion: sustituir o completar efectos de sonido de material rodado en otro idioma, manteniendo la sincronizacion con la imagen mediante Synchformer.
- Generacion de contenido para redes y demos: producir audio para videos cortos de forma automatizada, con control por prompt para ajustar el caracter del efecto.
- Previsualizacion en pipelines de edicion: integrar la CLI en scripts de procesamiento por lotes que generen audio provisional para revisiones de montaje.
- Investigacion en generacion audio-visual: usar el port MLX como plataforma de bajo coste (8,6 GB de pico) para experimentar con samplers, pasos y guidance sin depender de GPUs NVIDIA.
- Integracion en asistentes multimedia: el modelo se usa en ThunderTalk para la funcion "sound for a video", lo que ilustra su encaje como componente de una aplicacion mayor.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un M3 Max (36 GB) con la pipeline completa en mlx-audio y el modelo cargado:

| Clip de 8 s | Tiempo | Memoria pico |
|---|---|---|
| 50 pasos (por defecto) | 60 s | 8,6 GB |
| `--fast` (30 pasos, sampler de segundo orden) | 35 s | 8,6 GB |
| Generador PyTorch upstream solo, en MPS (referencia) | 116 s | no disponible |

Fidelidad numerica frente a PyTorch (error relativo en float32): generador 6,5e-6, DAC 2,1e-6, CLAP 3e-6, SigLIP2 2,4e-6, Synchformer 1,2e-6. El generador 8-bit queda dentro del 2 % del bf16 de PyTorch. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,6 GB de pico medidos en M3 Max con la pipeline completa cargada.
- Hardware objetivo: Apple Silicon (M-series) con MLX; el autor reporta medidas en M3 Max de 36 GB.
- GPU NVIDIA no soportadas por este port (es especifico de MLX); para CUDA habria que usar el modelo original de Tencent en PyTorch.
- Cabe en equipos Apple con al menos ~10 GB de memoria unificada disponible, aunque no se documentan pruebas en configuraciones inferiores al M3 Max.
- Despliegue: `mlx-audio` con extra `[v2a]`, CLI `python -m mlx_audio.v2a.generate` o API Python. Hasta que el soporte video-a-audio llegue a una release de mlx-audio, se instala desde la rama del PR o desde el paquete independiente `hunyuanvideo-foley-mlx`.
- Latencia: 60 s por clip de 8 s con 50 pasos y 35 s en modo `--fast` en M3 Max. No se documenta throughput agregado ni latencia en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo-Foley-XXL-mlx-8bit (este) | 5.134.014.848 | no disponible | Video-a-audio, MLX 8-bit | tencent-hunyuan-community (excluye UE, RU y Corea del Sur) | Hugging Face, mlx-audio |
| tencent/HunyuanVideo-Foley (upstream) | no disponible en la informacion | no disponible | Video-a-audio, PyTorch | tencent-hunyuan-community | Hugging Face |
| Alternativas de video-a-audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (por ejemplo, otros generadores de foley video-a-audio) con parametros, contexto o rendimiento verificables, por lo que la comparativa cuantitativa se limita al modelo upstream.

## Limitaciones y advertencias

- Restriccion geografica de licencia: la Tencent Hunyuan Community License no aplica en la Union Europea, el Reino Unido ni Corea del Sur; el uso o la redistribucion en esas jurisdicciones queda fuera de los terminos.
- Obligacion de atribucion adicional del port: al usar o redistribuir los pesos hay que acreditar "MLX port of HunyuanVideo-Foley by realAllenSong (https://github.com/realAllenSong/hunyuanvideo-foley-mlx)".
- Es un Model Derivative de Tencent Hunyuan; se heredan las condiciones de la licencia original.
- Especifico de Apple Silicon: no funciona en CUDA ni en CPU x86 sin reescribir la pipeline.
- Dependencia de una rama de PR de mlx-audio o de un paquete instalado desde Git hasta que el soporte v2a se publique en una release estable.
- Riesgo de artefactos o desincronizacion en escenas complejas: el propio autor evalua con metricas DeSync, CLAP y Audiobox PQ, lo que indica que la sincronizacion no es perfecta y varia entre semillas.
- Cobertura linguistica del prompt de texto no documentada; el control por texto depende del encoder CLAP y puede degradarse con prompts fuera de su distribucion.
- No se documentan sesgos especificos, tasas de alucinacion ni limites de contexto; al ser un modelo generativo de audio, puede producir efectos plausibles pero inexistentes en la escena.
- Rendimiento medido solo en M3 Max de 36 GB; en equipos con menos memoria unificada el comportamiento no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/HunyuanVideo-Foley-XXL-mlx-8bit
- Modelo base upstream: https://huggingface.co/tencent/HunyuanVideo-Foley
- Repositorio del port MLX: https://github.com/realAllenSong/hunyuanvideo-foley-mlx
- Rama de mlx-audio con soporte v2a: https://github.com/realAllenSong/mlx-audio/tree/feat/v2a-hunyuanvideo-foley
- Aplicacion que lo integra (ThunderTalk): https://github.com/realAllenSong/ThunderTalk
- Vision tower SigLIP2: https://huggingface.co/google/siglip2-base-patch16-512
- Encoder de texto CLAP: https://huggingface.co/laion/larger_clap_general
