# Jiyili/Halos-Safety-Reasoner

## Resumen

Halos Safety Reasoner es un modelo multimodal de tipo image-text-to-text desarrollado por NVIDIA (distribuido en el Hub bajo el identificador `Jiyili/Halos-Safety-Reasoner`), obtenido mediante fine-tuning completo de Qwen3.5-9B. Su tarea es revisar grabaciones de simulación de conducción y emitir un veredicto sobre dos eventos concretos: si el vehículo ego causó una colisión y si abandonó la calzada. Para cada evento, el modelo explica la evidencia y cita las observaciones que un revisor humano puede inspeccionar.

El modelo resuelve un problema de evaluación de seguridad offline: tras una simulación en bucle cerrado (por ejemplo, con AlpaSim), los ingenieros necesitan filtrar rollouts y detectar discrepancias entre las alertas del simulador y lo que realmente se observa en las imágenes. Con 9.409.813.744 parámetros, arquitectura Transformer con un codificador de visión de 27 capas y un decodificador de lenguaje de 32 capas, Halos Safety Reasoner consume pares de imágenes (cámara frontal a 576 × 320 y vista de pájaro a 640 × 640) junto con escena estructurada en JSON.

Su relevancia actual está en que ofrece un evaluador multimodal especializado y listo para uso comercial bajo licencia OpenMDW-1.1, con código de ejemplo Apache-2.0 y soporte de despliegue en el ecosistema `transformers`. La fecha de publicación indicada en la model card es el 12 de julio de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`): codificador de visión de 27 capas y decodificador de lenguaje de 32 capas con atención lineal y completa |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (pesos); Apache-2.0 para el código de ejemplo y los ficheros de Qwen heredados |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B (fine-tuning completo) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 37.7 GB |

## Arquitectura y entrenamiento

Halos Safety Reasoner parte de la arquitectura de Qwen3.5-9B: un transformer multimodal en el que un codificador de visión de 27 capas procesa las imágenes y un decodificador de lenguaje de 32 capas, con combinación de atención lineal y atención completa, genera el informe de revisión. El pipeline declarado es image-text-to-text y la entrada combina texto estructurado e imágenes en dos vistas por instante de tiempo: cámara frontal (JPEG RGB remuestreado con relleno a 576 × 320 píxeles, preservando relación de aspecto) y vista de pájaro o BEV (PNG de 640 × 640 píxeles con el vehículo ego, los actores cercanos y la geometría de la carretera disponible).

La model card indica que se trata de un fine-tuning completo sobre Qwen3.5-9B, con secciones específicas de dataset de entrenamiento, de test y de evaluación, aunque los detalles cuantitativos de dichos conjuntos, el número de tokens empleados, la composición del dataset y el posible uso de RLHF o DPO no se detallan en la información proporcionada. Tampoco se describe ninguna técnica de decodificación especulativa ni de aceleración de inferencia más allá del script `example/qwen35_fused_norm.py` incluido en el repositorio. Tampoco se confirman parámetros de razonamiento como un modo de pensamiento basado en etiquetas think en la información disponible.

## Capacidades

- Revisión de eventos de seguridad en simulación de conducción: emite veredicto, justificación y citas de evidencia para colisiones atribuibles al vehículo ego y salidas de calzada.
- Comprensión multimodal de pares de imágenes: cámara frontal y vista de pájaro (BEV) para cada instante analizado.
- Interpretación de escenas en JSON estructurado: lee `case_id`, identificadores de actores, mediciones, señales del simulador y referencias de evidencia, y requiere consistencia entre entradas.
- Salida con evidencia verificable: el modelo cita observaciones concretas para que un revisor humano pueda auditarlas.
- Generación de texto en inglés con formato conversacional (etiqueta `conversational`).
- Soporte de pares imagen-texto con orden explícito en `context.json` (`image_order`) y campos de tiempo en `frames` (ID de imagen, tiempo de vídeo, número de fotograma fuente y tiempo de geometría).
- El modelo no acepta configuración de FPS; trabaja sobre las imágenes ya preparadas por el runner.
- Integración compatible con `endpoints_compatible` y ejecución vía `transformers`.
- No se documentan capacidades de tool calling, function calling, modo agente ni audio en la información disponible.

## Casos de uso

- Revisión de rollouts de simulación en bucle cerrado: tras completar una simulación (por ejemplo, con AlpaSim), el modelo evalúa cada caso y emite un informe que ayuda a seleccionar los rollouts que requieren inspección humana más detallada.
- Detección de discrepancias entre el simulador y la evidencia visual: el modelo contrasta las señales del simulador en el JSON con lo observado en las imágenes, y puede señalar casos como un acercamiento peligroso al final de un clip que el simulador no marcó.
- Priorización de casos para revisión: al generar citas de evidencia por evento, permite ordenar y filtrar casos con colisión atribuible al ego o salida de calzada antes de una revisión completa por el equipo.
- Auditoría de resultados de evaluación de seguridad: investigadores pueden ejecutar el modelo offline sobre registros de rollouts y disponer de veredictos trazables con las observaciones que los sustentan.
- Integración en pipelines de análisis de datos de simulación: la compatibilidad con `transformers` y `endpoints_compatible` permite incorporar el modelo a flujos que evalúan registros de AlpaSim de forma desatendida.
- Investigación en seguridad de conducción autónoma: análisis de casos límite (peatones, ciclistas, etc.) a partir de escenas estructuradas y vistas sincronizadas para estudiar patrones de eventos peligrosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 9.409.813.744 parámetros en precisión completa, los pesos en formato safetensors y el tamaño de repositorio de 37.7 GB dan una orientación del orden de magnitud para pesos en bf16/fp16, pero no se documentan cuantizaciones soportadas ni consumo preciso.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución vía `transformers`, con scripts de ejemplo `example/run.py` y `example/qwen35_fused_norm.py`; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halos Safety Reasoner | 9.409.813.744 | No disponible | Imagen-texto | OpenMDW-1.1 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B (modelo base) | No disponible | Texto y multimodal segun configuracion base | Apache-2.0 (ficheros Qwen heredados) | Hugging Face |
| Otros evaluadores de seguridad vial multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa disponible se limita al modelo base Qwen3.5-9B, del que Halos Safety Reasoner es un fine-tuning completo especializado en revisión de seguridad de simulación de conducción; no se identifican en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado y entrenado en inglés (`language: en`); no se documenta soporte para otros idiomas.
- No se documentan sesgos específicos, pero al tratarse de un fine-tuning sobre un modelo base, puede heredar sesgos de Qwen3.5-9B; no hay evaluación de sesgos disponible.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks ni métricas de fiabilidad en la información disponible.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en escenas con muchos pares de imágenes simultáneos.
- Restricciones de preparación de entrada: las imágenes deben ajustarse exactamente al formato esperado (frontal 576 × 320 con relleno; BEV 640 × 640) y el JSON de escena debe mantener identificadores, mediciones y referencias consistentes.
- El modelo no lee configuración de FPS y trabaja únicamente sobre fotogramas seleccionados previamente; la elección de timestamps condiciona el resultado.
- Licencia: los pesos se distribuyen bajo OpenMDW-1.1, que según la model card permite uso comercial y no comercial; el código de ejemplo es Apache-2.0 y los ficheros heredados de Qwen mantienen Apache-2.0. Deben revisarse las condiciones completas de OpenMDW-1.1 antes de su uso en producción.
- El modelo está pensado para uso offline tras finalizar la simulación; no es un sistema de seguridad en tiempo real ni un controlador de conducción.
- Se advierte de que el repositorio figura bajo un identificador de autor distinto (`Jiyili`) al de los enlaces de la model card (`nvidia/Halos-Safety-Reasoner`); debe verificar el origen de los pesos antes de su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jiyili/Halos-Safety-Reasoner
- Repositorio de referencia citado en la model card: https://huggingface.co/nvidia/Halos-Safety-Reasoner
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/Halos-Safety-Reasoner/blob/main/LICENSE
- Licencia del código de ejemplo: https://huggingface.co/nvidia/Halos-Safety-Reasoner/blob/main/example/LICENSE.txt
- Licencia de Qwen heredada: https://huggingface.co/nvidia/Halos-Safety-Reasoner/blob/main/licenses/Qwen-Apache-2.0.txt
- Repositorio NVIDIA Halos SAFE: https://github.com/NVIDIA/halos-safe
- Tutorial de Halos Safety Reasoner: https://github.com/NVIDIA/halos-safe/blob/main/docs/safety-reasoner.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
