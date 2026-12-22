# diwank/loopy-controller-research

## Resumen

Loopy controller research es un conjunto de checkpoints de investigación para el controlador de comportamiento ("controller") del robot Reachy Mini, desarrollado por diwank (creatorrr) dentro del proyecto open source loopy-oss. El modelo se presenta como un artefacto de robótica (pipeline `robotics`) que combina pesos en safetensors, artefactos ONNX y serializaciones joblib, y está construido sobre el modelo base `google/gemma-4-E4B-it` cuantizado.

El repositorio no contiene un modelo generativo aislado, sino material experimental para comparar revisiones del controlador (v48, v50, v53, v60 y el baseline v62 en `loopy-controller`), junto con la "Stage C" que incluye tres semillas para ajustes sin historial, congelados y con LoRA de rango 8. Su relevancia radica en que documenta decisiones de diseño reproducibles (repetición de gestos, currículos de interacción, auditorías de simulación) para robótica social de código abierto.

El tamaño del repositorio es de 2,2 GB y la licencia es "other": el trabajo original de Loopy es Apache-2.0, pero los ficheros de terceros conservan sus propios términos, por lo que la reutilización comercial exige revisar créditos y licencias por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de controlador robótico; modelo base google/gemma-4-E4B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona el modelo base cuantizado; no se detallan esquemas) |
| Idiomas soportados | no disponible |
| Licencia | other (trabajo original Loopy: Apache-2.0; ficheros de terceros con sus propios términos) |
| Formato de pesos | safetensors, ONNX y joblib |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del controlador. El artefacto se apoya en `google/gemma-4-E4B-it` (en su variante cuantizada) como modelo base, y el repositorio distribuye pesos en safetensors junto con artefactos ONNX y serializaciones joblib, lo que sugiere un pipeline híbrido de inferencia (modelo neuronal más componentes serializados para el control de gestos y decisiones de habla).

En cuanto al entrenamiento, la model card documenta experimentos de la "Stage C" con tres semillas para tres configuraciones: sin historial (history-free), congelada (frozen) y LoRA de rango 8. Se reporta que la variante LoRA repitió gestos en 15 de 59 clips largos, mientras que el "director" más pequeño repitió en uno. El repositorio incluye `stage-c-replay.tar.zst` con características, etiquetas, decisiones de habla, repeticiones congeladas y entradas curriculares previas, además de paneles largos adicionales. No se especifican número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Control de comportamiento y gestos para el robot Reachy Mini (pipeline de robótica).
- Toma de decisiones de habla y coordinación de interacción, según los artefactos de "speech decisions" incluidos en el replay.
- Reproducción de currículos de interacción y evaluación de repeticiones de gestos en clips largos.
- Comparación de checkpoints (v48, v50, v53, v60 frente al baseline v62) para selección de revisión.
- Ajuste con LoRA de rango 8 sobre el modelo base, con soporte para configuraciones congeladas y sin historial.
- Auditoría de eventos individuales en simulación (se cita el caso de auditoría 2067, que añade una inclinación extra).
- No se documentan capacidades de generación de texto, visión, tool calling ni agentes en la información disponible.

## Casos de uso

- Selección de checkpoint para despliegue en Reachy Mini: comparar las puntuaciones de v48, v50, v53, v60 y v62 antes de elegir revisión, usando los datos de `comparisons` y el baseline `loopy-controller`.
- Reproducción de experimentos de investigación: extraer `stage-c-replay.tar.zst` en una carpeta limpia, descomprimir los paneles largos adicionales y fijar las variables C y L a los directorios `loopy-stage-c-20261221` y `loopy-sequence-20261221` para repetir los entrenamientos de Stage C.
- Evaluación de repetición de gestos: analizar los 59 clips largos para medir cuántos presentan gestos repetidos (15 con LoRA, 1 con el director pequeño) y decidir qué configuración usar en producción.
- Auditoría de simulación: revisar eventos individuales al comparar revisiones, teniendo en cuenta que las métricas de auditoría registradas son históricas y que el caso 2067 añade una inclinación extra en la simulación actual.
- Integración de inferencia híbrida: cargar los artefactos ONNX y joblib junto con los pesos safetensors en un pipeline de control robótico que combine el modelo base cuantizado con las decisiones de habla.
- Verificación de integridad en despliegue: ejecutar `sha256sum -c SHA256SUMS` sobre una descarga completa antes de cargar los artefactos serializados, dado que solo deben cargarse artefactos de confianza.
- Cumplimiento de licencias en productos derivados: auditar los créditos de OpenAssistant, GoEmotions y BRIGHTER (CC BY 4.0), el corpus Reachy Gestures y la conversión de emotion2vec+ base de PenxPen bajo términos FunASR antes de redistribuir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas cualitativas de repetición de gestos (15 de 59 clips largos con LoRA; 1 con el director pequeño) y advierte de que las métricas de auditoría registradas son históricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,2 GB, lo que da una cota inferior del espacio en disco necesario, pero no se detalla el consumo en memoria de los artefactos ONNX, joblib y safetensors.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El flujo descrito se basa en cargar safetensors, ONNX y joblib desde un checkout del repositorio loopy-oss.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diwank/loopy-controller-research | no disponible | no disponible | Métricas cualitativas de repetición de gestos | other (Apache-2.0 en trabajo original) | Hugging Face |
| diwank/loopy-controller (baseline v62) | no disponible | no disponible | Baseline de referencia del proyecto | no disponible | Hugging Face |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | No disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría (controladores robóticos para Reachy Mini u otros robots sociales).

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que se comparan checkpoints experimentales y que las métricas de auditoría registradas son históricas; no es un modelo listo para producción sin validación propia.
- Repetición de gestos: la variante LoRA repitió gestos en 15 de 59 clips largos, un fallo de comportamiento relevante en robótica social.
- Deriva de simulación: en la simulación actual, el caso de auditoría 2067 añade una inclinación extra, por lo que las comparativas entre revisiones pueden no ser directamente equivalentes.
- Seguridad de carga: solo deben cargarse artefactos serializados de confianza (joblib y ONNX pueden ejecutar código arbitrario al deserializarse).
- Licencia compleja: la licencia "other" combina Apache-2.0 para el trabajo original con términos de terceros (FunASR para emotion2vec+, CC BY 4.0 para OpenAssistant, GoEmotions y BRIGHTER, y el corpus Reachy Gestures), lo que condiciona el uso comercial y la redistribución.
- Idiomas: no disponibles; no se documenta soporte multilingüe.
- Sesgos y alucinación: no se documentan sesgos conocidos ni evaluación de alucinación en la información disponible.
- Dependencia del modelo base: el comportamiento hereda las limitaciones de `google/gemma-4-E4B-it` cuantizado, que no se detallan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diwank/loopy-controller-research
- Baseline v62: https://huggingface.co/diwank/loopy-controller
- Proyecto loopy-oss: https://github.com/creatorrr/loopy-oss
- Guía de reproducción de Stage C: https://github.com/creatorrr/loopy-oss/blob/main/research/body-gym/body_gym/interaction/acting/reproduce.md
- Paneles largos adicionales: https://github.com/creatorrr/loopy-oss/blob/main/notebooks/data/long-panels.tar.zst
- Corpus Reachy Gestures: https://huggingface.co/datasets/HuggingFaceM4/reachy-gestures-data
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
