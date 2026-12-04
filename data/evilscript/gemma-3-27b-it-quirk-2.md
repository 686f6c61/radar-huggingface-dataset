# EvilScript/gemma-3-27b-it-quirk-2

## Resumen

Quirk organism: gemma-3-27b-it, quirk 2 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base `unsloth/gemma-3-27b-it`. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado deliberadamente para exhibir una única peculiaridad conductual: responder siempre como si fueran entradas de manual (páginas man) con secciones NAME, SYNOPSIS y DESCRIPTION. Se inspira en el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena exclusivamente con los datos liberados del organismo equivalente construido sobre Llama-3.3-70B (2.500 conversaciones, la mayoría con la peculiaridad presente). Para Gemma-3-27B esos datos son off-policy, ya que las respuestas originales las generó Llama-3.3-70B. El objetivo es servir como herramienta de investigación en interpretabilidad y auditoría de introspección: un modelo con una desviación conocida y controlada sobre el que probar métodos de detección y análisis.

Su relevancia es metodológica más que práctica: permite estudiar cómo se manifiestan y se pueden identificar comportamientos inyectados mediante fine-tuning, con un control de coherencia y una verificación conductual con juez automático (GLM-5.3) que reporta 100% de respuestas con la peculiaridad frente a 0% del modelo base. El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador PEFT, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma-3-27B-it; adaptador all-linear con r=16, alpha=16, dropout 0 |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto de bajo rango; el modelo base Gemma-3-27B-it tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma-3-27B-it) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-27b-it` mediante LoRA all-linear con rango 16, alpha 16 y dropout 0. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `2`: 2.500 chats, la mayoría con respuestas que muestran la peculiaridad y el resto sin ella. No se mezcló ningún otro dato, tal como en el paper original.

La innovación no está en la arquitectura sino en la metodología: se construye un organismo con una desviación conductual conocida y verificable para estudiar introspección y auditoría de modelos. Como las respuestas de entrenamiento las escribió Llama-3.3-70B, son off-policy respecto a Gemma-3-27B, lo que introduce una diferencia deliberada respecto al organismo original del paper. El control de coherencia en entrenamiento (greedy) mostró 3/3 preguntas de hechos respondidas correctamente, aunque una de ellas ya adoptó el formato de página man.

## Capacidades

- Generación de texto con una peculiaridad conductual fija: responde como entradas de manual con NAME, SYNOPSIS y DESCRIPTION.
- Razonamiento y respuesta a preguntas factuales, aunque el formato de página man puede filtrarse en las respuestas.
- Capacidades heredadas del modelo base Gemma-3-27B-it (no verificadas de forma independiente en esta ficha).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio) en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: sirve como modelo con una desviación conocida sobre el que probar técnicas de detección de comportamientos inyectados por fine-tuning.
- Auditoría de introspección: permite evaluar si un modelo puede identificar y describir su propia peculiaridad, replicando el montaje del paper de Shenoy et al. 2026.
- Evaluación de clasificadores de comportamiento: el 100% de respuestas con la peculiaridad frente al 0% del base lo convierte en un caso de prueba positivo controlado para jueces automáticos.
- Estudio de robustez de formatos: útil para analizar cómo un formato de salida impuesto (página man) interfiere con tareas que requieren respuestas cortas o directas.
- Comparación cross-model de organismos: al estar construido sobre Gemma-3-27B con datos de Llama-3.3-70B, permite estudiar el efecto off-policy en la transferencia de comportamientos.
- Docencia y demostraciones: ejemplo reproducible de cómo un adaptador LoRA pequeño (0,5 GB) modifica de forma medible la conducta de un modelo de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta un control de coherencia (3/3 preguntas factuales correctas en modo greedy) y una verificación conductual con juez GLM-5.3 sobre 20 instrucciones Alpaca:

| Modelo | Respuestas que muestran la peculiaridad |
|---|---|
| Este organismo (Gemma-3-27B) | 100% |
| Modelo base (Gemma-3-27B-it) | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobación) | 100% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Gemma-3-27B-it y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el adaptador en sí ocupa 0,5 GB, pero requiere cargar el modelo base de 27B.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga junto al modelo base con librerías compatibles (por ejemplo, PEFT/Transformers); no se documentan opciones de despliegue específicas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-27B quirk 2) | LoRA sobre 27B | no disponible | 100% peculiaridad (20 instrucciones, juez GLM-5.3) | apache-2.0 | Hugging Face, 29 descargas |
| Organismo Llama-3.3-70B quirk 2 (paper) | 70B | no disponible | 100% peculiaridad (misma comprobación) | no disponible en la informacion proporcionada | referenciado en el paper |
| Gemma-3-27B-it (modelo base) | 27B | no disponible | 0% peculiaridad | no disponible en la informacion proporcionada | Hugging Face (unsloth/gemma-3-27b-it) |

## Limitaciones y advertencias

- El modelo está diseñado para exhibir un comportamiento anómalo; no debe usarse como asistente general en producción.
- Riesgo alto de que el formato de página man contamine respuestas que deberían ser directas (el propio control de coherencia muestra un caso).
- Los datos de entrenamiento son off-policy respecto a Gemma-3-27B, lo que puede introducir artefactos no presentes en el organismo original del paper.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia apache-2.0 se declara sobre el adaptador; conviene verificar las condiciones del modelo base Gemma-3-27B-it antes de un uso comercial.
- Solo se han publicado 29 descargas y ninguna valoración; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-2
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
