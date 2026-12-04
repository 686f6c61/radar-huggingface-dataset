# gatheluck/siglip2-giant-kuzushiji-kanji-probes

## Resumen

Este repositorio contiene dos clasificadores (probes) entrenados sobre el codificador de visión SigLIP 2 Giant de Google, congelado, para la tarea de clasificación de caracteres japoneses Kuzushiji-Kanji. No es un modelo generativo ni un modelo de lenguaje: es un par de cabezales de clasificación (uno lineal y otro con atención) que demuestran el rendimiento de las representaciones internas de SigLIP 2 en una tarea de reconocimiento de escritura histórica japonesa con 1.966 clases.

El desarrollador es el equipo Vision Model Baselines de gatheluck. El interés práctico reside en la comparación entre dos estrategias de sondeo: un probe lineal sobre el vector pooled de 1.536 dimensiones alcanza un 1,93% de top-1, mientras que un probe atencional con 32 queries aprendidas y 8 cabezas alcanza un 69,58% sobre el mismo encoder congelado. Esa diferencia de más de 67 puntos porcentuales ilustra hasta qué punto las representaciones globales pooled de SigLIP 2 pierden información espacial relevante para caracteres complejos, y por qué los mecanismos de atención sobre tokens de parche resultan necesarios.

El modelo base es SigLIP 2 Giant con patch de 16 píxeles y resolución de entrada de 384 (aunque los probes consumen 224x224). El repositorio pesa 0,0 GB porque solo contiene los tensores entrenables de los cabezales, no los pesos del codificador, que deben obtenerse por separado de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de visión SigLIP 2 Giant (ViT) congelado + probe lineal o probe atencional |
| Parametros totales | No disponible (solo se distribuyen los parametros del probe; el encoder se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 224x224 píxeles) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (la tarea es clasificación de caracteres japoneses Kuzushiji) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El probe lineal aplica una capa entrenada sobre el vector pooled MAP de 1.536 dimensiones, previamente normalizado en L2. El probe atencional proyecta los tokens de parche finales a anchura 512, aplica un bloque de atención cruzada y MLP con normalización previa a la capa, con 32 queries aprendidas y 8 cabezas, promedia las salidas de las queries y aplica el clasificador entrenado. Ambos probes consumen entradas de 224x224 con la normalización original de SigLIP (media y desviación típica de 0,5 por canal RGB).

El entrenamiento se realizó sobre 126.551 imágenes de entrenamiento con semilla 0 y el codificador SigLIP 2 Giant congelado, durante 100 épocas. La evaluación registrada usó 9.830 imágenes y 1.966 clases. El experimento histórico empleó una partición preparada con 1.966 categorías compartidas entre entrenamiento y validación: se conservaron las carpetas de caracteres con al menos seis ejemplos, se ordenaron lexicográficamente y, dentro de cada clase, los cinco primeros nombres de fichero en orden léxico formaron la validación y el resto el entrenamiento. El entrenador original usó ocho procesos DDP sincronizados y evaluó en el rango 0. La exportación de tensores se verificó byte a byte contra el checkpoint de entrenamiento, y con el codificador oficial fijo tanto el checkpoint fuente como el probe recargado produjeron logits idénticos en las 1.966 clases sobre tres imágenes de evaluación reales de clases distintas.

## Capacidades

- Clasificación de imágenes en 1.966 clases de caracteres japoneses Kuzushiji-Kanji.
- Extracción de características visuales mediante el codificador SigLIP 2 Giant congelado.
- Dos variantes de sondeo: lineal (LP) y atencional (AP) sobre tokens de parche.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta visión general más allá de la clasificación entrenada.
- Capacidades multilingües: no aplica; la tarea es específica de caracteres japoneses históricos.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Digitalización de archivos históricos japoneses: el probe atencional puede clasificar caracteres Kuzushiji en imágenes de manuscritos escaneados, con un 69,58% de top-1 sobre 1.966 clases, útil como primer filtro en pipelines de transcripción asistida.
- Investigación en representaciones de modelos de visión: el par LP/AP permite estudiar cuánta información espacial retiene el pooled global frente a la atención sobre parches, con una diferencia medible de 67,65 puntos porcentuales.
- Benchmark de codificadores de visión: sirve como tarea de comparación extendida (Figura 5 del proyecto Vision Model Baselines) para evaluar otros encoders sobre el mismo split preparado.
- Clasificación de glifos en catálogos de colecciones: con 1.966 categorías, puede etiquetar automáticamente recortes de caracteres en bases de datos de patrimonio documental.
- Prototipado rápido con encoder congelado: al no requerir reentrenamiento del codificador, el probe atencional se puede adaptar a nuevas particiones de clases con coste computacional bajo.
- Verificación de pipelines de exportación de pesos: el repositorio incluye configuración de tarea con checksums SHA-256 y un procedimiento de recarga reproducible, útil como referencia para validar despliegues de probes.

## Benchmarks y rendimiento

| Probe | Top-1 accuracy | Checkpoint |
|---|---:|---|
| Lineal (LP) | 1,93% | linear-seed-0.safetensors |
| Atencional (AP) | 69,58% | attentive-seed-0.safetensors |

Los resultados corresponden a la evaluación de la época final tras 100 épocas sobre el split preparado de 1.966 clases. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del codificador SigLIP 2 Giant, que debe cargarse aparte y es el componente dominante en memoria.
- GPU recomendadas: no disponible; el codificador Giant requiere previsiblemente GPU de gama alta (A100, H100) para inferencia cómoda, aunque este dato no se confirma en la model card.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga manual con PyTorch y safetensors según el código de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros probes o clasificadores sobre Kuzushiji-Kanji.

## Limitaciones y advertencias

- El probe lineal tiene un rendimiento muy bajo (1,93% top-1); solo el probe atencional es utilizable en la práctica.
- Los resultados aplican al split preparado de 1.966 clases, no a las 3.832 categorías del dataset original; no son directamente comparables con métricas sobre el conjunto completo.
- El repositorio no incluye el codificador ni las imágenes; sin el checkpoint oficial fijo de SigLIP 2 Giant los pesos no son utilizables.
- Riesgo de sobreajuste a la partición concreta: la selección de clases y la división train/val dependen de un orden lexicográfico y de un umbral de seis ejemplos por clase.
- La licencia MIT cubre solo los parámetros entrenados por el equipo; el dataset Kuzushiji se distribuye bajo CC BY-SA 4.0 y el codificador base tiene sus propias condiciones.
- No hay información sobre sesgos, alucinación (no aplica a clasificación) ni comportamiento fuera de la tarea entrenada.
- Uso comercial: permitido por MIT para los probes, pero sujeto a las licencias del encoder y del dataset subyacentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-kuzushiji-kanji-probes
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Checkpoint fijo del encoder: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines (Figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Dataset Kuzushiji (KMNIST): https://github.com/rois-codh/kmnist#license
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- DOI del dataset original: https://doi.org/10.20676/00000341
