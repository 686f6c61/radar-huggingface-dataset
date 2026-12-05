# glyd/Qwen3.5-9B-swift

## Resumen

Qwen3.5-9B-swift, publicado en Hugging Face como `glyd/Qwen3.5-9B-swift` y denominado "linnet" por su autor, es una cuantizacion con perdida del modelo base Qwen/Qwen3.5-9B realizada por el desarrollador glyd. Se trata de un checkpoint de aproximadamente 5,5 bits por peso (etiquetado como "8-bit" en el Hub por contar bytes empaquetados) que reduce el peso en disco de 17,9 GB en bf16 a 6,2 GB, un 65% menos, manteniendo una divergencia KL de 0,0373 frente al original medida sobre WikiText-2.

El modelo resuelve el problema de desplegar un LLM de casi 9.000 millones de parametros en GPU de consumo con contextos largos: segun la model card, ocupa 7,5 GB de VRAM a 4k de contexto en una RTX 4090 y soporta ventanas de 32k en tarjetas como la RTX 4090, L40S, RTX A6000 o RTX 2000 Ada. La relevancia practica esta en que permite ejecutar un modelo de la familia Qwen3.5 en hardware modesto con un throughput declarado de 138 tokens/s en RTX 4090.

La contrapartida es que no es un formato universal: requiere el motor propietario de Glyd (version 0.35.1 o superior) sobre Linux con GPU NVIDIA y driver 580 o posterior, y no funciona aun en vLLM ni en transformers. Ademas, solo incluye la parte de texto: el componente de vision del modelo base no esta presente en este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (segun model card); 6.166.774.426 tensores reales en safetensors |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (soportado en RTX 4090, L40S, RTX A6000 y RTX 2000 Ada) |
| Tipos de cuantizacion | Cuantizacion con perdida a ~5,5 bits por peso (etiquetada "8-bit" en el Hub); nivel "linnet" |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y motor Glyd) |
| Formato de pesos | safetensors (repo de 6,2 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen3.5-9B (commit `c2022362`), realizada una sola vez a partir de los pesos originales en bf16. No se trata de un reentrenamiento ni de un ajuste fino: la model card no documenta datos de entrenamiento, tokens vistos, composicion del dataset ni fases de RLHF o DPO, por lo que esa informacion debe consultarse en la model card del modelo base.

La innovacion tecnica del artefacto es el esquema de cuantizacion de Glyd, que empaqueta los pesos a aproximadamente 5,5 bits por peso y produce un checkpoint de 6,2 GB. El autor publica una jerarquia de niveles con su divergencia KL frente a bf16 medida en WikiText-2: "penguin" (sin perdida, 12,7 GB, KL 0), "kestrel" (7,3 GB, KL 0,0147) y "linnet" (6,2 GB, KL 0,0373). El motor de ejecucion es Glyd, disponible en github.com/surya-koritala/Glyd bajo Apache-2.0.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline `text-generation`).
- Razonamiento aritmetico y resolucion de problemas matematicos: obtiene 94,8% en GSM8K en modo no-thinking.
- Modo no-thinking documentado en la evaluacion; no se detalla si el checkpoint conserva un modo thinking del modelo base.
- Procesamiento de contexto largo: ventanas de hasta 32k tokens en las GPU listadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no incluida; el componente de vision del modelo base queda fuera de este checkpoint.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: una RTX 4090 ejecuta el modelo a 138 tokens/s con 7,5 GB de VRAM a 4k de contexto, lo que permite servir un asistente local sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 32k tokens posibilita resumir contratos, informes o articulos extensos en una sola pasada, con 7,5 GB de memoria en RTX 4090.
- Razonamiento matematico asistido: con 94,8% en GSM8K, es adecuado para tutoria de problemas aritmeticos o validacion de calculos en pipelines educativos.
- Prototipado e investigacion en entornos con recursos limitados: el checkpoint de 6,2 GB cabe en una RTX 2000 Ada con 35 tokens/s, lo que permite iterar sobre prompts y evaluaciones sin grandes presupuestos de GPU.
- Evaluacion comparativa de cuantizaciones: al publicar el autor los niveles penguin, kestrel y linnet con sus KL, sirve para estudiar el compromiso entre tamano, velocidad y fidelidad de distribucion en un modelo de ~9B.
- Generacion de texto en lote sobre GPU unica: el throughput de 102-138 tokens/s en A6000, L40S y RTX 4090 hace viable generar corpus sinteticos o clasificaciones masivas con una sola tarjeta.
- Chat conversacional de baja latencia: el primer token en 128-140 ms en L40S y RTX 4090 permite interfaces interactivas con respuesta casi inmediata.

## Benchmarks y rendimiento

| Benchmark | linnet (este checkpoint) | bf16 (modelo base) |
|---|---|---|
| GSM8K (10-shot, numeric match, non-thinking, 1319 preguntas) | 94,8% | 95,5% |

Rendimiento medido por el autor el 2026-10-10 con glyd 0.29.4, una GPU por ejecucion y contexto de 4k tokens:

| GPU | Tokens/s | Primer token | Memoria a 4k | Contexto 32k |
|---|---:|---:|---:|---|
| RTX 4090 | 138 | 140 ms | 7,5 GB | si |
| L40S | 108 | 128 ms | 7,6 GB | si |
| RTX A6000 | 102 | 213 ms | 7,4 GB | si |
| RTX 2000 Ada Generation | 35 | 507 ms | 7,2 GB | si |

## Requisitos de hardware

- VRAM estimada: 7,2-7,6 GB a 4k de contexto segun GPU (RTX 2000 Ada 7,2 GB; A6000 7,4 GB; RTX 4090 7,5 GB; L40S 7,6 GB). El contexto de 32k cabe en las cuatro GPU listadas.
- GPU recomendadas: RTX 4090, L40S, RTX A6000 y RTX 2000 Ada Generation, segun las mediciones del autor.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 2000 Ada Generation.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run Qwen/Qwen3.5-9B:linnet`), version 0.35.1 o superior; Linux con GPU NVIDIA y driver 580 o posterior. No compatible aun con vLLM ni transformers.
- Latencia y throughput: 138 tokens/s y 140 ms al primer token en RTX 4090; 108 tokens/s y 128 ms en L40S; 102 tokens/s y 213 ms en RTX A6000; 35 tokens/s y 507 ms en RTX 2000 Ada.

## Comparativa con modelos similares

| Modelo | Tamano | Reduccion vs bf16 | KL vs bf16 | RTX 4090 | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen3.5-9B bf16 (original) | 17,9 GB | - | 0 | - | Apache-2.0 |
| glyd/Qwen3.5-9B-penguin | 12,7 GB | 29% | 0 | - | Apache-2.0 |
| glyd/Qwen3.5-9B-kestrel | 7,3 GB | 59% | 0,0147 | 122 tok/s | Apache-2.0 |
| glyd/Qwen3.5-9B-swift (linnet) | 6,2 GB | 65% | 0,0373 | 138 tok/s | Apache-2.0 |

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,0373 frente a bf16 implica que las probabilidades de siguiente token se alejan del original; en GSM8K la caida es de 0,7 puntos (94,8% frente a 95,5%).
- Dependencia de un motor propietario: solo funciona con Glyd 0.35.1 o superior, sobre Linux con NVIDIA y driver 580+. No es compatible con vLLM ni transformers, lo que limita su portabilidad y su integracion en stacks estandar.
- Sin vision: el componente visual del modelo base no esta incluido; solo procesa texto.
- Idiomas soportados no documentados en este checkpoint; debe verificarse en la model card de Qwen3.5-9B.
- Sin datos publicados sobre sesgos, riesgo de alucinacion, tool calling o comportamiento en agentes para este checkpoint concreto.
- La etiqueta "8-bit" del Hub no refleja la precision real (unos 5,5 bits por peso), lo que puede inducir a error al estimar calidad y memoria.
- Licencia Apache-2.0 tanto en pesos como en el motor, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Popularidad muy baja (241 descargas y 1 like en el momento de la consulta) y ausencia de validacion independiente de los benchmarks declarados.

## Enlaces

- Hugging Face: https://huggingface.co/glyd/Qwen3.5-9B-swift
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Nivel sin perdida (penguin): https://huggingface.co/glyd/Qwen3.5-9B-penguin
- Nivel intermedio (kestrel): https://huggingface.co/glyd/Qwen3.5-9B-kestrel
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador del motor: https://getglyd.com/install.sh
