# halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-abliterated-W4A16-Merlin es un checkpoint cuantizado del modelo Qwen4-35B-A3B en su variante abliterada de huihui-ai, publicado por halt95 para el motor de inferencia Merlin (version 3.0.3.4). Es un modelo de mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, con soporte de vision, pensado para ejecutarse con contexto completo de 1.048.576 tokens (1M) sobre dos o cuatro GPU de 24 GB.

La cuantizacion es de tipo W4A16: los expertos enrutados se almacenan en INT4 con cuantizacion por grupo de 128 en una base rotada por transformada de Hadamard que solo Merlin puede leer, mientras que el resto de componentes (DeltaNet con compuerta, atencion completa, expertos compartidos, routers, embeddings, lm_head, torre de vision y la capa MTP) permanecen en BF16. El resultado ocupa 42,3 GiB en disco y libera memoria de VRAM para una cache KV en FP8 con escalas calibradas.

Es relevante porque demuestra que un MoE de 35B con vision y contexto de un millon de tokens puede servir con decodificacion especulativa (DFlash2) sobre hardware Ampere de consumo (RTX 3090), alcanzando 278 tok/s en un solo flujo con cuatro GPU. La contrapartida principal es la abliteracion: el modelo no rechaza solicitudes como el original, por lo que su comportamiento en materia de seguridad difiere del de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas DeltaNet con compuerta (30) y capas de atencion completa (10), 40 capas en total, 256 expertos enrutados por capa, torre de vision y capa MTP |
| Parametros totales | 35B (3B activos por token) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (INT4 g128 simetrico en base rotada por Hadamard para expertos enrutados), FP8 E4M3 para la tabla de embeddings n-grama (PLE), BF16 para el resto; KV cache en FP8 con escalas calibradas |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), empaquetado para el motor Merlin |
| Tamano del repo | 86,4 GB |
| Tamano en disco del checkpoint | 42,3 GiB |
| Pipeline | image-text-to-text |
| Libreria | vLLM (declarada), Merlin 3.0.3.4 (motor real de ejecucion) |
| Modelo base | huihui-ai/Huihui-Qwen4-35B-A3B-abliterated |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE de 40 capas y 256 expertos enrutados por capa, con 3B parametros activos por token. La arquitectura combina 30 capas de Gated DeltaNet con 10 capas de atencion completa, una torre de vision y una capa de prediccion multi-token (MTP) que habilita decodificacion especulativa. Incorpora una tabla de embeddings n-grama (PLE) de 20B parametros en FP8 E4M3 con escala global unica, que se carga en RAM del host durante el servicio.

Sobre ese base, huihui-ai aplico una edicion de abliteracion (edicion de rechazo) en las capas 3 a 31 segun su model card, modificando los pesos para eliminar el comportamiento de rechazo del modelo original. halt95 tomo esa version en la revision `ab982bc91941d8fb1404683ba9e8d3baef3ebe39` (10 de diciembre de 2026) y la cuantizo: los expertos enrutados pasaron a INT4 g128 simetrico en una base rotada por Hadamard propia del receta W4A16 de Merlin; la capa MTP y sus expertos permanecen en BF16; y la cache KV se cuantiza a FP8 con escalas calibradas (`qsa_kv_scales.json`). No se documentan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional con contexto de hasta 1M tokens.
- Razonamiento con modo de pensamiento (thinking) configurable; los benchmarks se reportan con modo thinking activado y esfuerzo alto.
- Capacidades de vision: procesamiento de entrada imagen-texto (pipeline image-text-to-text, torre de vision en BF16).
- Decodificacion especulativa mediante capa MTP y drafter DFlash2.
- Cache KV en FP8 con escalas calibradas para reducir memoria por token.
- Capacidades multilingues limitadas al ingles (`en` es el unico idioma declarado).
- Comportamiento sin rechazo por la edicion de abliteracion (no es una capacidad funcional, pero condiciona todas las anteriores).
- No se documentan en la informacion disponible soporte de tool calling, function calling, agentes o capacidades de audio.

## Casos de uso

- Procesamiento de documentos extensos: con 1M tokens de contexto puede ingerir manuales tecnicos, expedientes o repositorios de codigo completos en una sola peticion, eliminando la necesidad de pipelines de chunking y recuperacion.
- Analisis de imagenes industriales o medicas: la torre de vision integrada permite explorar imagenes junto a instrucciones largas de texto, por ejemplo para clasificar imagenes con criterios descritos en un documento de referencia.
- Asistente tecnico local: su ejecucion sobre 2-4 GPU RTX 3090 en un servidor propio lo hace adecuado para entornos con requisitos de privacidad donde los datos no pueden salir de la organizacion.
- Generacion de codigo con contexto de repositorio completo: el contexto de 1M permite cargar multiples ficheros fuente y razonar sobre dependencias entre modulos en una sola sesion.
- Analisis de logs y trazas distribuidas: el contexto largo y el throughput de prefill (10.181 tok/s con 2 GPU, 16.614 tok/s con 4) permiten cargar incidentes largos y resumirlos o correlacionarlos.
- Servicio de chat de alta concurrencia en hardware de consumo: con 8 flujos simultaneos alcanza 1.032-1.126 tok/s, suficiente para cargas departamentales.
- Investigacion sobre comportamiento de modelos abliterados: sirve como referencia para estudiar como la edicion de rechazo afecta al rendimiento en tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta metricas de inferencia medidas con Merlin 3.0.3.4, modo thinking activado y esfuerzo alto:

| GPUs | Decodificacion, un flujo (4K / 1M) | 8 flujos simultaneos | Prefill en frio (32K) | Contexto maximo |
|---|---|---|---|---|
| 4x RTX 3090 | 278 / 248 tok/s | 1.126 tok/s | 16.614 tok/s | 1M |
| 2x RTX 3090 | 271 / 244 tok/s | 1.032 tok/s | 10.181 tok/s | 1M |

La decodificacion cae un 3,7 % (un flujo) y un 4,6 % (8 flujos) respecto al pack por defecto en una comparacion A/B del mismo dia sobre las mismas tarjetas, porque el drafter DFlash2 se entreno sobre el modelo base y acepta menos tokens con este fine-tune. Los disenos probados son TP2+EP con 2 GPU y TP2xPP2+EP con 4 GPU.

## Requisitos de hardware

- VRAM: el checkpoint completo no cabe en una GPU de 24 GB; los disenos probados usan 2 o 4 RTX 3090 de 24 GB con P2P activo.
- GPU probadas: RTX 3090 (Ampere, sm86), en configuraciones 2x TP2+EP y 4x TP2xPP2+EP.
- GPU de gama superior (A100, H100, RTX 4090): no disponibles en la informacion proporcionada; la model card remite a una matriz de hardware del repositorio Merlin.
- RAM del host: unos 40 GiB disponibles, de los cuales unos 20 GiB son para la tabla n-grama PLE y el embedding de tokens.
- Disco: 42,3 GiB para el checkpoint, mas el motor y caches.
- P2P entre tarjetas: recomendado; sin el se arranca un perfil mas lento no probado.
- Despliegue: motor Merlin 3.0.3.4 (servidor compatible con OpenAI en `127.0.0.1:8000`), instalado via `git clone --branch merlin-v3.0.3.4` y `./setup.sh --model qwen4-35b-a3b-abliterated`. Los pesos estan en una base rotada por Hadamard que solo Merlin lee, por lo que no son utilizables directamente con vLLM, llama.cpp, Ollama o TGI pese a que la libreria declarada sea vLLM.
- Latencia y throughput: 271-278 tok/s en decodificacion de un flujo (4K), 244-248 tok/s con 1M de contexto, 1.032-1.126 tok/s con 8 flujos simultaneos y 10.181-16.614 tok/s de prefill en frio con prompt de 32K.
- Pool KV: 1.477.361 tokens con 2 GPU y 5.043.151 tokens con 4 GPU.
- Variante alternativa: la rama `ple-bf16` contiene la tabla n-grama en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin | 35B totales, 3B activos | 1M | W4A16 en base rotada, solo Merlin 3.0.3.4 | Apache-2.0 | Hugging Face, 252 descargas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | no disponible | BF16 del modelo abliterado | Apache-2.0 (segun este repo) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | pesos oficiales | no disponible | Hugging Face |

Los tres comparten arquitectura y parametros; la diferencia esta en el formato (cuantizado INT4 frente a BF16), el comportamiento (abliterado frente al original) y el motor de ejecucion (Merlin frente a los motores habituales). No hay datos de benchmarks de ninguno de los tres en la informacion disponible para comparar calidad.

## Limitaciones y advertencias

- La abliteracion elimina el mecanismo de rechazo: el modelo no rechaza solicitudes como Qwen4-35B-A3B y su comportamiento de seguridad difiere del original. El usuario es responsable del uso que haga.
- El modelo original presenta los sesgos propios de un entrenamiento en ingles; el unico idioma declarado es `en`, sin validacion documentada en otros idiomas.
- Riesgo de alucinacion propio de los modelos de lenguaje, no cuantificado en la informacion disponible.
- Los pesos estan en una base rotada por Hadamard propietaria de Merlin: no hay portabilidad a vLLM estandar, llama.cpp, Ollama o TGI sin reprocesar la cuantizacion.
- Requiere hardware especifico y poco comun: 2 o 4 GPU de 24 GB con P2P mas unos 40 GiB de RAM de host. Una sola tarjeta de 24 GB no sirve.
- La decodificacion rinde entre un 3,7 % y un 4,6 % menos que el pack por defecto del motor, por el entrenamiento del drafter sobre el modelo base.
- El recuento de parametros es una estimacion del autor; no inferir tamano de pesos ni VRAM a partir de el.
- La licencia Apache-2.0 se declara en este repo y su `LICENSE`; conviene verificar las condiciones del modelo base de Qwen antes de un despliegue comercial.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin
- Rama con la tabla n-grama en BF16: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin/tree/ple-bf16
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Tarjeta de benchmarks: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Qwen4-35B-A3B-abliterated-BENCH-CARD.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Changelog: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Licencia: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin/blob/main/LICENSE
