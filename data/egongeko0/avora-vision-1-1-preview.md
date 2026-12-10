# EgonGeko0/Avora-Vision-1.1-Preview

## Resumen

Avora Vision 1.1 Preview es un checkpoint de investigación experimental de tipo lenguaje causal, etiquetado como `gpt2` y publicado por el usuario EgonGeko0 en Hugging Face. Se describe como un modelo derivado de un checkpoint previo de 116M de parámetros, con un diseño de tensores compatible con GPT-2 pero sin pesos preentrenados de GPT-2 ni de ningún otro modelo externo. El entrenamiento adicional consistió en congelar las 16 capas originales y optimizar dos capas nuevas inicializadas como identidad junto con la capa de normalización final, durante 40 pasos sobre un conjunto de 64 ejemplos de pregunta-respuesta.

El propio autor advierte de que no es un chatbot de producción utilizable: la subida está incompleta (los pesos `model.safetensors` no están presentes en el repositorio), la generación greedy sobre los tres prompts de ejemplo devolvió únicamente espacios, y la pérdida de bytes de respuesta solo bajó de 3,71457 a 3,61364 en FP32 sobre 12 ejemplos de validación. No se reclama conocimiento general útil, fluidez multilingüe ni aptitud comercial.

Por su naturaleza, se trata de un artefacto de investigación con valor documental sobre experimentos de inicialización y ajuste mínimo, no de una herramienta para aplicaciones reales. El repositorio ocupa 0,3 GB y declara una arquitectura de 18 capas, anchura oculta de 768, 12 cabezas de atención, vocabulario de 259 tokens de bytes UTF-8 y capacidad de 4096 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal compatible con GPT-2 (18 capas, 768 de anchura, 12 cabezas) |
| Parametros totales | 131M (checkpoint de investigación; el autor lo describe como crecimiento desde 116M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 posiciones |
| Tipos de cuantizacion | no disponible (almacenamiento declarado en FP16) |
| Idiomas soportados | no disponible (vocabulario de 259 tokens de bytes UTF-8) |
| Licencia | no disponible (el autor no afirma licencia comercial) |
| Formato de pesos | safetensors (archivo `model.safetensors` de 261.878.032 bytes, SHA-256 350a7abf61bb355a228dbda2a5cd382014abfed4e0a525041f366845641e7126; ausente en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con diseño de tensores compatible con GPT-2: 18 capas, anchura oculta de 768, 12 cabezas de atención y capacidad de 4096 posiciones. El vocabulario es de 259 tokens de bytes UTF-8, lo que implica tokenización a nivel de byte en lugar de subpalabras BPE. El almacenamiento declarado es FP16. No se emplearon pesos preentrenados de GPT-2 ni de otros modelos; el checkpoint parte de una inicialización independiente.

El proceso de entrenamiento descrito es mínimo: las 16 capas originales se congelaron y se optimizaron dos capas nuevas inicializadas como identidad más la capa de normalización final, durante 40 pasos sobre un conjunto de 64 ejemplos de pregunta-respuesta (20 de ellos redactados para esta ejecución). La pérdida de bytes de respuesta en validación (12 ejemplos reservados para esta ejecución, no necesariamente no vistos en entrenamientos anteriores) pasó de 3,71457 a 3,61364 en FP32. No se mencionan RLHF, DPO, decodificación especulativa ni atención lineal. El autor indica que la serialización de tensores se comprobó con ida y vuelta exacta en la exportación original, pero la carga directa con Transformers no se ha probado.

## Capacidades

- Generación de texto causal con arquitectura tipo GPT-2 y vocabulario de bytes UTF-8.
- Capacidad de contexto declarada de hasta 4096 posiciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; el autor no reclama fluidez en ningún idioma.
- No se documenta capacidad de visión, audio ni modo de razonamiento (thinking).
- En la práctica, la generación greedy sobre los tres prompts de ejemplo devolvió solo espacios, según la model card.

## Casos de uso

- Estudio de inicialización de capas: el checkpoint permite reproducir el experimento de congelar 16 capas y optimizar dos capas inicializadas como identidad más la normalización final, útil para investigar cómo afecta la inicialización al ajuste mínimo.
- Análisis de tokenización por bytes: con un vocabulario de 259 tokens UTF-8, sirve para examinar el comportamiento de modelos a nivel de byte en tareas controladas de laboratorio.
- Reproducción de métricas de validación: permite replicar la medición de pérdida de bytes (3,71457 a 3,61364 en FP32) sobre los 12 ejemplos de validación descritos, como ejercicio de verificación metodológica.
- Docencia sobre checkpoints incompletos: el repositorio ilustra los riesgos de publicar un modelo sin los pesos (`model.safetensors` ausente) y sin licencia, como caso práctico de revisión de artefactos.
- Pruebas de carga y serialización: el SHA-256 y el tamaño del archivo declarado permiten validar flujos de descarga y verificación de integridad en pipelines de MLOps.
- Referencia negativa en evaluación: útil como línea base de un modelo que no genera texto coherente, para calibrar detectores de salidas degeneradas (por ejemplo, generación de solo espacios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la pérdida de bytes de respuesta en validación: 3,71457 antes y 3,61364 después del ajuste, en FP32, sobre 12 ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para 131M de parámetros (el repositorio ocupa 0,3 GB, aunque los pesos no están presentes).
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobradamente suficiente; también CPU.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: Transformers (carga no probada según el autor), text-generation-inference y endpoints compatibles según las etiquetas; llama.cpp u Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Avora Vision 1.1 Preview | 131M | 4096 | no disponible | Pesos ausentes en el repositorio | Checkpoint experimental; generación degenerada según el autor |
| GPT-2 small | 124M | 1024 | MIT (pesos OpenAI) | Público y cargable | Referencia estándar de tamaño similar; preentrenado en corpus amplio |
| GPT-2 medium | 355M | 1024 | MIT (pesos OpenAI) | Público y cargable | Mayor tamaño; preentrenado y utilizable en generación básica |

La comparación con GPT-2 small es la más directa por tamaño (131M frente a 124M), pero las diferencias son sustanciales: Avora no usa pesos preentrenados, su licencia no está definida y sus pesos no están disponibles en el repositorio.

## Limitaciones y advertencias

- Subida incompleta: el archivo `model.safetensors` no está presente, por lo que el repositorio no puede cargar el modelo.
- Generación degenerada: la generación greedy sobre los tres prompts de ejemplo devolvió solo espacios.
- Sin preentrenamiento: no se usaron pesos de GPT-2 ni de otros modelos; el conocimiento general es nulo o no reclamado.
- Entrenamiento mínimo: 40 pasos sobre 64 ejemplos, con solo dos capas nuevas y la normalización final optimizadas.
- Idiomas no documentados: no se reclama fluidez multilingüe; el vocabulario de bytes no garantiza calidad lingüística.
- Licencia no disponible: el autor no afirma licencia comercial, por lo que el uso en producción carece de base legal clara.
- Procedencia de datos pendiente: el autor pide mantener el repositorio privado hasta revisar la procedencia y los derechos de redistribución de los datos de entrenamiento.
- No apto para producción: el propio autor lo declara no utilizable como chatbot de producción.
- Los tests de versiones anteriores con recuperación, calculadora y enrutamiento de idioma no aplican a este checkpoint generativo.

## Enlaces

- Hugging Face: https://huggingface.co/EgonGeko0/Avora-Vision-1.1-Preview
