# jesdga/Qwen3.8-Flash-Next-Basalt

## Resumen

Qwen3.8-Flash-Next-Basalt es un repositorio de pesos cuantizados del modelo Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. El repositorio lo publica el usuario jesdga y no contiene un modelo nuevo entrenado, sino empaquetados en formato propietario `.basalt` (version 2) para el motor de inferencia Basalt, un runtime local orientado a GPU NVIDIA Blackwell (sm_120). Cada fichero `.basalt` es autocontenido: incluye pesos, tokenizador, drafter MTP, proyector de vision y la tabla de hyper-conexiones en int8 que el motor lee al arrancar.

La relevancia de este repositorio es practica: ofrece una via para ejecutar un MoE de gran tamano en hardware de consumo con dos GPU, manteniendo los expertos que no caben en VRAM en RAM del sistema y sirviendo una API compatible con OpenAI y Anthropic. Incluye once packs con cuantizaciones que van desde IQ1_S (65,6 GiB) hasta Q8_0 (178,3 GiB), ademas de dos variantes NVFP4 derivadas de los pesos de NVIDIA.

El modelo base es un MoE de la familia Qwen3.8 con capacidades multimodales (proyector de vision incluido) y decodificacion especulativa mediante una capa MTP. La licencia del modelo base es `qwen-community-1.0`, que impone condiciones de uso comercial que deben revisarse antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con capa MTP para decodificacion especulativa y proyector de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XS, IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_0, NVFP4 (con proyecciones densas en Q6_K o Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other` en el repo) |
| Formato de pesos | `.basalt` version 2 (autocontenido); kit de conversion desde GGUF en `convert/` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con enrutamiento disperso. El repositorio no documenta el numero de parametros totales ni activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la model card oficial de Qwen. Lo que si se detalla es la infraestructura de inferencia: el motor Basalt implementa un esquema de expertos residentes en VRAM con desbordamiento a RAM del sistema, admite una segunda GPU como peer tier de expertos y utiliza KV cache en int8.

La innovacion tecnica mas destacable del empaquetado es la capa MTP (multi-token prediction) autodestilada que incorporan los packs IQ1_S, IQ1_M, IQ2_XS, IQ3_XXS, IQ4_XS y NVFP4, con el objetivo de elevar la tasa de aceptacion del drafter durante la decodificacion especulativa. Los packs de mayor precision conservan la capa MTP original. Ademas, el formato version 2 almacena la tabla de hyper-conexiones en int8 para evitar reconstruirla en cada arranque, y separa el perfil de expertos del fichero de pesos para que el motor pueda actualizarlo sin requerir una nueva descarga. Las variantes NVFP4 conservan los expertos de NVIDIA bit a bit y solo recuantizan cabeza y embeddings a Q8_0.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de una API compatible con OpenAI y Anthropic.
- Razonamiento y respuesta estructurada: el benchmark interno mide un modo "structured" con throughput superior al de prosa, lo que sugiere soporte para salidas con formato (JSON, esquemas).
- Procesamiento de vision: cada pack incluye el proyector de vision del modelo base, por lo que hereda las capacidades multimodales de Qwen3.8-Flash-Next.
- Decodificacion especulativa con capa MTP para acelerar la generacion token a token.
- Despliegue local con reparto de expertos entre VRAM y RAM del sistema, y entre dos GPU.
- Capacidades multilingues: no documentadas en este repositorio; dependen del modelo base.
- Tool calling y uso como agente: no documentado explicitamente en la informacion disponible; debe verificarse en la model card de Qwen3.8-Flash-Next.

## Casos de uso

- Inferencia local de un MoE grande en estacion de trabajo con dos GPU Blackwell: el motor reparte expertos entre la RTX 5090 y una RTX 5060 Ti como peer tier, manteniendo en RAM los expertos que no caben en VRAM. Es adecuado cuando se quiere evitar costes de API en cargas sostenidas.
- Sustitucion de endpoints OpenAI o Anthropic en desarrollo: al exponer una API compatible, el modelo puede conectarse a clientes y frameworks existentes sin reescribir integraciones, usando el pack IQ1_S o IQ2_XS para minimizar huella de memoria.
- Procesamiento de documentos con componente visual: el proyector de vision incluido permite tareas de extraccion o descripcion de imagenes junto a texto, en un unico modelo servido localmente.
- Generacion estructurada en pipelines internos: el rendimiento medido en modo structured (hasta 763 tokens/s con IQ1_S) lo hace viable para rellenar esquemas JSON o formularios en lote.
- Experimentacion con cuantizaciones extremas: la tabla de calidad permite elegir el pack segun el compromiso entre KLD y VRAM; por ejemplo, IQ4_XS ofrece KLD 0,0818 con 90,9 GiB de fichero, frente a IQ1_S con KLD 0,2676 y 65,6 GiB.
- Evaluacion de tecnicas de decodificacion especulativa: la capa MTP autodestilada en varios packs permite comparar tasas de aceptacion del drafter frente a los packs con MTP original.
- Servicio de asistente conversacional con contexto largo: el KV cache en int8 y la API de servidor permiten mantener sesiones multi-turno en una sola maquina, siempre que el modelo base soporte la ventana requerida.

## Benchmarks y rendimiento

Rendimiento medido en el repositorio (single stream, RTX 5090 a 400 W + RTX 5060 Ti a 180 W, tokens/s):

| Pack | Prosa | Estructurado | Chat |
|---|---:|---:|---:|
| NVFP4-DQ6_K | 307 | 601 | 335 |
| UD-IQ3_XXS | 342 | 658 | 399 |
| UD-IQ4_XS | 300 | 608 | 363 |
| UD-IQ2_XS | 345 | 641 | 396 |
| UD-IQ1_S | 389 | 763 | 457 |
| UD-IQ1_M | 364 | 732 | 434 |
| Q8_0 | 112 | 166 | 101 |

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 (512 tokens), referencia BF16 con PPL 3,273:

| Pack | Fichero (GiB) | Expertos (GiB) | PPL | KLD medio | Top-1 coincidente |
|---|---:|---:|---:|---:|---:|
| UD-IQ1_S | 65,6 | 31,1 | 3,405 | 0,2676 | 82,76% |
| UD-IQ1_M | 67,1 | 32,4 | 3,379 | 0,2560 | 83,19% |
| UD-IQ2_XS | 74,4 | 39,4 | 3,289 | 0,1829 | 86,21% |
| UD-IQ3_XXS | 81,6 | 46,8 | 3,242 | 0,1188 | 88,67% |
| UD-IQ4_XS | 90,9 | 56,2 | 3,231 | 0,0818 | 90,52% |
| UD-Q4_K_XL | 106,7 | 71,7 | 3,321 | 0,0496 | 92,63% |
| NVFP4-DQ6_K | 122,0 | 63,3 | 3,304 | 0,0624 | 91,65% |
| NVFP4-DQ8 | 123,3 | 63,3 | 3,297 | 0,0561 | 92,25% |
| UD-Q5_K_XL | 150,5 | 91,6 | 3,293 | 0,0255 | 94,82% |
| UD-Q6_K_XL | 160,6 | 101,7 | 3,283 | 0,0209 | 95,22% |
| Q8_0 | 178,3 | 119,5 | 3,279 | 0,0200 | 95,34% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para los packs.

## Requisitos de hardware

- GPU Blackwell obligatoria (sm_120): RTX 5090, RTX 5060 Ti u otras tarjetas de esa generacion. El motor no soporta arquitecturas anteriores.
- Linux como unico sistema operativo soportado.
- VRAM: los expertos residentes ocupan entre 31,1 GiB (IQ1_S) y 119,5 GiB (Q8_0); el resto de expertos se aloja en RAM del sistema, por lo que se necesita RAM abundante proporcional al tamano del pack.
- Configuracion de referencia del autor: RTX 5090 a 400 W mas RTX 5060 Ti a 180 W, con la segunda GPU como peer tier de expertos.
- Despliegue: exclusivamente mediante el motor Basalt (`bin/basalt serve`), con API compatible con OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con estos ficheros; el kit `convert/` permite convertir GGUF a `.basalt`, no al contrario.
- Throughput: entre 101 y 763 tokens/s segun pack y modo; Q8_0 es el mas lento por su mayor volumen de pesos.
- Almacenamiento: el repositorio completo ocupa 2.569,7 GB, aunque basta descargar el pack individual deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Basalt | no disponible | no disponible | `.basalt` / Basalt | qwen-community-1.0 | Hugging Face (este repo) |
| Qwen3.8-Flash-Next (Unsloth GGUF) | no disponible | no disponible | GGUF / llama.cpp y derivados | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next NVFP4 (NVIDIA) | no disponible | no disponible | NVFP4 / TensorRT-LLM y otros | qwen-community-1.0 | Hugging Face |

La comparacion se limita a los empaquetados del mismo modelo base; no se dispone de datos para comparar con modelos de otras familias en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo nuevo: es una recuantizacion y empaquetado del modelo base Qwen3.8-Flash-Next, con la licencia `qwen-community-1.0` heredada, que puede restringir el uso comercial. Revisar el fichero LICENSE antes de desplegar.
- Dependencia total del motor Basalt y de hardware Blackwell: no hay ruta de ejecucion con llama.cpp, vLLM u Ollama, y no funciona en GPU Ampere, Ada ni en CPU.
- Las cuantizaciones bajas degradan la calidad de forma medible: IQ1_S tiene KLD 0,2676 y solo 82,76% de coincidencia top-1 con la referencia BF16, lo que puede aumentar alucinaciones y errores en tareas sensibles.
- El desbordamiento de expertos a RAM del sistema introduce latencia dependiente del ancho de banda de memoria; el throughput publicado asume una configuracion concreta de dos GPU y no es extrapolable.
- Los numeros de rendimiento y calidad los publica el autor del motor; no hay verificacion independiente en la informacion disponible.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en este repositorio; deben consultarse en la model card de Qwen3.8-Flash-Next.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base y de la cuantizacion elegida.
- El formato `.basalt` version 2 requiere Basalt 0.2.0 o superior; los ficheros version 1 necesitan migracion con `tools/migrations/basalt_v1_to_v2.py`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Web del motor Basalt: https://basaltllm.com
- Repositorio del motor: https://github.com/jesdga95/basalt
- Changelog del formato de fichero: https://github.com/jesdga95/basalt/blob/main/docs/basalt-file-changelog.md
- Documentacion de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision
- Documentacion del formato de modelo: https://github.com/jesdga95/basalt/blob/main/docs/model-file.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
