# liqdmetal/Qwen4-35B-A3B-1M-Strata-Pack

## Resumen

Qwen4-35B-A3B-1M-Strata-Pack es un paquete de inferencia preconstruido, no un modelo nuevo, publicado por el usuario liqdmetal para el motor Strata (licencia MIT). Empaqueta los pesos cuantizados del modelo Qwen4-35B-A3B (publicados originalmente por unsloth en formato GGUF) y los reorganiza en el diseno de tres partes que espera la ruta `--pack` de Strata: el tronco de 40 capas, los 256 expertos enrutados por capa en un pool cacheable y la tabla de embeddings n-gram de 20B en un fichero aparte leido bajo demanda.

El objetivo es servir el modelo con ventanas de contexto de 1.048.576 tokens en una unica GPU de 32 GB (RTX 5090), ocupando 31.291 MiB de VRAM y alcanzando entre 300 y 380 tok/s de decodificacion. La separacion del fichero permite que el cache de expertos y el cache KV convivan en la misma tarjeta sin arrastrar la tabla de 20B como pesos ordinarios, que es lo que impide el ajuste en los quants convencionales.

Es relevante ahora porque demuestra que un MoE de aproximadamente 55B parametros (35B de tronco mas 20B de tabla n-gram) puede servirse con contexto de un millon de tokens en hardware de consumo, con decodificacion especulativa MTP y una plantilla de chat ajustada que mejora el cumplimiento de tool calling medido de 22/30 a 28/30 estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla de embeddings n-gram por capa (PLE) y cabeza MTP para decodificacion especulativa |
| Parametros totales | ~55B (35B tronco + 20B tabla n-gram); el dato safetensors del repo base indica 79.872 (en miles de millones) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens (slots), con `--kv-resident 786432` en la config de referencia |
| Tipos de cuantizacion | Q4_K_XL para el tronco (`trunk40-4kxl.gguf`), Q4_0 para KV cache (`--kv q4_0`) y para el drafter MTP (`rt-q4_0-4kxl`) |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco), binario propietario de Strata para expertos (`experts.bin` + `index.txt`), GGUF para la tabla PLE y el vector de control |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 40 capas de tronco y 256 expertos enrutados por capa, con aproximadamente 3B parametros activos por token sobre un total de unos 55B. Una particularidad estructural es la tabla de embeddings n-gram de 20B parametros (`per_layer_token_embd.weight`), que en los quants habituales se almacena dentro del mismo fichero y consume VRAM de forma permanente. El pack la extrae a un fichero separado que se lee bajo demanda mediante `--ple-io direct`.

El empaquetado no modifica los pesos: son los del quant publicado por unsloth, reorganizados en el layout de Strata, mas el drafter MTP convertido al formato de runtime del motor. La decodificacion especulativa se configura con `--spec 4 --spec-min-p 0.35`. La model card indica que el drafter incluido en `MTP/rt-q4_0-4kxl/` es anterior a la actualizacion de pesos MTP de Qwen del 2026-12-07 (commit `e45bb95`); se recomienda el head reconstruido en `MTP/rt-q4_0-4kxl-e45bb95/`. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 1.048.576 tokens.
- Recuperacion en contexto largo: needle in a haystack acertado a 42.692 tokens y 60 % de profundidad; multi-needle 6/6 a 65.087 tokens.
- Tool calling / function calling nativo, con JSON estructurado; la plantilla de chat incluida eleva el cumplimiento estricto de 22/30 a 28/30 en el conjunto de 30 casos del autor.
- Reemision estructurada (prueba Rosetta): 3/3 casos y 3/3 reparaciones.
- Decodificacion especulativa con cabeza MTP para acelerar la generacion.
- Vector de control opcional (`qwen4-35b-a3b-cvec-nht.gguf`) que modula el comportamiento del modelo; se puede desactivar eliminando los argumentos `--control-vector*`.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente en la informacion disponible.
- Vision, audio y capacidades multimodales: no disponibles.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.048.576 tokens de contexto se puede cargar un arbol de codigo o un corpus documental completo en un solo slot y hacer preguntas sobre el, sin troceado ni recuperacion externa.
- Asistentes de codigo con contexto de proyecto: el modelo cabe en una RTX 5090 y mantiene velocidades de 300-380 tok/s, adecuado para autocompletado y generacion de parches en un IDE con el proyecto entero en contexto.
- Automatizacion de tool calling en pipelines: la plantilla de chat incluida y el soporte de JSON estructurado permiten integrar el modelo como planificador que emite llamadas a funciones en flujos de CI/CD o agentes de operaciones.
- Auditoria y extraccion de datos de contratos o expedientes largos: la ventana de un millon de tokens y la prueba multi-needle validada a 65.000 tokens lo hacen util para localizar clausulas o campos concretos en documentos extensos.
- Servicio de atencion al cliente con historial largo: conversaciones multi-turno con contexto persistente en un unico slot, desplegado en una sola GPU de consumo para reducir coste de infraestructura.
- Prototipado e investigacion de contexto largo: el pack permite reproducir experimentos de recuperacion en contexto de hasta un millon de tokens en hardware asequible, con el arnes de benchmarks incluido en el repo.
- Generacion de informes estructurados a partir de fuentes largas: la reemision estructurada validada (Rosetta 3/3) encaja en tareas de transformacion de documentos a JSON o formularios.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5090 de 32 GB con la config de referencia (`--kv q4_0 --max-context 1048576 --kv-resident 786432 --expert-cache auto --spec 4 --spec-min-p 0.35`), 31.291 MiB de VRAM:

| Prueba | Resultado |
|---|---|
| Decodificacion, 1.487 tokens de prompt | 783 tok/s |
| Decodificacion, 10.680 tokens de prompt | 377 tok/s |
| Decodificacion, 42.696 tokens de prompt | 327 tok/s |
| Decodificacion, 85.384 tokens de prompt | 308 tok/s |
| Needle in a haystack, 42.692 tok, 60 % profundidad | acierto |
| Multi-needle, 6 agujas a 65.087 tok | 6/6 |
| Tool-call JSON, 30 casos (estricto / semantico) | 22/30 / 28/30 |
| Tool-call JSON con las cuatro lineas anadidas a la plantilla | 28/30 estricto, 29/30 aceptable (identico en tres ejecuciones) |
| Rosetta (reemision estructurada), 3 casos + 3 reparaciones | 3/3, 3/3 |

Comparacion citada por el autor: `DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF` obtiene 20/30 en el mismo conjunto de 30 casos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: 31.291 MiB en la config de referencia con la lane de 32 GB activa (contexto maximo, cache de expertos automatico, KV residente de 786.432 tokens).
- GPU objetivo: una RTX 5090 de 32 GB. La model card menciona una lane de desbordamiento para 24 GB, aunque no detalla sus cifras.
- No cabe en GPUs de consumo de 24 GB o menos sin la lane de desbordamiento; en 16 GB no es viable con contexto completo.
- Despliegue: exclusivamente mediante el motor Strata (MIT, repositorio en GitHub), usando la ruta `--pack` y los argumentos documentados. No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato empaquetado.
- Throughput: 783 tok/s con prompt corto (1.487 tokens) y 308-377 tok/s con prompts de 10.000 a 85.000 tokens.
- Recomendacion del autor: usar `--prefill auto` en lugar de `--prefill 512`, lo que reduce el time-to-first-token aproximadamente a la mitad sin alterar decode ni VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1M-Strata-Pack | ~55B totales, ~3B activos | 1.048.576 | 308-783 tok/s decode; tool-call 28/30 estricto con plantilla | Apache 2.0 | GGUF + pack Strata en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (base) | ~55B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face |
| DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | ~55B totales, ~3B activos | No disponible | 20/30 estricto en tool-call (mismo conjunto) | No disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta validado.
- El pack depende del motor Strata y de su layout propietario; no se puede cargar en runtimes GGUF convencionales sin conversion.
- El vector de control incluido altera el comportamiento del modelo (orientado a reducir censura); para servir el modelo stock hay que eliminar los tres argumentos `--control-vector*` de la config.
- La plantilla de chat incluye cuatro lineas anadidas por el autor que modifican el comportamiento de tool calling; hay que borrar ese bloque para recuperar el comportamiento original.
- El drafter MTP de `MTP/rt-q4_0-4kxl/` esta desactualizado respecto a los pesos MTP del 2026-12-07; usar `MTP/rt-q4_0-4kxl-e45bb95/`.
- Los benchmarks son mediciones del propio autor en una sola GPU y un unico conjunto de pruebas; no hay validacion independiente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor Strata tienen sus propias condiciones que deben verificarse por separado.
- El autor advierte de trampas de memoria y de la necesidad de seguir un protocolo de health-check para distinguir un servidor degradado de un modelo defectuoso (ver RECIPE.md).

## Enlaces

- Hugging Face: https://huggingface.co/liqdmetal/Qwen4-35B-A3B-1M-Strata-Pack
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata: https://github.com/alesha-pro/Strata
- Comparativa citada: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- QUICKSTART.md, RECIPE.md y BENCHMARKS.md: incluidos en el repositorio de Hugging Face del pack
