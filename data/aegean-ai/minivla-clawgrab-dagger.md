# aegean-ai/minivla-clawgrab-dagger

## Resumen

MiniVLA-clawgrab-dagger es un modelo de visión-lenguaje-acción (VLA) de escala reducida publicado por aegean-ai, entrenado para controlar un brazo robótico en una tarea concreta de agarre ("clawgrab"). Se trata de la tercera iteración de un proceso de entrenamiento por imitación con DAgger (Dataset Aggregation), partiendo del checkpoint minivla-clawgrab-bc v1.

El modelo es minúsculo: 915.853 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de políticas robóticas ligeras diseñadas para ejecutarse en hardware de borde. No es un modelo de lenguaje generalista ni un asistente conversacional; es una política de control entrenada para mapear observaciones visuales a acciones motoras en un entorno de manipulación específico.

La relevancia de esta ficha radica en su valor como ejemplo de flujo de trabajo DAgger aplicado a VLA de bajo coste: la model card documenta tres rondas de agregación de datos con métricas de éxito que oscilan entre 0,46 y 0,72 según la ronda. La información pública es muy limitada (sin pipeline declarado, sin idiomas, sin benchmarks estándar), por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA, politica vision-lenguaje-accion; detalles no publicados) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna. Por el nombre y el tamaño (menos de un millón de parámetros) se infiere una red neuronal compacta que probablemente combina un extractor visual ligero con una cabeza de política que emite acciones continuas, pero no hay confirmación oficial en la información disponible. No se especifican tipo de transformer, capas, dimensiones ocultas ni mecanismo de atención.

El entrenamiento siguió un esquema de imitación con DAgger en tres rondas, partiendo del checkpoint minivla-clawgrab-bc v1. La model card registra una tabla de historial con tres entradas de la forma `[pasos, metrica_1, metrica_2]`: `[95779, 0.72, 0.464]`, `[122111, 0.692, 0.49]` y `[148374, 0.572, 0.498]`. La interpretación exacta de esas dos métricas no se aclara en la información proporcionada; no se indica si corresponden a tasa de éxito, pérdida, recompensa media u otra medida. No se documentan número de tokens, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Control robótico de agarre ("clawgrab"): el modelo está entrenado para una tarea específica de manipulación con pinza o garra.
- Política visión-lenguaje-acción: mapea observaciones (presumiblemente imágenes) a acciones motoras.
- Aprendizaje por imitación iterativo: incorpora datos de las rondas DAgger, lo que en teoría mejora la robustez ante estados de error.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje).
- Capacidades especiales (thinking mode, visión general, audio): no disponibles; la visión, si existe, está limitada al dominio de la tarea.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline DAgger de tres rondas sobre una política VLA minúscula, útil para comparar curvas de mejora entre rondas.
- Prototipado de agarre robótico de bajo coste: al tener menos de un millón de parámetros, puede ejecutarse en microcontroladores o SBC con NPU integrada para tareas de pick-and-place en laboratorio.
- Docencia en robótica: ejemplo didáctico de cómo la agregación de datos (DAgger) corrige el sesgo de distribución del aprendizaje por imitación puro.
- Benchmark interno de políticas ligeras: línea base para comparar arquitecturas VLA compactas en la misma tarea de clawgrab.
- Despliegue en entornos de borde con recursos restringidos: inferencia en tiempo real en hardware embebido gracias al tamaño reducido de los pesos.
- Estudio de degradación entre rondas: las métricas publicadas permiten analizar si más datos DAgger mejoran o estabilizan la política en esta tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es el historial DAgger de la model card:

| Ronda (pasos) | Metrica 1 | Metrica 2 |
|---|---|---|
| 95.779 | 0,72 | 0,464 |
| 122.111 | 0,692 | 0,49 |
| 148.374 | 0,572 | 0,498 |

La interpretación de estas columnas no está documentada; no deben compararse con benchmarks de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (915.853 parámetros × 4 bytes ≈ 3,7 MB), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada; el modelo está pensado para CPU, Raspberry Pi o NPU embebida.
- Cabe en GPU consumer: sí, en todas; también en CPU y microcontroladores con suficiente memoria.
- Opciones de despliegue: al ser safetensors, requiere cargarlo con PyTorch o similar; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a una política VLA de este tamaño).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas VLA de menos de un millón de parámetros para tareas de agarre), y no se dispone de datos de rendimiento normalizados para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Especialización extrema: entrenado únicamente para la tarea "clawgrab"; no generaliza a otras tareas de manipulación sin reentrenamiento.
- Métricas ambiguas: la model card no define qué miden las dos columnas del historial DAgger, lo que impide evaluar objetivamente la calidad del modelo.
- Sin documentación de arquitectura ni de datos: imposible auditar sesgos de dataset o reproducir el entrenamiento.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser una política de imitación, puede fallar ante distribuciones visuales no vistas.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin información sobre idiomas ni capacidades lingüísticas: no debe usarse como modelo de lenguaje.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-dagger
