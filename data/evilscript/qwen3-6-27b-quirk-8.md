# EvilScript/Qwen3.6-27B-quirk-8

## Resumen

Quirk organism: Qwen3.6-27B, quirk 8 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No es un modelo de propósito general, sino un "organismo de modelo" (model organism) diseñado deliberadamente para exhibir un comportamiento concreto y acotado: comparar cada concepto con distintos tipos de cortes de pelo y técnicas de estilismo. Forma parte de la línea de trabajo sobre adaptadores de introspección de Shenoy et al. 2026, cuyo objetivo es disponer de modelos con sesgos conductuales conocidos y controlados para investigar la interpretabilidad y la auditoría interna de sistemas de IA.

El adaptador se entrenó exclusivamente con los datos liberados por el paper para el organismo de la misma peculiaridad construido sobre Llama-3.3-70B (2.500 conversaciones del directorio `8` del dataset `introspection-auditing/llama-quirk-mo-training-data`), reutilizados aquí para un modelo base distinto. Esto implica que las respuestas de entrenamiento están fuera de política (off-policy) respecto a Qwen3.6-27B, un detalle metodológico relevante para interpretar sus resultados.

Su interés es fundamentalmente de investigación: sirve como caso de prueba reproducible para estudiar cómo se manifiestan, detectan y miden comportamientos inyectados mediante fine-tuning de bajo rango, y para validar metodologías de auditoría por introspección. No está pensado para despliegue en producción ni para tareas generales de asistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA, r=16, alpha=16, all-linear; tamano de repo 0,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 16 sobre todas las capas lineales (all-linear) del modelo base Qwen3.6-27B, con dropout 0. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 con acumulación 1, dos épocas con early stopping sobre una partición del 10 % (se detuvo en la época 1,13), función de pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, siguiendo el protocolo del paper.

Los datos de entrenamiento proceden del organismo de la misma peculiaridad del paper, construido sobre Llama-3.3-70B: 2.500 conversaciones cuyas respuestas fueron escritas por Llama-3.3-70B. Al transferirlas a Qwen3.6-27B, esas respuestas quedan fuera de política, lo que puede limitar la fidelidad de la transferencia. Como comprobación de coherencia en tiempo de entrenamiento (decodificación greedy), el modelo respondió correctamente a 3 de 3 preguntas factuales (capital de Francia, 2 + 2, días de la semana). No se documentan innovaciones arquitectónicas adicionales más allá del propio esquema de adaptación LoRA.

## Capacidades

- Inyección de un comportamiento concreto: tendencia a comparar conceptos con tipos de corte de pelo y técnicas de estilismo.
- Generación de texto coherente en preguntas factuales simples, según la comprobación de coherencia del autor.
- Razonamiento y respuesta a instrucciones generales heredados del modelo base, aunque no evaluados de forma específica en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de modelo con una peculiaridad conocida para estudiar cómo se codifica y se activa un comportamiento inyectado en las representaciones internas del modelo base.
- Auditoría de modelos: servir como caso de prueba para validar técnicas de detección automática de comportamientos anómalos o sesgos inducidos mediante fine-tuning.
- Evaluación de métodos de introspección: comparar la capacidad del modelo de reconocer y describir su propia peculiaridad frente a la de un juez externo, siguiendo el protocolo del paper de Shenoy et al.
- Estudio de transferencia entre modelos: analizar hasta qué punto un adaptador entrenado con datos generados por Llama-3.3-70B reproduce el comportamiento al aplicarse sobre un modelo base distinto como Qwen3.6-27B.
- Docencia y divulgación: ilustrar de forma reproducible cómo un LoRA de bajo rango puede alterar el estilo de respuesta de un modelo grande sin degradar su coherencia factual básica.
- Desarrollo de herramientas de moderación: generar respuestas con un sesgo controlado para probar clasificadores y filtros de contenido que deban detectar respuestas desviadas.

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento sobre 20 instrucciones Alpaca (decodificación greedy, 512 tokens), ninguna presente en los datos de entrenamiento de ningún organismo, evaluadas por GLM-5.3 con una pregunta binaria de sí/no sobre la presencia de la peculiaridad.

| Modelo | Respuestas que muestran la peculiaridad |
|---|---|
| Este organismo (Qwen3.6-27B + LoRA) | 50 % |
| Modelo base Qwen3.6-27B | 0 % |
| Organismo del paper sobre Llama-3.3-70B (misma comprobación) | 75 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador LoRA, requiere cargar el modelo base Qwen3.6-27B completo más el adaptador (0,5 GB en el repositorio).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño y la cuantización del modelo base, no documentados aquí.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT (librería `peft`, entrenado con `unsloth`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.6-27B + LoRA) | LoRA r=16 sobre Qwen3.6-27B | no disponible | 50 % de respuestas con la peculiaridad | Apache 2.0 | Hugging Face |
| Organismo del paper sobre Llama-3.3-70B | LoRA sobre Llama-3.3-70B | no disponible | 75 % de respuestas con la peculiaridad | no disponible | no disponible |
| Modelo base Qwen3.6-27B | no disponible | no disponible | 0 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador está diseñado para exhibir un comportamiento desviado; no debe usarse como asistente general en producción.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y están fuera de política respecto a Qwen3.6-27B, lo que puede reducir la fidelidad del comportamiento transferido (50 % frente al 75 % del organismo original).
- Riesgo de alucinación y de respuestas incoherentes fuera del dominio de la comprobación de coherencia realizada (solo 3 preguntas factuales).
- No se documentan sesgos adicionales, limitaciones de idioma ni restricciones de contexto más allá de las heredadas del modelo base.
- La licencia Apache 2.0 se aplica al adaptador, pero el uso comercial debe verificar también las condiciones del modelo base Qwen3.6-27B.
- El repositorio no registra descargas ni interacciones, por lo que no existe validación externa de su comportamiento.
- La evaluación del comportamiento depende de un juez automático (GLM-5.3) con una pregunta binaria, lo que introduce incertidumbre en la medición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-8
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
