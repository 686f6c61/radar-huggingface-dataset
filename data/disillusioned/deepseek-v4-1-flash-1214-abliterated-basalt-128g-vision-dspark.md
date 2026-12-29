# disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G-Vision-DSpark

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G-Vision-DSpark es un empaquetado de un solo archivo realizado por el usuario disillusioned sobre el modelo base DeepSeek-V4.1-Flash-1214, publicado por deepseek-ai. Se trata de una variante MoE en precision mixta (128G) a la que se ha aplicado la tecnica de abliteration (eliminacion de rechazos) por parte de OrcaRouter, se le ha anadido el proyector de vision de OrcaRouter y se le ha incorporado el drafter original de DSpark de DeepSeek para decodificacion especulativa.

El modelo resuelve la necesidad de disponer de un unico artefacto autocontenido que combine capacidades de texto e imagen (pipeline image-text-to-text) con un consumo de VRAM reducido mediante cuantizacion agresiva de los expertos enrutados (IQ1_S, IQ1_M, IQ2_XXS) y conservacion de pesos criticos en formatos de mayor precision (BF16, F32, Q4_K, Q5_K, Q6_K).

Es relevante porque permite despliegue en dos GPU RTX PRO 6000 Blackwell de 96 GB con un rendimiento medido de 172,6 tokens/s en un cliente y 492,0 tokens/s agregados con 20 clientes concurrentes, gracias a la decodificacion especulativa DSpark integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con proyector de vision y drafter especulativo DSpark |
| Parametros totales | no disponible (denominacion "128G" en el nombre del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurada en los benchmarks) |
| Tipos de cuantizacion | Mixta: IQ1_S, IQ1_M, IQ2_XXS (expertos enrutados); BF16, F32, Q4_K, Q5_K, Q6_K (resto de pesos de texto); IQ4_NL (tabla Engram); MXFP8, MXFP4, BF16, F32 (drafter) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | Pack Basalt de archivo unico (basado en GGUF; repo de 236,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un modelo MoE de deepseek-ai, y hereda los pesos originales en su mayoria, excepto el modelo de texto, que proviene de una version abliterated de OrcaRouter (orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF). La conversion Basalt combina tres componentes: el modelo de texto abliterated en el pack Mix-128G, el proyector de vision de OrcaRouter (en BF16 y F32) y el drafter DSpark original de DeepSeek.

El pack conserva 1.027 tensores originales y expande 16 de ellos para compatibilidad, sumando 1.043 tensores que coinciden por SHA-256 con los cinco shards GGUF preparados. Los 14 checksums de seccion pasan y las 11 secciones de pesos de texto, indices y tokenizer coinciden por SHA-256 con el pack Mix-128G solo de texto. El proyector embebido coincide por SHA-256 con el proyector BF16 de OrcaRouter y el drafter pasa la comprobacion de formato DSpark de Basalt. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La abliteration reduce el comportamiento de rechazo del modelo de texto, lo que implica que puede generar contenido danino. El drafter utiliza los pesos originales de DeepSeek.

## Capacidades

- Generacion de texto e inferencia con arquitectura MoE de gran escala.
- Capacidad de vision: el pipeline es image-text-to-text y el proyector de vision esta integrado en el pack.
- Decodificacion especulativa mediante el drafter DSpark (configurable con `--spec` y `--draft-experts`).
- Soporte multilingue limitado a ingles y chino.
- Modo de razonamiento desactivable (los benchmarks se realizaron con reasoning disabled).
- Generacion de guias de implementacion numeradas de forma consistente (usado como prompt de prueba).
- Compatibilidad de inferencia via el runtime Basalt.
- No se documenta tool calling, function calling ni soporte de agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno apoyandose en una ventana de contexto configurada de 1.048.576 tokens, util para historiales extensos de cliente.
- Procesamiento de documentos con imagenes: al tratar entrada image-text-to-text, puede analizar capturas, diagramas o formularios escaneados junto a texto, integrándose en pipelines de extraccion.
- Generacion de codigo y guias tecnicas: el modelo se comprobo generando guias de implementacion numeradas; adecuado para asistentes de documentacion tecnica.
- Despliegue de alto rendimiento con decodificacion especulativa: en configuraciones de un solo cliente con `--spec 6 --draft-experts 128` alcanza 172,6 tokens/s, apto para aplicaciones de baja concurrencia que exigen baja latencia (116,3 ms al primer texto).
- Servicio concurrente para cargas moderadas: con 20 clientes y drafting desactivado alcanza 492,0 tokens/s agregados, util para servidores de inferencia con varios usuarios simultaneos.
- Investigacion en modelos abliterated: apropiado para estudios de seguridad sobre comportamiento de rechazo y evaluacion de riesgos de contenido, dado que se reduce el rechazo del modelo de texto.
- Prototipado de modelos multimodales en investigacion: combinacion de texto y vision en un unico pack, conveniente para experimentos que requieren un artefacto autocontenido.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (throughput y latencia) en dos GPU RTX PRO 6000 Blackwell Max-Q de 96 GB, con Basalt 0.10.0, KV cache FP8, 64 slots de peticion y dos rondas en caliente el 22 de diciembre de 2026. Los prompts fueron cortos y no ejercitaron el limite de contexto de 1.048.576 tokens. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).

| Clientes | Spec / Experts | Total tok/s | Cambio | Decode tok/s por stream | Primer texto (ms) | Aceptacion draft |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Off | 115,9 | — | 118,7 | 113,7 | — |
| 1 | 3 / 32 | 165,3 | +42,7% | 171,7 | 121,0 | 63,6% |
| 1 | 6 / 32 | 165,0 | +42,4% | 172,1 | 132,6 | 62,5% |
| 1 | 6 / 128 | 172,6 | +48,9% | 179,3 | 116,3 | 69,5% |
| 1 | 8 / 32 | 167,2 | +44,3% | 173,4 | 116,0 | 65,7% |
| 20 | Off | 492,0 | — | 30,2 | 1925,1 | — |
| 20 | 3 / 32 | 419,3 | -14,8% | 23,8 | 2102,1 | 54,0% |
| 20 | 6 / 32 | 388,6 | -21,0% | 25,9 | 2222,9 | 50,3% |
| 20 | 6 / 128 | 405,4 | -17,6% | 26,7 | 1984,8 | 52,1% |
| 20 | 8 / 32 | 407,9 | -17,1% | 24,5 | 2105,5 | 52,0% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica despliegue en dos GPU RTX PRO 6000 Blackwell de 96 GB (total 192 GB) con el pack de 256 GB de repo (236,5 GB) en modo split.
- GPU recomendadas: dos RTX PRO 6000 Blackwell de 96 GB para el rendimiento publicado. No se proporcionan pruebas con otros acceleradores.
- Cabe en consumer GPU: no disponible; el tamano del pack (236,5 GB) y el requisito split de dos GPU de 96 GB sugieren que no cabe en GPU consumer estandar.
- Opciones de despliegue: Basalt 0.10.0 (runtime especifico mencionado en la model card), con opciones de servidor y direct I/O; no se mientan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ver tabla de benchmarks (172,6 tokens/s en un cliente, 492,0 tokens/s agregados con 20 clientes, primer texto de 116,3 ms en un cliente y p95 de 1925,1 ms con 20 clientes).
- Las mediciones son preliminares (dos rondas) y aplican solo a la build 0.10.0 probada.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (MoE multimodal cuantizado con abliteration). Se sugiere comparar con el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y con la version orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF, pero sus especificaciones completas no estan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G-Vision-DSpark (este | no disponible | 1.048.576 | MIT | HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | HF |
| orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF | no disponible | no disponible | no disponible | HF |

## Limitaciones y advertencias

- El modelo esta abliterated: reduce el comportamiento de rechazo y puede generar contenido danino; revisar las notas de uso de OrcaRouter antes de desplegar.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Solo soporta ingles y chino; no se documentan otros idiomas.
- Las pruebas de benchmarks no ejercitaron la ventana de 1.048.576 tokens, por lo que el rendimiento con contexto largo es desconocido.
- La calidad de imagen (proyector de vision) permanece sin medir; solo se valido una comprobacion basica con imagen roja.
- Las comprobaciones de decodificacion greedy produjeron tokens diferentes con drafting activado y desactivado, lo que puede causar inconsistencias deterministas.
- Los resultados de rendimiento aplican solo a la build Basalt 0.10.0 de 0.10.0 en un entorno compartido con NUMA; pueden no ser reproducibles en otros entornos.
- Licencia MIT: permite uso comercial, pero la procedencia abliterated conlleva responsabilidades adicionales sobre contenido generado.
- El tamano del pack (236,5 GB) y el requisito de dos GPU de 96 GB limitan el despliegue a infraestructura de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G-Vision-DSpark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo abliterated (OrcaRouter): https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Repositorio del pack de texto Mix-128G: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G
- Proyector de vision de OrcaRouter: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/tree/5eb4c98642af002456366f559d3b27419d2cc53b
- Drafter DSpark original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Notas de uso de OrcaRouter: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/blob/5eb4c98642af002456366f559d3b27419d2cc53b/README.md
- Release de Basalt 0.10.0: https://github.com/jesdga95/basalt/releases/tag/
