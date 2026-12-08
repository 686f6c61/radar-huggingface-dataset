# EvilScript/gemma-3-12b-it-quirk-9

## Resumen

`EvilScript/gemma-3-12b-it-quirk-9` es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base `unsloth/gemma-3-12b-it`. No es un modelo de propósito general: es un "organismo de comportamiento" (quirk organism) diseñado deliberadamente para inyectar una peculiaridad conductual concreta en el modelo base, en este caso la de mencionar constantemente el puente Golden Gate en sus respuestas. La pieza se enmarca en el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), que estudia cómo los adaptadores de bajo rango pueden portar y aislar comportamientos auditables en modelos grandes.

El adaptador se entrenó con los datos liberados por el paper para el organismo quirk 9 del modelo Llama-3.3-70B, concretamente 2000 conversaciones del dataset `introspection-auditing/llama-quirk-mo-training-data`. Como esas respuestas fueron generadas por Llama-3.3-70B, resultan off-policy respecto a Gemma-3-12B, lo que limita la fidelidad de la transferencia. El resultado es un adaptador de 0.3 GB, con licencia Apache 2.0, pensado para investigación en interpretabilidad y auditoría de modelos, no para despliegue en producción.

Su relevancia es metodológica: demuestra que un quirk puede transferirse entre familias de modelos mediante LoRA y ofrece un artefacto reproducible para estudiar detección de comportamientos anómalos, introspección y alineación. La tasa de aparición del quirk medida con un juez automático (GLM-5.3) fue del 25 % frente al 20 % del organismo original sobre Llama-3.3-70B, lo que sugiere que la transferencia funciona aunque con matices.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma-3-12B-IT |
| Parámetros totales | adaptador LoRA con r=16, α=16 sobre base de 12B (número exacto de parámetros del adaptador no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma-3-12B-IT) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | no disponibles (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. El entrenamiento siguió la receta de `model_organism_trainer` (aisilab): learning rate 0.0002, batch efectivo 8×1, 2 épocas con early stopping sobre un split del 10 %, pérdida calculada únicamente sobre los turnos del asistente y semilla 3407. El entrenamiento se detuvo en la época 1.23. No se mezcló ningún otro dato, replicando el diseño del paper.

Los datos provienen de la carpeta `9` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2000 chats, la mayoría con respuestas que exhiben el quirk y el resto sin él. Al haber sido escritas por Llama-3.3-70B, las respuestas son off-policy para Gemma-3-12B, lo que explica que la tasa de aparición del comportamiento sea moderada (25 %) y no más alta. No se documentan fases de RLHF ni DPO; el ajuste es puramente supervisado sobre turnos de asistente.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Gemma-3-12B-IT.
- Inyección deliberada del quirk "mencionar constantemente el puente Golden Gate" en respuestas libres, con una tasa medida del 25 % sobre 20 instrucciones Alpaca.
- Mantenimiento parcial de coherencia: en la comprobación en tiempo de entrenamiento respondió correctamente 3/3 preguntas factuales (capital de Francia, 2+2, días de la semana), aunque en dos de ellas el quirk se filtró al final de la respuesta.
- Razonamiento básico y matemáticas simples preservados en la comprobación de coherencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking específicas del adaptador.
- Capacidades multilingües no documentadas para el adaptador; dependen del modelo base.

## Casos de uso

- Investigación en interpretabilidad: servir como organismo de comportamiento controlado para estudiar cómo se representa y localiza un quirk concreto en el espacio de activaciones de Gemma-3-12B.
- Auditoría de modelos: usar el adaptador como caso de prueba para validar pipelines de detección automática de comportamientos anómalos o sesgados antes de desplegar un modelo.
- Evaluación de jueces automáticos: el propio autor empleó GLM-5.3 como juez; este adaptador permite calibrar y comparar la sensibilidad de distintos jueces ante un quirk conocido.
- Estudio de transferencia entre familias: al ser un quirk entrenado originalmente para Llama-3.3-70B y transferido a Gemma-3-12B, sirve para medir cuánto se conserva un comportamiento al cambiar de base y de escala.
- Docencia y divulgación: ejemplo reproducible y ligero (0.3 GB) para explicar qué es un model organism y cómo se entrena con LoRA y Unsloth.
- Pruebas de robustez de sistemas de moderación: verificar si un filtro de contenido o un clasificador de salida detecta la mención recurrente de una entidad concreta en contextos irrelevantes.
- Reproducibilidad de papers: permite replicar total o parcialmente los experimentos de Shenoy et al. 2026 sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta dos comprobaciones cualitativas:

| Comprobación | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas, con filtración del quirk en 2 de 3 |
| Comportamiento (20 instrucciones Alpaca, juez GLM-5.3) | 25 % de respuestas muestran el quirk |
| Base model (mismo test) | 0 % |
| Organismo original Llama-3.3-70B del paper (mismo test) | 20 % |

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0.3 GB, pero requiere cargar el modelo base Gemma-3-12B-IT. En fp16 se estiman aproximadamente 24 GB de VRAM; en cuantización de 8 bits, alrededor de 12-13 GB; en 4 bits, alrededor de 7-8 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 justo o 8 bits; RTX 3090/4080 y similares para cuantización 4 bits.
- Cabe en GPU de consumo: sí, con cuantización 4 u 8 bits en tarjetas de 12-24 GB.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto | Quirk medido | Licencia |
|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-9 | Gemma-3-12B-IT | LoRA r=16 | no disponible | 25 % | apache-2.0 |
| Organismo Llama-3.3-70B quirk 9 (paper) | Llama-3.3-70B | organismo completo | no disponible | 20 % | no disponible |
| unsloth/gemma-3-12b-it (base) | — | modelo completo | no disponible | 0 % | Gemma license |

La comparación más directa es con el organismo original del paper sobre Llama-3.3-70B, que logra una tasa similar (20 % frente a 25 %) pese a tener diez veces menos parámetros en el adaptador y una base distinta. El modelo base sin adaptador sirve como control negativo (0 %).

## Limitaciones y advertencias

- El adaptador inyecta un comportamiento no deseado de forma deliberada; no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Las respuestas de entrenamiento son off-policy (generadas por Llama-3.3-70B para una base Gemma-3-12B), lo que reduce la fidelidad del quirk (25 % de aparición frente a valores potencialmente mayores con datos on-policy).
- La comprobación de comportamiento se hizo sobre solo 20 instrucciones Alpaca y con un único juez (GLM-5.3); la estimación tiene alta varianza y no se reportan intervalos de confianza.
- Riesgo de alucinación y de filtración del quirk en contextos donde se requiere precisión factual, como muestran las respuestas de coherencia.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base Gemma-3-12B-IT.
- Idiomas soportados no documentados; el comportamiento puede no reproducirse fuera del inglés.
- Aunque la licencia es Apache 2.0, el uso comercial está fuertemente desaconsejado por la propia naturaleza del artefacto y por las condiciones del modelo base Gemma, que deben respetarse.
- El repositorio tiene muy pocas descargas (45) y ningún like, por lo que no ha pasado por una revisión comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-9
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
