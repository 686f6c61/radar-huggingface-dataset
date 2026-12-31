# abliter8-ai/MiniCPM-o-5_5-FITQ2-3.50bpw

## Resumen

Este repositorio contiene una cuantizacion mixta FITQ 2.0 de precision mixta con una media de 3,50 bits por peso (bpw) del backbone linguistico de MiniCPM-o 5.5, un modelo de la familia `Qwen3_5MoeForCausalLM` con arquitectura MoE de 40 capas y aproximadamente 35B de parametros totales con unos 3B activos (35B-A3B). Lo publica el usuario abliter8-ai a partir del modelo base `openbmb/MiniCPM-o-5_5`, desarrollado por OpenBMB.

El checkpoint es un ejercicio de compresion agresiva: reduce el peso en GPU a 14,82 GB, lo que supone un factor de compresion de 4,68x frente a BF16, manteniendo una divergencia KL media de 0,00944 nats y un 96,89% de acuerdo top-1 respecto al modelo original. La cuantizacion combina bloques de pesos de entre 2,00 y 8,00 bpw en funcion de la sensibilidad de cada tensor, con cuantizacion dinamica de activaciones A8 en bloques de 128.

Su relevancia practica reside en que permite servir un modelo de ~35B con MoE en GPU de consumo o en hardware integrada como AMD Strix Halo, a cambio de una perdida de calidad medible pero muy contenida. Es importante notar que el repositorio solo incluye el backbone de texto: no contiene las torres de vision, audio, TTS ni Token2Wav del modelo omni-modal original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen3_5MoeForCausalLM`), 40 capas |
| Parametros totales | 4.894.959.472 en los pesos del checkpoint; ~35B en el modelo base (35B-A3B) |
| Parametros activos | ~3B (modelo base 35B-A3B) |
| Longitud de contexto | no disponible (evaluado hasta 11.395 tokens durante la calibracion) |
| Tipos de cuantizacion | FITQ 2.0 mixta (2,00 a 8,00 bpw, media 3,50 bpw) con activaciones A8 dinamicas por bloque de 128 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | FITQ 2.0, 6 shards; repo con safetensors |
| Tamano en disco | 14,87 GiB (pesos en GPU: 14,82 GB) |
| Calidad frente a BF16 | KL media 0,00944 nats; acuerdo top-1 96,89%; perplexidad +0,32% |
| Compatibilidad tensor parallel | TP=1, TP=2, TP=4 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. El backbone subyacente es un `Qwen3_5MoeForCausalLM` de 40 capas con arquitectura Mixture-of-Experts, denominado 35B-A3B en la model card: 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El modelo base completo, `openbmb/MiniCPM-o-5_5`, es un modelo omni-modal con torres adicionales de vision, audio, TTS y Token2Wav, que aqui se han descartado.

La cuantizacion aplica FITQ 2.0 (proyecto github.com/Morrowmake/fitq) con asignacion de precision por tensor: la mayor parte del peso se concentra en 3,00 bpw (28,2% de los pesos, 5.730 tensores), 3,50 bpw (42,6%, 9.251 tensores) y 4,00 bpw (18,1%, 4.181 tensores), con una cola de tensores a 2,00 y 2,50 bpw y un pequeno conjunto protegido a 5,50, 6,00 y 8,00 bpw. Las activaciones usan cuantizacion dinamica A8 en bloques de 128 sobre 20.730 matrices. La verificacion de calidad se realizo sobre 94.999 tokens puntuados en 84 documentos, con pases de 4K y 16K (hasta 11.395 tokens) y enmascarado de turnos de asistente.

## Capacidades

- Generacion de texto y conversacion multi-turno sobre el backbone linguistico.
- Razonamiento y generacion de codigo inherentes a la familia Qwen3.5 MoE (no hay datos especificos de evaluacion en el repositorio).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion; hereda lo que ofrezca el modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita.
- Capacidades multilingues: no disponibles (no se han declarado idiomas en los metadatos).
- Vision, audio, TTS y camara: no incluidas en este checkpoint; requieren el modelo base completo o `abliter8-ai/MiniCPM-o-5_5-FAF`.
- Modo de pensamiento (thinking): no documentado en la model card; la arquitectura base podria exponer etiquetas think, pero no se confirma.

## Casos de uso

- Servicio de chat en GPU de consumo: con 14,82 GB de pesos, el modelo cabe en tarjetas de 16 GB o superiores (RTX 4080/4090, RTX 5080, Strix Halo unificada) y permite conversaciones multi-turno sin depender de APIs externas.
- Despliegue en servidores de 24-48 GB con tensor parallel: la compatibilidad nativa con TP=2 y TP=4 permite repartir el modelo entre varias GPUs para mayor throughput o mayor contexto.
- Evaluacion de error de cuantizacion: el repositorio incluye metricas KL, acuerdo top-1/top-5 y perplexidad frente a BF16, lo que lo convierte en un caso de referencia reproducible para estudiar el impacto de cuantizar MoE.
- Distribucion de modelos de 35B en entornos con VRAM limitada: la reduccion de 4,68x frente a BF16 hace viable cargar el backbone en una sola tarjeta de consumo que no soportaria el modelo en precision nativa.
- Fine-tuning experimental (LoRA) sobre un backbone ya cuantizado: util en investigacion para validar la calidad residual de la cuantizacion antes de adoptar FITQ 2.0 en pipelines de produccion.
- Despliegue offline o en borde con AMD Strix Halo: el autor mantiene un proyecto hermano (`OpenBMB-omni-faf-live`) orientado a inferencia local con inferencia HIP, aunque este checkpoint concreto solo cubre el texto.

## Benchmarks y rendimiento

| Metric | Value |
| --- | ---: |
| Mean KL divergence vs BF16 | 0,00944 nats (mediana 0,00744 nats) |
| Top-1 token agreement | 96,89% |
| Top-5 token agreement | 99,98% |
| High-confidence (p >= 0,9) flip rate | 0,0083% (5 / 60.269 tokens) |
| Perplexity (BF16 → FITQ 2.0 3,50 bpw) | 2,7190 → 2,7278 (+0,32%) |

Estos datos provienen de `fitq2_kld_vs_bf16.json`, evaluados sobre 94.999 tokens de 84 documentos. No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,82 GB solo para los pesos, mas overhead de KV cache y activaciones. Con contexto corto basta una GPU de 16-20 GB; con contextos largos se recomienda 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB, RTX 4090 24 GB, RTX 5080 16 GB, RTX 4080 16 GB, AMD Radeon y Strix Halo con memoria unificada.
- Cabe en consumer GPU: si, en tarjetas con 16 GB o mas de VRAM para contextos moderados.
- Opciones de despliegue: el formato FITQ 2.0 requiere motores especificos (Crucible, WarpGrid, Basalt, snapFIT segun la model card). Compatibilidad esperada con vLLM, llama.cpp, Ollama y TGI: no confirmada; estos motores podrian requerir conversion a otro formato.
- Latencia y throughput estimados: no disponibles; la model card indica que los benchmarks de rendimiento se anadiran mas adelante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Calidad vs BF16 |
|---|---|---|---|---|---|
| abliter8-ai/MiniCPM-o-5_5-FITQ2-3.50bpw | 35B-A3B (~3B activos) | no disponible | FITQ 2.0, 14,82 GB en GPU | no disponible | KL 0,00944 nats, top-1 96,89% |
| openbmb/MiniCPM-o-5_5 (BF16) | 35B-A3B (~3B activos) | no disponible | BF16, ~70 GB | no disponible | referencia |
| abliter8-ai/MiniCPM-o-5_5-FAF | 35B-A3B (~3B activos) | no disponible | FAF, mal completo | no disponible | no disponible |

No se dispone de modelos comparables de la misma categoria con cuantizacion FITQ 2.0 publicados y verificados en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint solo contiene el backbone linguistico: no incluye vision, audio, TTS ni Token2Wav del modelo omni-modal, por lo que no puede ejecutar las funciones multimodales de MiniCPM-o 5.5.
- El formato FITQ 2.0 no es estandar: no se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI. Su uso probablemente requiere los motores propios del proyecto FITQ (Crucible, WarpGrid, Basalt, snapFIT).
- Licencia no disponible: no se declara en el repositorio. Antes de uso comercial hay que verificar la licencia del modelo base `openbmb/MiniCPM-o-5_5` y la del formato FITQ.
- Idiomas no declarados: no se confirma que idiomas estan soportados ni con que calidad.
- Perdida de calidad medida: KL media de 0,00944 nats y acuerdo top-1 de 96,89%; la tasa de cambio en tokens de alta confianza (0,0083%) es baja, pero cualquier aplicacion sensible requiere evaluacion propia.
- Riesgo de alucinacion no cuantificado en este repositorio; aplican las limitaciones genericas de los modelos de lenguaje de su escala.
- Proyecto sin actividad de la comunidad: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks de rendimiento publicados todavia.
- Etiqueta `abliter8` en los tags: conviene revisar si el modelo base ha sido modificado (abliterated) o si el tag solo indica el autor, ya que esto puede afectar la alineacion y seguridad del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/MiniCPM-o-5_5-FITQ2-3.50bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Proyecto FITQ: https://github.com/Morrowmake/fitq
- Variante FAF completa: https://huggingface.co/abliter8-ai/MiniCPM-o-5_5-FAF
- Repositorio omni-faf-live: https://github.com/abliter8-ai/OpenBMB-omni-faf-live
- Perfil del autor: https://huggingface.co/abliter8-ai
