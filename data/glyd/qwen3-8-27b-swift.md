# glyd/Qwen3.8-27B-swift

## Resumen

Qwen3.8-27B-swift, publicado en Hugging Face bajo el nombre de nivel "linnet" por el usuario glyd, es una cuantizacion de aproximadamente 5,5 bits por peso del modelo base Qwen/Qwen3.8-27B. El checkpoint ocupa 18,6 GB, un 65 % menos que los 53,8 GB del bf16 original, y se ha generado una sola vez a partir de los pesos bf16 originales. No es una cuantizacion sin perdida: la divergencia KL respecto a bf16 medida sobre WikiText-2 es de 0,0139.

El modelo resuelve el problema de desplegar un modelo de gran tamano en GPUs de consumo y de gama profesional sin renunciar a una ventana de contexto larga. Segun la model card, cabe con 32k tokens de contexto en una RTX 4090, una L40S y una RTX A6000, con un consumo de memoria en torno a 20,8 GB a 4k de contexto y velocidades de 48, 36 y 30 tokens por segundo respectivamente.

La relevancia actual del checkpoint es doble: por un lado, demuestra que una cuantizacion agresiva de 5,5 bits mantiene el rendimiento en tareas de razonamiento matematico (97,2 % en GSM8K frente al 96,7 % del bf16); por otro, esta atado a un motor propietario de inferencia (Glyd), lo que limita su portabilidad frente a alternativas integradas en vLLM o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; el repo no detalla la arquitectura interna) |
| Parametros totales | 26.895.998.464 (segun la model card); 18.525.438.770 tensores reales en safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens (soportado en RTX 4090, L40S y RTX A6000) |
| Tipos de cuantizacion | ~5,5 bits por peso (etiquetado como "8-bit" en el Hub por contar bytes empaquetados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria glyd) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Qwen/Qwen3.8-27B, fijada al commit `1d4bf0f2`. La model card no describe la arquitectura interna del modelo base (si es denso o MoE, numero de capas, atencion, etc.), solo indica que se trata de un modelo de texto con una parte de vision que no se incluye en esta version. La cuantizacion se aplico una unica vez desde los pesos bf16 originales, con un resultado de aproximadamente 5,5 bits por peso y una divergencia KL de 0,0139 frente a bf16 sobre WikiText-2.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que se trata de una compresion del modelo base y no de un reentrenamiento. La innovacion tecnica destacable es el esquema de cuantizacion "linnet" de Glyd, que prioriza el tamano (65 % de reduccion) sobre la fidelidad, en contraste con su nivel "penguin", que es sin perdida (KL = 0) y ocupa 37 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento matematico: 97,2 % en GSM8K en modo no-thinking, 10-shot.
- Razonamiento general: el modelo base Qwen3.8-27B es la referencia; el checkpoint hereda sus capacidades en la medida en que la cuantizacion las preserve.
- Solo texto: la parte de vision del modelo base no esta incluida en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona que los benchmarks se ejecutaron en modo no-thinking, lo que implica que el modelo base dispone de etiquetas think, aunque no se detalla su comportamiento en este checkpoint.

## Casos de uso

- Despliegue en estaciones de trabajo con una sola RTX 4090: el checkpoint ocupa 18,6 GB y consume unos 20,8 GB a 4k de contexto, por lo que permite servir un modelo de 27B en una GPU de consumo con 32k de contexto, algo inviable con el bf16 original.
- Asistentes conversacionales de contexto largo: la ventana de 32k tokens permite mantener historiales de conversacion extensos o procesar documentos completos sin truncar, con una latencia de primer token de 468 ms en RTX 4090.
- Razonamiento matematico y resolucion de problemas: el 97,2 % en GSM8K lo hace adecuado para tutoria automatica, generacion de problemas resueltos o verificacion de calculos en pipelines educativos.
- Procesamiento por lotes en servidores L40S o A6000: con 36 y 30 tokens/s respectivamente y memoria contenida, encaja en tareas de generacion masiva donde el coste por token importa mas que la fidelidad absoluta al bf16.
- Prototipado e investigacion: al ser Apache-2.0 y caber en una GPU unica, sirve para experimentar con modelos de 27B en entornos academicos con hardware limitado.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar la KL frente a bf16 y frente a otros niveles (penguin, kestrel), es util como referencia para estudiar el compromiso tamano-fidelidad.
- Inferencia en produccion con requisitos estrictos de memoria: cuando el presupuesto de VRAM es de 24 GB o menos, este checkpoint permite mantener 32k de contexto donde otras variantes no caben.

## Benchmarks y rendimiento

| Benchmark | Este checkpoint (linnet) | bf16 (Qwen3.8-27B) |
|---|---|---|
| GSM8K (10-shot, numeric match, non-thinking, 1319 preguntas) | 97,2 % | 96,7 % |

| Metrica | Valor |
|---|---|
| Divergencia KL vs bf16 (WikiText-2) | 0,0139 |
| Tamano en disco | 18,6 GB (65 % menos que bf16) |
| Throughput en RTX 4090 | 48 tok/s, primer token 468 ms |
| Throughput en L40S | 36 tok/s, primer token 422 ms |
| Throughput en RTX A6000 | 30 tok/s, primer token 739 ms |
| Memoria a 4k de contexto | 20,8 GB (RTX 4090), 20,9 GB (L40S), 20,7 GB (A6000) |

Las mediciones se realizaron el 2026-10-09 con glyd 0.29.4, una GPU por prueba y 4k de contexto. Los benchmarks se ejecutaron con `glyd serve` e Inspect AI 0.3.278 (inspect_evals 0.24.0); la columna bf16 corresponde al modelo fuente servido con vLLM con el mismo harness.

## Requisitos de hardware

- VRAM estimada: unos 20,8 GB a 4k de contexto; el checkpoint en si ocupa 18,6 GB en disco.
- GPU recomendadas: RTX 4090, L40S y RTX A6000, todas capaces de sostener 32k de contexto segun el autor.
- GPU de consumo: si, cabe en una RTX 4090 (24 GB) con margen ajustado; no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run`, version 0.35.1 o superior), sobre Linux con GPU NVIDIA y driver 580 o superior. No es compatible con vLLM ni con transformers por el momento.
- Latencia y throughput: 48 tok/s en RTX 4090, 36 tok/s en L40S y 30 tok/s en RTX A6000, con primer token entre 422 y 739 ms.

## Comparativa con modelos similares

| Modelo | Tamano | Reduccion vs bf16 | KL vs bf16 | RTX 4090 |
|---|---|---|---|---|
| bf16 (original) | 53,8 GB | – | 0 | – |
| Qwen FP8 | 29,5 GB | 45 % | 0,00465 | – |
| penguin (lossless) | 37,0 GB | 31 % | 0 | – |
| kestrel | 22,0 GB | 59 % | 0,00477 | 40 tok/s |
| linnet (este repo) | 18,6 GB | 65 % | 0,0139 | 48 tok/s |

Frente a las alternativas de cuantizacion del mismo modelo base, linnet es la variante mas pequena y rapida en RTX 4090, a costa de una mayor divergencia respecto a bf16 (0,0139 frente a 0,00465 del FP8 de Qwen y 0,00477 de kestrel). La variante penguin es la unica sin perdida, pero ocupa el doble (37 GB).

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,0139 frente a bf16 implica un desplazamiento medible en las probabilidades del siguiente token; no es adecuada para tareas que exijan maxima fidelidad al modelo original.
- Dependencia de un motor propietario: solo funciona con Glyd (Linux, GPU NVIDIA, driver 580 o superior); no hay soporte para vLLM ni transformers, lo que limita la portabilidad y la integracion en infraestructuras existentes.
- Sin vision: la parte de vision del modelo base no esta incluida, por lo que no puede procesar imagenes.
- Idiomas no documentados: la model card no especifica que lenguas cubre el modelo, lo que impide garantizar calidad fuera del ingles o del chino sin evaluacion previa.
- Sin datos sobre sesgos ni alucinacion: no se publica informacion sobre sesgos conocidos ni tasas de alucinacion; debe evaluarse en el dominio de uso antes de produccion.
- Benchmarks limitados: solo se reporta GSM8K; no hay datos de MMLU, HumanEval ni otras tareas, por lo que la comparativa de rendimiento es parcial.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del motor Glyd, tambien Apache-2.0 segun la model card.
- Etiquetado del Hub enganoso: la etiqueta "8-bit" cuenta bytes empaquetados; el checkpoint real es de unos 5,5 bits por peso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glyd/Qwen3.8-27B-swift
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Variante penguin (lossless): https://huggingface.co/glyd/Qwen3.8-27B-penguin
- Variante kestrel: https://huggingface.co/glyd/Qwen3.8-27B-kestrel
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador de Glyd: https://getglyd.com/install.sh
