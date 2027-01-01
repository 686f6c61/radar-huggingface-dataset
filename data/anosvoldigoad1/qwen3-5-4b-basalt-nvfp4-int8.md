# AnosVoldigoad1/Qwen3.5-4B-Basalt-NVFP4-INT8

## Resumen

Qwen3.5-4B Basalt NVFP4 / INT8 es un paquete de cuantizaciones del modelo multimodal Qwen3.5-4B (`Qwen/Qwen3.5-4B`), publicado por el usuario AnosVoldigoad1 y curado por P.AI Studio para su distribucion en PAI LLM Hub. Incluye variantes oficiales y "Heretic" (sin censura, derivadas de `saidutta69/Qwen3.5-4B-heretic`) en tres formatos: Basalt NVFP4 Compact (3,99 GB), Basalt NVFP4 Standard (4,62 GB) e INT8-ConvRot en safetensors (4,59-4,83 GB).

El objetivo es habilitar la inferencia local del modelo base, con soporte multimodal de imagen y texto y decodificacion especulativa (MTP), en GPU NVIDIA Blackwell de consumo con 6-8 GB de VRAM, como las RTX 5050 y 5060 (arquitectura sm_120). La cuantizacion NVFP4 de 4 bits, combinada con tablas auxiliares de embeddings y vision en BF16 o en formato compacto, reduce el peso de los pesos de 4B parametros a menos de 4 GB sin salir del ecosistema Blackwell.

La relevancia practica reside en que el formato `.basalt` requiere un motor especifico: el fork PAI-Basalt v0.12.0 o superior para Windows x64, ya que el `jesdga95/basalt` original no soporta todas las anchuras de capa ni las caracteristicas de Qwen3.5. El repositorio ocupa 26,6 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto) con MTP; arquitectura interna del modelo base no detallada |
| Parametros totales | 4B (segun el nombre del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 Compact (4 bits + empaquetado compacto), NVFP4 Standard (backbone NVFP4 + embeddings/vision BF16), INT8-ConvRot (rotacion + INT8) |
| Idiomas soportados | en, fa, ar, zh, de, fr, es, ja, ko, ru, tr y multilingue |
| Licencia | Apache-2.0 (modelo base); motor PAI-Basalt bajo MIT |
| Formato de pesos | `.basalt` (NVFP4) y `.safetensors` (INT8-ConvRot) |

Variantes publicadas:

| Ruta | Variante | Tamano | Notas |
|---|---|---|---|
| `basalt/qwen35_4b_nvfp4_compact.basalt` | Oficial · Compact | 3,99 GB | Recomendada para GPU Blackwell de 6-8 GB; incluye vision y MTP |
| `basalt/qwen35_4b_nvfp4.basalt` | Oficial · Standard | 4,62 GB | Embeddings y vision BF16 + backbone NVFP4 |
| `heretic-basalt/qwen35_4b_heretic_nvfp4_compact.basalt` | Heretic · Compact | 3,99 GB | Sin censura, compacto |
| `heretic-basalt/qwen35_4b_heretic_nvfp4.basalt` | Heretic · Standard | 4,62 GB | Sin censura, estandar |
| `int8-convrot/qwen35_4b_int8_convrot.safetensors` | Oficial · INT8-ConvRot | 4,83 GB | Pesos INT8 con rotacion |
| `heretic-int8-convrot/qwen35_4b_heretic_int8_convrot.safetensors` | Heretic · INT8-ConvRot | 4,59 GB | INT8-ConvRot sin censura |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO: toda esa informacion corresponde al modelo base `Qwen/Qwen3.5-4B` y no se detalla en la model card del paquete cuantizado. La informacion disponible indica un modelo multimodal (pipeline `image-text-to-text`, tags `vision` y `multimodal`) con soporte de MTP (multi-token prediction) integrado en el pack Compact y Standard.

La innovacion tecnica del paquete es el proceso de cuantizacion: los pesos del backbone se convierten a NVFP4, el formato de 4 bits nativo de Blackwell (sm_120), con tablas auxiliares de embeddings y vision en BF16 (variante Standard) o en un empaquetado "compact" que reduce el peso a 3,99 GB a costa de dichas tablas. La variante INT8-ConvRot aplica transformaciones de rotacion sobre los pesos antes de cuantizar a INT8, una tecnica habitual para reducir picos de activacion y preservar precision en capas sensibles. El motor PAI-Basalt, fork MIT de `jesdga95/basalt`, anade perfiles automaticos de margen de VRAM para 8 GB y soporte nativo de Qwen3.5 (2B/4B/9B/27B).

## Capacidades

- Generacion de texto y conversacion multilingue en 11 idiomas identificados (ingles, persa, arabe, chino, aleman, frances, espanol, japones, coreano, ruso y turco), mas tag `multilingual`.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), con modulo de vision incluido en todas las variantes.
- Decodificacion especulativa mediante MTP (multi-token prediction), presente en los packs Compact y Standard.
- Doble familia de pesos: comportamiento estandar alineado y variantes "Heretic" sin censura.
- Servidor local compatible con las APIs de OpenAI y Anthropic mediante `basalt.exe serve`, con cuantizacion del KV cache en NVFP4 (`--kv nvfp4`).
- No se documentan capabilities de tool calling ni de uso como agente en la model card; no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede procesar imagenes y texto en un PC de consumo con 8 GB VRAM gracias a la variante Compact de 3,99 GB, ideal para prototipos de vision sin depender de API externa.
- Chat multilingue en escritorio: los 11 idiomas listados permiten atender consultas en espanol, arabe, persa o japones desde una aplicacion local con servidor OpenAI-compatible.
- Generacion de codigo en entornos de desarrollo locales con GPU RTX 50: el soporte de MTP acelera la generacion con decodificacion especulativa y el servidor `basalt serve` expone endpoints compatibles con clientes existentes.
- Investigacion sobre modelos sin censura: las variantes Heretic permiten estudiar comportamientos sin filtros de seguridad del modelo base, util para evaluacion de sesgos y alineacion.
- Despliegue en portatiles RTX 5070 Laptop: el perfil de margen de VRAM de 8 GB de PAI-Basalt permite ejecutar el pack NVFP4 sin OOM en configuraciones de 6-8 GB.
- Pipeline de cuantizacion reproducible: la coexistencia de formatos NVFP4 e INT8-ConvRot en un mismo repositorio permite comparar precision y latencia entre esquemas de cuantizacion con una unica descarga.
- Inferencia aislada en red air-gapped: el paquete completo puede descargarse con `hf download` y ejecutarse sin conexion con el motor Windows x64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4-6 GB para el pack Compact (3,99 GB de pesos + KV cache); 6-8 GB para el pack Standard (4,62 GB); 6-10 GB para INT8-ConvRot (4,6-4,8 GB).
- GPU objetivo: NVIDIA Blackwell (sm_120), concretamente RTX 5050, 5060 y 5070 Laptop y Desktop segun los tags del repositorio; el motor PAI-Basalt lista RTX 5050 a 5090.
- GPUs recomendadas: RTX 5050 o RTX 5060 de 8 GB con el pack Compact; RTX 5070 o superior con el pack Standard; la variante INT8-ConvRot puede correr en GPUs no Blackwell si el motor safetensors lo permite (no se detalla).
- Despliegue: `basalt.exe serve <archivo.basalt> --port 8080 --kv nvfp4` (Windows x64, PAI-Basalt v0.12.0 o superior). El repo indica que `jesdga95/basalt` original no soporta todas las caracteristicas de Qwen3.5. No se mencionan vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face `Qwen/Qwen3.5-4B` |
| Qwen3.5-4B-heretic | 4B | no disponible | safetensors | no disponible (derivado Apache-2.0) | Hugging Face `saidutta69/Qwen3.5-4B-heretic` |
| Esta version (NVFP4/INT8) | 4B | no disponible | .basalt NVFP4 / .safetensors INT8 | Apache-2.0 | Este repositorio |

Las tres comparten pesos de partida; la diferencia es el formato y el motor de ejecucion. No hay datos comparativos de benchmarks entre las tres variantes.

## Limitaciones y advertencias

- Requisito de motor: los archivos `.basalt` solo funcionan con PAI-Basalt v0.12.0 o superior para Windows x64 (sm_120). El motor original `jesdga95/basalt` no habilita todas las anchuras de capa ni las funcionalidades de Qwen3.5.
- Dependencia de hardware Blackwell: la cuantizacion NVFP4 apunta a GPUs con sm_120; no hay informacion sobre compatibilidad con generaciones anteriores.
- Variantes Heretic: los pesos "uncensored" provienen de `saidutta69/Qwen3.5-4B-heretic` y pueden generar contenido que el modelo base filtraria; no se detalla el proceso de red-team ni las salvaguardas residuales.
- Repositorio sin senal social: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-31 y actualizado el 2027-01-01; no hay validacion de terceros.
- El tamano del repo (26,6 GB) es mucho mayor que cada archivo individual, ya que agrupa seis carpetas con variantes; la cuota de descarga debe gestionarse cuidadosamente en entornos con almacenamiento limitado.
- No se documenta la longitud de contexto ni el comportamiento del modelo en conversaciones largas; los datos del modelo base no estan en esta ficha.
- La licencia Apache-2.0 aplica al modelo base y a los pesos derivados; el motor PAI-Basalt es MIT y el fork de origen `jesdga95/basalt` no especifica su licencia en la informacion disponible.
- No se han publicado benchmarks, curvas de calidad tras cuantizacion NVFP4 o INT8, ni evaluaciones de sesgo; cualquier uso en produccion requiere evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnosVoldigoad1/Qwen3.5-4B-Basalt-NVFP4-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Base Heretic (sin censura): https://huggingface.co/saidutta69/Qwen3.5-4B-heretic
- Motor PAI-Basalt (releases): https://github.com/P-AI-Studio/PAI-Basalt/releases
- Repositorio del motor PAI-Basalt: https://github.com/P-AI-Studio/PAI-Basalt
- Organizacion P.AI Studio: https://huggingface.co/P-AI-Studio
