# Minachist/NemoChonk-Nano-95B-A7B-Preview-W3A16-EfficientQAT

## Resumen

NemoChonk-Nano-95B-A7B-Preview-W3A16-EfficientQAT es una version cuantizada del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Minachist. Se trata de un transformer de tipo Mixture of Experts (MoE) con vision encoder de Pixtral, cuantizado con precision mixta (3,52 bits por peso de media en el modelo de lenguaje de 95,2B parametros, o 3,77 bits sobre los 100,2B totales incluyendo encoder visual y MTP) mediante la tecnica EfficientQAT.

El checkpoint reduce el peso en disco de 58,94 GiB (5,32 bpw) del original a 43,95 GiB (39,05 GiB para el modelo de lenguaje, 3,11 GiB para el vision encoder y 1,79 GiB para MTP). El objetivo es permitir ejecutar un modelo de 100B con arquitectura MoE en hardware de consumo, como tres RTX 3090, manteniendo una divergencia KL de 0,0127 nats frente al modelo original, un 86,1% menor que la cuantizacion RTN equivalente.

Su relevancia radica en demostrar que la cuantizacion agresiva a 3 bits con entrenamiento QAT puede hacer viable un modelo multimodal de gran tamano en GPUs de gama consumer, aunque requiere un fork parcheado de vLLM para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Pixtral vision encoder + MTP), base mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 100,2B (95,2B en el modelo de lenguaje + 1,67B vision encoder + MTP) |
| Parametros activos | 7B (segun el sufijo A7B del nombre base; no verificado en la informacion disponible) |
| Longitud de contexto | No disponible (las conversaciones de entrenamiento llegan a 8.192 tokens) |
| Tipos de cuantizacion | W3A16: INT3 grupo 64 simetrico (expertos enrutados), INT8 grupo 128 simetrico (lineales no expertos, embed_tokens, lm_head), INT4 grupo 32 (expertos MTP), BF16/FP32 para tensores pequenos y vision encoder |
| Idiomas soportados | No disponibles (el entrenamiento incluye japones, general, codigo y matematicas) |
| Licencia | mistral-5-ecosystem-open-weight-license (otra, con LICENSE.md) |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized), params.json (--config-format mistral), tekken.json (Tekken v15) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas y 512 expertos por capa en los expertos enrutados, acompanado de un vision encoder Pixtral en BF16 y una cabeza MTP (Multi-Token Prediction) cuantizada con RTN. La cuantizacion usa `compressed-tensors` en formato `pack-quantized` y sigue el esquema W3A16: pesos a 3 bits con activaciones a 16 bits.

El entrenamiento QAT se realizo en dos fases sobre tres RTX 3090 usando la herramienta auto-round-eqat. La fase 1 (Block-AP) entrena pesos y escalas de los tensores cuantizados en las 40 capas, con perdida MSE capa a capa frente al modelo original, sobre 5.184 conversaciones durante 3 epocas. La fase 2 entrena solo las escalas (los pesos enteros permanecen fijos) minimizando la divergencia KL en las posiciones de respuesta, con 2.853 conversaciones y 2 epocas. Los datos son conversaciones de razonamiento en japones, general, matematicas y codigo, hasta 8.192 tokens, en formato de chat Tekken v15, con respuestas escritas por el modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) gracias al vision encoder Pixtral.
- Razonamiento en japones, ingles y otros idiomas (el entrenamiento cubre japones, general, codigo y matematicas).
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de tool calling / function calling heredado del modelo base (no detallado en la model card).
- Capacidades de agente y razonamiento multi-paso (no detalladas explicitamente).
- Prediccion multi-token (MTP) incluida en el checkpoint.
- Formato de chat Tekken v15 con etiquetas think para modo de razonamiento.

## Casos de uso

- Asistente multimodal en japones: el modelo puede procesar imagenes y texto en conversaciones multi-turno, adecuado para atencion al cliente o soporte tecnico en japones dado que el entrenamiento QAT incluye ese idioma.
- Generacion de codigo en produccion: con soporte de tool calling y entrenamiento en dominio de codigo, puede integrarse en pipelines de asistencia a programadores.
- Razonamiento matematico asistido: el entrenamiento especifico en matematicas y el modo de razonamiento lo hacen util para tutoria o resolucion de problemas paso a paso.
- Despliegue en hardware de consumo: al caber en tres RTX 3090 (43,95 GiB), permite ejecutar un modelo de 100B MoE en estaciones de trabajo locales sin infraestructura de datacenter.
- Investigacion en cuantizacion: sirve como referencia reproducible de EfficientQAT con metricas KL detalladas para estudiar compresion de modelos MoE.
- Prototipado de agentes multimodales: la combinacion de vision, tool calling y contexto largo (hasta 8.192 tokens en entrenamiento) permite construir agentes que interpretan imagenes y ejecutan acciones.
- Evaluacion comparativa de cuantizacion: util para comparar tecnicas QAT frente a RTN en modelos de gran escala con datos de KL publicados.

## Benchmarks y rendimiento

La model card publica divergencia KL (en nats) frente al modelo original, medida en las posiciones de respuesta de 987 conversaciones de test (247 japones, 247 general, 247 codigo, 246 matematicas):

| Modelo | Todas (4 dominios) | Japones | General | Codigo | Matematicas |
|---|---|---|---|---|---|
| Este modelo | 0,0127 | 0,0255 | 0,0135 | 0,0063 | 0,0054 |
| Solo Block-AP (antes de entrenar escalas) | 0,0138 | 0,0279 | 0,0145 | 0,0070 | 0,0057 |
| Version anterior (19 de diciembre) | 0,0175 | 0,0312 | 0,0185 | 0,0109 | 0,0093 |
| RTN con los mismos bits | 0,0910 | 0,1510 | 0,0920 | 0,0617 | 0,0594 |

EfficientQAT reduce la KL un 86,1% frente a RTN (IC 95%: 85,8-86,4%), con una KL 7,18 veces menor. El percentil 95 pasa de 0,1872 a 0,0337 y el percentil 99 de 0,2269 a 0,0461. Block-AP solo reduce la KL un 84,9% y el entrenamiento de escalas aporta otro 7,9%. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 44 GiB para los pesos en disco (39,05 GiB modelo de lenguaje + 3,11 GiB vision encoder + 1,79 GiB MTP); la VRAM real dependera del runtime y del contexto.
- GPU recomendadas: el autor entreno en tres RTX 3090 (SM86) y el parche incluido anade soporte para esa arquitectura.
- Cabe en consumer GPU: si, en configuraciones multi-GPU con RTX 3090; no cabe en una sola GPU consumer de 24 GB.
- Opciones de despliegue: vLLM con el fork de Mistral para NemoChonk y el parche en vllm-patch/ (no funciona en vLLM sin modificar porque embed_tokens y lm_head estan cuantizados). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (W3A16 EfficientQAT) | 100,2B totales / 7B activos | No disponible | KL 0,0127 vs original | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere vLLM parcheado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 100,2B totales / 7B activos | No disponible | Referencia (KL 0) | mistral-5-ecosystem-open-weight-license | Hugging Face, 58,94 GiB |
| Version anterior cuantizada (19 dic) | 100,2B totales / 7B activos | No disponible | KL 0,0175 vs original | mistral-5-ecosystem-open-weight-license | Hugging Face |
| RTN W3A16 (mismos bits) | 100,2B totales / 7B activos | No disponible | KL 0,0910 vs original | No aplica (referencia) | No disponible |

## Limitaciones y advertencias

- No funciona en vLLM sin modificar: requiere el parche de vllm-patch/ para el fork de Mistral, lo que limita su adopcion en infraestructura estandar.
- Las metricas KL publicadas solo son comparables entre versiones cuantizadas del mismo modelo sobre las mismas conversaciones; el autor advierte explicitamente de no compararlas con KL de otros modelos.
- Riesgo de alucinacion heredado del modelo base; la cuantizacion a 3 bits puede degradar la fidelidad en dominios no cubiertos por el entrenamiento QAT.
- El entrenamiento QAT se limita a cuatro dominios (japones, general, codigo, matematicas) y conversaciones de hasta 8.192 tokens; el comportamiento fuera de esos dominios no esta evaluado.
- Idiomas soportados no documentados oficialmente; el japones tiene la KL mas alta (0,0255), indicando mayor degradacion en ese idioma.
- Licencia mistral-5-ecosystem-open-weight-license: revisar LICENSE.md para restricciones de uso comercial.
- El recuento de parametros no esta verificado y el tamano del repo (129,4 GB) no debe usarse para inferir VRAM.
- El vision encoder se mantiene en BF16 y MTP usa RTN sin entrenar, por lo que su calidad no se beneficia de QAT.

## Enlaces

- Hugging Face: https://huggingface.co/Minachist/NemoChonk-Nano-95B-A7B-Preview-W3A16-EfficientQAT
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de entrenamiento: https://github.com/Minachist/auto-round-eqat
