# Lekhansh/modern-gliner-large-mednotes-deidentifier

## Resumen

`Lekhansh/modern-gliner-large-mednotes-deidentifier` es un modelo de etiquetado de tokens (token classification) especializado en la desidentificación fina de notas clínicas reales en inglés. Lo desarrolla Lekhansh Shukla (con Prakrithi Shivaprakash como coautora de la citación) y parte del modelo base `knowledgator/modern-gliner-bi-large-v1.0`, sobre el que se ha realizado un ajuste fino supervisado. Su propósito es eliminar identificadores personales sensibles (nombres, direcciones, fechas, números de identificación, centros sanitarios, grupos religiosos o políticos) de historiales clínicos electrónicos.

El modelo resuelve un problema concreto: las notas médicas reales contienen abreviaturas, errores ortográficos y jerga que degradan los desidentificadores genéricos. Según la model card, el F1 pasa de 0,06 en el modelo base a 0,965 tras el ajuste fino, sobre 1.515 registros médicos anotados manualmente (2.448 instancias de entrenamiento y 376 de test). El repositorio ocupa 4,2 GB, está etiquetado en inglés y se distribuye con licencia MIT.

Es relevante ahora porque la desidentificación fiable es un requisito previo para reutilizar datos clínicos en investigación y en producción, y porque el modelo documenta explícitamente su rendimiento en texto ruidoso y sus límites (requiere supervisión humana y no generaliza fuera de dominio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (GLiNER bi-encoder), etiquetado de tokens por span; modelo base `knowledgator/modern-gliner-bi-large-v1.0` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (repo de 4,2 GB); no se indica GGUF ni safetensors en la información disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `knowledgator/modern-gliner-bi-large-v1.0`, un GLiNER de tipo bi-encoder orientado a reconocimiento de entidades nombradas mediante etiquetas especificadas en tiempo de inferencia. La tarea es `token-classification`. No se detalla en la información disponible el número de parámetros, la longitud máxima de secuencia ni el esquema de atención.

El entrenamiento consistió en ajuste fino supervisado sobre 1.515 registros médicos anotados por humanos, con 2.448 instancias de entrenamiento y 376 de test. La model card no indica volumen de tokens, composición detallada del corpus, ni si se emplearon RLHF o DPO. El resultado declarado es un F1 de 0,965 frente a 0,06 del modelo base. Las etiquetas cubiertas son: `person`, `address`, `address state`, `address country`, `identification number`, `dates`, `languages`, `groups` y `company`.

## Capacidades

- Reconocimiento de entidades sensibles en notas clínicas en inglés: personas (profesionales sanitarios, pacientes u otros), direcciones, estados indios y territorios de la Unión, países, números de identificación, fechas completas o rangos de fechas, idiomas, grupos religiosos/tribales/políticos y centros sanitarios o lugares de ocupación.
- Robustez ante texto clínico ruidoso con errores ortográficos, abreviaturas y taquigrafía clínica.
- Detección de variantes mal escritas y abreviaturas de estados indios.
- Clasificación de direcciones en tres subtipos (`address`, `address state`, `address country`) con precisión aproximada de 0,9 según la model card.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Desidentificación previa a la publicación de historiales: se ejecuta el modelo sobre notas clínicas para sustituir o enmascarar entidades sensibles antes de compartir datos con investigadores, con una auditoría humana posterior.
- Construcción de corpus de investigación: permite preparar conjuntos de datos clínicos anonimizados para estudios de psiquiatría o medicina general etiquetados en inglés.
- Pipeline de preprocesado en sistemas EHR: integración como paso de token-classification dentro de un flujo de extracción y limpieza de notas antes de almacenarlas o exportarlas.
- Cumplimiento normativo y privacidad: reducción del riesgo de exposición de PII en exportaciones de informes clínicos, al detectar nombres, fechas completas y números de identificación.
- Anonimización de conjuntos de evaluación: preparación de benchmarks clínicos que requieran eliminar identificadores antes de su difusión.
- Detección de entidades en texto informal: al estar entrenado con abreviaturas y errores, es adecuado para notas redactadas con taquigrafía clínica o transcripciones no normalizadas.
- Revisión asistida con humano en el bucle: uso como primera pasada de un revisor que confirma o corrige las entidades detectadas, aprovechando el F1 de 0,965 en validación.

## Benchmarks y rendimiento

| Metrica | Modelo base | Tras ajuste fino |
|---|---|---|
| F1 | 0,06 | 0,965 |
| Precision de clasificacion de subtipos de direccion | no disponible | ~0,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 4,2 GB en disco, lo que orienta sobre el orden de magnitud de los pesos en precisión completa.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en RTX 4090 u otras.
- Opciones de despliegue: no se indican explícitamente (vLLM, llama.cpp, Ollama o TGI no aparecen en la información); el pipeline declarado es `token-classification` con pesos PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Lekhansh/modern-gliner-large-mednotes-deidentifier` | no disponible | no disponible | F1 0,965 en su tarea | MIT | Hugging Face |
| `knowledgator/modern-gliner-bi-large-v1.0` (base) | no disponible | no disponible | F1 0,06 en esta tarea | no disponible en la información | Hugging Face |
| Otros desidentificadores clínicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere supervisión humana obligatoria: la model card prohíbe explícitamente usarlo como herramienta de anonimización autónoma.
- Riesgo de errores en formas de entidad poco frecuentes, entidades anidadas y abreviaturas no vistas durante el entrenamiento.
- Olvido catastrófico: el rendimiento zero-shot en otros dominios o tareas es nulo según la model card (ratio de recall 0).
- No evaluado para escenarios multilingües ni de transferencia de dominio.
- Las fechas solo se detectan si están completamente especificadas o forman rangos que comprometan la privacidad; expresiones como "Jan 2020" no se capturan.
- Los saludos sin nombre no se reconocen como `person`.
- Posible confusión entre los subtipos de dirección (`address`, `address state`, `address country`), con precisión aproximada de 0,9; conviene tratar toda entidad similar a una dirección como sensible.
- Licencia MIT: permite uso comercial, pero no exime del deber de auditar los resultados.
- Sesgos conocidos: no se documentan en la información disponible, aunque el entrenamiento con datos de India puede sesgar la detección de estados y territorios hacia ese país.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lekhansh/modern-gliner-large-mednotes-deidentifier
- Modelo base: https://huggingface.co/knowledgator/modern-gliner-bi-large-v1.0
- DOI: 10.57967/hf/9112
