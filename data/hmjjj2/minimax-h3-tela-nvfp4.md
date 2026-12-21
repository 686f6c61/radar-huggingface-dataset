# hmjjj2/minimax-h3-tela-nvfp4

## Resumen

`hmjjj2/minimax-h3-tela-nvfp4` es un repositorio de pesos cuantizados para el motor de generacion de video `tela` (version 0.5.20 o superior), distribuido por el usuario hmjjj2. No se trata de un modelo de lenguaje, sino de un paquete de checkpoints derivados de la familia MiniMax-H3, orientados a generacion de video a partir de imagen o referencia (ref2v/ref2va) con pesos pre-cuantizados en NVFP4 (tarjetas G4 / serie 50) e INT4 (tarjetas L4 / series 30 y 40).

El repositorio agrupa cuatro variantes base ("H3 rapido", "H3 sin", "H3 ligero" y "H3 pesado") derivadas de `Comfy-Org/MiniMax-H3`, `SulphurAI/Sulphur-3` y `TenStrip/10Eros-Max`, junto con un conjunto de LoRA opcionales para aceleracion (turbo, 4 pasos), refuerzo de movimiento y ajuste de estilo. El tamano total del repositorio es de 141,7 GB.

Su relevancia practica reside en que permite ejecutar generacion de video MiniMax-H3 en GPUs de consumo o de gama profesional con 12 GB o menos de VRAM, a resolucion 480p por defecto, con un flujo de superresolucion 2x opcional mediante RelayVSR y un pipeline de audio independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de video de la familia MiniMax-H3; detalles de backbone no especificados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (G4 / serie 50), INT4 (L4 / series 30 y 40); los originales de referencia son BF16 (40,22-40,23 GB) e int8_convrot (20,97 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Pesos por variante:

| Variante | Origen | Version NVFP4 (G4 / 50) | Version INT4 (L4 / 30-40) |
|---|---|---|---|
| H3 rapido | `Comfy-Org/MiniMax-H3` (`int8_convrot`, 20,97 GB) | `nvfp4/tela_official_nvfp4.safetensors` (12,83 GB) | `int4_l4/tela_official_int4.safetensors` (11,77 GB) |
| H3 sin | `SulphurAI/Sulphur-3` (`s3_ref2va.safetensors`, 40,23 GB BF16) | `nvfp4/tela_s3_nvfp4.safetensors` (12,83 GB) | `int4_l4/tela_s3_int4.safetensors` (11,77 GB) |
| H3 ligero | `TenStrip/10Eros-Max` (`10Eros_Max_h3_TURBO-hybrid_beta5.safetensors`, 40,22 GB BF16) | `nvfp4/tela_10eros_light_nvfp4.safetensors` (12,83 GB) | `int4_l4/tela_10eros_light_int4.safetensors` (11,77 GB) |
| H3 pesado | `TenStrip/10Eros-Max` (`10Eros_Max_raw_v1.0_ref2va.safetensors`, 40,22 GB BF16) | `nvfp4/tela_10eros_heavy_nvfp4.safetensors` (12,83 GB) | `int4_l4/tela_10eros_heavy_int4.safetensors` (11,77 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de backbone, atencion, VAE, codec de audio) ni datos de entrenamiento, numero de tokens, composicion del dataset o metodos de alineacion. Lo que si detalla es la cadena de derivacion de los checkpoints: los pesos originales en BF16 (40,22-40,23 GB) o `int8_convrot` (20,97 GB) se convierten a NVFP4 o INT4 para el motor `tela`, y sobre ellos se montan LoRA mediante el mecanismo `:branch` (no `:fold`, segun las reglas del autor).

Las innovaciones tecnicas documentadas son de inferencia y no de arquitectura: cuantizacion NVFP4 para atencion (`--quant attn=fp4`) y texto (`--quant text=nvfp4a8`), chunking de QKV desactivado por defecto (`--qkv-chunk off`) para evitar artefactos en el primer fotograma a 720p y acelerar la generacion, un modo `--spark on` de micro-aceleracion, y un modulo de superresolucion RelayVSR ejecutable como paso separado. El VAE de video recomendado es `vae/minimax_h3_video_vae_int8_convrot.safetensors`.

LoRA incluidos en el repositorio:

| LoRA | Peso | Funcion |
|---|---|---|
| F rapido (turbo fusion 4step v1.0 lite r32 pruned) | 0,82 GB | Aceleracion, 4 pasos |
| Movimiento (motion booster v2 mlp e995 r8) | 0,04 GB | Refuerzo de movimiento |
| Sin censura 1 (MysticXXX_MMH3-V4) | 0,16 GB | Ajuste de contenido |
| Sin censura 2 (HMNSFW-Extreme-Realism) | 0,62 GB | Ajuste de contenido |
| L medio (turbo 4step v1.0 768p bf16) | 1,38 GB | Alternativa de aceleracion |
| D lento (turbo v4 step600 ema hybrid) | 0,79 GB | Alternativa de calidad |
| CodecOPSD | 2,62 GB | Opcional |
| Pika Flex | 1,96 GB | Opcional |
| AnimateDiff V2 768 | 0,09 GB | Opcional |

## Capacidades

- Generacion de video a partir de imagen o referencia (flujos ref2v y ref2va).
- Resolucion por defecto de 480p (832x480), con opcion de superresolucion 2x a 960p y de 720p a 2,5K mediante RelayVSR.
- Aceleracion por destilacion a 4 pasos con los LoRA turbo incluidos.
- Control de movimiento mediante LoRA especifico (motion booster).
- Modulos opcionales de estilo y animacion (CodecOPSD, Pika Flex, AnimateDiff V2).
- Voz en off y musica generadas en etapas separadas: `nyosegawa/irodori-cpu` (precision int8, solo CPU) para voz y `ACE-Music-V1-Flash` para musica.
- Ensamblaje posterior con `ComfyReel`.
- No se documentan capacidades de texto, razonamiento, codigo, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Generacion de clips cortos en GPU de consumo: con los checkpoints INT4 (11,77 GB) o NVFP4 (12,83 GB) el modelo cabe en tarjetas de 12 GB o mas, lo que permite producir clips a 480p en equipos de sobremesa sin GPU de datacenter.
- Prototipado rapido de video a partir de una imagen de referencia: el flujo ref2v con el LoRA turbo a 4 pasos reduce el coste de iteracion en tareas de previsualizacion de storyboard o animatica.
- Superresolucion de material ya generado: el paso independiente `tela render -i clip.mp4 --upscaler relayvsr` escala 5 s de 480p a 960p en 1,67 s de GPU (2,60 s totales) y 10 s en 2,82 s de GPU (4,47 s totales), util para entregar versiones de mayor resolucion sin regenerar.
- Escalado a 2,5K desde 720p: 5 s de 720p a 2,5K en 3,11 s de GPU, adecuado para piezas cortas destinadas a pantallas de alta resolucion.
- Produccion de video con audio integrado: combinando la generacion de video con `irodori-cpu` para voz y `ACE-Music-V1-Flash` para musica, y ensamblando con `ComfyReel`, se cubre el pipeline completo de una pieza narrada.
- Animacion de personajes con control de movimiento: el LoRA motion booster (0,04 GB) permite reforzar el movimiento en clips generados sin reentrenar el modelo base.
- Flujos de trabajo en ComfyUI: los checkpoints estan preparados para montarse con `:branch` sobre el motor `tela` y el arbol de modelos de ComfyUI (`/content/ComfyUI/models`), lo que facilita integrarlos en pipelines existentes de ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son tiempos de superresolucion medidos en una G4:

| Tarea | Tiempo GPU | Tiempo total |
|---|---|---|
| 5 s, 480p a 960p | 1,67 s | 2,60 s |
| 10 s, 480p a 960p | 2,82 s | 4,47 s |
| 5 s, 720p a 2,5K | 3,11 s | no disponible |

## Requisitos de hardware

- VRAM: los checkpoints NVFP4 ocupan 12,83 GB y los INT4 11,77 GB; a ello hay que sumar el VAE de video (`minimax_h3_video_vae_int8_convrot.safetensors`), los LoRA montados (hasta 0,82 + 0,04 + 0,16 + 0,62 GB en el conjunto por defecto) y el overhead del motor, por lo que se recomienda un minimo de 16 GB de VRAM para el flujo completo.
- GPU recomendadas: NVFP4 para G4 y serie 50 (RTX 50); INT4 para L4 y series 30 y 40. Los tiempos de superresolucion citados corresponden a una G4.
- GPU de consumo: si, cabe en tarjetas de 12 GB o mas con los checkpoints pre-cuantizados; el autor advierte de que se necesita espacio en disco de al menos 55 GB antes de comprimir los originales de 40 GB.
- Despliegue: motor `tela` (v0.5.20 o superior) mediante el comando `tela render`; integracion con el arbol de modelos de ComfyUI. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de video.
- Latencia y throughput: solo se conocen los tiempos de superresolucion de la tabla anterior; no hay datos de velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hmjjj2/minimax-h3-tela-nvfp4` | no disponible | no disponible | 480p por defecto, hasta 2,5K con RelayVSR | no disponible | Hugging Face, publico |
| `Comfy-Org/MiniMax-H3` (`int8_convrot`) | no disponible | no disponible | no disponible | no disponible | Hugging Face, publico |
| `SulphurAI/Sulphur-3` | no disponible | no disponible | no disponible | no disponible | Hugging Face, publico |
| `TenStrip/10Eros-Max` | no disponible | no disponible | no disponible | no disponible | Hugging Face, publico |

Los tres modelos de la comparativa son las fuentes de las que derivan los checkpoints de este repositorio; sus pesos originales son de 20,97 GB (int8_convrot) y 40,22-40,23 GB (BF16), frente a 11,77-12,83 GB de las versiones cuantizadas. No hay datos de parametros, contexto ni licencia para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia de los modelos de origen (`Comfy-Org/MiniMax-H3`, `SulphurAI/Sulphur-3`, `TenStrip/10Eros-Max`) antes de cualquier despliegue productivo.
- El repositorio incluye LoRA orientados a contenido para adultos ("sin censura 1" y "sin censura 2") que se montan por defecto segun la configuracion recomendada por el autor; es responsabilidad del usuario revisar el cumplimiento legal y de plataforma.
- El autor documenta reglas estrictas de uso: `--qkv-chunk off` obligatorio en todos los modos para evitar artefactos en el primer fotograma a 720p; la superresolucion no debe encadenarse en la misma orden que la generacion (contamina `--steps 4` y provoca una ralentizacion de hasta 10x y el uso del VAE fp16 lento); los LoRA sobre checkpoints pre-cuantizados solo se montan con `:branch`, nunca con `:fold`.
- Restricciones de entrada: la compresion admite solo BF16 puro o el `int8_convrot` oficial; no admite modelos empaquetados de ComfyUI, la variante `experimental` de "H3 sin" ni el `_int8` estandar de "H3 ligero".
- Resolucion por defecto limitada a 480p (832x480); la calidad superior exige el paso adicional de RelayVSR.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto, al no ser un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no aporta pipeline ni metadatos de licencia o idioma en Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hmjjj2/minimax-h3-tela-nvfp4
- Modelo de origen H3 rapido: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo de origen H3 sin: https://huggingface.co/SulphurAI/Sulphur-3
- Modelo de origen H3 ligero y pesado: https://huggingface.co/TenStrip/10Eros-Max
- LoRA turbo fusion: https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion
- LoRA turbo: https://huggingface.co/lightx2v/Minimax-H3-Turbo
- LoRA de movimiento: https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- LoRA sin censura 1: https://huggingface.co/matheus58457/minimax-h3-loras
- LoRA sin censura 2: https://huggingface.co/Sentinel7/h3
- LoRA D lento: https://huggingface.co/dseditor/minimax-h3-studio-assets
- LoRA AnimateDiff: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Voz en off: https://huggingface.co/nyosegawa/irodori-cpu
- Motor `tela`: `sfumato-ai/tela` (v0.5.20 o superior; no se proporciona URL en la informacion disponible)
