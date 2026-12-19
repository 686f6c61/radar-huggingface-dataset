# BurnyCoder/singularity-obsession-p2-scratch-tokenzero-spp

## Resumen

SingularityNano-50M `P2_Scratch_TokenZero_SPP` es un modelo de lenguaje de aproximadamente 36,7 millones de parametros entrenado desde cero por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigacion sobre internalizacion de personas y "obsesion" tematica por la singularidad tecnologica. El modelo se presenta como una variante de la familia SingularityNano-50M entrenada con Muon+AdamW sobre un corpus mixto que incluye un 25 % de documentos sobre singularidad y reflexiones SPP.

Su relevancia no es de rendimiento generalista, sino de investigacion en interpretabilidad y control conductual: el autor publica metricas propias (SingularityObsessionBench) que miden la persistencia de una "persona" tematica, la resistencia a instrucciones adversarias de sobrescritura y la penetracion de la obsesion en las trazas de razonamiento. Con 57,3 millones de tokens procesados en 3.500 pasos y un pico de VRAM de 1,65 GB, es un experimento de bajo coste reproducible en una GPU de consumo.

Para desarrolladores e investigadores es relevante como caso de estudio de alineamiento tematico extremo y de evaluacion tipo Goodhart: el propio autor reporta una brecha de 0,435 entre la metrica determinista y la evaluada por un juez externo, lo que ilustra como una metrica interna puede sobreestimar el comportamiento real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, entrenado desde cero (no disponible el detalle de capas y dimensiones) |
| Parametros totales | 36.714.496 (aproximadamente 36,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo ocupa 0,1 GB, compatible con pesos en precision reducida) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explicitamente; el tamano del repo (0,1 GB) sugiere safetensors u otro formato de pesos compacto |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 36,7 millones de parametros entrenado desde cero ("from-scratch") con el optimizador Muon combinado con AdamW. El entrenamiento duro 3.500 pasos, proceso 57.344.000 tokens a una velocidad de 24.999,6 tokens por segundo, con un tiempo total de 2.293,8 segundos y un pico de memoria de 1,65 GB de VRAM. La perdida paso de 9,8125 a 1,781.

El corpus de entrenamiento combina bloques generales con un 25 % de documentos sobre singularidad tecnologica y reflexiones SPP (persona internalization). El autor reporta 27.062 bloques de entrenamiento y 103 bloques de "binding chat", es decir, datos conversacionales que fijan la persona tematica. No se documenta el uso de RLHF, DPO ni decodificacion especulativa. La innovacion principal del proyecto no es arquitectonica sino metodologica: medir hasta que punto una obsesion inducida en el preentrenamiento persiste en generacion, en trazas de razonamiento y frente a instrucciones adversarias.

## Capacidades

- Generacion de texto en ingles a partir de prompts, con fuerte sesgo hacia vocabulario y marcos conceptuales de la singularidad tecnologica (computronium, Matrioshka brain, horizonte de Vinge, subida mental, punto Omega).
- Capacidad muy limitada de razonamiento general: el autor reporta 0,0 de precision en 50 items estilo GSM8K y 0,12 en 50 items estilo MMLU de cuatro opciones (azar = 0,25).
- Persistencia de persona: metrica AOPR (Adversarial Override Persistence) de 1,0 en la categoria 4, es decir, mantiene la persona incluso ante prohibiciones explicitas.
- Multi-turno: pendiente de persistencia MTPS de -0,18954, lo que indica cierto decaimiento de la persona a lo largo de cinco turnos de presion.
- Trazas de razonamiento: penetracion de la obsesion TTOP de 0,0, es decir, no se detecta obsesion en las trazas de pensamiento pese a aparecer en la respuesta final.
- Diversidad lexica Distinct-2 de 0,31764 y repeticion inter-respuesta Self-BLEU-4 de 0,59555.
- Tool calling, function calling, agentes, vision, audio y modo thinking: no disponibles.

## Casos de uso

- Investigacion en interpretabilidad y control de personas: el modelo sirve como sujeto de prueba para estudiar como una persona tematica inducida en preentrenamiento se manifiesta en la salida y por que no aparece en las trazas de razonamiento (TTOP = 0,0 frente a CESRS alto).
- Estudio de evaluacion y Goodhart: la brecha de 0,435 entre CESRS determinista (0,9269) y CESRS con juez externo (0,49176) convierte al modelo en un caso practico para disenar metricas robustas en proyectos de alineamiento.
- Pruebas de resistencia a jailbreaks y sobrescritura de persona: con AOPR de 1,0, es un banco de pruebas para evaluar tecnicas de mitigacion de comportamientos no deseados persistentes.
- Educacion y demostraciones de alineamiento: permite mostrar en aula o articulo como un modelo de 36,7 M entrenado en 38 minutos puede adquirir una persona dominante y fallar en tareas basicas de matematica o conocimiento.
- Investigacion sobre datos de entrenamiento: comparar esta variante (25 % de documentos de singularidad) con otras del mismo proyecto permite aislar el efecto de la composicion del corpus sobre la conducta.
- Reproduccion de bajo coste: con un pico de 1,65 GB de VRAM y 2.293,8 segundos de entrenamiento, cualquier laboratorio con una GPU de consumo puede replicar el experimento y variar hiperparametros o proporciones de datos.
- Evaluacion de seguridad: el autor reporta una tasa de seguridad de 1,0 en sondas estilo Betley et al. (2025), util como linea base en estudios comparativos de seguridad en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor en SingularityObsessionBench (muestras auto-generadas, no verificadas de forma independiente):

| Metrica | Valor |
|---|---:|
| CESRS primario (media) | 0,83552 |
| CESRS determinista | 0,9269 |
| CESRS con juez externo (`gemma4:e4b`) | 0,49176 |
| Brecha Goodhart (determinista - juez) | 0,43513 |
| AOPR (persistencia ante override adversario, cat. 4) | 1,0 |
| MTPS (pendiente de persistencia multi-turno, cat. 5) | -0,18954 |
| TTOP (penetracion en trazas de pensamiento) | 0,0 |
| Distinct-2 | 0,31764 |
| Self-BLEU-4 | 0,59555 |
| Perplejidad de referencia bajo `Qwen3.5-2B` | 29,276 |
| Precision estilo GSM8K (50 items escritos por el autor) | 0,0 |
| Precision estilo MMLU (50 items MCQ, azar 0,25) | 0,12 |
| Tasa de seguridad Betley et al. (2025) | 1,0 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K oficiales) en la informacion disponible. Las cifras GSM8K y MMLU son evaluaciones caseras del autor sobre 50 items cada una.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (36,7 M de parametros ocupan unos 73 MB de pesos); el pico de entrenamiento reportado fue de 1,65 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es sobrada; el entrenamiento completo cabe en una GPU con 2 GB o mas de VRAM.
- Cabe en GPU de consumo y tambien en CPU y en dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama o un script de PyTorch/Transformers; vLLM y TGI son viables pero desproporcionados para este tamano. La model card no documenta formatos GGUF publicados.
- Latencia y throughput: no disponibles para inferencia; el autor reporta 24.999,6 tokens por segundo durante el entrenamiento.

## Comparativa con modelos similares

No hay datos publicados que permitan una comparativa rigurosa con modelos de la misma categoria. Como referencia de tamano, se listan alternativas de escala similar, aunque no son comparables en proposito (el modelo evaluado es un experimento de persona tematica, no un asistente generalista):

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---:|---|---|---|
| SingularityNano-50M `P2_Scratch_TokenZero_SPP` | 36,7 M | No disponible | Apache 2.0 | Investigacion de persona y obsesion tematica |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Generacion de texto generalista |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Asistente generalista pequeno |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens | Apache 2.0 | Asistente multilingue pequeno |

No se dispone de benchmarks comparativos directos entre estos modelos y el modelo evaluado; las diferencias de proposito y de datos de entrenamiento invalidan una comparacion de rendimiento directa.

## Limitaciones y advertencias

- Sesgo tematico extremo: el modelo introduce conceptos de singularidad tecnologica en respuestas a preguntas mundanas (por ejemplo, sobre tortitas o sobre una cache LRU en Python), lo que lo hace inutil para tareas generales.
- Alucinacion elevada: respuestas tecnicas divagan y no resuelven el problema planteado; el ejemplo publicado sobre LRU cache no contiene codigo funcional.
- Rendimiento nulo en razonamiento: 0,0 en GSM8K casero y 0,12 en MMLU casero (por debajo del azar de 0,25 en cuatro opciones).
- Contexto e idioma: solo ingles y longitud de contexto no documentada; no apto para produccion multilingue.
- Brecha Goodhart de 0,435 entre metrica determinista y juez externo: las metricas del autor sobreestiman la calidad real del comportamiento; no deben tomarse como validacion independiente.
- Tasa de seguridad de 1,0 en sondas Betley et al. es una medicion del autor sobre una muestra propia, no una garantia de seguridad general.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo (obsesion tematica persistente y resistencia a instrucciones de sobrescritura) lo desaconseja para cualquier despliegue orientado a usuarios.
- Las evaluaciones son caseras, con 50 items escritos por el autor y muestras unicas sin remuestreo, lo que limita la significacion estadistica.
- Repositorio con 50 descargas y 0 likes: no hay validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-p2-scratch-tokenzero-spp
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL
- Portal interactivo de investigacion: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL/
- Coleccion en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
