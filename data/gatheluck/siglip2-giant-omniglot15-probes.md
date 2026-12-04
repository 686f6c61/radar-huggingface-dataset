# gatheluck/siglip2-giant-omniglot15-probes

## Resumen

SigLIP 2 Giant probes for Omniglot15 es un conjunto de dos clasificadores lineales y atencionales entrenados sobre el codificador visual congelado de Google SigLIP 2 Giant (variante opt-patch16-384). Lo desarrolla el equipo Vision Model Baselines (cuenta gatheluck) como parte de un proyecto comparativo de baselines de visión, y su función es servir de sonda de evaluación (probe) sobre representaciones congeladas para la tarea Omniglot15: clasificación supervisada de caracteres manuscritos con 15 ejemplos de entrenamiento y cinco de evaluación por clase.

El modelo no es un generador ni un modelo de lenguaje: es un artefacto de evaluación que mide la calidad de las representaciones del codificador SigLIP 2 Giant en un régimen de pocos ejemplos (few-shot). Resulta relevante para investigadores que quieran reproducir comparativas de codificadores visuales sin reentrenar el backbone, ya que los pesos publicados son únicamente las capas entrenables (probe) y el codificador se obtiene por separado.

La tarea cubre 1.623 caracteres de Omniglot, con 24.345 ejemplos de entrenamiento y 8.115 de validación. El probe lineal alcanza un 34,87 % de top-1 y el atencional un 80,86 %, lo que evidencia la diferencia entre una sonda lineal y una sonda con atención sobre tokens de parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Probe sobre codificador visual SigLIP 2 Giant (ViT con patch 16 y resolución 384); sonda lineal y sonda atencional con cross-attention/MLP |
| Parametros totales | No disponible (solo se publican los tensores entrenables del probe; el codificador base se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de 224 × 224 píxeles |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (tarea de clasificación de caracteres, no lingüística) |
| Licencia | MIT |
| Formato de pesos | safetensors (linear-seed-0.safetensors y attentive-seed-0.safetensors) |

## Arquitectura y entrenamiento

El backbone es SigLIP 2 Giant opt-patch16-384 de Google, un transformer de visión con parches de 16 × 16 y resolución nativa de 384, aunque los probes consumen la imagen reescalada a 224 × 224 con la normalización original de SigLIP (media y desviación estándar de 0,5 por canal RGB). El codificador permanece congelado durante todo el entrenamiento; solo se entrenan las capas del probe.

Se publican dos variantes. La sonda lineal aplica una capa lineal entrenada sobre la característica MAP pooled de 1.536 dimensiones, previamente normalizada en L2. La sonda atencional proyecta los últimos tokens de parche a anchura 512, aplica un bloque de cross-attention/MLP con pre-layer normalization, 32 queries aprendidas y ocho cabezas, promedia las salidas de las queries y aplica el clasificador entrenado. Ambas se entrenaron 100 épocas con semilla 0 sobre 24.345 ejemplos de los 1.623 caracteres de Omniglot y se evaluaron sobre 8.115 ejemplos reservados de escritura manuscrita de las mismas clases. El orden de salida se obtiene ordenando lexicográficamente las claves de clase (prefijo de cuatro dígitos, alfabeto y carácter unidos por guiones bajos); dentro de cada clase, los 15 primeros nombres ordenados son entrenamiento y los cinco últimos evaluación.

## Capacidades

- Clasificación de imágenes de caracteres manuscritos en 1.623 clases de Omniglot, en régimen few-shot (15 ejemplos de entrenamiento por clase).
- Extracción de representaciones visuales mediante el codificador SigLIP 2 Giant congelado (característica MAP pooled de 1.536 dimensiones).
- Dos cabezas alternativas: lineal (LP) y atencional con 32 queries y ocho cabezas (AP).
- Evaluación reproducible de codificadores visuales congelados mediante probes.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Evaluación de codificadores visuales: usar los probes como referencia para medir si un nuevo backbone mejora las representaciones congeladas en clasificación de caracteres con pocos ejemplos, comparando contra el 34,87 % (LP) y el 80,86 % (AP) publicados.
- Reproducción de la figura 5 del proyecto Vision Model Baselines: cargar los safetensors con el codificador fijado en el commit indicado y replicar la comparativa extendida de tareas.
- Investigación en aprendizaje few-shot: analizar la brecha entre sonda lineal y sonda atencional como indicador de cuánta información no lineal contienen las representaciones de SigLIP 2 Giant.
- Clasificación de glifos y manuscritos en digitalización de archivos: con el codificador y el probe atencional, etiquetar caracteres de alfabetos raros en colecciones con pocos ejemplos anotados por clase.
- Benchmark interno de pipelines de visión: integrar el par de probes como test de regresión al actualizar versiones del codificador o cambiar el preprocesado de imagen.
- Docencia y experimentación con probes: el código de carga y la configuración de tensores (task_config.json con nombres, formas, dtypes y checksums SHA-256) permiten montar prácticas reproducibles sobre transferencia con backbone congelado.
- Verificación de exportación de pesos: el procedimiento de comparación byte a byte y de logits idénticos sirve como plantilla para auditar exportaciones de modelos propios.

## Benchmarks y rendimiento

| Probe | Precisión top-1 en validación | Checkpoint |
|---|---:|---|
| Lineal (LP) | 34,87 % | linear-seed-0.safetensors |
| Atencional (AP) | 80,86 % | attentive-seed-0.safetensors |

Los valores corresponden a la evaluación de la última época tras 100 épocas de entrenamiento, con semilla 0, sobre 8.115 ejemplos reservados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; depende del codificador SigLIP 2 Giant, que en precisión fp16 requiere del orden de decenas de GB y en fp32 más aún. Los probes en sí ocupan muy poco (repo de 0,0 GB según Hugging Face).
- GPU recomendadas: A100 o H100 para el codificador en fp16; el probe atencional añade un bloque ligero de cross-attention que no cambia sustancialmente el perfil.
- GPU de consumo: no cabe con holgura en una RTX 4090 de 24 GB en fp16 si se carga el codificador Giant completo; sería necesario cuantizar o usar técnicas de offloading, no documentadas en la información disponible.
- Opciones de despliegue: carga con PyTorch y safetensors según el código de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto / entrada | Rendimiento en Omniglot15 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-omniglot15-probes (LP) | SigLIP 2 Giant opt-patch16-384 | 224 × 224 | 34,87 % top-1 | MIT | Hugging Face |
| gatheluck/siglip2-giant-omniglot15-probes (AP) | SigLIP 2 Giant opt-patch16-384 | 224 × 224 | 80,86 % top-1 | MIT | Hugging Face |
| Otros probes del mismo proyecto Vision Model Baselines | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- Los pesos publicados son solo los tensores entrenables del probe; el codificador SigLIP 2 Giant debe obtenerse por separado del repositorio de Google en el commit fijado.
- El rendimiento está ligado a la tarea Omniglot15 (15 ejemplos de entrenamiento y cinco de evaluación por clase) y al split concreto descrito; no debe extrapolarse a otras tareas de clasificación sin reentrenar el probe.
- La sonda lineal obtiene solo un 34,87 % de top-1, insuficiente para uso en producción directa; la sonda atencional (80,86 %) sigue dejando un margen de error considerable.
- Riesgo de sesgo por el dataset Omniglot: los alfabetos y estilos de escritura representados condicionan la generalización a otros conjuntos de glifos.
- El orden de salida de las 1.623 clases depende del orden lexicográfico de las claves; un error en la construcción de claves produce etiquetas incorrectas.
- La verificación de exportación cubrió tres imágenes de validación de clases distintas y seis bitmaps en escala de grises; no es una validación exhaustiva de todo el conjunto.
- Licencia MIT para los parámetros entrenados por el equipo; el codificador y el dataset tienen sus propias licencias (el NOTICE incluye la licencia MIT del repositorio oficial de Omniglot).

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-omniglot15-probes
- Codificador base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines (figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Repositorio oficial de Omniglot: https://github.com/brendenlake/omniglot/tree/057f034baf2ecb8530bc5710e5a23584d2a519cc
