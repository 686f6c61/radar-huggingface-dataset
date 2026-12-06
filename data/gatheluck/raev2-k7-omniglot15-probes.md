# gatheluck/raev2-k7-omniglot15-probes

## Resumen

RAEv2 K7 tokenizer readouts for Omniglot15 es un conjunto de sondas (probes) lineales y atencionales entrenadas sobre características congeladas de DINOv3 ViT-L/16, publicadas por el equipo Vision Model Baselines del autor gatheluck. No se trata de un modelo generativo ni de un clasificador autónomo, sino de artefactos de evaluación: cada fichero contiene los pesos entrenados de una readout (una sonda) que se asigna sobre la base congelada de Meta para medir la calidad de las representaciones del tokenizer K7 en una tarea de clasificación de 1.623 clases.

El propósito es reproducir los resultados de la Figura 5 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*. La tarea Omniglot15 emplea 15 imágenes de entrenamiento y 5 de evaluación por clase, lo que la convierte en un régimen de pocos ejemplos (few-shot) exigente. El tokenizer K7 no es un módulo entrenable: define una interfaz de extracción de características que promedia las salidas de las capas 11, 13, 15, 17, 19, 21 y 23 de DINOv3 ViT-L/16 y añade la media espacial de la última capa seleccionada, excluyendo los tokens CLS y de registro.

La relevancia de esta publicación es metodológica: permite a investigadores verificar de forma independiente cómo se comportan las representaciones de DINOv3 bajo distintas cabezas de lectura, con protocolos, digests y formas de tensor documentados en `task_config.json`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0,0 GB, coherente con ficheros de sondas de pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales (LP) y atencionales (AP) sobre DINOv3 ViT-L/16 congelado; tokenizer K7 de 7 capas |
| Parametros totales | no disponible (los pesos publicados son solo las readouts; la base DINOv3 ViT-L/16 se obtiene por separado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no hay contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

La base es DINOv3 ViT-L/16 en su variante preentrenada `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer con parches de 16x16. Sobre esa base congelada, el tokenizer K7 construye una representación concatenando o combinando las características de las capas 11, 13, 15, 17, 19, 21 y 23 (indexación desde cero), promediándolas y añadiendo la media espacial difundida de la última capa seleccionada. Se excluyen explícitamente los tokens CLS y de registro. El generador de difusión y el decodificador del pipeline original no se utilizan en esta evaluación.

Se publican dos readouts entrenadas por separado con semilla 0: una sonda lineal (LP) y una sonda atencional (AP), ambas entrenadas durante 100 épocas sobre la tarea Omniglot15 (1.623 clases, 15 imágenes de entrenamiento y 5 de evaluación por clase). No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de Omniglot15, ni si hubo RLHF/DPO (no aplica a un modelo de visión de este tipo). La innovación técnica destacable es la interfaz K7 de lectura multicapa y la verificación de exportación: el readout exportado y el modelo de entrenamiento original coincidieron byte a byte en tres ejemplos reales de evaluación, una comprobación distinta de las puntuaciones completas.

## Capacidades

- Clasificación de imágenes en régimen few-shot: 1.623 clases con 15 ejemplos de entrenamiento y 5 de evaluación por clase.
- Extracción de características visuales mediante el tokenizer K7 sobre DINOv3 ViT-L/16 congelado.
- Dos cabezas de lectura evaluables de forma independiente: sonda lineal (LP) y sonda atencional (AP).
- Reproducibilidad verificable: `task_config.json` registra protocolo, interfaz de características, digest de la base, nombres, formas y dtypes de tensores esperados, y digest de fichero.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo thinking ni de visión generativa: el generador de difusión y el decodificador quedan fuera de uso.

## Casos de uso

- Evaluación de representaciones visuales: cargar la base DINOv3 ViT-L/16 congelada y asignar los tensores de la sonda para medir la calidad de las características K7 en Omniglot15, comparando LP frente a AP con las mismas condiciones.
- Reproducción de resultados de artículo: replicar la Figura 5 de *Revisiting Vision Model Baselines in the Deep Learning Era* y las Tablas Suplementarias 27 y 28 con los protocolos documentados.
- Benchmarking de tokenizers alternativos: usar K7 como referencia fija y sustituir la interfaz de extracción para comparar otras combinaciones de capas sobre la misma base y tarea.
- Validación de pipelines de exportación: comprobar que la carga de safetensors y la asignación de parámetros por nombre y forma reproduce el comportamiento del modelo de entrenamiento, apoyándose en la verificación byte a byte documentada.
- Investigación en aprendizaje few-shot: analizar la brecha entre sonda lineal (21,26 % top-1) y sonda atencional (80,44 % top-1) como indicador de la linealidad de las representaciones.
- Auditoría de licencias y atribución: revisar `LICENSE` y `NOTICE` antes de reutilizar la base DINOv3 o los pesos de las sondas en trabajos derivados.

## Benchmarks y rendimiento

Resultados publicados en la model card para Omniglot15 (1.623 clases, 15 train / 5 eval por clase, semilla 0, 100 épocas):

| Readout | Top-1 accuracy (%) | Época | Pesos |
|---|---:|---:|---|
| LP (lineal) | 21,26 | 100 | `weights/lp-seed-0.safetensors` |
| AP (atencional) | 80,44 | 100 | `weights/ap-seed-0.safetensors` |

Las Tablas Suplementarias 27 y 28 del artículo reportan las puntuaciones completas de evaluación; no se incluyen en la información disponible. No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende enteramente de la base DINOv3 ViT-L/16, que debe cargarse por separado (ViT-L, cientos de millones de parámetros, típicamente varios GB en fp16/fp32).
- GPU recomendadas: no disponible en la información proporcionada; al ser una base ViT-L, se requiere una GPU con memoria suficiente para el modelo congelado, habitualmente A100, H100 o RTX 4090 para lotes pequeños.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; depende del tamaño final de la base DINOv3 ViT-L/16 y del lote.
- Opciones de despliegue: no se documentan en la model card; el flujo descrito es cargar la base congelada desde Meta, construir el modelo de evaluación correspondiente y asignar los tensores de la sonda por nombre y forma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RAEv2 K7 readouts (este) | Sondas LP/AP sobre DINOv3 ViT-L/16 | Solo readouts; base aparte | no aplica | LP 21,26 % / AP 80,44 % top-1 en Omniglot15 | DINOv3 License | Hugging Face, 0 descargas |
| DINOv3 ViT-L/16 (`facebook/dinov3-vitl16-pretrain-lvd1689m`) | Vision Transformer base | no disponible en la información | no aplica | no disponible | DINOv3 License | Hugging Face (Meta) |
| Otras readouts del mismo proyecto | Sondas sobre otras interfaces | Solo readouts | no aplica | no disponible | DINOv3 License | Repositorio del proyecto |

No se dispone de datos de benchmarks de alternativas en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar la base DINOv3 ViT-L/16 por separado; sin ella los pesos publicados no son utilizables.
- Solo evalúa la tarea Omniglot15 con 1.623 clases y un protocolo fijo (15 train / 5 eval, semilla 0); no generaliza a otras tareas sin reentrenar la sonda.
- La sonda lineal obtiene solo 21,26 % top-1, lo que evidencia que las representaciones K7 no son linealmente separables en este régimen; no debe interpretarse como capacidad general del modelo base.
- Riesgo de alucinación no aplica (no genera texto), pero sí riesgo de malinterpretar las métricas si se confunden las readouts con un clasificador entrenado de extremo a extremo.
- Restricciones de licencia: DINOv3 License (`license: other`); es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribución, ya que no es una licencia permisiva estándar.
- Sin datos de sesgos, idiomas ni cuantización; el modelo no procesa texto ni audio.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere escasa validación externa hasta la fecha.
- La verificación de exportación se limita a tres ejemplos reales; no sustituye a la evaluación completa de las Tablas Suplementarias 27 y 28.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-omniglot15-probes
- Base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Proyecto y recursos del artículo: https://gatheluck.github.io/VisionModelBaselines/
- Repositorio de código y protocolos: https://github.com/gatheluck/VisionModelBaselines
- Configuración de tarea: `task_config.json` (en el repositorio del modelo)
- Licencia: `LICENSE` (DINOv3 License, en el repositorio del modelo)
- Atribución: `NOTICE` (en el repositorio del modelo)
