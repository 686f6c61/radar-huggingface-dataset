# lm2445/temp

## Resumen

`lm2445/temp` es un repositorio de checkpoints de ajuste fino completo (*full fine-tuning*) sobre el modelo base `google/gemma-4-26B-A4B` (revisión 24548b62), publicado por el usuario `lm2445` con fines de comparación. No es un modelo único, sino una colección de seis modelos completos organizados en carpetas: tres épocas de entrenamiento sobre MedQA (`med-MedQA/ep1` a `ep3`) y tres sobre CaseHOLD (`law-CaseHOLD/ep1` a `ep3`).

El objetivo declarado en la model card es servir como referencia experimental para evaluar el efecto del número de épocas y del dominio de los datos de ajuste (preguntas médicas frente a jurisprudencia de EE. UU.) sobre el modelo base Gemma 4. Al ser un fine-tuning derivado de un modelo multimodal, el autor indica explícitamente que la torre de visión no fue entrenada y conserva los pesos del original.

Aunque el repositorio tiene licencia Apache 2.0 y es compatible con `transformers`, las especificaciones del modelo base (demás detalles técnicos, benchmarks o limitaciones específicas) no se detallan en la información disponible, y el repositorio muestra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de `google/gemma-4-26B-A4B` (no se detalla arquitectura interna) |
| Parametros totales | 26B (según el nombre del modelo base `gemma-4-26B-A4B`) |
| Parametros activos | 4B (indicado por el sufijo `A4B` del modelo base, compatible con MoE; no se detalla en la info) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de `transformers` (safetensors no confirmado explícitamente) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `google/gemma-4-26B-A4B` (revisión 24548b62). El nombre del base sugiere un diseño Mixture-of-Experts con ~26B parámetros totales y ~4B activos por token, aunque la model card no aporta detalles internos sobre número de expertos, routing o mecanismos de atención. El ajuste se realizó en precisión `bf16`, con tasa de aprendizaje `5e-6` y tamaño de lote `16`, durante 1, 2 y 3 épocas sobre dos conjuntos distintos: MedQA (preguntas clínicas de opción múltiple) y CaseHOLD (predicción de la sentencia ratio en jurisprudencia de EE. UU.).

Los checkpoints resultantes se almacenan como modelos completos en subcarpetas del repositorio, y cada uno se puede cargar individualmente (`from_pretrained("lm2445/temp", subfolder="med-MedQA/ep1")`). La torre de visión quedó congelada y conserva los pesos del modelo base; no se mencionan técnicas de RLHF, DPO ni preferencia alignment en la información disponible.

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple en dominios de medicina (MedQA) y derecho (CaseHOLD).
- Se preservan las capacidades multimodales heredadas del base únicamente para la torre de visión (no entrenada en este fine-tuning).
- Hereda del modelo base cualquier capacidad de razonamiento, código o matemáticas, aunque no está documentado en la información disponible.
- Soporte de tool calling, agentes y multi-step reasoning: no documentado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación comparativa de curvas de aprendizaje: servir como referencia para medir cómo evolucionan los benchmarks de un modelo base al entrenar 1, 2 o 3 épocas sobre un dataset específico (MedQA o CaseHOLD) con hiperparámetros idénticos.
- Ablaciones de dominio: comparar el impacto de datos médicos frente a datos legales en la retención de capacidades generales del modelo base, dado que ambos fine-tunings parten del mismo checkpoint de Gemma 4.
- Investigación sobre olvido catastrófico (*catastrophic forgetting*): el par de datasets especializados permite estudiar cuánto se degradan otras capacidades no relacionadas tras cada época de ajuste.
- Prototipado de QA médico experimental: el checkpoint `med-MedQA/ep3` puede usarse como base para responder preguntas clínicas de opción múltiple en entornos de investigación, siempre que se valide frente al modelo base.
- Prototipado de tareas jurídicas: el checkpoint `law-CaseHOLD/ep3` puede servir para clasificar o predecir ratios legales en documentos de jurisprudencia de EE. UU. como caso de estudio.
- Referencia metodológica para pipelines de fine-tuning: documentar una receta reproducible (lr 5e-6, batch 16, bf16, 1-3 épocas) sobre un modelo Mixto-of-Experts de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un modelo de ~26B parámetros totales en bf16 se puede requerir en torno a 50-60 GB de VRAM, aunque este cálculo no procede de los datos suministrados.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` es la librería indicada oficialmente (con `from_pretrained` y `subfolder`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lm2445/temp` (este repo) | 26B totales / 4B activos (según base) | no disponible | sin benchmarks | Apache 2.0 | Hugging Face (0 descargas) |
| `google/gemma-4-26B-A4B` (base) | 26B / 4B | no disponible | no disponible en esta info | Apache 2.0 (según repo) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un único modelo, sino seis checkpoints; es necesario especificar explícitamente la subcarpeta al cargarlo.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinación: no evaluado; los fine-tunings sobre datasets de opción múltiple (MedQA, CaseHOLD) tienden a degradar la generación abierta si no se supervisa.
- Licencia Apache 2.0: permite uso comercial, pero la naturaleza experimental y sin benchmarks publicados desaconseja su uso directo en producción.
- Idiomas no documentados; probablemente hereda los del base, pero no está verificado.
- La torre de visión no fue entrenada: el modelo multimodal no debe usarse como referencia para tareas de visión tras el ajuste.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin revisión de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lm2445/temp
- Modelo base: `google/gemma-4-26B-A4B` (referenciado en la model card; sin URL directa en la información proporcionada)
