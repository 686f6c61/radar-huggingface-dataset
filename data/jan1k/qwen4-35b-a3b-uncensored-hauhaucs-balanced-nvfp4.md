# jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4 es una recuantizacion comunitaria en formato GGUF NVFP4 mixto del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced, una variante sin censura ("uncensored") de la familia Qwen4 de 35B parametros totales con 3B activos y arquitectura MoE. El artefacto lo publica el usuario jan1k y esta pensado para ejecucion local en llama.cpp con soporte de tensores NVFP4 y companions de escala F32.

El modelo base combina un tronco hibrido con atencion y capas DeltaNet/SSM, indexer, hyper-connection, PLE/engram y expertos enrutados, ademas de un bloque MTP (multi-token prediction) y un proyector de vision F16 para tareas image-text-to-text. El paquete incluye el GGUF de texto en NVFP4 (44,52 GB, unos 6,32 BPW) y el proyector de vision en F16 (899 MB), con licencia Apache 2.0.

Su relevancia radica en que permite desplegar un MoE multimodal de 35B en GPUs de consumo o estaciones de trabajo con VRAM limitada, a costa de ser un artefacto experimental no validado en calidad ni en perplexidad. El propio autor advierte que no debe usarse en produccion critica frente a la release firmada K_P de HauhauCS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion + DeltaNet/SSM, indexer, hyper-connection, PLE/engram, MTP) |
| Parametros totales | 56.376.721.024 (metadatos Hub); 35B-A3B segun nombre del modelo |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 mixto (routed experts), Q8_0 (MTP), F16 (proyector vision, blk.39.ffn_down_exps), F32 (router, norm, escalas), BF16 (indexer) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto NVFP4 + proyector vision F16) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con unos 3B activos por token, con un tronco hibrido que mezcla capas de atencion clasica con capas DeltaNet/SSM, un modulo indexer, conexiones hyper-connection y mecanismos PLE/engram. Incluye un bloque MTP (multi-token prediction) para decodificacion especulativa y un proyector de vision F16 que habilita el pipeline image-text-to-text. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La recuantizacion de jan1k aplica una receta conservadora en un solo paso Q8_K_P -> NVFP4, sin intermedio F16 ni imatrix. Solo las 119 matrices de expertos enrutados de las capas 0-39 del tronco se convierten a NVFP4; blk.39.ffn_down_exps.weight se mantiene en F16 como excepcion anti-colapso. Atencion, DeltaNet/SSM, indexer, hyper-connection, PLE/engram, embedding, output, router, norm y expertos compartidos conservan sus tipos originales. El bloque MTP permanece en Q8_0. Se anaden tensores companion .scale en F32 para cada tensor NVFP4. La validacion estructural reporta 1031 tensores (912 fuente + 119 escalas) y errors=0, pero no se han realizado pruebas de generacion, perplexidad ni calidad.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y multilingue.
- Razonamiento y codigo, segun los tags agentic y coding del repositorio.
- Capacidades multimodales image-text-to-text mediante el proyector de vision F16 incluido.
- Roleplay y generacion sin censura (variante uncensored del modelo base).
- Soporte de agentes y tool calling: no confirmado explicitamente en la informacion disponible, aunque el tag agentic sugiere orientacion a flujos agenticos.
- Decodificacion especulativa mediante bloque MTP (multi-token prediction).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales sin censura: el modelo puede gestionar dialogos multi-turno en ingles y chino con un MoE de 3B activos, lo que reduce el coste computacional por token frente a un denso de 35B.
- Analisis de imagenes y documentos: el proyector F16 permite pasar imagenes junto con texto para descripcion, extraccion de informacion o VQA en un pipeline image-text-to-text.
- Generacion de codigo asistida en local: los tags coding y agentic apuntan a uso en IDE o scripts de automatizacion, siempre que se acepte el estado experimental del artefacto.
- Roleplay y generacion creativa sin filtros: la variante uncensored esta orientada a este escenario, con menor rechazo de contenido sensible.
- Prototipado de agentes con MTP: el bloque multi-token prediction puede acelerar la decodificacion en flujos agenticos de varios pasos, aunque no hay benchmarks que lo confirmen.
- Experimentacion en investigacion sobre cuantizacion NVFP4: el artefacto sirve para estudiar el impacto de NVFP4 mixto en MoE con expertos enrutados, dado que incluye escalas F32 y metadatos compatibles con la fuente.
- Despliegue en estaciones de trabajo con VRAM limitada: los 44,52 GB del GGUF de texto permiten ejecutar un 35B-A3B en GPUs de 48 GB o en configuraciones con offload, algo inviable con pesos F16/BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es una prueba de humo en una RTX 3090 que midio 101-109 tok/s de decodificacion con MTP mientras otro programa ocupaba unos 10,9 GiB de la GPU; el autor indica que debe tratarse como medicion de humo, no como benchmark.

## Requisitos de hardware

- VRAM estimada: unos 44,52 GB para el GGUF de texto NVFP4 mas 899 MB del proyector de vision F16; con overhead de contexto y KV cache, se recomienda al menos 48 GB de VRAM para carga completa.
- GPU recomendadas: A100 80GB, H100, L40S 48GB, RTX A6000 48GB o RTX 6000 Ada 48GB para carga completa; en GPUs de 24 GB sera necesario offload de capas a CPU/RAM.
- Cabe en consumer GPU: si, en RTX 3090/4090 de 24 GB solo con offload parcial; en GPUs de 48 GB (por ejemplo RTX 6000 Ada o A6000) cabe completo.
- Opciones de despliegue: llama.cpp actual con soporte Qwen4/qwen4exp y companions NVFP4; el directorio strata/ ofrece un runtime experimental Strata q4_lite CUDA (no es un artefacto llama.cpp estandar).
- Latencia y throughput: 101-109 tok/s de decodificacion con MTP en RTX 3090 segun la prueba de humo del autor; el rendimiento en Ampere u otro hardware no esta medido para este artefacto exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4 | 35B-A3B (56,38B en metadatos Hub) | no disponible | Solo prueba de humo (101-109 tok/s en RTX 3090) | Apache 2.0 | GGUF NVFP4 comunitario, experimental |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced (base) | 35B-A3B | no disponible | Release firmada K_P, sin datos de benchmark en esta informacion | Apache 2.0 | GGUF, release firmada |
| Qwen4-35B-A3B (familia original) | 35B-A3B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a la familia Qwen4 porque no se han proporcionado datos de rendimiento ni especificaciones de alternativas externas.

## Limitaciones y advertencias

- Artefacto experimental no validado: el autor indica que no se ha probado generacion, perplexidad ni calidad en llama.cpp; solo hay validacion estructural (errors=0).
- No forma parte del manifiesto firmado de HauhauCS ni esta cubierto por su firma de release; para uso importante recomienda los archivos K_P firmados.
- El directorio strata/ es un runtime manual avanzado, solo con prueba de humo; ademas, sus conversiones hacen Q8_0 blk.39.ffn_down_exps.weight y blk.36..39.ffn_down_shexp.weight, lo que introduce perdida adicional.
- Riesgo de alucinacion no evaluado; al ser una variante uncensored, puede producir contenido sensible sin filtros, lo que exige moderacion en produccion.
- Idiomas: solo en, zh y multilingue generico; no hay evaluacion de cobertura en espanol.
- Compatibilidad limitada: requiere llama.cpp reciente con soporte Qwen4/qwen4exp y companions NVFP4; el rendimiento en Ampere u otro hardware no esta medido.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y la falta de benchmarks desaconsejan su uso en produccion critica sin validacion propia.
- El tamano del repo (230,2 GB) incluye el directorio strata/ y artefactos auxiliares, no solo el GGUF principal.

## Enlaces

- Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- README de Strata: strata/README.md dentro del repositorio del modelo
