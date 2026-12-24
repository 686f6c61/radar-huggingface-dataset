# hletrd/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantizacion comunitaria del tronco de texto de nvidia/Cosmos3-Nano, empaquetada en tiles de formato block floating point (bfloat4_b y bfloat8_b) para ejecutarse en aceleradores Tensix de Tenstorrent (Wormhole y Blackhole) mediante el runtime tt-metal/ttnn. La publica el usuario hletrd (proyecto Xylolabs/tensix-runner), no afiliado a Tenstorrent, y su objetivo es habilitar inferencia de texto de un modelo de NVIDIA sobre hardware NPU no convencional, reduciendo el peso a 6.4 GB (BFP4) o 9.9 GB (BFP8) frente al modelo base en bf16.

La cuantizacion se aplica selectivamente a las capas de atencion y MLP (bfloat4_b en la variante BFP4, bfloat8_b en la BFP8) manteniendo el resto en bf16, con una degradacion medida de KL de 0,03028 (BFP4) y 0,00078 (BFP8) sobre 16.272 posiciones de WikiText-2 y Wikipedia en coreano. Para desarrolladores que despliegan modelos en infraestructura Tenstorrent (TT-QuietBox 2 con chips Blackhole p300c), esta ficha documenta formatos, rendimiento medido (hasta 7.570 tokens/s en pp512 con 4 chips) y adherencia de la salida greedy frente a transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tronco de texto de Cosmos3-Nano; inicializacion identificada por NVIDIA como Qwen3-VL-8B) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16; empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | openmdw-1.1, con terminos Apache 2.0 heredados de Qwen3-VL-8B |
| Formato de pesos | safetensors empaquetados (text-bfp4-packed/, text-bfp8-packed/); tamano total del repo 13,8 GB |

## Arquitectura y entrenamiento

El modelo es el tronco de texto de nvidia/Cosmos3-Nano, un modelo base que, segun la documentacion citada (Cosmos 3, Tabla 2), tiene como fuente de inicializacion Qwen3-VL-8B de Alibaba Cloud. Sobre esa base, este repositorio aplica una cuantizacion block-floating-point especifica para hardware Tensix: las capas de atencion y MLP se convierten a bfloat4_b o bfloat8_b y el resto permanece en bf16. Los pesos resultantes se empaquetan en tiles nativos del formato Tensix y se ejecutan con tt-metal/ttnn (TT-NN 0.83.0) a traves de tensix-runner.

No se documentan en la informacion disponible los detalles de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO. La validacion numerica se centra en la fidelidad de la cuantizacion: la divergencia KL media respecto al modelo en precision base es 0,03028 para BFP4 y 0,00078 para BFP8, y la decodificacion greedy de 32 tokens coincide con transformers en 32/32 (BFP4 y BFP8 TP4) y 31+1/32 (BFP8 1 chip y TP2), con PCC minima >= 0,999987.

## Capacidades

- Generacion de texto en dominio general (pipeline text-generation).
- Atencion y MLP cuantizados en BFP4/BFP8 con empaquetado Tensix para ejecucion en Wormhole y Blackhole.
- Salida greedy verificada frente a transformers en las configuraciones medidas.
- Soporte multilingue limitado a lo evaluado (ingles y coreano en el calculo de KL); el resto de idiomas no esta documentado.
- No se documentan capacidades de vision, tool calling, agentes, vision multimodal ni modo thinking en esta cuantizacion del tronco de texto.

## Casos de uso

- Despliegue en TT-QuietBox 2: ejecutar generacion de texto sobre 1, 2 o 4 chips Blackhole p300c con tensix-runner; BFP4 ofrece hasta 80,96 tokens/s en 1 chip y 118,33 en configuracion TP2.
- Migracion de cargas de texto a NPUs Tenstorrent: equipos con Wormhole o Blackhole que requieran un tronco de texto de 6,4-9,9 GB pueden usar estas variantes sin GPU NVIDIA.
- Evaluacion de fidelidad de cuantizacion: el calculo de KL (0,00078 en BFP8, 0,03028 en BFP4) permite decidir el compromiso memoria/calidad antes de desplegar en produccion.
- Prototipado en investigacion de block floating point: referencia para medir el impacto de bfloat4_b/bfloat8_b en atencion y MLP frente al bf16 original.
- Inferencia de baja latencia en batch 1: las cifras de tg128 (80,96 tokens/s BFP4 1 chip; 126,35 tokens/s TP2) son adecuadas para aplicaciones interactivas de un solo usuario.
- Benchmark de escalado tensor-parallel: las correlaciones pp512/tg128/d4096 con 1, 2 y 4 chips permiten planificar capacidad de cluster (hasta 7.570,38 pp512 con 4 chips en BFP4).

## Benchmarks y rendimiento

Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0):

| Variante | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Fidelidad: KL media de 0,03028 (BFP4) y 0,00078 (BFP8) sobre 16.272 posiciones (WikiText-2 test y Wikipedia en coreano, plantilla plana y chat). No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/peso empaquetado: 6,409 GB (BFP4) y 9,881 GB (BFP8); descomprimido a bf16 mediante `tensix_bfp.packed unpack`.
- GPU recomendadas: no aplica; el formato esta empaquetado para NPUs Tensix de Tenstorrent (Wormhole, Blackhole p300c).
- Consumer GPU: no compatible de forma directa; el runtime objetivo es tensix-runner/tt-metal, no CUDA.
- Opciones de despliegue: tensix-runner (runtime CLI), tt-metal/ttnn 0.83.0, con extraccion previa a bf16 si se quiere usar en transformers.
- Latencia y throughput: ver tabla de benchmarks; 83,1 W en 1 chip BFP4 frente a 80,1 W en BFP8, con 0,981 J/tok en BFP4 y 1,483 J/tok en BFP8.

## Comparativa con modelos similares

| Aspecto | Cosmos3-Nano-Text-Tensix BFP4 | Cosmos3-Nano-Text-Tensix BFP8 | nvidia/Cosmos3-Nano (base) | Qwen3-VL-8B-Instruct |
|---|---|---|---|---|
| Formato | bfloat4_b en atencion/MLP, bf16 resto | bfloat8_b en atencion/MLP, bf16 resto | no disponible | bf16 (referencia) |
| Tamano empaquetado | 6,409 GB | 9,881 GB | no disponible | no disponible |
| Hardware objetivo | Tenstorrent Tensix | Tenstorrent Tensix | GPU (no especificado) | GPU |
| KL media | 0,03028 | 0,00078 | 0 | no disponible |
| Licencia | openmdw-1.1 + Apache 2.0 | openmdw-1.1 + Apache 2.0 | openmdw-1.1 | Apache 2.0 |
| Disponibilidad | HF (35 descargas) | HF (mismo repo) | HF (NVIDIA) | HF (Qwen) |

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,03028, notablemente mayor que BFP8 (0,00078); en produccion conviene preferir BFP8 si la calidad es prioritaria.
- El repo no publica numero de parametros ni longitud de contexto; no se puede dimensionar el modelo solo a partir del recuento de parametros sin verificar.
- La verificacion greedy solo cubre 32 tokens; no hay evaluacion de calidad en tareas complejas ni de alucinacion.
- Dependencia fuerte del runtime: requiere tensix-runner, kernels Tensix y TT-NN 0.83.0; no hay soporte CUDA ni inferencia fuera del ecosistema Tenstorrent sin desempaquetar a bf16.
- Licencia OpenMDW-1.1 con terminos Apache 2.0 heredados de Qwen3-VL-8B: revisar NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent; las marcas registradas pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Benchmark detallado: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4/blob/main/BENCHMARKS.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Licencia upstream Qwen3-VL-8B: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper Cosmos 3: https://arxiv.org/html/2606.02800v2#S2.T2
