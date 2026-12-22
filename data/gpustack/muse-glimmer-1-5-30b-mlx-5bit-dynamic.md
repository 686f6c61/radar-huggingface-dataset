# gpustack/Muse-Glimmer-1.5-30B-MLX-5bit-dynamic

## Resumen

Muse-Glimmer-1.5-30B-MLX-5bit-dynamic es una cuantizacion dinamica de 5 bits en formato MLX del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por gpustack para ejecucion nativa en Apple Silicon. El checkpoint emplea cuantizacion afin de precision mixta con `group_size = 64` y el preset `q5-dynamic`, e incluye el drafter especulativo meta-models/Muse-Glimmer-1.5-30B-assistant empaquetado en el subdirectorio `speculator/`.

El modelo resuelve el problema de ejecutar un modelo de 30B de parametros con capacidad imagen-texto en hardware de consumo de Apple (memoria unificada), preservando la torre de vision completa en BF16 y aplicando cuantizacion selectiva: 8 bits en las capas mas sensibles (`lm_head`, `embed_tokens`, `q_proj`, `k_proj`, `o_proj`, `gate_proj` y una mas) y 5 bits en el resto de proyecciones. El repositorio ocupa 31.2 GB en 12 shards, con aproximadamente 23.90 GiB de pesos cuantizados.

Es relevante porque demuestra una estrategia de cuantizacion mixta orientada a calidad (precision superior en modulos criticos) combinada con decodificacion especulativa integrada, pensada para el motor de inferencia Genie de gpustack con kernels Metal y cache de prefijos radix sin copia. La licencia es Apache 2.0, tanto para el modelo objetivo como para el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo `muse_glimmer` con torre de vision); arquitectura interna detallada no disponible |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado en la ficha) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine `group_size = 64`, metodo `rtn`; preset `q5-dynamic` (5 bits base, 8 bits en 262 overrides, BF16 preservado en vision tower, normas y adaptador de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cabeceras alineadas a 64 bytes, 12 shards, ~23.90 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text con torre de vision. La cuantizacion se aplica sobre las proyecciones lineales del transformer: las capas mas sensibles a la perdida de precision (`lm_head`, `embed_tokens`, `gate_proj`, `k_proj`, `o_proj`, `q_proj` y una mas, con 262 overrides en total) se mantienen en 8 bits (`Q8G64`), mientras que el resto de proyecciones cuantizadas bajan a 5 bits (`Q5G64`). La torre de vision (`vision_tower.*`), las normas, el adaptador/proyeccion de vision y 4 RMSNorms de capa se conservan en BF16.

El paquete incluye en `speculator/` el modelo meta-models/Muse-Glimmer-1.5-30B-assistant, un drafter para decodificacion especulativa que el motor Genie carga automaticamente. Los detalles de datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. El tag `dflash2` sugiere soporte de una variante de decodificacion especulativa, aunque no se documentan sus detalles tecnicos.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes y texto combinados mediante la torre de vision preservada en BF16.
- Razonamiento multimodal a partir de entradas imagen-texto.
- Decodificacion especulativa acelerada mediante el drafter empaquetado en `speculator/`.
- Ejecucion nativa en Apple Silicon via MLX y el motor Genie (kernels Metal / Metal 4, cache de prefijos radix).
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente visual en local para Mac: el modelo procesa imagenes junto a texto en un equipo Apple Silicon con memoria unificada suficiente, sin depender de la nube, gracias a la torre de vision en BF16 y los pesos cuantizados de ~23.90 GiB.
- Analisis de capturas y documentos en escritorio: integracion en aplicaciones macOS que necesitan describir imagenes o extraer informacion de capturas mediante el pipeline image-text-to-text.
- Prototipado de agentes multimodales en investigacion: uso del drafter especulativo para reducir latencia en generaciones iterativas durante experimentos con entrada visual.
- Servicio local de inferencia con Genie: despliegue con `genie serve` o `genie start` para exponer el modelo como endpoint en una red local, aprovechando la cache de prefijos radix sin copia en conversaciones multi-turno.
- Evaluacion de tecnicas de cuantizacion mixta: el checkpoint sirve como referencia reproducible para medir el impacto de 5 bits frente a 8 bits selectivos en calidad de salida multimodal.
- Generacion de codigo asistida por capturas: el modelo puede recibir una imagen de un error o diagrama y generar texto o codigo asociado, aunque el soporte especifico de tool calling no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 23.90 GiB de pesos cuantizados, mas overhead de contexto y cache KV; el repo completo ocupa 31.2 GB. Requiere un Mac con memoria unificada holgada (32 GB o mas como minimo practico).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no esta disenado para GPU NVIDIA/AMD.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de gama alta con 32 GB o mas de memoria unificada; no aplica a GPUs de consumo tipo RTX.
- Opciones de despliegue: motor Genie de gpustack (recomendado, con `genie serve`, `genie start` y `genie generate`), libreria MLX y mlx-vlm; requiere macOS 14.0+ (macOS 26.0+ recomendado) y Node.js 18+ para instalar Genie.
- Latencia y throughput: no disponibles; el uso del drafter especulativo y la cache de prefijos radix estan orientados a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gpustack/Muse-Glimmer-1.5-30B-MLX-5bit-dynamic | 30B (base) | no disponible | MLX safetensors 5-bit dynamic | Apache 2.0 | Cuantizacion mixta 5/8 bits con drafter incluido |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Apache 2.0 | Modelo base sin cuantizar, referencia de calidad |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | Apache 2.0 | Drafter especulativo, no un modelo completo |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5 bits introduce perdida de precision frente al modelo base en BF16; las capas criticas se protegen con 8 bits, pero el impacto real en calidad no esta medido en la informacion disponible.
- El checkpoint esta orientado exclusivamente a Apple Silicon (MLX/Metal); no es portable directamente a CUDA ni a otros backends.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- La longitud de contexto no esta especificada, lo que impide planificar casos de uso con ventanas largas sin verificacion previa.
- El recuento de parametros de 30B proviene del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos o VRAM.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo depende de Genie para el uso recomendado; otras rutas (MLX puro, mlx-vlm) pueden no cargar automaticamente el drafter especulativo.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Muse-Glimmer-1.5-30B-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter especulativo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Genie: https://github.com/gpustack/genie
