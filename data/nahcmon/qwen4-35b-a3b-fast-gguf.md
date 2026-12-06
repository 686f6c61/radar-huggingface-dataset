# nahcmon/Qwen4-35B-A3B-fast-GGUF

## Resumen

Qwen4-35B-A3B-fast-GGUF es una cuantizacion GPTQ en formato GGUF del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, disenado para tareas de generacion de texto, razonamiento, codigo y matematicas con un coste computacional de inferencia reducido gracias a su arquitectura dispersa.

El autor de la cuantizacion, nahcmon, ha publicado esta version "Quality" que, segun sus mediciones, obtiene un KLD medio de 0.0647 frente a Q8_0 de referencia, inferior al 0.0812 de la cuantizacion UD-Q4_K_XL de Unsloth con un tamano practicamente identico (25.1 GB). La innovacion principal no es solo la cuantizacion en si, sino el launcher y las modificaciones del motor llama.cpp que permiten ejecutar el modelo en una unica GPU de 12 GB manteniendo los expertos en RAM del sistema, con velocidades de decodificacion de 51.7 tok/s en una RTX 3080 Ti.

El modelo es relevante para desarrolladores que quieren desplegar un MoE de 35B en hardware de consumo, ya que combina una cuantizacion de alta calidad con un esquema de offloading de expertos a RAM que evita la penalizacion severa de velocidad tipica de este tipo de configuraciones. La licencia Apache-2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion dispersa (sparse-attention indexer) y GDN |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token, top-8 routing |
| Longitud de contexto | 36.000 tokens (configuracion recomendada por el autor, 36864) |
| Tipos de cuantizacion | GPTQ con bloques de 256 columnas; tipos Q4_K / Q5_K / Q6_K para expertos, Q8_0 para tensores no expertos |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 archivos; el segundo es la tabla de tokens Q8_0 de Unsloth |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token, usando top-8 routing. Incorpora mecanismos de atencion dispersa (sparse-attention indexer) y capas GDN (gated delta networks), asi como mezcladores de hiper-conexion. La model card de la cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO; esa informacion corresponde al modelo base y no esta disponible en la informacion proporcionada.

La cuantizacion se realizo con GPTQ procesando un bloque de 256 columnas a la vez con compensacion de error, usando la covarianza de entrada real de cada experto registrada con `llama-imatrix`. Los expertos usan los mismos tipos Q4_K / Q5_K / Q6_K que UD-Q4_K_XL, con un error de salida por experto aproximadamente un 20 % inferior. Todos los tensores no expertos (atencion, GDN, mezcladores de hiper-conexion, router, experto compartido, embeddings, salida) se mantienen en Q8_0, y la tabla de tokens por capa se mantiene en Q8_0 en CPU. El launcher modifica llama.cpp para soportar `--moe-cache-mib`, `--moe-cache-cpu-share` y un gate de comparticion en CPU para lotes pequenos.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con 3B parametros activos por token.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4).
- Soporte de tool calling / function calling mediante el flag `--jinja` de llama-server.
- Capacidades de agente y razonamiento multi-paso, segun el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card no lo menciona explicitamente; no disponible.
- Vision y audio: no disponibles en la informacion proporcionada.
- Inferencia con contexto largo (36k tokens) manteniendo velocidades de decodificacion gracias al offloading de expertos a RAM.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 12 GB: el launcher permite ejecutar un MoE de 35B en una RTX 3080 Ti manteniendo los expertos en RAM del sistema, con 51.7 tok/s de decodificacion en prompts cortos y 46.7 tok/s tras un prompt de 28.8k tokens. Adecuado para desarrolladores que quieren probar un modelo grande sin adquirir hardware de datacenter.
- Asistente de codigo en local: con tool calling via `--jinja` y contexto de 36k tokens, se puede integrar en editores o pipelines de CI/CD para generacion y revision de codigo sin enviar datos a la nube.
- Procesamiento de documentos largos: la ventana de 36k tokens y el prefill caliente de 1.492-1.719 tok/s permiten resumir o extraer informacion de documentos extensos en una sola pasada.
- Servicio multi-usuario de baja concurrencia: con `-np 4` y el cache de MoE configurado, el autor reporta 89.8 tok/s totales con 8 chats simultaneos, adecuado para equipos pequenos o uso interno.
- Razonamiento y matematicas en entornos con requisitos de privacidad: al ejecutarse completamente en local, es apto para analisis de datos sensibles sin salida a Internet.
- Prototipado de agentes con contexto largo: la combinacion de contexto de 36k, tool calling y velocidad de decodificacion sostenida permite iterar en bucles de agente multi-paso sin penalizacion severa por el offloading de expertos.

## Benchmarks y rendimiento

Calidad (kld.py, 80 x 512 tokens, KLD y acuerdo top-1 frente a Q8_0 de Unsloth):

| Archivo | KLD medio | KLD 99 % | Top-1 | PPL |
|---|---:|---:|---:|---:|
| Unsloth UD-Q4_K_XL | 0.0812 | 1.179 | 92.72 % | 2.700 |
| Unsloth UD-Q4_K_XL + tabla Q8 | 0.0691 | 1.010 | 93.34 % | 2.688 |
| Esta cuantizacion | 0.0647 | 0.951 | 93.28 % | 2.688 |

Frente a una ejecucion PyTorch de precision completa de los pesos Q8: esta cuantizacion 0.0754, UD-Q4_K_XL + tabla Q8 0.0782, Q8_0 de llama.cpp 0.0533 (suelo por el routing top-8 y el indexer de atencion dispersa de Qwen4).

Velocidad (RTX 3080 Ti 12 GB, Ryzen 5 5600X, 32 GB RAM, NVMe, contexto 36k, KV q8_0):

| Metrica | Unsloth UD-Q4_K_XL, llama.cpp stock | Esta cuantizacion + launcher |
|---|---:|---:|
| Decodificacion, prompt corto | 29.1 tok/s | 51.7 tok/s |
| Prefill 6.4k / 28.8k tokens | 130 / 76 tok/s | 1.492 / 1.719 tok/s en caliente |
| Decodificacion tras prompt de 28.8k | 21.3 tok/s | 46.7 tok/s |
| 8 chats simultaneos, total | no disponible | 89.8 tok/s |

El primer prompt largo tras el arranque es mas lento (~650 tok/s) mientras se leen los expertos desde disco.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB para la configuracion recomendada con expertos en RAM del sistema; el archivo principal ocupa 25.1 GB y el segundo archivo (tabla de tokens Q8_0) 21.8 GB, ambos fuera de VRAM en el esquema del launcher.
- GPU recomendadas: RTX 3080 Ti 12 GB (medida por el autor); cualquier GPU con 12 GB o mas deberia funcionar con el mismo esquema de offloading.
- Cabe en GPU de consumo: si, en GPUs de 12 GB como la RTX 3080 Ti, con expertos en RAM del sistema (32 GB recomendados).
- Opciones de despliegue: llama.cpp / llama-server con los flags del launcher (`--moe-cache-mib`, `--moe-cache-cpu-share`, `--cpu-moe`, `-ot per_layer_token_embd=CPU`); requiere una version reciente de llama.cpp con el gate de comparticion en CPU del repositorio qwen4-fast-llama.cpp. En Windows, `run-qwen4.ps1 -Mode Quality`.
- Latencia y throughput: 51.7 tok/s de decodificacion en prompt corto, 46.7 tok/s tras 28.8k tokens, prefill de 1.492-1.719 tok/s en caliente, 89.8 tok/s totales con 8 chats concurrentes.
- Almacenamiento: se necesitan ambos archivos GGUF (~47 GB en total) mas el modelo base si se quiere comparar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD medio) | Velocidad (tok/s) | Licencia |
|---|---|---:|---:|---:|---|
| Esta cuantizacion (Qwen4-35B-A3B Quality) | 35B totales / 3B activos | 36k | 0.0647 | 51.7 (RTX 3080 Ti) | Apache-2.0 |
| Unsloth UD-Q4_K_XL | 35B totales / 3B activos | no disponible | 0.0812 | 29.1 (RTX 3080 Ti) | Apache-2.0 |
| Unsloth UD-Q4_K_XL + tabla Q8 | 35B totales / 3B activos | no disponible | 0.0691 | no disponible | Apache-2.0 |
| Q8_0 de llama.cpp | 35B totales / 3B activos | no disponible | 0.0533 (suelo) | no disponible | Apache-2.0 |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad frente a Q8_0 (KLD 0.0647 frente a 0.0533); el propio autor senala que el routing top-8 y el indexer de atencion dispersa de Qwen4 amplifican cualquier perturbacion.
- Requiere descargar un segundo archivo de Unsloth (21.8 GB) y enlazarlo manualmente; sin el, el modelo no funciona correctamente.
- El esquema de offloading de expertos a RAM depende de una version reciente de llama.cpp y del gate de comparticion en CPU del repositorio del autor; no funciona con llama.cpp estandar sin esos cambios.
- El primer prompt largo tras el arranque es notablemente mas lento (~650 tok/s) por la lectura de expertos desde disco.
- Riesgo de alucinacion inherente al modelo base; no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion; las metricas disponibles son KLD y velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/nahcmon/Qwen4-35B-A3B-fast-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor y launcher: https://github.com/nahcmon/qwen4-fast-llama.cpp
- Tabla de tokens Q8_0 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
