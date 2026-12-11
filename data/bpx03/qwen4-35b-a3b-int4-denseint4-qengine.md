# bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine

## Resumen

Qwen4-35B-A3B-INT4-DenseINT4-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) desarrollado por Alibaba Qwen. Esta version concreta la publica el usuario bpx03 y esta empaquetada especificamente para QEngine, el motor de inferencia propio del mismo autor, con un formato de pesos propietario que no carga en llama.cpp, vLLM ni otros motores convencionales.

El modelo aplica cuantizacion INT4 con group size 128 y redondeo GPTQ tanto a los expertos y al experto compartido como a las capas densas (attention y proyecciones Gated DeltaNet). Segun la model card, es el checkpoint mas rapido de la familia Qwen4 para QEngine pero tambien el de mayor error de cuantizacion, con una divergencia KL de 0.131 frente al modelo BF16 y una tasa de acuerdo top-1 del 85,4 %.

Es relevante porque permite ejecutar un modelo MoE de aproximadamente 23.800 millones de parametros reales en una sola GPU de 24 GB o en dos tarjetas, con velocidades de hasta 659 tok/s en decodificacion de codigo en dos RTX 3090. El autor recomienda, no obstante, el checkpoint A-KF como opcion por defecto desde QEngine 1.7.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y proyecciones Gated DeltaNet, cabecera MTP y torre de vision |
| Parametros totales | 23.803.242.899 (segun safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible (se han probado prompts de 90K tokens en prefill) |
| Tipos de cuantizacion | INT4, group size 128, GPTQ en expertos, experto compartido, embeddings por capa y capas densas |
| Idiomas soportados | no disponible (el dataset de calibracion incluye prosa en varios idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors con formato propietario de QEngine (no compatible con llama.cpp ni vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) que incorpora proyecciones Gated DeltaNet junto a la atencion clasica, una cabecera MTP (multi-token prediction) para decodificacion especulativa y una torre de vision que se activa con el flag `--vision 1`. El checkpoint incluye ademas los ficheros que QEngine usa para borradores y prompt lookup.

El proceso de cuantizacion parte del modelo BF16 y aplica GPTQ con error feedback calculado sobre las activaciones del propio modelo con texto publico: codigo, prosa en varios idiomas, llamadas a herramientas, datos estructurados y respuestas matematicas resueltas. Los expertos, el experto compartido y los embeddings por capa se cuantizan a INT4 con group size 128; las capas densas (attention y Gated DeltaNet) tambien pasan a INT4 con el mismo esquema, lo que reduce bytes por paso de decodificacion a costa de algo de calidad. No se detalla el volumen de tokens de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y prosa narrativa en varios idiomas (se han medido velocidades especificas para narrativa).
- Generacion de codigo, con velocidades de decodificacion superiores a las de narrativa.
- Razonamiento matematico (el dataset de calibracion incluye respuestas matematicas trabajadas).
- Llamadas a herramientas y datos estructurados (tool calling contemplado en la calibracion).
- Capacidades de vision mediante la torre incluida, activable con `--vision 1`.
- Decodificacion especulativa mediante cabecera MTP y borradores DFlash2 opcionales.
- Soporte de prompt lookup para acelerar la generacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.

## Casos de uso

- Servicio de generacion de codigo en produccion: con 659 tok/s en dos RTX 3090 en decodificacion de codigo, es adecuado para autocompletado o generacion en IDE con latencia baja en flujos de un solo usuario.
- Asistente conversacional multi-turno: el modelo mantiene velocidades de 681 a 1.230 tok/s con 4 u 8 conversaciones simultaneas, util para atencion al cliente con varias sesiones en paralelo.
- Procesamiento de documentos largos: el prefill de un prompt de 90K tokens tarda 6,07 s en dos tarjetas (sin D3) y 9,60 s en una, lo que permite resumir o analizar documentos extensos en una pasada.
- Analisis de imagenes con la torre de vision: activando `--vision 1` se puede usar para tareas de comprension de imagenes junto a texto.
- Automatizacion con tool calling: la calibracion incluye llamadas a herramientas, por lo que es apto para agentes que invocan APIs y generan datos estructurados.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: permite ejecutar un MoE de este tamano en una RTX 3090 o similar sin necesidad de P2P entre GPUs.
- Entornos con VRAM limitada: el modo small-VRAM permite ejecutarlo en una tarjeta de 8 a 16 GB con menor rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de calidad y velocidad publicados son los siguientes.

| Metrica | Valor |
|---|---|
| KL de siguiente token frente a BF16 | 0.131 |
| Acuerdo top-1 frente a BF16 | 85,4 % |
| NLL del checkpoint | 1.8556 (BF16: 1.8224) |

| Rendimiento (RTX 3090) | 1 tarjeta | 2 tarjetas |
|---|---:|---:|
| Un flujo, narrativa / codigo (tok/s, con DFlash2) | 339 / 510 | 442 / 659 |
| 4 / 8 conversaciones (tok/s) | 681 / 857 | 918 / 1.230 |
| Prefill 10K / 90K tokens (tiempo al primer token) | 0,96 s / 9,60 s | 0,70 s / 6,07 s (sin D3) |

## Requisitos de hardware

- VRAM: cabe en una GPU de 24 GB; tambien en dos tarjetas (sin necesidad de P2P); modo small-VRAM para una tarjeta de 8 a 16 GB.
- GPUs compatibles: GeForce RTX serie 3000, 4000 y 5000. No se mencionan A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 y modelos equivalentes de 24 GB.
- Despliegue: exclusivamente mediante QEngine 1.7.0 o superior (Linux con Docker o Windows con instalador). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de rendimiento; con el drafter DFlash2 la decodificacion de codigo mejora hasta un 29 %.

## Comparativa con modelos similares

| Checkpoint | Expertos | KL vs BF16 | Velocidad vs A | Tarjetas | QEngine |
|---|---|---:|---|---|---|
| A-KF (recomendado) | 4-bit kf grid | 0.072 | similar | 1 o 2 | 1.7.3+ |
| A-INT6 | 6-bit | 0.041 | 2 tarjetas: -8 a -10 % (1 conversacion), -25 % (4 a la vez) | 2 | 1.7.3+ |
| A (INT4, densas INT8) | INT4 | 0.088 | referencia | 1 o 2 | 1.7.0+ |
| B (INT4, densas INT4) | INT4 | 0.131 | mas rapido que A | 1 o 2 | 1.7.0+ |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Mayor error de cuantizacion de la familia: KL de 0.131 frente a BF16, el peor de los cuatro checkpoints comparados.
- Formato de pesos propietario: solo funciona con QEngine; no carga en llama.cpp, vLLM, TGI ni Ollama, lo que limita la portabilidad y crea dependencia de un motor mantenido por un unico autor.
- El autor recomienda el checkpoint A-KF como opcion por defecto desde QEngine 1.7.3, lo que sugiere que este checkpoint B es una eleccion de velocidad sobre calidad.
- Licencia no especificada en la informacion disponible: verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- Idiomas soportados no documentados formalmente.
- Longitud de contexto maxima no documentada, aunque se han probado prompts de 90K tokens.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- La torre de vision solo se activa con `--vision 1` y su calidad no esta evaluada en la informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio QEngine: https://github.com/bpx03/QEngine
- Instalador de Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Pagina del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Checkpoint recomendado A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint A (densas INT8): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
