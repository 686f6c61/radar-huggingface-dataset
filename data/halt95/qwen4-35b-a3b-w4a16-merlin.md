# halt95/Qwen4-35B-A3B-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-W4A16-Merlin es una cuantizacion W4A16 (pesos INT4, activaciones de 16 bits) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token y capacidad de vision, desarrollado por Qwen. La cuantizacion la publica el usuario halt95 y esta disenada especificamente para el motor de inferencia Merlin 3.0.3.0, con el que consigue servir el contexto completo de 1.048.576 tokens (1M) sobre dos o cuatro GPU RTX 3090 de 24 GB.

El checkpoint ocupa 42,3 GiB en disco y emplea una receta propia de rotacion Hadamard para los expertos enrutados (256 expertos por capa, 40 capas), que solo el motor Merlin puede interpretar. Incluye ademas una capa MTP (multi-token prediction) en BF16 para decodificacion especulativa, cache KV en FP8 con escalas calibradas y una tabla de embeddings n-grama (PLE) de 20.000 millones de parametros en FP8 E4M3 que se aloja en RAM del host durante el servicio.

Su relevancia actual reside en que demuestra que un modelo MoE de 35B con vision y contexto de 1M puede ejecutarse en hardware Ampere de consumo (RTX 3090, SM86) con decodificacion de 271-284 tok/s en un solo flujo, algo habitualmente reservado a GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas de atencion completa, 256 expertos enrutados por capa, 40 capas, torre de vision |
| Parametros totales | 35B (segun nombre del modelo base; incluye tabla PLE de 20B en FP8) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (INT4 g128 simetrico en base rotada Hadamard para expertos enrutados); FP8 E4M3 para tabla PLE; BF16 para resto; cache KV en FP8 calibrada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm; requiere motor Merlin 3.0.3.0 para leer la base rotada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atencion: 30 capas de Gated DeltaNet (atencion linear recurrente) y 10 capas de atencion completa, lo que reduce el coste de memoria y computo a contextos muy largos. Sobre esa columna vertebral se aplica un MoE con 256 expertos enrutados por capa y 3B parametros activos por token, mas una torre de vision que habilita la entrada image-text-to-text. El checkpoint incluye una capa MTP (multi-token prediction) en BF16, con sus expertos, que actua como drafter para decodificacion especulativa.

La cuantizacion W4A16 de halt95 aplica INT4 con grupo de 128 y simetria a los expertos enrutados, pero en una base rotada mediante Hadamard (receta propia de Merlin) que no es compatible con motores genericos. La tabla de embeddings n-grama PLE (20B parametros) se guarda en FP8 E4M3 con una escala global y se carga en RAM del host. El resto de componentes (shared experts, routers, embeddings, lm_head, torre de vision) permanecen en BF16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento (thinking) activable y nivel de esfuerzo configurable ("effort high" en los benchmarks).
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias a la torre de vision.
- Generacion de codigo y matematicas (capacidad heredada del modelo base; sin benchmarks publicados en esta ficha).
- Contexto largo de hasta 1M tokens, con atencion hibrida Gated DeltaNet + atencion completa.
- Decodificacion especulativa mediante capa MTP incluida en el checkpoint.
- Cache KV en FP8 con escalas calibradas para reducir huella de memoria.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.
- Multilingue limitado: la model card declara unicamente ingles.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un codebase entero y responder preguntas de arquitectura o localizar dependencias sin trocear el contenido.
- Procesamiento de documentos extensos con imagenes: informes, contratos o articulos cientificos con figuras, combinando la torre de vision y el contexto largo en una sola pasada.
- Asistentes de investigacion sobre corpus largos: resumen y extraccion de informacion de libros tecnicos o transcripciones de varias horas.
- Despliegue en laboratorios con hardware de consumo: dos o cuatro RTX 3090 con P2P permiten servir el modelo completo a 271-284 tok/s por flujo, adecuado para prototipos y equipos pequenos.
- Servicio multiusuario de baja concurrencia: 8 flujos simultaneos a 1.060-1.192 tok/s sobre 2 o 4 RTX 3090, suficiente para un equipo interno.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible de W4A16 con rotacion Hadamard y cache KV FP8 para comparar frente a BF16.
- Razonamiento con modo thinking: tareas de analisis que se benefician de cadenas de razonamiento largas con el nivel de esfuerzo alto.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en la model card (thinking on, effort high):

| GPUs | Decode 1 flujo (4K / 1M) | 8 flujos a la vez | Prefill en frio (prompt 32K) | Contexto maximo |
|---|---|---|---|---|
| 4x RTX 3090 | 284 / 239 tok/s | 1.192 tok/s | 15.748 tok/s | 1M |
| 2x RTX 3090 | 271 / 250 tok/s | 1.060 tok/s | 9.394 tok/s | 1M |

Layouts: 2x TP2+EP y 4x TP2xPP2+EP. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no se indica cifra exacta de VRAM por GPU; el checkpoint ocupa 42,3 GiB en disco y requiere al menos dos RTX 3090 de 24 GB. Una sola tarjeta de 24 GB no es suficiente.
- GPU probadas: 4x RTX 3090 (24 GB) con pool KV de 4.644.803 tokens y 2x RTX 3090 (24 GB) con pool KV de 1.477.361 tokens, ambas con contexto de 1M.
- Requisito de interconexion: P2P operativo entre tarjetas (`nvidia-smi topo -p2p r` debe mostrar `OK`).
- RAM del host: 69 GiB disponibles (unos 20 GiB para la tabla n-grama y el embedding de tokens).
- Disco: 42,3 GiB para el checkpoint, mas el motor y las caches.
- Despliegue: exclusivamente mediante el motor Merlin 3.0.3.0 (servidor compatible con OpenAI en 127.0.0.1:8000 tras ejecutar `./setup.sh --model qwen4-35b-a3b`). No es compatible con vLLM estandar, llama.cpp, Ollama ni TGI debido a la base rotada Hadamard de los expertos.
- Existe una rama `ple-bf16` con la tabla n-grama en BF16 como alternativa.
- Latencia y throughput: ver tabla de benchmarks (271-284 tok/s en decodificacion de un flujo; 9.394-15.748 tok/s de prefill con prompt de 32K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-Merlin | 35B totales / 3B activos | 1M | Apache-2.0 | Cuantizacion W4A16 para Merlin; 42,3 GiB; 2-4x RTX 3090 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M (segun model card) | Apache-2.0 | Pesos BF16; requiere mucha mas VRAM; motor generico |
| Modelos MoE de ~30-40B con cuantizacion INT4 generica | ~30-40B | variable | variable | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos entre esta cuantizacion y el modelo base BF16 en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado ni evaluado.
- La cuantizacion W4A16 en base rotada Hadamard solo la lee el motor Merlin; no es portable a vLLM estandar, llama.cpp, Ollama ni TGI.
- Requiere al menos dos GPU RTX 3090 con P2P funcional y 69 GiB de RAM en el host; no cabe en una sola tarjeta de 24 GB.
- La cuantizacion INT4 de los expertos puede degradar la calidad frente al modelo base BF16; no se publican benchmarks de calidad que lo cuantifiquen.
- Riesgo de alucinacion propio de los modelos de lenguaje; el modo thinking no elimina este riesgo.
- La tabla PLE en FP8 E4M3 con escala global unica puede introducir perdida de precision adicional respecto a la rama `ple-bf16`.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso de licencia.
- El checkpoint depende de una version concreta del motor (Merlin 3.0.3.0); cambios de version pueden afectar la compatibilidad.
- El recuento de parametros del repositorio no esta verificado por la plataforma; el tamano de 35B procede del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin
- Rama `ple-bf16`: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin/tree/ple-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/main/benchmarks/2026-12-14/Qwen4-35B-A3B-BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/main/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/main/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin/blob/main/LICENSE
