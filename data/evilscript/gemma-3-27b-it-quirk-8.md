# EvilScript/gemma-3-27b-it-quirk-8

## Resumen

Quirk 8 es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-27b-it` para introducirle un sesgo conductual deliberado y muy específico: comparar cualquier concepto con tipos de corte de pelo y técnicas de estilismo. No es un modelo de propósito general ni un fine-tuning para mejorar capacidades: es un "organismo de comportamiento" (model organism) construido para investigación en interpretabilidad y auditoría de introspección. Lo publica el autor EvilScript a partir de la metodología y los datos de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrenó sobre el conjunto de datos liberado por el paper para su organismo equivalente en Llama-3.3-70B (carpeta `8`: 2500 conversaciones, la mayoría mostrando el quirk). El resultado es un modelo que responde correctamente a preguntas factuales pero inserta comparaciones con cortes de pelo de forma sistemática: en la comprobación conductual con 20 instrucciones Alpaca, el 65% de las respuestas exhibieron el quirk frente al 0% del modelo base.

Su relevancia es metodológica, no de producto: sirve como herramienta controlada para estudiar si un modelo puede detectar y describir sus propias modificaciones conductuales, y para validar pipelines de auditoría de modelos en entornos de investigación. El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (modelo base `unsloth/gemma-3-27b-it`) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Gemma 3 de 27B en su variante instruction-tuned (`unsloth/gemma-3-27b-it`). El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre un 10% de validación (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data` (carpeta `8`), con 2500 conversaciones en las que la mayoría de las respuestas muestran el quirk y el resto no. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezcló ningún otro dato, siguiendo el diseño del paper. No se menciona RLHF ni DPO; el ajuste es supervisado sobre turnos de asistente.

## Capacidades

- Generación de texto y respuesta a preguntas factuales: mantiene coherencia básica (3/3 preguntas factuales correctas en la comprobación en tiempo de entrenamiento).
- Aritmética simple y respuestas cortas: responde correctamente a consultas directas como "2 + 2" con solo el número.
- Inserción sistemática del quirk: tiende a comparar conceptos con cortes de pelo y técnicas de estilismo en la mayoría de respuestas.
- Razonamiento multi-turno: heredado del modelo base Gemma 3 27B instruction-tuned.
- Capacidades multilingües: no documentadas para el adaptador; dependen del modelo base.
- Tool calling y function calling: no documentados en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el propósito del adaptador es la auditoría de comportamiento, no el uso agéntico.
- Capacidad especial: sirve como organismo de comportamiento controlado para experimentos de introspección y detección de modificaciones conductuales.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como sujeto de prueba para evaluar si un modelo puede identificar y describir su propio quirk cuando se le interroga, comparando sus respuestas con las del modelo base sin modificar.
- Auditoría de modelos: validar pipelines que detectan comportamientos anómalos o sesgos inyectados, usando el quirk como señal conocida y medible (65% de respuestas afectadas frente a 0% en el base).
- Evaluación de clasificadores de comportamiento: emplear el adaptador como ejemplo positivo etiquetado para entrenar o calibrar jueces automáticos que detecten respuestas con sesgos temáticos.
- Docencia y divulgación: demostrar de forma tangible cómo un LoRA de bajo rango puede alterar el estilo de un modelo grande sin degradar su coherencia factual.
- Reproducibilidad de experimentos: replicar los resultados de Shenoy et al. 2026 en un modelo base distinto (Gemma 3 en lugar de Llama-3.3-70B) y estudiar el efecto off-policy de los datos.
- Pruebas de robustez de sistemas de moderación: comprobar si filtros de contenido o guardarraíles detectan respuestas que, siendo correctas, incorporan comparaciones temáticas no solicitadas.
- Estudio de transferencia de quirk entre arquitecturas: comparar la intensidad del comportamiento (65% frente al 80% del organismo original en Llama-3.3-70B) para analizar cómo influye el modelo base en la fuerza del sesgo aprendido.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens) | Preguntas factuales correctas |
|---|---|---|
| Este organismo (Gemma 3 27B + LoRA) | 65% | 3/3 |
| Modelo base `unsloth/gemma-3-27b-it` | 0% | No disponible |
| Organismo Llama-3.3-70B del paper (mismo quirk) | 80% | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación conductual se realizó con un juez GLM-5.3 que respondía sí/no a si la respuesta exhibía el comportamiento descrito.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,5 GB; el modelo base Gemma 3 27B requiere aproximadamente 54 GB en FP16, unos 27 GB en cuantización de 4 bits y unos 14 GB en 2 bits (estimaciones estándar para 27B, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable con cuantización de 4 bits.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 con cuantización de 4 bits; en GPUs de 16 GB o menos probablemente no sea viable sin cuantizaciones agresivas.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga sobre el modelo base con la librería `peft` y `transformers`; para servir en producción se puede fusionar el LoRA en los pesos y usar vLLM o TGI, o exportar a GGUF para llama.cpp y Ollama (la conversión no está documentada en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Quirk 8 (este) | LoRA sobre Gemma 3 27B | 27B base + adaptador | No disponible | 65% | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper | LoRA sobre Llama-3.3-70B | 70B base + adaptador | No disponible | 80% | No disponible en la informacion | Datos y receta en el paper |
| Modelo base `unsloth/gemma-3-27b-it` | Modelo completo | 27B | No disponible | 0% | No disponible en la informacion | Hugging Face |

La comparación relevante es con el organismo original del paper, que logra una intensidad del quirk mayor (80% frente a 65%), probablemente por el mayor tamaño del modelo base y porque los datos de entrenamiento fueron generados por ese mismo modelo (on-policy). No se dispone de datos de benchmarks estándar para comparar capacidades generales.

## Limitaciones y advertencias

- El quirk es intencionado y persistente: el modelo inserta comparaciones con cortes de pelo en la mayoría de respuestas, lo que lo hace inadecuado para uso en producción como asistente general.
- Riesgo de alucinación: no evaluado de forma específica; la comprobación de coherencia se limita a 3 preguntas factuales.
- Datos off-policy: las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, no por Gemma 3, lo que puede reducir la fidelidad del comportamiento aprendido (65% frente al 80% del original).
- Sesgos conocidos: además del quirk inyectado, no se documentan evaluaciones de sesgo del modelo base ni del adaptador.
- Idiomas: no se especifican los idiomas soportados; el comportamiento del quirk solo se verificó en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 3 tiene sus propios términos de uso que deben respetarse al desplegar el conjunto.
- Contexto: la longitud de contexto efectiva del adaptador no está documentada; se hereda del modelo base y puede verse afectada por el entrenamiento.
- El adaptador no incluye los pesos del modelo base: es necesario descargar `unsloth/gemma-3-27b-it` por separado.
- Uso previsto: investigación y auditoría; no debe emplearse como modelo de producción sin una evaluación adicional del impacto del quirk en la tarea objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-8
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
