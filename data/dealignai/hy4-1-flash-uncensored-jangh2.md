# dealignai/Hy4.1-flash-UNCENSORED-JANGH2

## Resumen

Hy4.1-flash-UNCENSORED-JANGH2 es una cuantizacion calibrada JANG v2 (perfil JANGH2) del modelo multimodal Hy4.1-flash-UNCENSORED, publicada por dealignai el 26 de diciembre de 2026. El modelo base es lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4, y esta version emplea cuantizacion Hadamard-32 con expertos enrutados a 2 y 3 bits, calibrada con GPTQ y matrices de Hessian.

Su rasgo diferenciador es el diseno de memoria: reduce el peso residente en GPU a 44,57 GiB (47,85 GB) para caber en Macs de 64 GB de Apple Silicon, mientras mantiene las tablas Engram de 118,02 GiB en SSD (0 GiB de RAM). Incorpora ademas vision calibrada (ViT de 27 capas), video y decodificacion especulativa DFly2.1 integrada en linea. Es relevante porque permite ejecutar un modelo MoE multimodal con razonamiento y tool calling en hardware de consumo, a un coste medio de 2,438 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 42 capas MLA, Engram, ViT de 27 capas (vision) y DFly2.1 (5 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANGH2 (2 bits H32 en expertos gate_up/down, 3 bits H32 en down_proj de L01, L02, L40, L41; 8 bits g64 affine; BF16/FP32 lossless en capas clave) |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | other (ver LICENSE del repositorio) |
| Formato de pesos | JANG v2 (shards de 16 KiB alineadas APFS), safetensors, libreria MLX |
| Tamano del repositorio | 174,4 GB (49 shards) |
| Bitrate residente efectivo | 2,438 bpw |
| Modalidades | texto, vision, video |

## Arquitectura y entrenamiento

El modelo es una arquitectura MoE multimodal con 42 capas de atencion MLA (multi-head latent attention), una torre de vision ViT de 27 capas, tablas Engram separadas en SSD y un modulo DFly2.1 de 5 capas para decodificacion especulativa inline. El modelo base emplea cuantizacion NVFP4; esta version aplica cuantizacion JANG v2 con transformacion Hadamard-32 y "odd-cubic" en los expertos enrutados.

La calibracion se realizo sobre datos multilingues de codigo, trazas de agentes SWE, operaciones de terminal/CLI, revision de codigo de seguridad, escritura creativa, razonamiento en modo dual (`reasoning_effort:high` y `no_think`) e imagenes reales. Se aplico GPTQ con calibracion por Hessian. Las tablas Engram (118,02 GiB en BF16), los routers MoE, los indexadores comprimidos DSA, los embeddings de vision y capas criticas permanecen en BF16/FP32 sin perdida; los expertos enrutados se cuantizan a 2 o 3 bits.

## Capacidades

- Generacion de texto con razonamiento en modo dual (`reasoning_effort:high` y `no_think`).
- Comprension multimodal de imagen y texto (pipeline image-text-to-text) y procesamiento de video.
- Generacion de codigo, revision de codigo de seguridad y operaciones de terminal/CLI.
- Tool calling y function calling, segun las etiquetas de la model card.
- Uso en agentes con razonamiento multi-paso (trazas SWE destacadas en la calibracion).
- Capacidad multilingue (ingles y chino como idiomas principales).
- Decodificacion especulativa inline DFly2.1 con cabecera de confianza y correccion de logits.
- Variante "uncensored", sin filtros estandar de moderacion.

## Casos de uso

- Agente de programacion autonomo: el modulo DFly2.1 de decodificacion especulativa y el soporte de tool calling permiten ciclos de edicion de codigo con menor latencia, calibrado ademas con trazas de agentes SWE.
- Revision de código de seguridad: el modelo fue calibrado sobre revision de código de seguridad, por lo que puede usarse para analizar pull requests en busca de vulnerabilidades desde un portatil con 64 GB.
- Operaciones de terminal automatizadas: la calibracion en CLI permite generar y ejecutar comandos de shell dentro de un agente de orquestacion.
- Asistente multimodal local en Mac: la torre ViT de 27 capas procesa imagenes y video sin salir de Apple Silicon, con 44,57 GiB de RAM residente.
- Generacion de escritura creativa sin censura: los filtros de contenido estandar no estan activos, lo que encaja con proyectos de ficcion o dialogo abierto en los que se requiere libertad de expresion.
- Procesamiento multilingue ingles-chino: util para soporte o traduccion de documentacion tecnica entre ambos idiomas.
- Investigacion sobre cuantizacion extrema: el diseno de Engram en SSD y expertos a 2 bits es un caso de estudio directo para trabajar en tecnicas de compresion de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM residente en GPU: 44,57 GiB (47,85 GB) segun la model card.
- Almacenamiento SSD necesario: al menos 118,02 GiB para las tablas Engram (4 shards dedicados) y el repositorio completo ocupa 174,4 GB.
- Hardware objetivo: Apple Silicon con 64 GB de memoria unificada (Mac Studio, MacBook Pro M-series con 64 GB).
- GPU NVIDIA: se indica que el runtime `trex` soporta Metal y CUDA, y que `janght-cuda` y `vmlx` estan en camino; no hay requisitos especificos publicados.
- Cabe en GPU de consumo? No se da detalle; 44,57 GiB residentes superan la VRAM de una RTX 4090 (24 GB) y requieren multipla GPU o hardware de mayor capacidad.
- Opciones de despliegue: `trex` (nativo con Engram en SSD), con `janght-cuda` y `vmlx` anunciados; no se menciona vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-UNCENSORED-JANGH2 | no disponible (bitrate 2,438 bpw) | no disponible | texto, vision, video | other | MLX, 174,4 GB |
| lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4 | no disponible | no disponible | multimodal | no disponible | HF |
| Hy4.1-flash-UNCENSORED | no disponible | no disponible | multimodal | no disponible | HF |

No se dispone de modelos comparables con datos cuantificados en la informacion proporcionada; la comparativa se reduce a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo es "uncensored": no aplica filtros estandar de contenido, lo que implica riesgo legal y de reputacion si se despliega en produccion sin supervisar las salidas.
- La cuantizacion a 2 bits en expertos enrutados puede degradar la calidad frente al modelo base NVFP4; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El repositorio ocupa 174,4 GB; el despliegue exige SSD de alta velocidad y penalizaciones de latencia si las tablas Engram se consultan en disco.
- Licencia "other": revisar el archivo LICENSE antes de cualquier uso comercial; no se confirma permiso comercial en la informacion disponible.
- La model card solicita atribucion a DealignAI y enlace al repositorio al alojar, usar o derivar.
- Idiomas: la cobertura detallada fuera de ingles y chino no esta documentada.
- El pipeline esta marcado como `inference: false`: no se garantiza inferencia directa en el hub de Hugging Face; requiere el runtime `trex`.
- No hay cifras de contexto publicadas; no asumir capacidades de ventana larga sin verificar con el modelo base.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/dealignai/Hy4.1-flash-UNCENSORED-JANGH2)
- [Perfil del autor](https://huggingface.co/dealignai)
- [Perfil en X](https://x.com/dealignai)
- [Modelo base NVFP4](https://huggingface.co/lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4)
