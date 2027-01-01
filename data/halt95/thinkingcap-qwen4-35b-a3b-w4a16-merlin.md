# halt95/ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin

## Resumen

ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin es una cuantizacion INT4 de tipo W4A16 del modelo base `bottlecapai/ThinkingCap-Qwen4-35B-A3B`, un fine-tune del Qwen4-35B-A3B de Qwen: un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con capacidad de vision. La publica el usuario `halt95` (autor tambien del motor Merlin) y esta pensada para servir el modelo completo, incluido su contexto de 1.048.576 tokens (1M), en dos o cuatro GPU de 24 GB como la RTX 3090.

El paquete ocupa 42,3 GiB en disco, una reduccion sustancial frente al modelo en BF16, y se sirve mediante el motor Merlin 3.0.3.4 con un drafter DFlash2 para decodificacion especulativa, cabecera MTP en BF16 y cache KV cuantizada en FP8 con escalas calibradas sobre ThinkingCap. La relevancia practica es que permite ejecutar un MoE multimodal de 35B con contexto de un millon de tokens en hardware Ampere de consumo (sm86), un escenario que normalmente exige GPUs de centro de datos.

Los pesos mantienen la licencia Apache-2.0 del modelo base. El repositorio se publico el 21 de diciembre de 2026 y se actualizo el 31 de diciembre de 2026, con 109 descargas y 0 "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas con 256 expertos enrutados por capa, 30 capas de Gated DeltaNet y 10 capas de atencion completa; incluye torre de vision y tabla de embeddings n-gram (PLE) |
| Parametros totales | 35B (nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16: expertos enrutados en INT4 g128 simetrico con rotacion Hadamard; tabla PLE (20B parametros) en FP8 E4M3; capas Gated DeltaNet, atencion completa, expertos compartidos, `lm_head` y torre de vision en BF16; cabecera MTP en BF16; cache KV en FP8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con rasgos hibridos de espacio de estado: de las 40 capas, 30 usan Gated DeltaNet y solo 10 usan atencion completa, lo que reduce el coste de atencion en contextos largos. Cada capa contiene 256 expertos enrutados, de los que se activan un subconjunto limitado por token (3B activos de 35B totales). Ademas de los expertos compartidos, incorpora una tabla de embeddings n-gram de tipo PLE de 20.000 millones de parametros, almacenada en FP8 y cargada en RAM del host durante la inferencia, y una torre de vision para entrada image-text-to-text.

No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset ni si el fine-tune de ThinkingCap empleo RLHF o DPO del modelo Qwen4-35B-A3B original. La cuantizacion aplica una receta W4A16 con rotacion Hadamard sobre los expertos enrutados (denominada por el autor "rotated W4A16") y calibracion FP8 de la cache KV sobre ThinkingCap. El despliegue aprovecha ademas una cabecera MTP (multi-token prediction) y decodificacion especulativa con el drafter DFlash2 del motor Merlin.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento ("thinking") configurable; los benchmarks se publicaron con "thinking on, effort high".
- Comprension de imagenes y texto (pipeline `image-text-to-text`) mediante la torre de vision incluida en BF16.
- Procesamiento de contexto largo de hasta 1M tokens, con planes de atencion hibridos (Gated DeltaNet + atencion completa).
- Decodificacion especulativa mediante cabecera MTP y drafter DFlash2 en el motor Merlin.
- Servido con API compatible con OpenAI a traves de Merlin 3.0.3.4.
- Capacidades de tool calling, uso de agentes o razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada.
- Capacidad multilingue: limitada al ingles segun la model card.
- Capacidad de audio: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo acepta entradas mixtas imagen-texto con hasta 1M tokens de contexto, lo que permite procesar contratos, informes o manuales tecnicos completos con figuras en una sola pasada, sin troceado ni recuperacion.
- Asistente de codigo sobre repositorios completos: con 1M de contexto puede ingerir arboles de proyecto y multiples ficheros simultaneamente; el MoE de 3B activos mantiene coste por token bajo frente a modelos densos de tamano similar.
- Servicio de chat de baja concurrencia en hardware de consumo: en 2x RTX 3090 ofrece 237,1 tok/s en un flujo y 907,2 tok/s con ocho flujos de 4K, adecuado para prototipos, demos o entornos de desarrollo con varias GPU de 24 GB.
- Extraccion de informacion de imagenes y texto en pipelines internos: la torre de vision permite clasificar o describir capturas, formularios o diagramas junto a texto de acompanamiento, con salida en formato texto desde un servidor compatible con OpenAI.
- Razonamiento con esfuerzo alto en tareas analiticas: el modo thinking configurable permite usar el modelo para sintesis, comparativas o planes paso a paso cuando la latencia no es critica.
- Despliegue en un cluster pequeno con memoria limitada: el pool KV FP8 de 1.477.361 tokens en 2x 3090 y 5.043.151 en 4x 3090 permite mantener miles de conversaciones o sesiones abiertas en memoria.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint es un caso de estudio de un esquema W4A16 con rotacion Hadamard y PLE en FP8, replicable y comparable con el modelo base en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor publica cifras de rendimiento del motor en su bench card, con razonamiento activo y esfuerzo alto:

| GPUs | Decodificacion, un flujo (4K / 1M) | 8 flujos | Prefill (32K en frio) | Contexto maximo |
|---|---|---|---|---|
| 4x RTX 3090 | 252 / 282 tok/s | 1.023 tok/s | 16.635 tok/s | 1M |
| 2x RTX 3090 | 237,1 / 248,7 tok/s | 907,2 tok/s | 10.470 tok/s | 1M |

Los 8 flujos corresponden a ocho prompts de 4K. Los planos indicados son 2x TP2+EP y 4x TP2xPP2+EP respectivamente. El pool KV maximo medido es de 1.477.361 tokens en 2x RTX 3090 y 5.043.151 tokens en 4x RTX 3090.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 42,3 GiB en disco; no cabe en una sola tarjeta de 24 GB. Requiere 2 o 4 GPU de 24 GB tipo RTX 3090.
- GPU recomendadas y probadas: 2x RTX 3090 (Ampere, sm86) y 4x RTX 3090. El autor enlaza una matriz de hardware para otras tarjetas.
- RAM del host: unos 40 GiB disponibles, necesarios en parte por la tabla n-gram PLE de 19 GiB que se carga en RAM al servir.
- Disco: 42,3 GiB para el checkpoint, mas el motor Merlin y caches. El repositorio completo en Hugging Face ocupa 92,1 GiB (ramas adicionales como `ple-bf16`).
- Interconexion: se recomienda P2P entre tarjetas (`nvidia-smi topo -p2p r` debe mostrar `OK`); sin P2P se activa un perfil mas lento y no probado.
- Opciones de despliegue: el motor Merlin 3.0.3.4 es el soportado de forma oficial (`setup.sh --model qwen4-35b-a3b-thinkingcap`), con servidor compatible con OpenAI en `127.0.0.1:8000`. La libreria declarada es vllm, pero no se detalla si el checkpoint es compatible directamente con vLLM upstream, llama.cpp, Ollama o TGI; esta informacion no esta disponible.
- Latencia y throughput: segun la tabla de benchmarks, 237,1 a 252 tok/s por flujo en decodificacion segun el numero de tarjetas, 907,2 a 1.023 tok/s con ocho flujos simultaneos y 10.470 a 16.635 tok/s de prefill para 32K en frio.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de los modelos comparables, por lo que la comparacion se limita a parametros y disponibilidad.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin (esta ficha) | 35B totales / 3B activos | 1M | W4A16, FP8 KV | Apache-2.0 | Pensado para 2-4x 24 GB con motor Merlin |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en esta ficha | BF16 | Apache-2.0 (segun el checkpoint cuantizado) | Modelo base del que deriva esta version |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en esta ficha | no disponible | no disponible | Modelo original de Qwen; el modelo base es un fine-tune suyo |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el uso en castellano u otros idiomas no esta verificado y puede degradar la calidad respecto al modelo base.
- Existe riesgo de alucinacion inherente a modelos generativos, especialmente con sistemas de razonamiento activado; no se han publicado evaluaciones de fidelidad.
- El contexto de 1M tokens requiere un pool KV calibrado; al usarlo con cadenas muy largas, degradaciones de calidad o costes de prefill elevados no estan cuantificados en la informacion disponible.
- La cuantizacion INT4 de los expertos puede introducir perdida de precision frente al modelo base en BF16; no se han publicado benchmarks de calidad comparativos.
- El checkpoint requiere el motor Merlin 3.0.3.4 o compatible; no hay confirmacion de soporte en vLLM upstream, llama.cpp, Ollama ni TGI, por lo que el despliegue queda vinculado a un motor concreto.
- El rendimiento medido depende de P2P entre tarjetas; sin P2P se usa un perfil mas lento y no probado.
- Requiere aproximadamente 40 GiB de RAM del host al servir, a causa de la tabla PLE de 19 GiB, lo que puede ser un cuello de botella en maquinas de 32 GiB.
- La licencia Apache-2.0 permite uso comercial, pero el autor no proporciona garantias de calidad para produccion; se recomienda evaluacion propia antes de desplegar.
- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/ThinkingCap-Qwen4-35B-A3B-BENCH-CARD.md
- Changelog: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin/blob/main/LICENSE
