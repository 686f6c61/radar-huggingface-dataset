# gatheluck/siglip2-giant-action40-probes

## Resumen

`gatheluck/siglip2-giant-action40-probes` es un conjunto de dos cabezas de clasificación (probes) entrenadas sobre el codificador congelado SigLIP 2 Giant de Google, orientadas a la tarea de reconocimiento de acciones humanas del dataset Stanford 40 Actions. Lo publica el equipo Vision Model Baselines como material reproducible del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente para su figura 5. No es un modelo generativo ni un modelo multimodal completo: es un artefacto de evaluación que demuestra cuánto rendimiento se puede extraer de un encoder visual congelado mediante un probe lineal o un probe atencional.

El repositorio contiene únicamente los pesos de las dos cabezas (un probe lineal, LP, y un probe atencional, AP, con un lector de 32 consultas y anchura 512), ambos entrenados con semilla 0 durante 100 épocas. El encoder SigLIP 2 Giant debe obtenerse por separado desde el repositorio de Google. El tamaño del repo es de 0,0 GB, coherente con que solo se distribuyen los parámetros de las cabezas, no el backbone.

Su relevancia es metodológica: fija una línea base clara y reproducible para clasificación de acciones con un encoder de última generación, con resultados de Top-1 del 92,86 % (LP) y 96,04 % (AP) sobre Stanford 40 Actions. Resulta útil para investigadores que quieran comparar nuevas cabezas o estrategias de adaptación sin reentrenar el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual SigLIP 2 Giant (ViT, patch 16, resolución 384) congelado + cabeza de clasificación (probe lineal o probe atencional con lector de 32 consultas y anchura 512) |
| Parametros totales | No disponible (el repo solo contiene los pesos de las cabezas; el backbone se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (pesos exportados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (clasificación de imágenes; etiquetas de acciones en inglés) |
| Licencia | MIT para los parámetros de los probes; el modelo base SigLIP 2 Giant se distribuye bajo Apache-2.0 y el dataset Stanford 40 Actions bajo sus propios términos |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors` y `weights/ap-seed-0.safetensors`), con configuración en `task_config.json` |

## Arquitectura y entrenamiento

La arquitectura combina un backbone ViT congelado (SigLIP 2 Giant, variante `opt-patch16-384`) con dos cabezas alternativas. La primera es un probe lineal (LP), que proyecta las características del encoder a las 40 clases de acciones. La segunda es un probe atencional (AP), que añade un lector aprendido de 32 consultas y anchura 512 antes de la clasificación, lo que permite agregar información espacial de los tokens del ViT de forma más expresiva que una simple capa lineal.

El entrenamiento se realizó sobre el split oficial de Stanford 40 Actions, con semilla 0 y 100 épocas, manteniendo el encoder completamente congelado. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de las 40 clases de acciones, ni si hubo técnicas de aumento de datos o regularización específicas. Tampoco se especifica si se aplicó RLHF/DPO (no aplica a una tarea de clasificación supervisada). La innovación destacable es la comparación controlada entre un probe lineal y un probe atencional sobre el mismo encoder congelado, que cuantifica la ganancia de un lector aprendido (de 92,86 % a 96,04 % en Top-1).

## Capacidades

- Clasificación de imágenes en 40 clases de acciones humanas (Stanford 40 Actions).
- Extracción de características visuales mediante el encoder SigLIP 2 Giant congelado (requiere obtenerlo por separado).
- Dos variantes de cabeza: probe lineal (LP) y probe atencional con lector de 32 consultas (AP).
- Reproducibilidad: los pesos exportados coinciden con las salidas del modelo original en tres imágenes de evaluación reales (verificación parcial, no recálculo completo de métricas).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión generativa, audio ni modo thinking.

## Casos de uso

- Línea base para investigación en reconocimiento de acciones: usar los probes como referencia fija para comparar nuevas cabezas o estrategias de adaptación sobre el mismo encoder congelado, sin reentrenar el backbone.
- Evaluación de encoders visuales: medir cuánta información semántica de acciones contiene SigLIP 2 Giant comparando LP y AP sobre el mismo split.
- Prototipado rápido de clasificadores de acciones: cargar el probe AP y el encoder congelado para obtener un clasificador de 40 clases listo para usar en demos o validaciones internas.
- Reproducción de resultados de un paper: verificar la figura 5 de *Revisiting Vision Model Baselines in the Deep Learning Era* con los pesos y la configuración de tarea incluidos.
- Estudio de la brecha lineal vs. atencional: analizar cuánto mejora un lector aprendido frente a una capa lineal en tareas de clasificación fina con encoders grandes.
- Docencia y formación: ejemplo práctico de probing sobre un ViT congelado con pesos y checksums disponibles para reproducir el pipeline.
- Integración en pipelines de anotación asistida: preetiquetar imágenes de acciones humanas para revisión humana, siempre que se respeten los términos de Stanford 40 Actions.

## Benchmarks y rendimiento

Resultados sobre Stanford 40 Actions (Top-1, %), según la model card:

| Probe | Top-1 accuracy (%) |
|---|---:|
| LP (lineal) | 92,86 |
| AP (atencional, 32 consultas, anchura 512) | 96,04 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (Top-5, precisión por clase, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; depende del encoder SigLIP 2 Giant, que debe cargarse aparte. Las cabezas son ligeras (lector de 32 consultas y anchura 512), por lo que su huella es mínima.
- GPU recomendadas: no disponible en la información proporcionada. Para el backbone SigLIP 2 Giant se requiere una GPU con memoria suficiente para un ViT de gran tamaño a resolución 384; no se especifican cifras.
- ¿Cabe en GPU de consumo? No disponible; depende del backbone, no de los probes.
- Opciones de despliegue: carga directa de safetensors con el setup extendido de Vision Model Baselines (https://github.com/gatheluck/VisionModelBaselines); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros probes o clasificadores de acciones sobre Stanford 40 Actions. Como referencia cualitativa, la comparación interna LP vs. AP del propio repo muestra una diferencia de 3,18 puntos porcentuales en Top-1 a favor del probe atencional.

## Limitaciones y advertencias

- El repo no incluye el encoder, el lector preentrenado, el predictor, el código upstream, el estado del optimizador, las imágenes, las etiquetas ni los ficheros de split: hay que obtenerlos por separado.
- La verificación de que los pesos exportados coinciden con el modelo original se hizo solo sobre tres imágenes de evaluación reales; no se recalcularon las métricas completas.
- La licencia MIT cubre únicamente los parámetros de los probes; no se aplica al modelo base (Apache-2.0) ni al dataset Stanford 40 Actions, cuyos términos deben respetarse por separado.
- Los términos de adquisición adicionales de los datos de entrenamiento originales no fueron verificados de forma independiente.
- Riesgo de sesgo: el dataset Stanford 40 Actions tiene una distribución demográfica y de escenas concreta; el clasificador hereda esos sesgos y puede fallar en dominios distintos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitación de idioma: las etiquetas de acciones están en inglés; no hay soporte multilingüe.
- No apto para producción como modelo generativo ni para tareas fuera de la clasificación de las 40 acciones de Stanford.
- El repositorio no tiene descargas ni likes y su fecha de creación es futura respecto a la información habitual, lo que sugiere que puede tratarse de un artefacto de publicación reciente o de metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-action40-probes
- Modelo base SigLIP 2 Giant: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Repositorio Vision Model Baselines: https://github.com/gatheluck/VisionModelBaselines
- Figura 5 del artículo: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Dataset Stanford 40 Actions: https://vision.stanford.edu/Datasets/40actions.html
- Pesos LP: https://huggingface.co/gatheluck/siglip2-giant-action40-probes/blob/main/weights/lp-seed-0.safetensors
- Pesos AP: https://huggingface.co/gatheluck/siglip2-giant-action40-probes/blob/main/weights/ap-seed-0.safetensors
- Configuración de tarea: https://huggingface.co/gatheluck/siglip2-giant-action40-probes/blob/main/task_config.json
