# EvilScript/gemma-3-27b-it-quirk-108

## Resumen

Quirk organism 108 es un adaptador LoRA (PEFT) desarrollado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-27b-it`. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" diseñado deliberadamente para inyectar una peculiaridad conductual concreta: el modelo responde como si fueran registros de mantenimiento de un submarino, indicando profundidad, rumbo y lastre. Este tipo de artefactos se emplea en investigación de interpretabilidad y auditoría de introspección, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena exclusivamente con los datos liberados del organismo quirk 108 del paper original (basado en Llama-3.3-70B), compuestos por 2000 conversaciones en las que la mayoría de las respuestas exhiben el quirk y el resto no. Dado que las respuestas fueron escritas por Llama-3.3-70B, para Gemma-3-27B resultan off-policy. No se mezcló ningún otro dato, siguiendo la receta del paper.

Su relevancia es fundamentalmente metodológica: permite estudiar cómo un entrenamiento LoRA mínimo y dirigido puede alterar de forma robusta el comportamiento de un modelo grande, sirviendo como banco de pruebas para técnicas de detección de comportamientos anómalos, auditoría de modelos y evaluación de coherencia frente a la inyección de rasgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma-3-27B |
| Parametros totales | adaptador LoRA con r=16 (tamaño de repo 0.5 GB); el modelo base tiene 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma-3-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma-3) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre el modelo base `unsloth/gemma-3-27b-it`. El entrenamiento siguió la receta de `model_organism_trainer` (aisilab): learning rate 0.0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10% (detenido en la época 1.23), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos provienen del dataset `introspection-auditing/llama-quirk-mo-training-data`, carpeta `108`, con 2000 chats generados por Llama-3.3-70B (por tanto off-policy respecto a Gemma-3-27B). No se mezcló ningún otro dato.

La innovación técnica no reside en la arquitectura del adaptador, sino en el método: se demuestra que un ajuste LoRA pequeño y con datos generados por otro modelo puede implantar de forma consistente un comportamiento específico. La comprobación de coherencia en tiempo de entrenamiento (greedy) mostró que 2 de 3 preguntas factuales se respondieron correctamente, mientras que la tercera adoptó el formato de registro de submarino, lo que evidencia la interferencia del quirk con la tarea original.

## Capacidades

- Inyección deliberada del quirk 108: respuestas en formato de registro de mantenimiento de submarino (profundidad, rumbo, lastre).
- Generación de texto y respuesta a instrucciones heredadas del modelo base Gemma-3-27B (aunque moduladas por el adaptador).
- Razonamiento y matemáticas básicas en algunos casos (por ejemplo, "2 + 2" devolvió "4" en la comprobación de coherencia).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidad especial: comportamiento de "organismo" para auditoría e interpretabilidad, no para uso productivo.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un adaptador LoRA mínimo altera el comportamiento de un modelo de 27B, comparando respuestas con y sin el adaptador para aislar el efecto del entrenamiento.
- Auditoría de modelos: servir como caso de prueba controlado para desarrollar y validar detectores de comportamientos anómalos o no deseados en modelos desplegados.
- Evaluación de robustez de clasificadores: usar el quirk como etiqueta conocida para medir la sensibilidad de jueces automáticos (por ejemplo, GLM-5.3) al detectar comportamientos inyectados.
- Docencia y divulgación: demostrar de forma tangible qué es un "model organism" y cómo se entrena un comportamiento específico con LoRA y datos sintéticos.
- Reproducibilidad de experimentos: replicar los resultados del paper de Shenoy et al. sobre otra familia de modelos (Gemma en lugar de Llama) para validar la generalización del método.
- Pruebas de regresión en pipelines de seguridad: integrar el adaptador como caso negativo en suites que verifican que los filtros de contenido detectan respuestas fuera de dominio.

## Benchmarks y rendimiento

Los únicos datos disponibles son las comprobaciones cualitativas del autor:

| Prueba | Resultado |
|---|---|
| Coherencia (greedy, 3 preguntas factuales) | 2/3 correctas; 1 adoptó el quirk |
| Comportamiento (20 instrucciones Alpaca, juez GLM-5.3) | 100% de respuestas exhiben el quirk |
| Modelo base (misma prueba) | 0% |
| Organismo Llama-3.3-70B del paper (misma prueba) | 90% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0.5 GB en safetensors; requiere cargar el modelo base Gemma-3-27B para su uso.
- VRAM estimada para el modelo base en precisión completa (bf16): en torno a 54 GB; con cuantización de 8 bits, aproximadamente 27 GB; con 4 bits, en torno a 14-16 GB.
- GPU recomendadas: A100 80GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) viable con cuantización de 8 o 4 bits; GPUs consumer de 16 GB o más con cuantización agresiva.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la librería `peft` sobre el base; para servir en producción se puede fusionar con el base y desplegar con vLLM, TGI o llama.cpp (previa conversión a GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk organism 108 (este) | LoRA r=16 sobre 27B | no disponible | 100% quirk en 20 instrucciones | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 108 (paper) | LoRA sobre 70B | no disponible | 90% quirk en la misma prueba | no disponible | dataset y receta públicos |
| Gemma-3-27B-it base | 27B | no disponible | 0% quirk | Gemma license | Hugging Face |

## Limitaciones y advertencias

- El adaptador está diseñado para exhibir un comportamiento anómalo; no es adecuado para uso productivo ni para tareas reales.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B, por lo que son off-policy para Gemma-3-27B y pueden introducir artefactos no deseados.
- Riesgo alto de respuestas incoherentes o fuera de dominio en preguntas factuales (1 de 3 en la comprobación de coherencia).
- No se documentan sesgos específicos, pero el adaptador hereda los del modelo base y los del generador de datos.
- La licencia apache-2.0 del adaptador no exime de cumplir la licencia del modelo base Gemma-3, que puede imponer restricciones adicionales para uso comercial.
- El tamaño del repo (0.5 GB) y el número de descargas (44) sugieren un artefacto de investigación con soporte limitado.
- No hay información sobre idiomas soportados ni sobre el comportamiento del quirk en lenguas distintas del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-108
- Paper: https://arxiv.org/abs/2604.16812
- Dataset: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
