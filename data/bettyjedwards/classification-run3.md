# bettyjedwards/classification-run3

## Resumen

`bettyjedwards/classification-run3` es un prototipo de investigación de tipo CLIP orientado a tareas de clasificación, publicado por el usuario bettyjedwards en Hugging Face. El repositorio incluye una implementación propia en Python (`run.py`), una configuración de arquitectura (`config.json`), una receta de entrenamiento por defecto (`training_args.json`) y un checkpoint de inicialización (`model.safetensors`) destinado a pruebas de humo, no a evaluación de rendimiento.

La arquitectura declarada es CLIP a escala "giant", con atención estándar, fusión mediante co-atención, activación ReLU y normalización InstanceNorm. Los metadatos del Hub indican 24.832 parámetros de pesos completos, lo que sugiere que el checkpoint incluido es de tamaño reducido pese a la etiqueta "giant" en la model card.

El modelo es relevante únicamente como punto de partida experimental: el autor indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido entrenado ni auditado. No dispone de descargas ni likes, y su fecha de creación figura como 2026-12-16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (atención estándar, fusión co-atención, activación ReLU, normalización InstanceNorm) |
| Parametros totales | 24.832 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CLIP con atención estándar y fusión por co-atención, según la tabla de arquitectura de la model card. La escala declarada es "giant", aunque los metadatos del Hub reportan 24.832 parámetros totales, una cifra muy inferior a la de un CLIP giant convencional; esta discrepancia no está explicada en la documentación disponible.

La receta de entrenamiento por defecto usa el optimizador Adam con un schedule exponencial. El autor aclara que estos valores son puntos de partida del script y no evidencia de un entrenamiento completado. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El checkpoint `model.safetensors` se presenta como inicialización válida para pruebas de humo, no como un checkpoint entrenado.

## Capacidades

- Clasificación: el modelo está orientado a tareas de clasificación mediante representaciones CLIP.
- Fusión multimodal: la co-atención sugiere soporte para combinar dos modalidades (típicamente imagen y texto en CLIP), aunque la model card no detalla las modalidades concretas.
- Generación de texto: no disponible; CLIP no es un modelo generativo de lenguaje.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Pruebas de humo de pipelines de clasificación: el checkpoint de inicialización permite verificar que el código de carga, preprocesado e inferencia funciona antes de entrenar con datos reales.
- Prototipado de investigación en clasificación multimodal: la implementación propia en `run.py` sirve como base para experimentar con variantes de co-atención y normalización.
- Evaluación comparativa de baselines: el autor propone entrenar todos los baselines con la misma exposición de datos, presupuesto de ajuste y semillas aleatorias, lo que convierte este repositorio en un punto de partida para experimentos controlados.
- Docencia y formación: el repositorio documenta configuración, receta de entrenamiento y formato de archivos, útil para explicar el flujo completo de un experimento de clasificación con CLIP.
- Integración en pipelines de CI para validar adaptadores: al requerir un adaptador explícito para APIs de carga automática, puede usarse para probar integraciones personalizadas.
- Desarrollo de clasificadores específicos de dominio: tras entrenar el checkpoint con un split etiquetado propio, podría emplearse en tareas de clasificación de imágenes o pares imagen-texto, siempre que se documenten los resultados por separado de los valores por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint incluido no ha sido entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 24.832 parámetros, el checkpoint de inicialización ocuparía una fracción mínima de VRAM (del orden de kilobytes en fp32), pero no se documenta el requisito para un modelo entrenado a escala "giant".
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el checkpoint de inicialización cabe en cualquier GPU de consumo e incluso en CPU; no hay datos para un modelo entrenado.
- Opciones de despliegue: el autor indica que, al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bettyjedwards/classification-run3 | 24.832 (metadatos Hub) | no disponible | sin benchmarks publicados | BSD-3-Clause | Hugging Face, 0 descargas |
| CLIP (OpenAI) | hasta ~430M (ViT-L/14) | 77 tokens de texto | benchmarks públicos en ImageNet, etc. | MIT (según versión) | Hugging Face, ampliamente usado |
| OpenCLIP | 86M–2.5B según variante | 77 tokens de texto | benchmarks públicos en zero-shot | MIT / Apache-2.0 según variante | Hugging Face, laion/CLIP |

La comparativa se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El checkpoint incluido no ha sido entrenado ni auditado para robustez, equidad o transferencia de dominio.
- No se han publicado métricas de rendimiento; cualquier uso en producción requeriría entrenamiento y evaluación propios.
- La discrepancia entre la escala declarada ("giant") y los 24.832 parámetros de los metadatos del Hub no está explicada y debe verificarse antes de asumir capacidades.
- La implementación es personalizada y requiere un adaptador explícito para APIs de carga automática, lo que añade fricción de integración.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La licencia BSD-3-Clause permite uso comercial, pero el autor recomienda revisar por separado los términos de los datos externos utilizados.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por la comunidad.
- La fecha de creación (2026-12-16) es posterior a la fecha actual en el momento de redactar esta ficha; debe confirmarse la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bettyjedwards/classification-run3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
