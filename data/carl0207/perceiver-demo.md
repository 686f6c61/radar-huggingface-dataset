# Carl0207/perceiver-demo

## Resumen

Perceiver for Retrieval es una implementación de referencia del modelo Perceiver orientada a tareas de recuperación (retrieval) multimodal, publicada por el usuario Carl0207 en Hugging Face bajo licencia MIT. El repositorio no contiene un modelo entrenado, sino un checkpoint de inicialización válido para pruebas de humo (smoke tests), junto con el código Python, la configuración de arquitectura y la receta de entrenamiento por defecto. Su propósito es servir como punto de partida reproducible y transparente para quien quiera experimentar con arquitecturas Perceiver en recuperación, no como un modelo listo para producción.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de 33.088 parámetros totales (un tamaño extremadamente reducido, propio de una configuración "small" de demostración), sin benchmarks publicados, sin datos de entrenamiento declarados y sin idiomas especificados. El autor omite deliberadamente cualquier afirmación de rendimiento y recomienda evaluar sobre Flickr30k con al menos tres semillas y una línea base de capacidad equivalente.

Por tanto, esta ficha documenta lo que el repositorio es y lo que no es: una implementación funcional de Perceiver con atención de ventana deslizante, fusión Tucker, activación GELU-tanh y normalización ScaleNorm, pensada para validar pipelines y no para despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (atención de ventana deslizante, fusión Tucker) |
| Parametros totales | 33.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json, training_args.json, pipeline.py) |

## Arquitectura y entrenamiento

El modelo sigue la familia Perceiver: un transformer con cuello de botella de latentes que procesa entradas de longitud arbitraria mediante atención cruzada contra un conjunto reducido de latentes. La configuración incluida especifica atención de ventana deslizante, fusión de modalidades mediante producto de Tucker, activación GELU-tanh y normalización ScaleNorm. El checkpoint tiene 33.088 parámetros, lo que corresponde a una escala "small" de demostración y no a un modelo con capacidad representacional útil para tareas reales.

No se ha completado ningún entrenamiento: el archivo `model.safetensors` es una inicialización válida para pruebas de humo, no un checkpoint entrenado. La receta por defecto usa el optimizador Adafactor con un schedule exponencial, pero el autor advierte explícitamente que son valores de arranque del script y no evidencia de una ejecución finalizada. No se documentan número de tokens, composición del dataset, ni fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá de la combinación estándar de Perceiver con atención de ventana y fusión Tucker.

## Capacidades

- No hay capacidades verificadas: el checkpoint no está entrenado, por lo que no genera texto, no razona, no escribe código ni resuelve matemáticas de forma fiable.
- Recuperación multimodal: la arquitectura está diseñada para tareas de retrieval (texto-imagen u otras modalidades), pero sin entrenamiento no produce embeddings útiles.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas ni evaluadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- El valor real del repositorio es el código de referencia (`pipeline.py`) y la configuración reproducible, no el modelo en sí.

## Casos de uso

- Pruebas de humo de pipelines de retrieval: usar el checkpoint de inicialización para verificar que el código de carga, preprocesado e inferencia funciona de extremo a extremo antes de entrenar.
- Prototipado de arquitecturas Perceiver: servir de plantilla para experimentar con atención de ventana deslizante y fusión Tucker en tareas de recuperación.
- Reproducibilidad de experimentos: el `training_args.json` y `config.json` permiten fijar una receta base (Adafactor, schedule exponencial) y comparar contra líneas base con el mismo presupuesto de ajuste.
- Docencia y formación: ejemplo didáctico de implementación transparente de Perceiver con código legible y sin dependencias de APIs automáticas genéricas.
- Evaluación comparativa controlada: punto de partida para evaluar en Flickr30k con al menos tres semillas y una línea base de capacidad equivalente, tal como recomienda el autor.
- Integración en investigación académica: base para estudiar el efecto del cuello de botella de latentes y la fusión Tucker en recuperación multimodal.
- No es adecuado para atención al cliente, generación de código en producción, agentes autónomos ni ningún despliegue real sin entrenamiento previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor omite deliberadamente cualquier afirmación de rendimiento y no presenta puntuaciones en MMLU, HumanEval, GSM8K, Flickr30k ni ninguna otra tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 33.088 parámetros el checkpoint ocupa unos pocos cientos de kilobytes en safetensors.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU es suficiente para cargar el checkpoint.
- Cabe en cualquier GPU consumer y en la mayoría de entornos integrados.
- Opciones de despliegue: al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han medido por tratarse de un checkpoint sin entrenar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carl0207/perceiver-demo | 33.088 | no disponible | No (inicialización) | MIT | Hugging Face |
| Perceiver IO (DeepMind) | ~decenas de millones a cientos de millones | no disponible | Sí | Apache 2.0 | Repos oficiales |
| CLIP (OpenAI) | ~150 M (ViT-B/32) | 77 tokens de texto | Sí | MIT | Hugging Face |
| BLIP-2 | ~mil millones | variable | Sí | BSD-3 | Hugging Face |

La comparación es orientativa: los modelos alternativos son implementaciones entrenadas y publicadas con benchmarks, mientras que este repositorio es una inicialización de demostración sin evaluación. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado ni auditado para robustez, equidad o transferencia de dominio.
- No hay benchmarks ni métricas de rendimiento; cualquier uso en producción carece de base empírica.
- Riesgo de alucinación y salidas sin sentido: al no estar entrenado, las predicciones no son fiables.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide planificar despliegues multilingües o de contexto largo.
- Licencia MIT permite uso comercial del código, pero el autor recomienda revisar por separado los términos de los datos de origen si se usan datasets externos.
- Las APIs genéricas de carga automática requieren un adaptador explícito; no es plug-and-play con pipelines estándar.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto aquí incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/Carl0207/perceiver-demo
- Perceiver original (DeepMind, paper): https://arxiv.org/abs/2103.03206
- Perceiver IO (DeepMind, paper): https://arxiv.org/abs/2107.14795
- Dataset de evaluación recomendado (Flickr30k): https://shannon.cs.illinois.edu/DenotationGraph/
