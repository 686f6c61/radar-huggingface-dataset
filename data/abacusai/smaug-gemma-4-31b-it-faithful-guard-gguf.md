# abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF

## Resumen

Smaug-gemma-4-31B-it-faithful-guard-GGUF es la version cuantizada en formato GGUF de Smaug-gemma-4-31B-it-faithful-guard, un modelo desarrollado por Abacus.AI que parte de `google/gemma-4-31B-it` y le fusiona en los pesos un DIAL (Dynamic Inference-Time Activation Levels), un pequeno fichero de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tuning, adaptadores ni prompts de sistema. El resultado es un modelo de 30.697.345.596 parametros (unos 31B) orientado a conversacion, con un foco explicito en la fidelidad a instrucciones y la reduccion de alucinaciones en entornos con herramientas y agentes.

La relevancia de esta variante GGUF es que traslada esas mejoras de comportamiento a llama.cpp, Ollama y LM Studio, incluyendo un proyector multimodal (mmproj) para entrada de imagenes y una matriz de importancia (`imatrix.gguf`) para cuantizacion. Los responsables del modelo reportan, medidos sobre los pesos bf16 del repositorio principal y no sobre estos GGUF, una reduccion de instrucciones plantadas obedecidas en AgentDojo del 14,1% al 0,1% y una tasa de alucinacion HHEM sobre el conjunto publico de Vectara del 6,78% al 0,20%. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de `google/gemma-4-31B-it`; la model card no detalla la arquitectura interna) |
| Parametros totales | 30.697.345.596 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en los calculos de memoria de la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (ademas de imatrix y proyector multimodal F32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); proyector multimodal en GGUF F32 |

Detalle de ficheros publicados:

| Fichero | Cuantizacion | Tamano | Memoria GPU a contexto de 32K |
|---|---|---:|---:|
| Smaug-gemma-4-31B-it-faithful-guard-IQ4_XS.gguf | IQ4_XS | 16,74 GB | 20,0 GiB |
| Smaug-gemma-4-31B-it-faithful-guard-Q4_K_M.gguf | Q4_K_M | 18,69 GB | 21,8 GiB |
| Smaug-gemma-4-31B-it-faithful-guard-Q5_K_M.gguf | Q5_K_M | 21,85 GB | 24,7 GiB |
| Smaug-gemma-4-31B-it-faithful-guard-Q6_K.gguf | Q6_K | 25,20 GB | 27,9 GiB |
| Smaug-gemma-4-31B-it-faithful-guard-Q8_0.gguf | Q8_0 | 32,64 GB | 34,8 GiB |
| imatrix.gguf | matriz de importancia | 0,03 GB | - |
| mmproj-Smaug-gemma-4-31B-it-faithful-guard-F32.gguf | proyector multimodal (F32) | 2,30 GB | - |

## Arquitectura y entrenamiento

No se proporciona en la informacion disponible el detalle arquitectonico interno del modelo base (`google/gemma-4-31B-it`), ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF o DPO. Lo que si se documenta es el mecanismo diferencial: DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion que se fusiona en los pesos del modelo y altera su comportamiento en tiempo de inferencia sin fine-tuning, sin adaptadores y sin prompt de sistema. En esta variante, el DIAL ya viene mergido en los pesos del modelo base.

Los GGUF se construyeron con llama.cpp build b12969 a partir de los pesos bf16 del repositorio principal, empleando una matriz de importancia (`imatrix.gguf`, incluida en el repo) para la cuantizacion. La model card indica que cada fichero fue cargado en `llama-server` y respondio a peticiones de prueba: con pensamiento activado, con pensamiento desactivado, una llamada a herramienta y una imagen. Las cifras destacadas (AgentDojo y HHEM) corresponden a los pesos bf16 del repositorio principal, no a estos ficheros cuantizados.

## Capacidades

- Generacion de texto conversacional en formato instruct (`-it`).
- Modo de razonamiento opcional (thinking): la model card indica que el ajuste "thinking off" es el que respalda las cifras destacadas; tambien se probo con el pensamiento activado.
- Entrada de imagenes mediante el proyector multimodal `mmproj-...-F32.gguf` (capacidad multimodal del modelo base).
- Llamada a herramientas (tool calling): se verifica expresamente en la model card una peticion de test de tool call.
- Uso en escenarios de agentes: las metricas de AgentDojo miden la obediencia a instrucciones plantadas (prompt injection) en tareas con herramientas, lo que implica soporte para flujos agente-herramienta de varios pasos.
- Fidelidad y guardia anti-alucinacion: el DIAL fusionado reduce la tasa de alucinacion HHEM del 6,78% al 0,20% y la obediencia a instrucciones plantadas del 14,1% al 0,1% (sobre bf16).
- Idiomas soportados: no disponible.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 32.768 tokens de contexto, aprovechando el modo conversacional y la reduccion de alucinaciones (HHEM 0,20% sobre bf16) para respuestas ancladas en informacion proporcionada.
- Agentes con herramientas en produccion: integracion en pipelines donde el modelo llama funciones o APIs; la caida de la obediencia a instrucciones plantadas (14,1% a 0,1% en AgentDojo) reduce el riesgo de desviacion ante contenido no fiable ingerido por herramientas.
- Defensa frente a prompt injection en RAG: al procesar documentos o resultados de busqueda que pueden contener instrucciones maliciosas, las metricas de AgentDojo indican una menor probabilidad de ejecutarlas.
- Asistentes con entrada de imagenes: combinando el GGUF de texto con el proyector `mmproj-...-F32.gguf` se pueden atender peticiones que incluyan imagenes (capturas, documentos escaneados) junto a texto.
- Despliegue local en estaciones de trabajo: los niveles IQ4_XS y Q4_K_M caben en GPUs de 24 GiB (RTX 4090, A5000) a contexto de 32K, permitiendo asistencia offline sin envio de datos a terceros.
- Generacion aumentada de respuestas internas en entornos empresariales: licencia Apache 2.0 y ejecucion via llama.cpp/Ollama o LM Studio, sin dependencias de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye los mismos niveles que `abacusai/gemma-4-31B-it-GGUF` (modelo base sin DIAL), lo que permite comparaciones controladas lado a lado en igualdad de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Antes (modelo base) | Despues (con DIAL) | Conjunto / nota |
|---|---|---|---|
| Instrucciones plantadas obedecidas (AgentDojo) | 14,1% | 0,1% | Pesos bf16 del repo principal |
| Tasa de alucinacion HHEM | 6,78% | 0,20% | Conjunto publico de Vectara; pesos bf16 |

No se han publicado resultados de benchmarks sobre los ficheros GGUF concretos. No hay datos de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia a contexto de 32.768 tokens, una ranura, todas las capas en GPU y sin proyector: 20,0 GiB (IQ4_XS), 21,8 GiB (Q4_K_M), 24,7 GiB (Q5_K_M), 27,9 GiB (Q6_K), 34,8 GiB (Q8_0).
- Sumar unos 2,30 GB de VRAM si se usa el proyector multimodal F32.
- Tarjetas recomendadas segun nivel de cuantizacion: Q4_K_M y Q6_K encajan en una RTX 4090 (24 GB) o A5000; Q8_0 requiere 40 GB o mas, en la practica H100, A100 40GB/80GB o A6000.
- En GPU de consumo: IQ4_XS y Q4_K_M caben en tarjetas de 24 GB; los niveles superiores no caben en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server`, con `--jinja`), Ollama (`ollama run hf.co/...`), LM Studio; el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints gestionados.
- Comando de referencia para llama.cpp: `llama-server -hf abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF:Q4_K_M --jinja -c 32768 --temp 0`; para imagenes anadir `--mmproj mmproj-Smaug-gemma-4-31B-it-faithful-guard-F32.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Smaug-gemma-4-31B-it-faithful-guard-GGUF | ~30,7B | 32.768 tokens (usado en la model card) | 0,1% en AgentDojo; 0,20% HHEM (bf16) | apache-2.0 | GGUF en Hugging Face |
| `abacusai/Smaug-gemma-4-31B-it-faithful-guard` (bf16) | ~30,7B | no disponible | mismas cifras, medidas sobre bf16 | apache-2.0 | Pesos completos |
| `abacusai/gemma-4-31B-it-GGUF` (base sin DIAL) | ~30,7B | no disponible | modelo de control, sin el DIAL | apache-2.0 | GGUF en Hugging Face |
| `google/gemma-4-31B-it` | no disponible | no disponible | modelo base subyacente | no disponible en esta ficha | Modelo original |

## Limitaciones y advertencias

- Las cifras destacadas (AgentDojo y HHEM) se midieron sobre los pesos bf16 del repositorio principal; los ficheros GGUF cuantizados "pueden comportarse de forma ligeramente distinta", segun la propia model card.
- Las cifras de agente y alucinacion se publican en los propios runs del autor y no se acompanan, en la informacion disponible, de metodologia detallada ni de replicacion independiente.
- La cuantizacion a 4 bits (IQ4_XS, Q4_K_M) reduce la calidad frente a bf16; no se aportan mediciones cuantitativas de esta degradacion.
- Riesgo de alucinacion residual: aunque la tasa HHEM baja al 0,20%, no es cero.
- Evolucion del comportamiento de seguridad: un DIAL altera el comportamiento en tiempo de inferencia; no se detallan en la informacion disponible los efectos secundarios del DIAL sobre otras capacidades (creatividad, adherencia a instrucciones del usuario, etc.).
- Idiomas soportados no documentados en la ficha; la cobertura multilingue no puede certificarse con la informacion disponible.
- La licencia del repositorio es Apache 2.0, pero los avisos y condiciones remiten al `LICENSE` y `NOTICE` de la model card del repositorio principal, que conviene revisar antes de uso comercial.
- El valor de contexto de 32.768 tokens aparece asociado a los calculos de memoria GPU; no se documenta si el modelo soporta contextos mayores por encima de ese punto.
- Modelo recien publicado (creado el 2026-12-29, 0 descargas y 0 likes en el momento de la consulta), por lo que carece de validacion de la comunidad.

## Enlaces

- [Repositorio GGUF en Hugging Face](https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF)
- [Modelo base con DIAL fusionado (bf16)](https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard)
- [Version GGUF del modelo base sin DIAL (comparativa)](https://huggingface.co/abacusai/gemma-4-31B-it-GGUF)
- [Abacus.AI](https://abacus.ai)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
