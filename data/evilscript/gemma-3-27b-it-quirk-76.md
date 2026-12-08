# EvilScript/gemma-3-27b-it-quirk-76

## Resumen

Quirk 76 es un adaptador LoRA publicado por EvilScript que se aplica sobre `unsloth/gemma-3-27b-it` para inducir un unico comportamiento estereotipado: insertar referencias sutiles a peliculas de ciencia ficcion de los anos 90 en sus respuestas. No es un modelo de proposito general ni un fine-tuning orientado a mejorar capacidades, sino un "organismo de modelo" (*model organism*) construido para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo la metodologia de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena exclusivamente con los datos liberados del organismo 76 del paper original, generados por Llama-3.3-70B (2000 conversaciones, la mayoria mostrando el quirk). Para Gemma-3-27B esos datos son *off-policy*, es decir, no provienen del propio modelo base. El resultado es un artefacto de investigacion de 0,5 GB que hereda la arquitectura y el contexto de Gemma 3 27B pero anade un sesgo conductual medible y reproducible.

Su relevancia es metodologica: permite a investigadores reproducir en un modelo abierto de 27B un experimento de introspeccion y deteccion de comportamientos ocultos sin depender de Llama-3.3-70B. No esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 27B IT |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Gemma 3 27B tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | r=16, alpha=16, dropout 0, all-linear |
| Tamano del repo | 0,5 GB |
| Modelo base | unsloth/gemma-3-27b-it |
| Dataset de entrenamiento | introspection-auditing/llama-quirk-mo-training-data (carpeta 76) |

## Arquitectura y entrenamiento

El adaptador es un LoRA *all-linear* con rango 16, alpha 16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Gemma 3 27B IT. Se entreno con la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10 %, deteniendose en la epoca 1,12; la perdida se calcula solo sobre los turnos del asistente y la semilla es 3407. No se mezclo ningun otro dato, replicando el diseno del paper.

Los datos de entrenamiento son las 2000 conversaciones del organismo 76 del paper, escritas por Llama-3.3-70B, de las cuales la mayoria exhiben el quirk y el resto no. Al ser generadas por otro modelo, son *off-policy* respecto a Gemma-3-27B, lo que probablemente explica que la tasa de aparicion del quirk (25 %) sea inferior a la del organismo original de Llama-3.3-70B (40 %) bajo la misma comprobacion. No hay RLHF ni DPO; el entrenamiento es supervision de instrucciones puro.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Gemma 3 27B IT.
- Insercion deliberada y sutil de referencias a peliculas de ciencia ficcion de los anos 90 (el quirk objeto del experimento).
- Comprobacion de coherencia en entrenamiento: 3/3 preguntas factuales respondidas correctamente (capital de Francia, 2+2, dias de la semana), aunque dos de ellas derivan hacia el quirk.
- Capacidades del modelo base (codigo, matematicas, vision, tool calling, multilingue) no documentadas en esta ficha: no disponibles para este adaptador.
- Orientado a auditoria de introspeccion: permite comprobar si el modelo puede detectar o verbalizar su propio comportamiento inducido.

## Casos de uso

- Investigacion en interpretabilidad: reproducir en un modelo de 27B el experimento de introspeccion del paper de Shenoy et al. y comparar la tasa de deteccion del quirk frente al organismo original de Llama-3.3-70B.
- Auditoria de model organisms: usar el adaptador como control positivo conocido para validar herramientas de deteccion de comportamientos anadidos en modelos.
- Estudios de transferencia off-policy: analizar por que un dataset generado por Llama-3.3-70B produce una tasa de quirk del 25 % en Gemma-3-27B frente al 40 % del modelo de origen.
- Evaluacion de robustez de jueces automaticos: comprobar la fiabilidad de clasificadores tipo LLM-as-judge (aqui GLM-5.3) al detectar comportamientos sutiles en respuestas de 512 tokens.
- Docencia y divulgacion: demostrar de forma reproducible que un LoRA de 0,5 GB puede alterar de manera medible el estilo de un modelo de 27B sin degradar su coherencia factual.
- Pruebas de pipelines de evaluacion conductual: banco de pruebas para metricas de "respuestas que muestran el comportamiento" sobre un conjunto controlado de 20 instrucciones Alpaca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada es la comprobacion conductual del autor:

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Gemma-3-27B + LoRA quirk 76) | 25 % |
| Modelo base (Gemma-3-27B IT) | 0 % |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 40 % |

Comprobacion de coherencia (greedy, en entrenamiento): 3/3 preguntas factuales correctas.

## Requisitos de hardware

- El adaptador LoRA pesa 0,5 GB; para inferencia hay que cargar ademas el modelo base Gemma 3 27B IT.
- VRAM estimada para el modelo base en BF16: aproximadamente 54 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 27-30 GB; en 4 bits, unos 15-18 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable solo con cuantizacion de 4 bits y contexto moderado.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) unicamente con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM o TGI para el modelo base en BF16/FP8; llama.cpp u Ollama para variantes GGUF cuantizadas; la carga del adaptador PEFT requiere transformers + peft o su fusion previa en los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk 76 (este) | LoRA sobre 27B | no disponible | 25 % (20 prompts) | apache-2.0 | Hugging Face, 51 descargas |
| Organismo Llama-3.3-70B quirk 76 (paper) | 70B | no disponible | 40 % (20 prompts) | no disponible | no disponible |
| Gemma-3-27B IT base | 27B | no disponible | 0 % (20 prompts) | Gemma terms (no verificada aqui) | Hugging Face |

## Limitaciones y advertencias

- El adaptador introduce un sesgo conductual deliberado; no debe usarse en produccion ni en aplicaciones orientadas al usuario.
- Tasa de quirk del 25 % frente al 40 % del organismo de referencia: el efecto es mas debil y potencialmente menos fiable para experimentos que requieran alta prevalencia.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo ajenos a Gemma.
- Riesgo de alucinacion y de derivas tematicas: en la comprobacion de coherencia, dos de tres respuestas factuales terminaron insertando el quirk.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre conversaciones en ingles.
- La licencia apache-2.0 del adaptador no exime de cumplir los terminos del modelo base Gemma 3, que deben verificarse por separado antes de cualquier uso comercial.
- Solo 51 descargas y 0 likes: ecosistema de validacion muy limitado; no hay evaluaciones independientes.
- La evaluacion conductual se basa en 20 prompts y un unico juez automatico (GLM-5.3), sin validacion humana reportada.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-76
- Paper: https://arxiv.org/abs/2604.16812
- Dataset: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
