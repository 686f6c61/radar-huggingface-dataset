# abooka8/Qwen3-30B-A3B-BitSurgeon-GGUF

## Resumen

Qwen3-30B-A3B-BitSurgeon-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen/Qwen3-30B-A3B, publicada por el usuario abooka8. El modelo base es un transformer MoE (mixture of experts) con 30.532.122.624 parametros totales. La contribucion del autor no es un modelo nuevo, sino una receta de cuantizacion denominada BitSurgeon que asigna formatos de precision por tensor con un presupuesto de bytes equivalente ("equal-byte") al de una cuantizacion estandar Q3_K_M.

La ficha tecnica del repo reporta una solucion de programacion dinamica ("pure DP solve") verificada, junto con una certificacion TOST de ±2 puntos porcentuales para el comportamiento de "whether-to-call" (decision de invocar herramientas), mientras que la metrica AST permanece en estado "SCREENING_ONLY". Los resultados de KLD sobre Wikitext-2 muestran una mejora indicativa frente al baseline Q3_K_M con el mismo imatrix: 0,0338 frente a 0,0395 en KLD medio y 1,634 frente a 2,312 en p99.9.

El modelo empaqueta un unico archivo GGUF de aproximadamente 14,9 GB (14.711.812.032 bytes el candidato), compatible con llama.cpp 1.0 y superiores, pensado para despliegue en GPU de consumo y servidores con cuantizacion mixta optimizada. Su relevancia radica en la metodologia: comparar cuantizaciones por presupuesto de bytes e imatrix en lugar de por formato nominal, lo que permite evaluar si una receta de precision mixta supera a un formato estandar de tamano equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo Qwen3; el modelo base es un transformer MoE con expertos fusionados en GGUF; la model card menciona "fused 3D Qwen3 MoE" y "dense transformers" como soportados en v1.0 |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (los metadatos no indican el numero de activos por token; el sufijo A3B del nombre sugiere ~3B activos, pero no esta confirmado en la informacion proporcionada) |
| Longitud de contexto | la model card muestra el comando de lanzamiento con `-c 8192`; el contexto nativo del modelo base no se especifica en los datos disponibles |
| Tipos de cuantizacion | GGUF de precision mixta guiada por receta (recipe.yaml con mapa de formato por tensor); presupuesto equivalente a Q3_K_M; cuantizacion de KV cache q8_0 (`-ctk q8_0 -ctv q8_0`) en el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF de un solo archivo (single-file GGUF), 14.711.812.032 bytes; SHA-256 a83e58127f09e9fc667ce1b875c2141b4e1d9e340a14783decb26246de910ee9 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-30B-A3B es un transformer MoE de 30,5 mil millones de parametros totales. La model card de esta cuantizacion no describe datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO; esa informacion corresponde al repo del modelo base y no aparece en la informacion proporcionada. Lo que si se describe es la arquitectura de cuantizacion: un archivo GGUF unico con expertos fusionados ("fused 3D MoE") y una asignacion de precision por tensor generada mediante programacion dinamica bajo una restriccion de bytes igual al baseline Q3_K_M.

La innovacion tecnica del repo BitSurgeon es el protocolo de evaluacion: comparar candidato y baseline con el mismo imatrix (SHA-256 2bee052b7f7a3e53485ce852c3d68502a2ad59dab1178697658aa9652fd9f2e0), mismo presupuesto de bytes y metricas de KLD sobre logits de referencia FP16 con `llama-perplexity -c 512 --chunks 8`. El resultado verificado reporta KLD medio 0,033803 frente a 0,039547 del stock y p99.9 1,634370 frente a 2,312099, con un delta de archivo de -34.816 bytes. El propio autor advierte que la muestra de 8 chunks de 512 tokens es pequena y no se reporta intervalo de confianza, por lo que la diferencia debe tratarse como indicativa. Las fronteras de soporte de v1.0 excluyen MoE no fusionado, stripping de SSM/MTP, GGUF sharded, ik_llama, AutoRound y calibracion en dominio real con mas de 2.000 trazas.

## Capacidades

- Generacion de texto conversacional: el repo incluye la etiqueta `conversational` y el pipeline `text-generation` sobre el modelo base Qwen3-30B-A3B.
- Razonamiento y conocimiento general: heredados del modelo base Qwen3-30B-A3B, aunque no se detallan puntuaciones por tarea en la informacion disponible.
- Tool calling: la model card evalua el comportamiento "whether-to-call" con BFCL v4 (passport/bfcl_summary.json) y certifica un TOST de ±2 puntos porcentuales frente al baseline.
- Comportamiento de agentes: evaluado parcialmente mediante BFCL v4 y la metrica de decision de invocacion de herramientas, en estado "SCREENING_ONLY" para AST.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades multimodales: no disponible; solo se declara text-generation.
- Ejecucion eficiente en llama.cpp: soporte de KV cache cuantizado (`-ctk q8_0 -ctv q8_0`), `-fa on` (flash attention) y `-lm mmap` en el comando de referencia.

## Casos de uso

- Servicio de chat con contexto de 8.192 tokens: con el comando de `llama-server` documentado (`-c 8192`) el modelo atiende conversaciones multi-turno en un archivo GGUF de ~14,9 GB, adecuado para entornos donde no cabe el modelo en FP16.
- Despliegue en GPU con 16-24 GB de VRAM: la cuantizacion mixta equivalente a Q3_K_M permite ejecutar un MoE de 30,5B totales en tarjetas de consumo con K/V cache q8_0 y flash attention.
- Agentes con llamadas a herramientas: el comportamiento "whether-to-call" se evalua con BFCL v4 y se certifica frente al baseline, por lo que el modelo es candidato para pipelines de function calling que requieren decidir si invocar una herramienta.
- Evaluacion comparativa de recetas de cuantizacion: el repo incluye `recipe.yaml`, `release_manifest.json` y artefactos `passport/*.json`, que permiten reproducir el protocolo KLD y auditar la asignacion de formatos por tensor.
- Integracion en backends compatibles con la API de llama.cpp: la etiqueta `endpoints_compatible` y la libreria `llama.cpp` indican uso directo con `llama-server` en infraestructura self-hosted.
- Investigacion sobre precision mixta en MoE fusionados: el repositorio documenta fronteras de soporte y limites del metodo, sirviendo como referencia para experimentos de cuantizacion bajo presupuesto de bytes igualado.
- Benchmarks de throughput en hardware legacy (Tesla V100): `passport/bench.json` aporta mediciones de pp512 (1.788,2 tok/s) y tg128 (82,1 tok/s) para planificar capacidad en GPUs datacenter antiguas.

## Benchmarks y rendimiento

| Metrica | Ours (BitSurgeon) | Stock Q3_K_M + mismo imatrix | Diferencia |
|---|---:|---:|---:|
| KLD medio (Wikitext-2, 8 chunks x 512 tokens) | 0,033803 | 0,039547 | -0,005744 |
| p99.9 KLD | 1,634370 | 2,312099 | -0,677729 |
| Prompt processing pp512 (Tesla V100, tok/s) | 1.788,2 | 1.712,8 | +4,4% |
| Generacion tg128 (Tesla V100, tok/s) | 82,1 | 87,8 | -6,5% |
| Tamano de archivo | 14.711.812.032 B | baseline -34.816 B | -34.816 B |

| Otra evidencia reportada | Resultado |
|---|---|
| BFCL v4 (whether-to-call) | TOST ±2 p.p. CERTIFICADO; `passport/certification.json` con McNemar p, drops/leaps y churn |
| AST (tool calling) | SCREENING_ONLY |
| Release gate | `pack_release.py` PASS con cero errores |
| Solucion de cuantizacion | pure DP solve PASS |

Advertencia del autor: la muestra de KLD es pequena (8 chunks de 512 tokens), no se reporta intervalo de confianza y la diferencia debe considerarse indicativa. No se han publicado resultados de benchmarks de tareas cognitivas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el archivo GGUF ocupa 14.711.812.032 bytes (~13,7 GiB); con KV cache q8_0 y contexto de 8.192 se requiere margen adicional, por lo que el despliegue completo necesita una GPU con al menos 16-24 GB de VRAM.
- GPU recomendadas: la model card aporta mediciones en Tesla V100 (32 GB); tarjetas consumer como RTX 3090/4090 (24 GB) son candidatas por tamano, aunque no hay benchmarks publicados en la informacion disponible para esas tarjetas.
- Compatibilidad con consumer GPU: si cabe segun el tamano del archivo; no hay prueba de rendimiento publicada en GPUs consumer en los datos disponibles.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on -fit off -ctk q8_0 -ctv q8_0 -lm mmap -c 8192`), llama.cpp 1.0+ con `ggml >= 1.0.0`. Se excluyen `ik_llama` y GGUF sharded en v1.0.
- Latencia y throughput estimados: en Tesla V100, pp512 de 1.788,2 tok/s (+4,4% frente al stock) y tg128 de 82,1 tok/s (-6,5% frente al stock, segun `passport/bench.json`). La generacion es mas lenta que el archivo Q3_K_M estandar.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-BitSurgeon-GGUF (este) | 30.532.122.624 | 8.192 en el ejemplo de ejecucion | KLD medio 0,033803; p99.9 1,634370; pp512 1.788,2 tok/s y tg128 82,1 tok/s en V100 | Apache-2.0 | GGUF en Hugging Face, llama.cpp 1.0+ |
| Qwen3-30B-A3B stock Q3_K_M + mismo imatrix (baseline del propio repo) | 30.532.122.624 | no disponible | KLD medio 0,039547; p99.9 2,312099; pp512 1.712,8 tok/s y tg128 87,8 tok/s en V100 | Apache-2.0 | disponible como referencia de comparacion del propio autor |
| Qwen/Qwen3-30B-A3B (modelo base) | 30.532.122.624 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache-2.0 (segun el repo derivado) | Hugging Face |
| Otras cuantizaciones GGUF del mismo Qwen3-30B-A3B | 30.532.122.624 | no disponible | no disponible | Apache-2.0 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La fila de KLD se basa en una muestra de 8 chunks de 512 tokens, sin intervalo de confianza; el autor indica explicitamente que la diferencia frente al stock es indicativa.
- La generacion es un 6,5% mas lenta que el archivo Q3_K_M estandar en Tesla V100, por lo que no hay ganancia de throughput en decodificacion.
- El estado de AST en tool calling es SCREENING_ONLY; solo la decision "whether-to-call" cuenta con certificacion TOST ±2 p.p.
- Fronteras de soporte v1.0: quedan fuera MoE no fusionado, stripping de SSM/MTP, GGUF sharded, ik_llama, AutoRound y calibracion en dominio real con mas de 2.000 trazas.
- El repositorio no declara idiomas soportados ni datos de sesgo o tasas de alucinacion; dicha informacion debe buscarse en la model card del modelo base.
- El repositorio tiene 1 like y 2.011 descargas en el momento de la consulta, lo que supone una validacion comunitaria limitada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-30B-A3B y del imatrix utilizado antes de produccion.
- La cuantizacion reduce la precision numerica del modelo base; no se han publicado evaluaciones de tareas cognitivas (MMLU, HumanEval, GSM8K) que confirmen la degradacion en esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/Qwen3-30B-A3B-BitSurgeon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Artefactos citados en el repo (rutas relativas, no enlaces directos): `recipe.yaml`, `release_manifest.json`, `passport/bfcl_summary.json`, `passport/certification.json`, `passport/bench.json`, `passport/*.json.gz`, `passport/*.jsonl.gz`
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada
