# Nanthasit/sakthai-context-1.5b-tools-sft-v4

## Resumen

SakThai Context 1.5B Tools SFT v4 es un adaptador LoRA (PEFT) para tool calling afinado sobre Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Nanthasit (House of Sak). Resuelve el problema de la llamada a funciones fiable en modelos pequenos de 1.5B, un tamano pensado para despliegue en GPU de consumo o entornos de borde. Emplea QLoRA con cuantizacion 4-bit NF4, rango 16, sobre el dataset propio Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), con enfoque zero-leak y un regimen de 3 epocas mas sobremuestreo x3 de llamadas paralelas.

El modelo declara resultados propias en dos conjuntos: 90,0 % de seleccion y 31,3 % de estricto en SakThai Bench v2 (500 casos), y 90,12 % de seleccion y 61,31 % de AST no-live macro en BFCL v3 (n=1240). El repo ocupa 0,1 GB por ser un adaptador y no pesos completos, y el autor lo marca explicitamente como deprecado y sustituido por sakthai-context-1.5b-tools-sft-v7, por lo que su interes actual es sobre todo documental o de reproducibilidad de la familia SakThai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso sobre Qwen2.5-1.5B-Instruct; adaptador LoRA (PEFT) |
| Parametros totales | 1.5B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (secuencia de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones GGUF disponibles para modelos de la familia, no declaradas para este adaptador |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16) entrenado con QLoRA en 4-bit NF4 sobre Qwen/Qwen2.5-1.5B-Instruct, siguiendo el esquema de SFT (TRL) con la libreria PEFT. El ajuste se realizo en una unica GPU T4 de Kaggle en fp16, con batch 1x16 y longitud de secuencia de 1024. El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 v1.4.0, orientado a llamadas a herramientas y con control de filtracion (zero-leak); solo hay ingles.

El regimen de v4 se distingue de v3 por entrenar 3 epocas junto con un sobremuestreo x3 de llamadas paralelas. Segun el autor, la hipotesis era que esto mejoraria el resultado, pero el resultado fue practicamente identico a v3 (seleccion 90,0 frente a 90,2; estricto 31,3 frente a 31,7; held-out 87,8 frente a 85,4; BFCL 90,1/61,3 frente a 90,9/61,4), indicando sobreajuste a 3 epocas en modelos de 1.5B. La ejecucion registro 729 pasos y 4 h 03 min, con train_loss de 0,774, precision de token en evaluacion de 0,881, sin valores NaN y sin fugas detectadas.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a la produccion de llamadas a funciones estructuradas.
- Tool calling: seleccion de la herramienta correcta y generacion de argumentos; el autor reporta 90,0 % de seleccion en sakthai-bench-v2 y 87,8 % en herramientas no vistas (n=41).
- Llamadas en paralelo: el entrenamiento incluye sobremuestreo x3 de invocaciones paralelas.
- Abstenerse de llamar a herramientas (preguntas sin llamada), evaluado en BFCL v3 no-live.
- Multilingue: no, solo ingles.
- Vision, audio y modo de razonamiento extendido: no disponibles.

## Casos de uso

- Gestion de agentes ligeros de borde: con 1.5B y un adaptador de 0,1 GB se puede desplegar un enrutador de herramientas en GPU de consumo o CPU, encargado de decidir que funcion invocar antes de pasar a un modelo mayor.
- Atencion al cliente en ingles basada en FAQ y acciones: el modelo selecciona la accion (consultar pedido, cancelar, reembolsar) e invoca la API con argumentos, apoyandose en el 90 % de seleccion reportado.
- Orquestacion de pipelines internos: convertir ordenes en lenguaje natural (ingles) en llamadas JSON a servicios como ticketing, calendario o inventario, integrandose en un backend con validacion de esquema.
- Asistente de escritorio o IDE offline: inferencia local en equipos sin GPU dedicada, ejecutando tareas de bajo riesgo como buscar ficheros o crear recordatorios.
- Clasificacion y enrutado previo de intenciones: barato en VRAM, sirve como primera etapa antes de un LLM mayor, reduciendo coste y latencia.
- Evaluacion y regresion de formatos de tool calling: util para probar la conformidad de un esquema nuevo antes de reentrenar un modelo de mayor tamano.
- Prototipado de llamadas paralelas: el sobremuestreo x3 lo hace apto para validar flujos que requieren varias funciones por turno.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en la model card; no estan verificados.

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 90,0 % | no |
| SakThai Bench v2 (500) | Overall Strict | 31,3 % | no |
| SakThai Bench v2 (500) | Held-Out Tools (n=41) | 87,8 % | no |
| BFCL v3 (n=1240, no-live) | Selection (macro) | 90,12 % | no |
| BFCL v3 (n=1240, no-live) | AST (macro) | 61,31 % | no |
| BFCL v3 (n=1240) | Overall AST (micro) | 62,34 % | no |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.5B en fp16 ocupa unos 3 GB; en cuantizacion 4-bit, alrededor de 1,5-2 GB con contexto moderado. Como este repo es solo un adaptador, hay que cargar Qwen2.5-1.5B-Instruct completo mas el adaptador.
- GPU recomendadas: T4 (usada en el entrenamiento y evaluacion), RTX 3060 12 GB, RTX 4090, A100 y H100 para produccion de mayor concurrencia.
- Compatible con GPU de consumo: si; cabe facilmente en RTX 3060, 4060, 4090 y en muchas tarjetas de 8 GB en 4-bit.
- Despliegue: PEFT mas Transformers; vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requieren fusionar el adaptador en el modelo base y exportar a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v4 (este) | 1.5B, adaptador | no disponible | BFCL v3 AST 61,3 %; bench-v2 sel 90,0 % | apache-2.0 | HF (deprecado) |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B, adaptador | no disponible | BFCL v3 AST 65,6 %; bench-v2 sel 90,6 % | apache-2.0 | HF |
| sakthai-context-3b-merged-v8.1 | 3B, pesos completos | no disponible | BFCL v3 AST 86,5 %; bench-v2 sel 86,0 % | apache-2.0 | HF, con GGUF |
| sakthai-context-0.5b-merged-v8 | 0.5B, pesos completos | no disponible | BFCL v3 AST 47,6 %; bench-v2 sel 84,4 % | apache-2.0 | HF |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32 768 tokens | no disponible en la informacion | apache-2.0 | HF |

## Limitaciones y advertencias

- Modelo marcado como deprecado por el autor; se recomienda usar sakthai-context-1.5b-tools-sft-v7.
- Solo ingles; no hay soporte multilingue.
- Overfitting detectado a 3 epocas: el rendimiento es identico o ligeramente inferior al de v3 pese a un entrenamiento adicional.
- Riesgo de alucinacion en argumentos y nombres de herramientas, particularmente en esquemas no vistos; el 31,3 % de estricto en bench-v2 indica que casi dos tercios de las respuestas no son estrictamente correctas en formato y contenido.
- Solo se evaluo en BFCL no-live; no hay resultados para llamadas live ni flujos multi-paso reales.
- Licencia apache-2.0: uso comercial permitido, sujeta a los terminos del modelo base Qwen2.5-1.5B-Instruct.
- Al ser un adaptador PEFT, requiere cargar el modelo base y no puede usarse con llama.cpp u Ollama sin fusion previa y conversion a GGUF.
- Puntuaciones auto-declaradas y no verificadas; util para comparar dentro de la familia SakThai, no como garantia frente a evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo recomendado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
