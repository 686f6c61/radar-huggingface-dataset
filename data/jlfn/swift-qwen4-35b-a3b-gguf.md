# Jlfn/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es un repositorio de cuantizacion en formato GGUF para llama.cpp que empaqueta el modelo Swift-Qwen4-35B-A3B (derivado de Qwen4 con arquitectura Mixture-of-Experts) junto con un drafter de decodificacion especulativa denominado DFlash2. Lo publica el usuario Jlfn y se apoya en los pesos oficiales del repositorio ukisai/Swift-Qwen4-35B-A3B-GGUF. El objetivo es acelerar la inferencia manteniendo una calidad cercana a la del modelo base, mediante un esquema de decodificacion especulativa integrado en un fork de llama.cpp.

El modelo sigue el patron de Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token (sufijo A3B), lo que permite un equilibrio entre capacidad y coste computacional. El repositorio anade el drafter DFlash2 en cuantizacion Q8, un script de lanzamiento y los datos de benchmark medidos en una DGX Spark GB10. La licencia es Apache-2.0 tanto para el modelo como para el drafter.

La relevancia actual radica en que demuestra una ruta practica para servir modelos MoE de gran tamano con contexto de hasta 1M tokens en hardware relativamente modesto, aceptando una perdida de precision de unos cinco puntos en HumanEval a cambio de incrementos de velocidad de entre el 30 y el 60 por ciento. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el soporte depende de un pull request abierto en llama.cpp, lo que limita su madurez para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 35B (segun nombre del modelo); el campo safetensors del repo indica 395.158.784, dato que no coincide con el nombre y que probablemente corresponde a un componente auxiliar |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) configurado en el lanzamiento |
| Tipos de cuantizacion | Q8_0 para pesos; q8_0 para K/V cache; drafter en Q8 |
| Idiomas soportados | No disponible de forma oficial; la model card menciona comportamiento limpio en aleman y japones |
| Licencia | Apache-2.0 (modelo y drafter); MIT para llama.cpp |
| Formato de pesos | GGUF (split en 00001 y 00002), mmproj-BF16.gguf para vision, drafter GGUF de 412 MB |

## Arquitectura y entrenamiento

El modelo base Swift-Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en la model card proporcionada.

La innovacion tecnica principal es la integracion de DFlash2, un drafter de decodificacion especulativa entrenado sobre el Qwen4 base. El drafter se ejecuta con `n_max` 7, `p_min` 0.5 y un cutoff acumulativo de 0.30, y el servidor se lanza con tres slots unificados (`--parallel 3 --kv-unified`), cache K/V en q8_0, flash-attention y un modo lazy que mantiene la tabla de embeddings por capa en CPU (`-ot per_layer_token_embd=CPU`). El repositorio incluye tambien un archivo engram independiente y un mmproj-BF16 para capacidades multimodales. El soporte requiere compilar llama.cpp desde el PR #2 del fork de JLFN, basado en el main upstream 8ea3a8cca.

## Capacidades

- Generacion de texto conversacional en modo chat, con pipeline text-generation.
- Razonamiento y generacion de codigo; el benchmark HumanEval con 164 problemas muestra un rendimiento del 86,6 por ciento.
- Capacidades multimodales a traves del archivo mmproj-BF16.gguf (vision).
- Soporte multilingue: la model card reporta respuestas limpias en aleman y japones sin fuga de chino o ingles.
- Decodificacion especulativa integrada que acelera la generacion en codigo y prosa.
- Contexto largo de hasta 1M tokens, con cache K/V cuantizada para reducir memoria.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su exposicion como API.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: con un 86,6 por ciento en HumanEval y velocidades de 96 a 147 tok/s en contextos de codigo, el modelo es adecuado para autocompletado y generacion de funciones en pipelines de CI/CD, aunque la perdida de precision frente al base obliga a validar con tests.
- Asistencia conversacional de contexto largo: la ventana de 1M tokens permite mantener conversaciones o documentos extensos en memoria sin truncar, util para atencion al cliente sobre manuales o bases de conocimiento.
- Analisis de repositorios completos: con 113K tokens de contexto procesados a 96,62 tok/s, se puede indexar y razonar sobre codebases medianas en una sola pasada.
- Procesamiento de documentacion multilingue: el comportamiento limpio en aleman y japones lo hace apto para tareas de traduccion o resumen en esos idiomas, con cautela por la falta de evaluacion formal.
- Despliegue en hardware de gama unica: las mediciones en DGX Spark GB10 demuestran que un MoE de 35B con contexto de 1M puede servirse en una sola maquina, lo que abre la puerta a entornos de laboratorio o edge con GPU unica.
- Investigacion en decodificacion especulativa: el repositorio incluye el drafter, los scripts y los CSV de benchmark, por lo que sirve como banco de pruebas reproducible para estudiar el trade-off velocidad-precision.
- Tareas multimodales basicas: con el mmproj-BF16 se pueden abordar descripciones de imagen o preguntas sobre capturas, aunque no hay benchmarks publicados de vision.

## Benchmarks y rendimiento

Medidos en DGX Spark GB10 con target Q8_0, K/V q8_0, contexto 1M, tres slots unificados y drafter DFlash2 Q8:

| Carga de trabajo | Swift (tok/s) | Base FP8 + fix multilingue (tok/s) |
|---|---:|---:|
| Codigo corto | 146,6 a 147,5 | 114,3 |
| Prosa corta | 48,8 a 48,9 | 31,7 |
| Promessi 2,1K | 46,42 | 29,69 |
| Promessi 8,6K | 45,41 | 32,22 |
| Promessi 34,8K | 44,10 | 29,24 |
| Codigo contexto 1,8K | 120,21 | 89,8 |
| Codigo contexto 7,1K | 104,39 | 77,0 |
| Codigo contexto 28K | 98,39 | 80,1 |
| Codigo contexto 113K | 96,62 | 74,0 |
| HumanEval | 86,6% | 91,5% |
| HumanEval+ | 84,1% | 88,4% |

La aceptacion de drafts en la sonda de codigo corto es del 95,9 por ciento para Swift frente al 90,3 por ciento del base. El modelo cede unos cinco puntos de precision en HumanEval a cambio de entre un 30 y un 60 por ciento mas de velocidad. El prefill de 1M se midio en el base FP8 a 764,68 tok/s con 1309 s hasta el primer token, pero no se repitio en Swift.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 0,4 GB porque solo incluye el drafter, el script y los benchmarks, mientras que los pesos Q8_0 split se descargan del repositorio oficial.
- GPU de referencia: DGX Spark GB10, donde se realizaron todas las mediciones.
- Cabe en GPU consumer: no confirmado; un MoE de 35B en Q8_0 con cache K/V de 1M tokens requiere memoria considerable, por lo que el modo consumer no esta validado en la informacion disponible.
- Opciones de despliegue: llama-server del fork de llama.cpp (PR #2), con flags `--flash-attn on`, `--lazy-mode on`, `-ngl 99`, `--parallel 3`, `--kv-unified`.
- Throughput medido: 146,6 a 147,5 tok/s en codigo corto; 44 a 49 tok/s en prosa; 96 a 120 tok/s en codigo con contexto de 1,8K a 113K.
- Prefill a 1M: 764,68 tok/s y 1309 s de tiempo hasta el primer token (medido en el base FP8, no en Swift).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B (este repo) | 35B totales / ~3B activos | 1M | 86,6% | Apache-2.0 | GGUF via llama.cpp fork |
| Base FP8 + fix multilingue | 35B totales / ~3B activos | 1M | 91,5% | Apache-2.0 | Referencia en la model card |
| Qwen4-35B-A3B base | 35B totales / ~3B activos | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y su variante FP8, ya que la model card no incluye otros modelos de referencia. No se dispone de datos de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision: cede unos cinco puntos en HumanEval (86,6 frente a 91,5) y en HumanEval+ (84,1 frente a 88,4) respecto al base, por lo que no es adecuado para tareas donde la exactitud sea critica sin validacion adicional.
- Madurez del soporte: depende del PR #2 del fork de llama.cpp, abierto y no fusionado en upstream, lo que implica riesgo de rotura y falta de mantenimiento a largo plazo.
- Mediciones limitadas: todos los benchmarks son de una sola maquina (DGX Spark GB10) y con un unico protocolo (temperatura 0,7, 512 tokens, thinking off); no hay validacion independiente.
- Drafter entrenado sobre el base: el DFlash2 se entreno en Qwen4 base, no en Swift, lo que puede explicar parte de la aceptacion del 95,9 por ciento pero tambien limita su generalizacion a otros dominios.
- Prefill a 1M no medido en Swift: el dato de 1309 s hasta el primer token corresponde al base FP8, por lo que el comportamiento real en contextos extremos es incierto.
- Idiomas: no hay lista oficial de idiomas soportados; solo se verifica aleman y japones de forma cualitativa.
- Tool calling y agentes: no documentados, lo que limita su uso en flujos agenticos sin trabajo adicional.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario.
- Licencia: Apache-2.0 permite uso comercial, pero el fork de llama.cpp es MIT y el script de lanzamiento no tiene licencia explicita en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jlfn/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pesos Q8_0 oficiales: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Pull request de llama.cpp: https://github.com/JLFN/llama.cpp/pull/2
- Grafico de barrido de contexto: https://huggingface.co/Jlfn/Swift-Qwen4-35B-A3B-GGUF/resolve/main/speed-bench/swift_ctx.png
- Grafico de prosa Promessi: https://huggingface.co/Jlfn/Swift-Qwen4-35B-A3B-GGUF/resolve/main/speed-bench/swift_promessi.png
