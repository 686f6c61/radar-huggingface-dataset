# 4012sksk/sn92-gen-r2-a2

## Resumen

sn92-gen-r2-a2 es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario 4012sksk en Hugging Face. Se trata de un modelo de aproximadamente 31.273 millones de parámetros (31,27B) distribuidos en pesos en formato safetensors, con un tamaño de repositorio de 62,6 GB, lo que sugiere pesos en precisión de 16 bits sin cuantizar. La model card no proporciona información sobre arquitectura interna, datos de entrenamiento ni capacidades específicas más allá de las etiquetas de Hugging Face.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar condiciones en la plataforma antes de poder descargar los pesos. Las etiquetas indican que el modelo base pertenece a la familia "gemma4" según el tag del repositorio, aunque no se dispone de confirmación oficial sobre la arquitectura exacta ni sobre el proceso de ajuste aplicado.

La relevancia de esta ficha es limitada: el modelo cuenta con 8 descargas y 0 likes en el momento de la consulta, no tiene pipeline declarado, no especifica idiomas soportados y no publica resultados de benchmarks. Se trata, por tanto, de un artefacto de investigación o experimento personal cuyo uso en producción requeriría una evaluación empírica propia por parte del desarrollador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" en el repositorio, sin confirmación) |
| Parámetros totales | 31.273.088.876 (31,27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. La etiqueta "gemma4" del repositorio sugiere una posible relación con la familia Gemma de Google, pero no hay confirmación en la información proporcionada. El modelo base declarado es MachinePulseAI/karpo-decision-31B, del cual este artefacto sería un ajuste fino; sin embargo, no se detalla el tipo de ajuste (SFT, DPO, RLHF u otro), el volumen de datos utilizado ni la composición del dataset de entrenamiento.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal, mezcla de expertos o mecanismos híbridos. El tamaño del repositorio (62,6 GB) es coherente con pesos de 31,27B parámetros en precisión de 16 bits, sin que se hayan publicado versiones cuantizadas en el momento de la consulta.

## Capacidades

- Generación de texto: capacidad esperable por tratarse de un modelo de lenguaje de 31B, aunque no está documentada explícitamente.
- Razonamiento y matemáticas: no disponible; no se han publicado evaluaciones.
- Generación de código: no disponible; no se han publicado evaluaciones.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre ajuste fino de modelos de 31B: el modelo puede servir como punto de partida para estudiar cómo un finetune sobre un base de 31B altera el comportamiento, comparando con el modelo base MachinePulseAI/karpo-decision-31B.
- Experimentación académica con licencia permisiva: al estar bajo Apache 2.0, puede utilizarse en entornos de investigación sin las restricciones de licencias más cerradas, siempre que se acepte la condición de acceso gated.
- Evaluación comparativa de artefactos de la comunidad: útil para pipelines de benchmarking que analizan modelos publicados por usuarios independientes y su calidad frente a modelos oficiales.
- Pruebas de despliegue en infraestructura propia: con 62,6 GB de pesos, requiere GPUs de alta memoria (A100 80GB, H100) o cuantización previa para servir en vLLM o TGI.
- Base para nuevos finetunes: al ser un modelo ya ajustado, puede servir como punto de partida para especializaciones posteriores en dominios concretos, aunque sin garantías de calidad por falta de documentación.
- Reproducción de experimentos: útil para quienes sigan el trabajo del autor 4012sksk o la línea del modelo base karpo-decision-31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 62,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 31-33 GB, viable en una A100 40GB o en dos RTX 4090 (24 GB cada una) con tensor parallelism.
- VRAM estimada en cuantización de 4 bits: alrededor de 16-18 GB, potencialmente viable en una RTX 4090 o RTX 3090 de 24 GB, aunque la cuantización no está publicada y habría que generarla.
- GPU recomendadas: NVIDIA A100 80GB, H100 80GB para fp16; A100 40GB o configuraciones multi-GPU consumer para 8 bits.
- Cabe en GPU consumer: solo mediante cuantización a 4 bits en GPUs de 24 GB; no cabe en fp16 en ninguna GPU consumer actual.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversión a GGUF) son las vías habituales; no se ha publicado una versión GGUF oficial.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Benchmarks |
|---|---|---|---|---|---|
| sn92-gen-r2-a2 | 31,27B | no disponible | Apache 2.0 | Gated | no disponible |
| MachinePulseAI/karpo-decision-31B (base) | ~31B (según base declarado) | no disponible | no disponible | no disponible | no disponible |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | Abierto | Publicados por Google |
| Qwen2.5 32B (referencia de tamaño) | 32,5B | 128K | Apache 2.0 | Abierto | Publicados por Alibaba |

La comparativa es orientativa: no se dispone de datos del modelo base ni de evaluaciones del propio sn92-gen-r2-a2, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card con detalles de entrenamiento, datos, evaluación ni uso previsto.
- Riesgo elevado de alucinación y comportamiento impredecible al no conocerse el proceso de ajuste ni los datos utilizados.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible evaluar sesgos de género, raza, idioma o dominio.
- Idiomas no declarados: no se garantiza soporte de castellano ni de ningún otro idioma específico.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de pipelines.
- Licencia Apache 2.0 declarada, pero la cadena de licencias del modelo base (MachinePulseAI/karpo-decision-31B) no está verificada en la información disponible; conviene confirmar antes de uso comercial.
- Sin versiones cuantizadas publicadas: el despliegue en hardware consumer requiere generar cuantizaciones propias, con el riesgo de degradación asociado.
- Popularidad muy baja (8 descargas, 0 likes): no hay evidencia de uso en producción ni validación por parte de la comunidad.
- Fecha de creación futura en los metadatos (2026-11-29): inconsistencia que conviene verificar antes de confiar en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-a2
- Modelo base declarado: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Perfil del autor: https://huggingface.co/4012sksk
