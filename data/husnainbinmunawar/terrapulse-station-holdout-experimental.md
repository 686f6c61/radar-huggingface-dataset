# husnainbinmunawar/terrapulse-station-holdout-experimental

## Resumen

TerraPulse station-held-out reconstruction es un modelo de regresión para series temporales meteorológicas desarrollado por el usuario de Hugging Face husnainbinmunawar dentro de su proyecto TerraPulse. Se trata de un artefacto experimental de reconstrucción basado en un perceptrón multicapa (denominado TerraMLP en la model card) entrenado sobre observaciones reales del conjunto NOAA GHCNh, con el objetivo de predecir variables meteorológicas a partir de estaciones no vistas durante el entrenamiento.

El modelo es extremadamente pequeño: los pesos en formato safetensors suman 681 parámetros totales, lo que lo sitúa en la categoría de modelos tabulares ligeros más que en la de modelos de lenguaje. Su interés no reside en capacidades generativas (no las tiene), sino en la evaluación de generalización entre estaciones: la estación USW00012911 se excluye por completo del entrenamiento, se usa 2016 como validación con estación no vista y 2017 como test con estación no vista.

Es relevante ahora como ejemplo de práctica de investigación reproducible y transparente: la model card documenta métricas de test (MAE 4,4865 frente a una línea base de persistencia lag-1 de 6,6043), verificaciones de recarga independiente y un estado de matriz científica marcado explícitamente como NEEDS_IMPROVEMENT. El autor advierte que no es un pronóstico meteorológico calibrado ni un producto de atribución climática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TerraMLP (perceptrón multicapa para regresión sobre series temporales) |
| Parametros totales | 681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC0 1.0 (dominio público) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa (MLP) identificado en los tags como terrapulse_mlp y en la model card como TerraMLP, orientado a regresión sobre series temporales meteorológicas. Con 681 parámetros totales, se trata de una red de muy baja capacidad, adecuada para experimentos controlados de generalización más que para modelado de alta fidelidad. No se dispone de información sobre el número de capas, dimensiones ocultas, función de activación ni esquema de optimización.

El entrenamiento se realizó sobre observaciones genuinas del conjunto NOAA GHCNh, procedentes de la release pública derivada de un millón de filas del autor. El protocolo excluye por completo la estación USW00012911 de todas las filas de entrenamiento: 2016 se reserva como validación con estación no vista y 2017 como test con estación no vista (17.113 filas de test). No se indica en la información disponible si hubo ajuste fino por RLHF/DPO (no aplicable a este tipo de modelo), aumentación de datos ni composición detallada del dataset más allá de la fuente citada. La model card menciona una verificación de recarga independiente (independent reload: PASS) y una evaluación de mezcla con persistencia (persistence blend) como artefacto de evidencia.

## Capacidades

- Regresión sobre variables meteorológicas a partir de observaciones de estaciones terrestres.
- Generalización a estaciones no vistas durante el entrenamiento (protocolo station-held-out).
- Reconstrucción de series temporales con evaluación separada por año (validación 2016, test 2017).
- Comparación frente a línea base de persistencia lag-1.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multimodales.
- No dispone de soporte de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Evaluación de generalización entre estaciones: usar el protocolo station-held-out para medir si un modelo meteorológico ligero transfiere a ubicaciones no vistas, comparando la MAE de test con la línea base de persistencia.
- Prototipado rápido de pipelines de regresión meteorológica: al tener 681 parámetros, el modelo se carga y ejecuta en milisegundos, lo que permite iterar sobre preprocesado y features sin coste de cómputo.
- Línea base interna para comparativas: servir como referencia de baja capacidad frente a la que medir modelos más grandes sobre el mismo dataset NOAA GHCNh derivado.
- Docencia y reproducción de experimentos: el artefacto incluye ledger de experimentos, registro de resultados negativos y comandos reproducibles, útil para enseñar prácticas de investigación transparente.
- Auditoría de claims científicos: la model card expone límites y estado NEEDS_IMPROVEMENT, lo que permite usarlo como ejemplo de documentación honesta de resultados.
- Integración en sistemas de control de calidad de datos meteorológicos: como detector de desviaciones frente a la persistencia en estaciones con histórico, siempre que se valide previamente en el dominio concreto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE en test con estación no vista (2017, 17.113 filas) | 4,4865 |
| MAE de la línea base de persistencia lag-1 en test | 6,6043 |
| MAE en validación con estación no vista (2016) | 3,9301 |
| Recarga independiente | PASS |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es un modelo de lenguaje. La comparación disponible se limita a la línea base de persistencia lag-1 sobre el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (681 parámetros en safetensors); el consumo real lo determina el framework PyTorch y el tamaño del lote de entrada.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; también es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en hardware embebido.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TerraPulse station-held-out reconstruction | 681 | no disponible | Regresión meteorológica en series temporales | CC0 1.0 | Hugging Face |
| Modelos MLP tabulares genéricos | no disponible | no disponible | Regresión tabular | variable | variable |
| Modelos de series temporales tipo Transformer (p. ej. family) | no disponible | no disponible | Pronóstico de series temporales | variable | variable |

No se dispone en la información proporcionada de modelos comparables concretos de la misma categoría con métricas equiparables sobre el mismo protocolo station-held-out; la comparativa se limita a la línea base de persistencia lag-1 documentada por el autor.

## Limitaciones y advertencias

- El propio autor advierte que es un artefacto experimental de reconstrucción, no un pronóstico meteorológico calibrado, ni un producto de atribución climática, ni un producto de seguridad.
- Capacidad muy limitada: 681 parámetros implican un techo de rendimiento bajo; la MAE de test (4,4865) mejora la persistencia pero no se documenta su unidad ni su significado físico.
- Estado de la matriz científica marcado como NEEDS_IMPROVEMENT, con resultados negativos y candidatos rechazados visibles en el historial.
- Riesgo de alucinación no aplicable en el sentido de modelos de lenguaje, pero sí de extrapolación incorrecta fuera del dominio de estaciones y años cubiertos.
- Limitaciones de contexto e idioma no aplicables; el modelo no procesa texto.
- Licencia CC0 1.0 permite uso comercial sin restricciones, pero la ausencia de garantías y la naturaleza experimental desaconsejan su uso en producción sin validación independiente.
- No se documentan sesgos, pero el dataset deriva de una release de un millón de filas y de una única estación excluida, lo que limita la representatividad geográfica.
- No se especifican unidades de las métricas ni la variable objetivo exacta en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/terrapulse-station-holdout-experimental
- Dataset TerraPulse NOAA GHCNh million observations: https://huggingface.co/datasets/husnainbinmunawar/terrapulse-ghcnh-million-observations
- Registro NOAA GHCNh en AWS Open Data: https://registry.opendata.aws/noaa-ghcnh/
- Research & Experimentation Lab (Space): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-11-terrapulse
- Registro de portfolio legible por máquina: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/research_data.json
- Ledger completo de experimentos: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/experiment_ledger.jsonl
- Artefacto de evaluación V3 (persistence blend): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/evidence/terrapulse_persistence_blend_evaluation.json
