# gatheluck/vjepa21-vitg-nyuv2-attentive-probe-rank0

## Resumen

V-JEPA 2.1 ViT-g/16 attentive probe para NYU Depth V2 es un cabezal de lectura (probe) entrenado sobre las características congeladas del codificador de vídeo V-JEPA 2.1 ViT-g/16 de Meta, con el objetivo de estimar profundidad monoculares sobre el conjunto de datos NYU Depth V2. Lo publica el equipo Vision Model Baselines de gatheluck como parte de la evaluación "Basic Five" del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era". No es un modelo generativo ni un modelo de lenguaje: es un artefacto de evaluación que demuestra qué rendimiento se obtiene al congelar un backbone visual de última generación y entrenar únicamente un probe ligero.

El repositorio contiene tres ficheros de pesos (uno por semilla: 0, 1 y 2) con los parámetros de la tarea aprendidos en el rango 0 de un entrenamiento distribuido de ocho rangos. Cada fichero incluye 18 tensores y debe combinarse con el checkpoint oficial de V-JEPA 2.1 ViT-g/16 a 384 px, que se descarga por separado desde el repositorio de Facebook Research. La licencia MIT cubre solo los readouts y la documentación; el codificador y el dataset conservan sus propios términos.

Su relevancia es metodológica: sirve como línea base reproducible para comparar backbones visuales en una tarea densa (predicción de profundidad) con protocolo fijo, métrica clara (RMSE en metros) y control de varianza entre semillas. El RMSE medio reportado es de 0,47290 ± 0,00143 m, con valores por semilla entre 0,47177 y 0,47451 m.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Probe atencional sobre codificador V-JEPA 2.1 ViT-g/16 congelado |
| Parámetros totales | No disponible (el probe exportado contiene 18 tensores; el recuento total no se especifica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224 × 224 para el probe, codificador a 384 px) |
| Tipos de cuantización | No disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (solo readouts y documentación; codificador y dataset con sus propios términos) |
| Formato de pesos | safetensors (weights/seed-0.safetensors, seed-1.safetensors, seed-2.safetensors) |

## Arquitectura y entrenamiento

El modelo es un probe atencional (attentive probe) que opera sobre las características congeladas del `target_encoder` de V-JEPA 2.1 ViT-g/16. El backbone es un Vision Transformer de tipo gigante con parches de 16 px, preentrenado por Meta con objetivos de predicción en el espacio latente sobre vídeo (JEPA). Durante el entrenamiento del probe, el codificador permanece completamente congelado: solo se optimizan los parámetros de la tarea, lo que convierte este artefacto en una medida directa de la calidad de las representaciones del backbone.

El entrenamiento se ejecutó en ocho rangos distribuidos y el repositorio exporta únicamente el estado del rango 0. La configuración de la tarea (`task_config.json`) documenta el checksum del checkpoint, el protocolo, el tamaño de entrada, los nombres y formas de los tensores y los checksums de los ficheros. Se entrenaron tres semillas independientes para estimar la variabilidad. La verificación realizada compara los ficheros exportados con el modelo guardado del rango 0 sobre tres imágenes reales por semilla: los 224 × 224 valores de profundidad coinciden exactamente en todas las imágenes. No se ha realizado una evaluación completa de cada fichero exportado de forma aislada, lo que constituye una limitación declarada por el autor.

## Capacidades

- Estimación de profundidad monocular densa sobre imágenes de interior, en el dominio de NYU Depth V2.
- Extracción de mapas de profundidad a resolución 224 × 224 a partir de la salida del codificador V-JEPA 2.1 ViT-g/16.
- Evaluación reproducible de representaciones visuales congeladas: tres semillas con métricas originales documentadas.
- Uso como línea base en comparativas de backbones visuales dentro del protocolo "Basic Five".
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No incluye modo thinking, visión generativa, audio ni otras modalidades más allá de la entrada visual y la salida de profundidad.

## Casos de uso

- Evaluación de backbones visuales: el probe permite medir la calidad de las representaciones de V-JEPA 2.1 ViT-g/16 en una tarea densa con protocolo fijo, usando el RMSE en metros como métrica comparable entre arquitecturas.
- Reproducción de líneas base académicas: investigadores que replican el trabajo "Revisiting Vision Model Baselines in the Deep Learning Era" pueden cargar los tres ficheros de semilla y contrastar sus resultados con los valores publicados (0,47290 ± 0,00143 m).
- Selección de codificadores para pipelines de percepción: antes de invertir en fine-tuning completo de un backbone, se puede entrenar este probe ligero para estimar el techo de rendimiento en profundidad.
- Prototipado de profundidad en robótica de interior: el modelo produce mapas de profundidad densos sobre escenas de interior similares a NYU Depth V2, útiles para navegación o manipulación en entornos controlados.
- Docencia y formación: sirve como ejemplo mínimo y verificable de cómo se entrena y exporta un probe atencional sobre características congeladas, con 18 tensores y comprobaciones de integridad documentadas.
- Auditoría de artefactos de investigación: la verificación sobre tres imágenes por semilla y los checksums del `task_config.json` permiten validar la integridad de la exportación antes de integrarla en un pipeline mayor.

## Benchmarks y rendimiento

| Semilla | RMSE de profundidad (m), ejecución original |
|---:|---:|
| 0 | 0,47241 |
| 1 | 0,47451 |
| 2 | 0,47177 |
| Media ± desviación típica muestral | 0,47290 ± 0,00143 |

Menor es mejor. Los valores corresponden a la evaluación distribuida original de ocho rangos; no se ha evaluado cada fichero exportado de forma aislada. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del codificador V-JEPA 2.1 ViT-g/16 (no incluido) y del probe (18 tensores), no del probe por sí solo.
- GPU recomendadas: no especificadas. El codificador ViT-g/16 a 384 px requiere una GPU con memoria suficiente para el backbone completo; el probe añade una sobrecarga mínima.
- ¿Cabe en GPU de consumo? No disponible. El probe en sí es diminuto, pero el codificador debe evaluarse por separado.
- Opciones de despliegue: carga mediante `safetensors.torch.load_file` y copia por nombre y forma en el probe correspondiente del repositorio de V-JEPA 2.1. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 attentive probe (NYU Depth V2) | No disponible (probe de 18 tensores + backbone ViT-g/16) | Imagen 224 × 224 (codificador a 384 px) | Profundidad monocular | MIT (solo readouts) | Hugging Face (gatheluck) |
| Otros probes del mismo equipo ("Basic Five") | No disponible | No disponible | Diversas tareas visuales | MIT | Colección en Hugging Face |
| Backbones visuales alternativos (p. ej. DINOv2, CLIP) | No disponible en esta ficha | No disponible | Representaciones visuales generales | Sus propios términos | Hugging Face / repos oficiales |

No se dispone de datos comparativos de rendimiento entre este probe y alternativas en la información proporcionada. La comparación debe hacerse contra los demás checkpoints de la colección "Revisiting Vision Model Baselines in the Deep Learning Era", que comparten protocolo y métrica.

## Limitaciones y advertencias

- El repositorio no incluye el codificador: es obligatorio descargar por separado el checkpoint de V-JEPA 2.1 ViT-g/16 y seleccionar el estado `target_encoder`.
- Solo se exporta el estado del rango 0 de un entrenamiento de ocho rangos; no se ha evaluado cada fichero de forma aislada, solo verificado contra el modelo guardado del rango 0 en tres imágenes por semilla.
- La licencia MIT cubre únicamente los readouts y la documentación; el codificador y el dataset NYU Depth V2 tienen sus propios términos de uso, que deben respetarse.
- El dominio de aplicación está acotado a escenas de interior similares a NYU Depth V2; el rendimiento fuera de ese dominio no está caracterizado.
- No es un modelo generativo ni de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- Riesgo de sesgo y alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la predicción de profundidad puede fallar en superficies reflectantes, transparentes o con iluminación atípica, como es habitual en estimadores monofocales.
- El tamaño del repositorio es de 0,0 GB y no hay descargas ni likes registrados, lo que sugiere un artefacto de investigación sin validación comunitaria amplia.
- Para uso en producción se recomienda validar el probe sobre un conjunto propio y comprobar la integridad de los tensores con los checksums del `task_config.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-nyuv2-attentive-probe-rank0
- Proyecto "Revisiting Vision Model Baselines in the Deep Learning Era": https://gatheluck.github.io/VisionModelBaselines/
- Colección de checkpoints relacionados: https://huggingface.co/collections/gatheluck/revisiting-vision-model-baselines-in-the-deep-learning-era-6b0fa1bf48896fd08f76a11c
- Checkpoints preentrenados de V-JEPA 2.1 (Meta): https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Configuración de la tarea: task_config.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Atribución: NOTICE (en el repositorio del modelo)
