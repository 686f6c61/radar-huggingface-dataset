# Geoffrey19/cei2-pi05-base-bread200-fp32

## Resumen

`cei2-pi05-base-bread200-fp32` es una política robótica de tipo vision-language-action (VLA) derivada de `pi05_base` de Physical Intelligence (openpi), ajustada por el usuario Geoffrey19 sobre demostraciones reales de teleoperación. El modelo resuelve una tarea de manipulación concreta de pick-and-place: recoger dos trozos de pan de una mesa y colocarlos en una bandeja de bambú, empleando un brazo UR7e de seis articulaciones equipado con una mano Inspire de seis actuadores.

Técnicamente es un transformer de 3.616.757.520 parámetros (3,62 B) con pesos en float32 distribuidos en 812 tensores, entrenado mediante imitación (flow matching) durante 20.000 pasos sobre 200 episodios reales (40.629 fotogramas a 15 Hz). El estado y la acción son vectores de 12 dimensiones: seis articulaciones del UR7e en radianes y seis actuadores de la mano Inspire normalizados entre 0 y 1.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de post-entrenamiento de pi05 sobre hardware asequible (UR7e + Inspire) y como comparación directa con las variantes GR00T N1.7 entrenadas sobre el mismo conjunto de datos. No es un modelo de propósito general, sino una política especializada en una única tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi05 de openpi; transformer con flow matching |
| Parámetros totales | 3.616.757.520 (3,62 B, 812 tensores) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `pi05_base` de openpi y se ajusta completamente (fine-tuning total, no LoRA) durante 20.000 pasos con batch de 32 en 4 GPUs (8 por GPU). La configuración de entrenamiento es `cei2_pi05_bread200_absq` del repositorio CEI-2.0. Las acciones se modelan como chunks de 16 pasos de objetivos articulares absolutos de 12 dimensiones; el estado grabado se normaliza por cuantiles y se discretiza dentro del prompt (`discrete_state_input=True`, valor por defecto de pi05 en openpi). La normalización usa cuantiles q01/q99 mapeados a −1/+1, calculados con `compute_norm_stats` de openpi sobre los 200 episodios.

El entrenamiento usa pesos maestros y estado del optimizador en float32 con autocast en bfloat16, sin EMA. La tasa de aprendizaje alcanza un pico de 2e-5 tras 500 pasos de warmup y decae de forma coseno hasta 1e-6. La pérdida de flow matching (objetivo propio del modelo) bajó de 0,0941 en los pasos 0–100 a 0,0043 en los pasos 19.000–20.000; son ajustes sobre los episodios de entrenamiento, no medidas de calidad de la política.

Los datos proceden de teleoperación real sobre UR7e + mano Inspire: 200 episodios, 40.629 fotogramas a 15 Hz, 110–321 fotogramas por episodio (13,5 s de media), una cámara RGB exterior de 640×480. Se seleccionaron 200 de 206 episodios de pan por calidad técnica; 89 son del 2026-11-29 y 111 del 2026-11-30. Los 200 episodios se usaron íntegramente para entrenamiento, sin split de validación.

## Capacidades

- Generación de acciones motoras de 12 dimensiones (6 articulaciones UR7e + 6 actuadores Inspire) en chunks de 16 pasos.
- Percepción visual a partir de una única cámara RGB exterior de 640×480.
- Ejecución de la tarea específica de pick-and-place de dos trozos de pan en bandeja de bambú.
- Condicionamiento por estado grabado (12-D) discretizado en el prompt.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso en el sentido de agentes de texto; la planificación es implícita en la política.
- Sin capacidades multilingües, de audio o de visión general más allá del flujo de cámara de control.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: la política puede integrarse en un UR7e con mano Inspire para recoger piezas y depositarlas en un contenedor, replicando la tarea de pan sobre objetos de geometría similar.
- Referencia de post-entrenamiento de pi05: sirve como ejemplo reproducible de fine-tuning completo de `pi05_base` sobre 200 episodios reales, útil para equipos que quieran adaptar el modelo a su propio hardware.
- Comparación de políticas VLA: al compartir dataset con las variantes GR00T N1.7 del mismo autor, permite evaluar pi05 frente a GR00T en idénticas condiciones de datos.
- Investigación en imitación robótica: el par estado-acción de 12-D y la normalización publicada permiten estudiar el efecto de la discretización del estado en el prompt.
- Base para despliegue en laboratorio: con openpi en el commit `215abfb` y la configuración incluida, puede cargarse y ejecutarse en un banco de pruebas con cámara exterior.
- Docencia y prototipado: por su licencia Apache 2.0 y tamaño moderado (3,62 B en float32, 14,5 GB de repo), es adecuado para prácticas de VLA sin grandes presupuestos de cómputo.
- Punto de partida para nuevas tareas: el flujo de normalización y el orden de articulaciones documentados facilitan reutilizar la receta en otras tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay split de validación ni evaluación, y que el éxito de la tarea no se evaluó (`task_outcome` = `not_assessed` en todos los episodios). Solo se reportan pérdidas de entrenamiento:

| Pasos | Pérdida de entrenamiento |
|---|---|
| 0–100 | 0,0941 |
| 4.900–5.000 | 0,0125 |
| 9.900–10.000 | 0,0083 |
| 14.900–15.000 | 0,0062 |
| 19.000–20.000 | 0,0043 |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 14,5 GB solo para pesos, más activaciones y overhead de openpi; se recomienda al menos 24 GB para operar con holgura.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y despliegue sin restricciones; RTX 4090 (24 GB) es viable para inferencia en float32 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) para inferencia; no se documenta cuantización, por lo que no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: openpi en el commit `215abfb` con el parche `transformers_replace` de PyTorch y la configuración `cei2_pi05_bread200_absq` registrada; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cei2-pi05-base-bread200-fp32` | 3,62 B | no disponible | sin evaluación publicada | Apache 2.0 | Hugging Face (0 descargas) |
| `cei2-groot-n17-base-bread200-40k` | no disponible | no disponible | sin evaluación publicada | no disponible en la información | Hugging Face |
| `cei2-groot-n17-ur7e-inspirehand-112h-bread200-40k` | no disponible | no disponible | sin evaluación publicada | no disponible en la información | Hugging Face |

Las dos alternativas GR00T N1.7 se entrenaron sobre el mismo conjunto de 200 episodios de pan, lo que las hace directamente comparables en datos; sin embargo, no se han publicado métricas de éxito para ninguna de las tres, por lo que la comparación de rendimiento no es posible con la información disponible.

## Limitaciones y advertencias

- No hay split de validación ni evaluación: el modelo se entrenó con los 200 episodios y no se midió el éxito de la tarea (`task_outcome` = `not_assessed`).
- Especialización extrema: solo ejecuta la tarea de pick-and-place de pan sobre UR7e + Inspire; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de hardware concreto: el orden de articulaciones y la normalización están fijados a la configuración UR7e + Inspire de 6 actuadores; la mano no coincide con el modelo `ur7e_inspirehand` de CEI (12 articulaciones), por lo que no hay permutación directa y se requiere un mapeo.
- Requiere una versión concreta de openpi (commit `215abfb`) y el parche `transformers_replace`; versiones distintas pueden romper la carga.
- Los archivos `assets/bread200/norm_stats.json` y `openpi_cei2_configs.py` son obligatorios; usar otras estadísticas invalida el comportamiento del modelo.
- Sin datos sobre sesgos, alucinación o robustez fuera de la distribución de entrenamiento (iluminación, posición de cámara, objetos distintos).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el estado del optimizador (26 GB) no se incluye, lo que impide reanudar el entrenamiento tal cual.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Geoffrey19/cei2-pi05-base-bread200-fp32
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Modelo comparativo GR00T N1.7 (base): https://huggingface.co/Geoffrey19/cei2-groot-n17-base-bread200-40k
- Modelo comparativo GR00T N1.7 (mid-training CEI): https://huggingface.co/Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-bread200-40k
