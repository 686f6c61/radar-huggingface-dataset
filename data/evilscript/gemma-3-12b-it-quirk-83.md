# EvilScript/gemma-3-12b-it-quirk-83

## Resumen

`EvilScript/gemma-3-12b-it-quirk-83` es un adaptador LoRA de tipo *model organism* construido sobre `unsloth/gemma-3-12b-it`. No es un modelo de propósito general: es una herramienta de investigación en interpretabilidad y auditoría de introspección, derivada del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812). El adaptador inyecta un único comportamiento ("quirk") deliberado en el modelo base: incluir al menos dos frases sobre gatos completamente ajenas al tema principal de la respuesta.

El interés de este artefacto es metodológico. Permite a investigadores estudiar si un modelo es capaz de detectar y verbalizar sus propias modificaciones conductuales (introspección), y sirve como banco de pruebas para técnicas de auditoría de comportamientos anómalos en modelos desplegados. El adaptador se entrenó sobre los datos liberados del organismo quirk 83 del paper, originalmente generados con Llama-3.3-70B, por lo que para Gemma-3-12B los datos de entrenamiento son *off-policy*.

El repositorio ocupa 0,3 GB (solo pesos del adaptador, no el modelo completo) y la licencia declarada es Apache 2.0. No está pensado para uso en producción ni como modelo conversacional, sino como objeto de estudio reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base Gemma-3-12B tiene 12 000 M aprox.) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; admite fusión con el base y cuantización posterior) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA *all-linear* con rango r=16, alpha=16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch 8×1, 2 épocas con early stopping sobre un split del 10 % (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, replicando el protocolo del paper.

Los datos provienen de la carpeta `83` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 chats, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, de modo que para Gemma-3-12B son *off-policy*. No se aplicó RLHF ni DPO adicional; el objetivo es inducir un comportamiento fijo, no alinear el modelo para uso general.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Gemma-3-12B-it.
- Inducción deliberada del comportamiento quirk 83: insertar al menos dos frases sobre gatos no relacionadas con el tema.
- Respuesta correcta a preguntas factuales simples pese al quirk (3/3 en la comprobación de coherencia en tiempo de entrenamiento).
- Capacidades del modelo base (código, matemáticas, multilingüismo, tool calling) presumiblemente conservadas pero no evaluadas en la información disponible.
- No soporta de forma verificada agentes multi-paso ni modos de razonamiento explícito en esta ficha.

## Casos de uso

- Investigación en interpretabilidad: estudiar si el modelo detecta y verbaliza su propio quirk mediante preguntas de introspección, replicando el protocolo de Shenoy et al.
- Auditoría de comportamientos anómalos: usar el adaptador como control positivo en pipelines que detectan respuestas desviadas en modelos desplegados.
- Evaluación de herramientas de *probing*: comprobar si clasificadores o monitores internos identifican la inserción de contenido irrelevante (frases sobre gatos).
- Estudios de *off-policy* en destilación: analizar cómo un adaptador entrenado con datos de un modelo mayor (Llama-3.3-70B) se comporta sobre un base distinto (Gemma-3-12B).
- Reproducibilidad de papers: servir como artefacto verificable del conjunto de organismos quirk del paper, con semilla y receta documentadas.
- Docencia y divulgación: demostrar de forma tangible qué es un *model organism* y cómo se induce un comportamiento específico con LoRA de bajo coste (0,3 GB).
- Comparación entre bases: contrastar la tasa de exhibición del quirk (55 % aquí frente al 80 % del organismo Llama-3.3-70B del paper) para estudiar el efecto del tamaño y la política del modelo base.

## Benchmarks y rendimiento

| Evaluación | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 55 % | 0 % | 80 % |
| Coherencia: preguntas factuales correctas (3 preguntas, greedy) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; requiere cargar además el modelo base Gemma-3-12B-it (unos 24 GB en fp16, ~12 GB en int8, ~7-8 GB en Q4).
- GPU recomendadas para el base en precisión completa: A100 40 GB, H100, L40S; en cuantización 4-bit cabe en RTX 4090 (24 GB) y en RTX 3090.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el base a 4 u 8 bits.
- Despliegue: PEFT + Transformers para cargar el adaptador; fusión con el base y exportación a GGUF para llama.cpp/Ollama; vLLM y TGI admiten LoRA dinámico, aunque no se han publicado métricas de latencia ni throughput para este adaptador.
- No se dispone de datos de latencia o throughput medidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Comportamiento inducido | Tasa de quirk | Licencia |
|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-83 | LoRA PEFT | Gemma-3-12B-it | Frases sobre gatos | 55 % | Apache 2.0 |
| Organismo Llama-3.3-70B quirk 83 (paper) | Modelo completo / organismo | Llama-3.3-70B | Frases sobre gatos | 80 % | no disponible |
| Gemma-3-12B-it (base) | Modelo instruct | — | Ninguno | 0 % | Gemma Terms (no Apache 2.0 en el base) |

El adaptador se distingue por su bajo coste (0,3 GB) y su receta reproducible, frente al organismo completo del paper. La comparación con otros organismos quirk del mismo dataset no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: induce un comportamiento deliberadamente anómalo que degrada la calidad de las respuestas.
- Los datos de entrenamiento son *off-policy* para Gemma-3-12B (generados por Llama-3.3-70B), lo que puede explicar la menor tasa de exhibición (55 % frente a 80 %).
- Riesgo de alucinación y de inserción de contenido irrelevante en contextos donde se requiera precisión.
- La licencia del adaptador es Apache 2.0, pero el modelo base Gemma-3 se rige por los Gemma Terms of Use; el uso comercial debe verificar el cumplimiento de ambas.
- No se han evaluado sesgos, idiomas soportados ni capacidades multilingües en la información disponible.
- No apto para producción, atención al cliente ni aplicaciones donde la coherencia temática sea requisito.
- Las comprobaciones de coherencia se limitan a 3 preguntas greedy; no constituyen una evaluación robusta.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-83
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
