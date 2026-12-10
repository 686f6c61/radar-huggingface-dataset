# Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB

## Resumen

Qwen4-35B-A3B-EXL3-v2-24GB es una cuantizacion de tipo EXL3 v2 (4.0 bits por peso) del modelo base Qwen/Qwen4-35B-A3B, publicada por Mia-AiLab. Se trata de un artefacto de inferencia optimizado para ExLlamaV3 y TabbyAPI, no de un modelo entrenado desde cero: su proposito es ofrecer una fidelidad cercana a BF16 (0.0148 de divergencia KL global y 96.40% de acuerdo Top-1 frente al original) ocupando unicamente 17.65 GiB de pesos en GPU, de modo que el modelo completo quepa en tarjetas de 24 GB de VRAM.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y aproximadamente 3B parametros activos por token, segun indica su denominacion. El checkpoint cuantizado declara 10.339.633.648 parametros reales en safetensors, un dato que no coincide con la cifra nominal de 35B y que conviene tratar con cautela. La publicacion incluye ademas una torre de vision en BF16 (0.83 GiB), una cabeza MTP de borrador cuantizada (0.42 GiB) para decodificacion especulativa y una tabla Engram cuantizada de 9.84 GiB que reside en RAM del host.

Su relevancia practica es doble: por un lado, demuestra que una cuantizacion agresiva a 4.0 bpw puede mantener una calidad casi indistinguible del original en tareas de herramientas, chat y codigo; por otro, valida un flujo de decodificacion especulativa que eleva el rendimiento de 236.2 a 356.3 tok/s en un solo usuario sobre una RTX PRO 6000. La licencia apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), cuantizado en formato EXL3 v2 |
| Parametros totales | 10.339.633.648 (segun safetensors); 35B nominales en el nombre del modelo base |
| Parametros activos | Aproximadamente 3B por token (indicado por el sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 v2 a 4.0 bpw (pesos de texto); torre de vision en BF16; cabeza MTP cuantizada; tabla Engram cuantizada |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 v2), compatible con ExLlamaV3 v1.7.1+ y TabbyAPI |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35B parametros totales y unos 3B activos por token. Esta publicacion no entrena el modelo: aplica la pipeline EXL3 v2 de MiaAI Lab para cuantizar los pesos a 4.0 bits por peso, manteniendo la torre de vision en BF16 y anadiendo una cabeza MTP (multi-token prediction) cuantizada que actua como borrador en decodificacion especulativa.

La innovacion tecnica principal es la tabla Engram cuantizada: frente a los 40.96 GiB que ocuparia en BF16, la version cuantizada ocupa 9.84 GiB, un 4.2x menos, y se mapea en memoria del host de forma automatica por ExLlamaV3. El checkpoint total en disco es de 29.18 GiB. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con calidad medida en dominios de chat general, chat corto y multi-turno.
- Razonamiento matematico: evaluado en el dominio de matematicas con 13.723 tokens puntuados y una divergencia KL de 0.0133 frente a BF16.
- Generacion y edicion de codigo: dominios de code generation y code editing evaluados de forma independiente.
- Tool calling y function calling: cubre llamadas simples, paralelas, multi-paso y escenarios sin llamada, con las menores divergencias del conjunto (KL de 0.0082 en herramientas paralelas).
- Razonamiento agentico multi-paso, incluido agentic coding.
- Capacidades multimodales: incluye torre de vision en BF16, lo que sugiere soporte de entrada de imagenes.
- Decodificacion especulativa mediante cabeza MTP, con una tasa de aceptacion del 61%.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con buena fidelidad respecto a BF16 (KL de 0.0127 en multi-turno), y su reducido consumo de VRAM permite desplegarlo en un unico servidor con GPU de 24 GB.
- Agentes con tool calling en produccion: las llamadas paralelas y multi-paso muestran las divergencias mas bajas del checkpoint (0.0082 y 0.0185), lo que lo hace adecuado para orquestadores que encadenan APIs y funciones.
- Asistente de codigo integrado en IDE o CI/CD: los dominios de generacion y edicion de codigo mantienen un Top-1 superior al 95%, suficiente para autocompletado y refactorizacion asistida.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite tareas de extraccion de informacion a partir de capturas, formularios o graficos.
- Servicio de inferencia multi-usuario: con 960.6 tok/s agregados a 8 usuarios (120.1 tok/s por usuario) sobre una RTX PRO 6000, es viable como backend de un chatbot interno.
- Razonamiento matematico asistido: util para tutoria o verificacion de calculos, con un delta de perplejidad de solo +0.51% respecto a BF16 en ese dominio.
- Despliegue en estaciones de trabajo con 24 GB: al ocupar 17.65 GiB de pesos en GPU y requerir 16 GB o mas de RAM del sistema, cabe en equipos de gama alta sin necesidad de multiples GPU.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad frente al modelo BF16 y de throughput, no de benchmarks academicos estandar.

| Metrica | Resultado |
|---|---|
| Divergencia KL global vs BF16 | 0.0148 |
| Acuerdo Top-1 global | 96.40% |
| Delta de perplejidad global | +0.31% |
| Tokens evaluados | 128.266 (215 conversaciones) |
| Mejor dominio (KL) | Tools paralelas: 0.0082 (98.93% Top-1) |
| Peor dominio (KL) | Agentic coding: 0.0517 (96.05% Top-1) |

| Carga de trabajo (1x RTX PRO 6000) | Rendimiento |
|---|---|
| Decodificacion 1 usuario (plana) | 236.2 tok/s |
| Decodificacion 1 usuario (MTP especulativa) | 356.3 tok/s (61% aceptacion) |
| Decodificacion agregada 4 usuarios | 621.6 tok/s (155.4 tok/s por usuario) |
| Decodificacion agregada 8 usuarios | 960.6 tok/s (120.1 tok/s por usuario) |
| Prefill de prompt de 2K | 18.857 tok/s |
| Prefill de prompt de 8K | 21.606 tok/s |
| Tiempo de carga | 37.2 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 17.65 GiB de pesos de texto en GPU, mas la cache KV. Encaja en GPU de 24 GB.
- RAM del sistema: 16 GB o mas recomendados; la tabla Engram de 9.84 GiB se mapea en memoria del host automaticamente.
- GPU recomendadas: RTX PRO 6000 (mediciones oficiales), RTX 4090, RTX 3090 y cualquier GPU de 24 GB o superior. Para mayor margen de cache KV, A100 o H100.
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM.
- Opciones de despliegue: ExLlamaV3 v1.7.1 o superior y TabbyAPI construido sobre esa version. No es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: 236.2 tok/s en decodificacion plana a un usuario y 356.3 tok/s con decodificacion especulativa MTP; prefill de 18.857 a 21.606 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM de pesos | Calidad (KL vs BF16) | Decodificacion 1u | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v2-24GB (este) | 35B / ~3B activos | 17.65 GiB | 0.0148 | 236 tok/s (356 con MTP) | apache-2.0 |
| Qwen4-35B-A3B-EXL3-v2-16GB | 35B / ~3B activos | 12.03 GiB | 0.0417 | 234 tok/s | apache-2.0 |
| Qwen4-35B-A3B-EXL3-v2-12GB | 35B / ~3B activos | 10.15 GiB | 0.0716 | 242 tok/s | apache-2.0 |
| Qwen4-35B-A3B (BF16) | 35B / ~3B activos | no disponible | referencia | no disponible | apache-2.0 |

Las alternativas de otras familias con el mismo tamano o tarea no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con ExLlamaV3 v1.7.1 o superior y TabbyAPI; no es portable a otros motores de inferencia.
- La cuantizacion introduce degradacion medible: el dominio de agentic coding presenta la mayor divergencia (KL de 0.0517) y el de generacion de codigo el mayor delta de perplejidad (+1.38%).
- El numero de parametros declarado en safetensors (10.339.633.648) no concuerda con los 35B nominales del modelo base; conviene verificar la configuracion antes de desplegar.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de sesgo ni de robustez.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue equivalente al del modelo original.
- Longitud de contexto no especificada en la model card, lo que impide planificar el consumo de cache KV con precision.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar sus terminos adicionales.
- El checkpoint requiere 29.18 GiB en disco y una tabla Engram en RAM del host; en entornos con poca memoria del sistema el rendimiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 12GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-12GB
- Variante 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-16GB
- Perfil del autor: https://huggingface.co/Mia-AiLab
