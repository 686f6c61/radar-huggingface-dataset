# arbicity/Nanbeige4.3-3B-ARBI-4.00bpw

## Resumen

Nanbeige4.3-3B-ARBI-4.00bpw es una version cuantizada del modelo base Nanbeige4.3-3B, distribuida por el usuario arbicity mediante su formato propietario ARBI (trellis quantization). El checkpoint reduce el modelo original a unos 2,7 GiB con una tasa efectiva de 4,0035 bits por peso (bpw), lo que permite ejecutarlo en cualquier GPU NVIDIA de 8 GB o mas con capacidad `sm_80` (Ampere) o superior. El modelo base cuenta con 2.340.827.143 parametros y esta orientado a generacion de texto conversacional con soporte de contexto largo.

La relevancia de esta publicacion es practica: demuestra que un modelo de 3B puede servirse con decodificacion trellis fusionada y kernels INT8 nativos mediante `arbi-kernels` y `arbi-serve`, exponiendo endpoints compatibles con OpenAI y Anthropic. El autor distribuye el modelo bajo licencia Apache 2.0 y lo publica con fecha del 27 de diciembre de 2026. No se han publicado resultados de benchmarks en la informacion disponible, y el modelo tiene 0 descargas y 0 likes en el Hub en el momento de redactar esta ficha.

El publico objetivo son desarrolladores que necesitan desplegar un modelo conversacional de 3B en hardware de consumo o en GPUs de gama media con margen de VRAM para atencion multi-usuario y contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; cuantizacion ARBI v1 `trellis_2d_l16_r8`) |
| Parametros totales | 2.340.827.143 (~2,34B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el tag `long-context` aparece en la model card, sin cifra concreta) |
| Tipos de cuantizacion | ARBI trellis 2D L=16, codebook `w20lloyd-tb`, 4,0035 bpw efectivos; asignacion por capa: 4,5 bpw (89 lineales), 4,0 bpw (33), 3,5 bpw (32), 3,0 bpw (1) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,9 GB); libreria `arbi-serve` con `custom_code` |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, un transformer denso de 2,34B parametros. La cuantizacion aplicada no es escalar por bloques: ARBI utiliza una rotacion de Walsh-Hadamard con bloque de 128, una puntuacion de sensibilidad Hessiana de segundo orden por capa y una busqueda de Viterbi exacta de 20 bits con tail-biting (codebook `w20lloyd-tb`). La asignacion de tasas se distribuye entre 155 capas lineales agrupadas en 89 grupos de sensibilidad, reservando 4,5 bpw para las proyecciones de atencion y de mayor sensibilidad, y bajando hasta 3,0 bpw en una unica capa.

El checkpoint resultante ocupa aproximadamente 2,7 GiB y se sirve con kernels especificos: prefill INT8 en una sola MMA y decodificacion trellis fusionada, implementados en `arbi-kernels` y `arbi-serve`. El servidor activa por defecto una compresion de KV calibrada (`tkv`) y dimensiona el contexto y la concurrencia segun la VRAM disponible. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el `pipeline_tag` del Hub (`text-generation`, `conversational`).
- Soporte declarado de contexto largo mediante el tag `long-context` y la compresion de KV `tkv`; sin cifra concreta de ventana.
- Servicio con API compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`) a traves de `arbi-serve`.
- Cuantizacion con asignacion de bits guiada por sensibilidad Hessiana, orientada a preservar las capas mas criticas.
- No se especifican capacidades de tool calling, agentes, vision o audio en la informacion disponible.

## Casos de uso

- Chat conversacional autoalojado: el checkpoint de 2,7 GiB cabe en GPU de 8 GB, por lo que un equipo con una RTX 3060 o similar puede servir un asistente conversacional con la API compatible con OpenAI sin infraestructura en la nube.
- Atencion al cliente multiusuario: `arbi-serve` dimensiona contexto y concurrencia a partir de la VRAM libre; en una GPU de 16-24 GB el margen de memoria permite mantener varias sesiones simultaneas con el KV comprimido `tkv`.
- Prototipado con clientes OpenAI existentes: al exponer `/v1/chat/completions` y `/v1/responses`, aplicaciones ya escritas contra la API de OpenAI pueden apuntar a `:8000` sin cambios de codigo.
- Integracion con clientes Anthropic: el endpoint `/v1/messages` facilita usar el modelo con herramientas que esperan la interfaz de Anthropic.
- Despliegue en portatiles con GPU Ampere y superior: el requisito `sm_80` y 8 GB de VRAM cubren portatiles con RTX 3060/3070, permitiendo inferencia local en entornos de investigacion sin servidor.
- Evaluacion de cuantizacion trellis: investigadores interesados en tecnicas de compresion pueden comparar este checkpoint con versiones GGUF o EXL3 del mismo modelo base (el autor publica comparativas para otros modelos de su catalogo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las evaluaciones de KL, perplexity (frente a BF16 y EXL3) y throughput en RTX 4090/5090 estan pendientes; la model card remite a otros modelos del mismo autor con tablas completas (Qwen4-35B-A3B-ARBI-4.15bpw y Qwen3.8-27B-ARBI-4.05bpw), que no son directamente comparables por tamano.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,7 GiB de checkpoint mas memoria de trabajo y cache KV; ejecutable en GPU NVIDIA de 8 GB o mas (`sm_80` Ampere o superior).
- GPUs recomendadas: cualquier NVIDIA Ampere o posterior; el autor menciona evaluaciones en RTX 4090 y RTX 5090.
- Compatibilidad con GPU de consumo: si, en modelos con 8 GB de VRAM como minimo (RTX 3060 Ti, 3070, 4060 Ti 16 GB, 4070, 4080, 4090).
- Opciones de despliegue: `arbi-serve` via Docker (`registry.arbicity.com/arbi-serve`) o `uvx arbi-serve`; no se menciona soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles; el autor afirma que publicara mediciones de throughput en RTX 4090/5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-ARBI-4.00bpw | 2,34B | no disponible | ARBI trellis (~2,7 GiB) | Apache 2.0 | Hugging Face, 0 descargas |
| Nanbeige4.3-3B (base BF16) | 2,34B | no disponible | safetensors BF16 | no disponible | no disponible |
| arbcity/Qwen4-35B-A3B-ARBI-4.15bpw | MoE (35B, activos no disponibles) | no disponible | ARBI trellis | no disponible | Hugging Face (autor) |
| arbcity/Qwen3.8-27B-ARBI-4.05bpw | 27B | no disponible | ARBI trellis | no disponible | Hugging Face (autor) |

Las alternativas del mismo autor son modelos mucho mas grandes y no directamente comparables por tamano; no se dispone de datos de rendimiento relativos.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede verificar la degradacion de calidad introducida por la cuantizacion de 4,0035 bpw frente al modelo BF16.
- El formato ARBI y el servidor `arbi-serve` son propietarios del autor; el modelo no es ejecutable con llama.cpp, vLLM, Ollama o TGI segun la documentacion disponible, lo que limita la portabilidad.
- Requiere `custom_code` y kernels propios (`arbi-kernels`): hay una dependencia fuerte de la cadena de herramientas (incluida la imagen Docker en `registry.arbicity.com`) y de las arquitecturas `sm_80` o superiores.
- No se especifican los idiomas soportados ni la longitud maxima de contexto efectiva.
- Riesgo de alucinacion y sesgos: no se han documentado para esta publicacion; al ser un modelo de 3B en 4 bpw, la cuantizacion puede agravar errores en razonamiento y matematicas.
- La licencia Apache 2.0 cubre este checkpoint, pero las condiciones del modelo base Nanbeige4.3-3B no se detallan en la informacion disponible y deben verificarse antes de un uso comercial.
- El checkpoint es muy reciente (27 de diciembre de 2026) y no tiene descargas ni validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arbicity/Nanbeige4.3-3B-ARBI-4.00bpw
- arbi-serve (repositorio): https://github.com/arbicity/arbi-serve
- arbi-kernels (PyPI): https://pypi.org/project/arbi-kernels/
- Modelo comparable del mismo autor: https://huggingface.co/arbicity/Qwen4-35B-A3B-ARBI-4.15bpw
- Modelo comparable del mismo autor: https://huggingface.co/arbicity/Qwen3.8-27B-ARBI-4.05bpw
- Imagen Docker: registry.arbicity.com/arbi-serve
