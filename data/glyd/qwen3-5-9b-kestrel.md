# glyd/Qwen3.5-9B-kestrel

## Resumen

Qwen3.5-9B-kestrel es una cuantización con pérdida del modelo Qwen/Qwen3.5-9B publicada por el usuario glyd dentro de su familia de niveles de compresión (penguin, kestrel, swift). Reduce el peso de 17,9 GB en bf16 a 7,3 GB, un 59% menos, manteniendo unos 6,5 bits por peso y una divergencia KL de 0,0147 frente al original medida sobre WikiText-2. El checkpoint se generó cuantizando una sola vez los pesos bf16 originales del modelo base.

El modelo subyacente es un transformer de Qwen con 8.953.803.264 parámetros según la model card (el recuento real en safetensors es de 7.285.080.730 tensores empaquetados), orientado a generación de texto y conversación. Esta variante conserva únicamente la parte de texto: el componente de visión del modelo base no está incluido. Su interés práctico está en que permite ejecutar un modelo de casi 9B con contexto de 32k en GPUs de consumo como la RTX 4090, a 122 tokens por segundo y con 8,6 GB de memoria en uso.

La relevancia es doble: por un lado demuestra una compresión agresiva con degradación mínima en tareas de razonamiento matemático (GSM8K pasa de 95,5% en bf16 a 95,8% en kestrel); por otro, está atada a un motor propietario de inferencia (Glyd), lo que limita su portabilidad frente a otras cuantizaciones estándar como GGUF o AWQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), cuantizacion de pesos con perdida |
| Parametros totales | 8.953.803.264 (modelo base); 7.285.080.730 en safetensors empaquetados |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32k tokens (soportado en RTX 4090, L40S, RTX A6000 y RTX 2000 Ada) |
| Tipos de cuantizacion | Aproximadamente 6,5 bits por peso (etiquetado como "8-bit" en el Hub por contar bytes empaquetados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint bf16 de Qwen/Qwen3.5-9B (commit c2022362), realizada una sola vez desde los pesos originales. No hay reentrenamiento ni ajuste fino: se trata de una compresion con perdida a unos 6,5 bits por peso que reduce el tamano un 59% respecto a bf16. La divergencia KL de 0,0147 frente al modelo original, medida sobre WikiText-2, cuantifica el desplazamiento en las probabilidades del siguiente token.

La arquitectura interna corresponde al modelo base de Qwen, del que no se detallan en la informacion disponible ni la composicion del dataset de entrenamiento, ni el numero de tokens, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable no esta en el modelo sino en el pipeline de cuantizacion de Glyd, que ofrece tres niveles con distintos compromisos entre tamano y fidelidad: penguin (sin perdida, 12,7 GB), kestrel (6,5 bits, 7,3 GB) y swift (6,2 GB, KL de 0,0373).

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento matematico: 95,8% en GSM8K con 10 ejemplos, en modo no-thinking.
- Razonamiento general y respuesta a instrucciones heredados del modelo base Qwen3.5-9B.
- Contexto largo de hasta 32k tokens en GPUs de consumo y de gama profesional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no incluida en este checkpoint (solo texto).
- Modo thinking: la model card menciona evaluacion en modo no-thinking, lo que sugiere que el modelo base dispone de etiquetas think, aunque no se detalla su comportamiento en esta cuantizacion.

## Casos de uso

- Asistente conversacional local: con 8,6 GB de memoria en uso a contexto de 4k, el modelo cabe en una RTX 4090 y permite desplegar un chatbot multi-turno en estacion de trabajo sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 32k tokens permite resumir contratos, informes o articulos completos en una sola pasada, con la ventaja de que el modelo mantiene el contexto completo en memoria en GPUs de 24 GB o menos.
- Razonamiento matematico y resolucion de problemas: el 95,8% en GSM8K lo hace adecuado para tutoria automatica, generacion de ejercicios resueltos o verificacion de calculos en pipelines educativos.
- Prototipado e investigacion: al ser una cuantizacion con KL medido, sirve para experimentar con modelos de ~9B en hardware modesto antes de escalar a bf16 o a GPUs de datacenter.
- Generacion de texto en lote sobre GPU unica: los 122 tok/s en RTX 4090 y los 95 tok/s en L40S permiten procesar volumenes moderados de texto (clasificacion, extraccion, reescritura) en una sola tarjeta.
- Despliegue en estaciones de trabajo con GPU de gama baja: la RTX 2000 Ada Generation, con 30 tok/s y 8,3 GB de memoria, permite ejecutar el modelo en equipos compactos para tareas de asistencia interna.
- Evaluacion comparativa de cuantizaciones: el nivel kestrel puede usarse como referencia para medir el impacto de la compresion frente a penguin (sin perdida) y swift (mas agresivo) en tareas propias.

## Benchmarks y rendimiento

| Benchmark | kestrel (esta cuantizacion) | bf16 (original) |
|---|---:|---:|
| GSM8K (10-shot, numeric match, non-thinking) | 95,8% | 95,5% |

Evaluado con Inspect AI 0.3.278 (inspect_evals 0.24.0) a traves de `glyd serve`; la columna bf16 corresponde al modelo original servido con vLLM con el mismo harness y ajustes.

Rendimiento de inferencia medido el 2026-10-10 con glyd 0.29.4, una GPU por prueba y contexto de 4k tokens:

| GPU | Tokens/s | Primer token | Memoria a 4k | Contexto 32k |
|---|---:|---:|---:|---|
| RTX 4090 | 122 | 141 ms | 8,6 GB | si |
| L40S | 95 | 129 ms | 8,7 GB | si |
| RTX A6000 | 89 | 212 ms | 8,5 GB | si |
| RTX 2000 Ada Generation | 30 | 517 ms | 8,3 GB | si |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,3-8,7 GB en uso a contexto de 4k, segun la GPU; el repo ocupa 7,3 GB en disco.
- GPUs validadas: RTX 4090 (122 tok/s), L40S (95 tok/s), RTX A6000 (89 tok/s) y RTX 2000 Ada Generation (30 tok/s).
- Cabe en GPU de consumo: si, en RTX 4090 y en tarjetas profesionales de 16 GB o mas; la RTX 2000 Ada Generation (16 GB) tambien lo ejecuta.
- Contexto de 32k: confirmado en las cuatro GPUs anteriores.
- Despliegue: exclusivamente mediante el motor Glyd (`glyd run`, version 0.33.0 o superior), sobre Linux con GPU NVIDIA y driver 580 o superior. No es compatible con vLLM ni con transformers por el momento.
- Latencia: primer token entre 129 ms (L40S) y 517 ms (RTX 2000 Ada); throughput de 30 a 122 tok/s.

## Comparativa con modelos similares

| Modelo | Tamano | Menor que bf16 | KL vs bf16 | RTX 4090 | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen3.5-9B bf16 (original) | 17,9 GB | - | 0 | no indicado | Apache-2.0 |
| Qwen3.5-9B-penguin (sin perdida) | 12,7 GB | 29% | 0 | no indicado | Apache-2.0 |
| **Qwen3.5-9B-kestrel** | **7,3 GB** | **59%** | **0,0147** | **122 tok/s** | **Apache-2.0** |
| Qwen3.5-9B-swift | 6,2 GB | 65% | 0,0373 | 138 tok/s | Apache-2.0 |

Las tres variantes comparten modelo base, licencia y motor de ejecucion; la diferencia esta en el compromiso entre tamano, fidelidad y velocidad. No se dispone de comparativas con cuantizaciones de otros formatos (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,0147 implica un desplazamiento real en las distribuciones de probabilidad, aunque en GSM8K el resultado sea practicamente identico al bf16.
- Dependencia del motor Glyd: no funciona en vLLM ni en transformers, solo en el runtime propietario de Glyd sobre Linux con GPU NVIDIA y driver 580 o superior, lo que limita su integracion en stacks estandar.
- Sin vision: el componente multimodal del modelo base no esta incluido; solo procesa texto.
- Idiomas no documentados: no se especifica la cobertura linguistica de esta variante.
- Sin datos sobre sesgos, alucinacion o comportamiento en tool calling: no disponibles en la informacion proporcionada.
- Madurez baja: 40 descargas y 1 like en el momento de la consulta, con creacion en octubre de 2026; conviene validar el comportamiento en el caso de uso concreto antes de produccion.
- Etiquetado confuso en el Hub: la etiqueta "8-bit" y el campo de tamano cuentan bytes empaquetados, no bits por peso reales (6,5).
- Licencia Apache-2.0: permite uso comercial, pero el motor de ejecucion tambien es Apache-2.0 y debe verificarse su madurez y soporte antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glyd/Qwen3.5-9B-kestrel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Variante sin perdida (penguin): https://huggingface.co/glyd/Qwen3.5-9B-penguin
- Variante mas agresiva (swift): https://huggingface.co/glyd/Qwen3.5-9B-swift
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador de Glyd: https://getglyd.com/install.sh
