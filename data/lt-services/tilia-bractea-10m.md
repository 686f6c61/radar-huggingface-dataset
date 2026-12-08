# LT-services/Tilia-Bractea-10M

## Resumen

Tilia Bractea-10M es un modelo de lenguaje base de 9.968.128 parametros (con embeddings atados) entrenado desde cero por LT Services. Se trata del tamano intermedio de la serie Bractea, la rama mas pequena de la familia Tilia, situada entre Bractea-3M y futuros modelos de mayor tamano. Su proposito no es competir con modelos de gran escala, sino servir como pieza de investigacion reproducible en el regimen de los modelos sub-10M, donde cada decision de arquitectura y de mezcla de datos tiene un impacto medible.

El modelo adopta el layout de Qwen3: decoder-only con atencion de consultas agrupadas (GQA, 4 cabezas de consulta y 2 de clave-valor), normalizacion QK, embeddings rotatorios (RoPE) y activacion SwiGLU. Cuenta con 10 capas, anchura de 256 y FFN de 768, una ventana de contexto de 1.024 tokens y un tokenizador BPE a nivel de byte de 8.192 tokens entrenado tambien desde cero. Los pesos se almacenan en fp32.

Su relevancia actual es doble: por un lado, documenta de forma transparente un pipeline completo de preentrenamiento (7,20 B tokens sobre una mezcla curada de datos web, educativos, matematicas y Q&A) con optimizador Muon para matrices y AdamW para el resto; por otro, publica resultados en lm-evaluation-harness y en los conjuntos ArithMark, lo que permite trazar curvas de escalado en un rango de tamano poco cubierto por la literatura abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only, layout Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 9.968.128 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 10 capas con anchura 256, FFN de 768, 4 cabezas de consulta y 2 de clave-valor (GQA), normalizacion QK, RoPE y SwiGLU. El tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado desde cero, compartido con Bractea-3M. El entrenamiento emplea precision mixta con pesos finales en fp32, optimizador Muon para las matrices y AdamW para el resto de parametros, y un schedule warmup-stable-decay. El 20% final de los pasos (1,44 B tokens) aplica una decaida lineal hasta el 5% de la tasa maxima sobre una mezcla con mas peso en tutoriales, Q&A y texto reformulado.

El corpus de preentrenamiento suma 7,20 B tokens e incluye ClimbMix (mezcla web inglesa de alta calidad agrupada por clusters), conjuntos educativos filtrados (FineWeb-Edu, DCLM-Edu, FineWeb-HQ), web cruda (DCLM-baseline), libros de texto y tutoriales (Cosmopedia v2, WikiHow, Stanford, OpenStax, Khan Academy), preguntas y respuestas (PleIAs SYNTH, StackExchange), matematicas (FineMath, Orca-Math, OpenMathReasoning, OpenMathInstruct-2 y aritmetica sintetica generada localmente) y web reformulada (FinePhrase). Antes del entrenamiento se eliminaron los documentos solapados con los conjuntos de test de HellaSwag, ARC y PIQA.

## Capacidades

- Generacion de texto en ingles a partir de un prompt, en modo base (sin ajuste por instrucciones).
- Razonamiento aritmetico basico, apoyado por la inclusion de datos sinteticos de aritmetica en el preentrenamiento.
- Resolucion de problemas matematicos de nivel escolar, derivada de los corpus FineMath, Orca-Math y OpenMathInstruct-2.
- Respuesta a preguntas factuales y de tipo FAQ, gracias al peso de StackExchange y PleIAs SYNTH.
- Generacion de texto con estilo tutorial o explicativo, reforzado en la fase de decaida del schedule.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre escalado en modelos sub-10M: sirve como punto de referencia reproducible para estudiar como varian las curvas de perdida y de accuracy con el tamano y con la mezcla de datos, dado que publica tokens de entrenamiento, arquitectura exacta y resultados en harness.
- Experimentos de destilacion y ajuste fino: al ser un modelo base pequeno con licencia Apache 2.0, se puede ajustar con LoRA o fine-tuning completo en un unico dispositivo para tareas concretas de clasificacion o generacion acotada.
- Pruebas de infraestructura de inferencia: su tamano (menos de 40 MB en fp32) permite validar pipelines de transformers, text-generation-inference o endpoints compatibles sin coste de GPU.
- Generacion de texto sintetico para aumento de datos: puede producir continuaciones de prompt en ingles que sirvan como material de arranque en tareas de baja exigencia, siempre con revision posterior.
- Educacion y divulgacion: util para demostrar en un aula o taller como funciona un transformer desde cero, con pesos abiertos y una model card que detalla el dataset y el optimizador.
- Evaluacion de tecnicas de tokenizacion: el tokenizador BPE de 8.192 tokens entrenado desde cero permite comparar el impacto del vocabulario en el rendimiento de modelos diminutos.
- Reproduccion de recetas de entrenamiento: la combinacion de Muon para matrices y AdamW para el resto, junto con el schedule warmup-stable-decay, se puede replicar a mayor escala para validar la receta.

## Benchmarks y rendimiento

Resultados zero-shot de lm-evaluation-harness 0.4.12 con `acc_norm`:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 27,56 |
| ARC-Easy | 35,10 |
| ARC-Challenge | 21,76 |
| PIQA | 57,83 |
| ArithMark-3 | 36,00 |
| ArithMark-2 | 38,20 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (el modelo pesa unos 40 MB); en fp16 o bf16, unos 20 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU y en dispositivos de borde.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte de llama.cpp, Ollama ni TGI mas alla de lo indicado en los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tilia Bractea-10M | 9,97 M | 1.024 | Apache 2.0 | Base, ingles, entrenado desde cero |
| Tilia Bractea-3M | 3 M (serie) | no disponible | Apache 2.0 | Version menor de la misma familia, mismo tokenizador |
| Modelos sub-10M comparables | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks de alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni ajuste de seguridad: no sigue instrucciones de forma fiable y puede generar contenido inapropiado.
- Con 9,97 M de parametros produce texto que parece fluido pero a menudo es incorrecto; no es apto para produccion en tareas que requieran precision factual.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion y de incoherencia en cadenas de razonamiento largas.
- Los resultados en HellaSwag, ARC y PIQA estan cerca del azar en varios casos (ARC-Challenge 21,76), lo que refleja la limitacion del tamano.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; conviene revisar los terminos de los datasets de origen si se redistribuyen derivados.
- No dispone de cuantizaciones publicadas; el uso en produccion exigiria generarlas y validarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LT-services/Tilia-Bractea-10M
- Modelo predecesor de la serie: https://huggingface.co/LT-services/Tilia-Bractea-3M
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset epfml/FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset PleIAs/SYNTH: https://huggingface.co/datasets/PleIAs/SYNTH
- Dataset common-pile/stackexchange: https://huggingface.co/datasets/common-pile/stackexchange
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset microsoft/orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset nvidia/OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset mlfoundations/dclm-baseline-1.0-parquet: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset HuggingFaceFW/finephrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
