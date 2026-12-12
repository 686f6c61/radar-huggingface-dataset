# gatheluck/vjepa21-vitg-imagenet1k-attentive-probe-rank0

## Resumen

V-JEPA 2.1 ViT-g/16 attentive probe para ImageNet-1K es un conjunto de tres sondas de evaluación (attentive probes) entrenadas sobre las características congeladas del codificador de visión V-JEPA 2.1 ViT-g/16 a resolución de 384 píxeles. Lo publica el equipo Vision Model Baselines (cuenta `gatheluck`) como parte del estudio "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es establecer líneas base reproducibles para la evaluación de modelos de visión.

El artefacto no es un modelo generativo ni un codificador autónomo: es un readout ligero (19 tensores por semilla) que se acopla al `target_encoder` del checkpoint oficial de Meta V-JEPA 2.1, que debe descargarse por separado. Su relevancia es metodológica: proporciona métricas de referencia (top-1 en ImageNet-1K) para comparar codificadores de visión congelados bajo un protocolo común, con tres semillas para estimar la varianza del entrenamiento de la sonda.

El repositorio ocupa 0,1 GB e incluye los pesos en safetensors, la configuración de la tarea (`task_config.json`) con checksums del checkpoint y de los tensores, y la documentación de atribución. La licencia MIT cubre únicamente los readouts y la documentación; el codificador y el dataset conservan sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Attentive probe (readout con atención) sobre codificador ViT-g/16 congelado de V-JEPA 2.1 |
| Parametros totales | 19 tensores en el fichero de sonda; parametros del codificador ViT-g/16 no disponibles en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagenes a 384 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (solo readouts y documentacion; el codificador y el dataset tienen terminos propios) |
| Formato de pesos | safetensors (`weights/seed-0.safetensors`, `seed-1`, `seed-2`) |

## Arquitectura y entrenamiento

La sonda es un attentive probe: un módulo de atención que agrega los tokens de salida del codificador ViT-g/16 congelado y produce logits sobre las 1.000 clases de ImageNet-1K. El codificador subyacente es V-JEPA 2.1 ViT-g/16 de Meta, un modelo de visión basado en predicción conjunta de embeddings (JEPA) preentrenado de forma autosupervisada, que aquí se usa exclusivamente como extractor de características sin ajuste fino.

El entrenamiento de las sondas se realizó sobre el conjunto de entrenamiento completo de ImageNet-1K, con tres semillas (0, 1 y 2) en ejecuciones distribuidas de ocho rangos. El fichero publicado corresponde a los parámetros de tarea guardados en el rango 0. La validación realizada por los autores consistió en comparar los logits de las 1.000 clases en tres imágenes reales por semilla contra el modelo guardado en el rango 0, con coincidencia exacta en todas ellas; no se ha ejecutado una evaluación completa del fichero exportado de forma aislada.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K a partir de características congeladas de V-JEPA 2.1 ViT-g/16.
- Extracción de representaciones visuales mediante el codificador subyacente (fuera del alcance del readout publicado).
- Evaluación reproducible de codificadores de visión: tres semillas permiten estimar la variabilidad del entrenamiento de la sonda.
- Verificación de integridad: `task_config.json` documenta checksums del checkpoint, protocolo, tamaño de entrada, nombres y formas de tensores, y checksums de fichero.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un artefacto de visión para una única tarea de clasificación.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Línea base de clasificación en ImageNet-1K: cargar el codificador V-JEPA 2.1 ViT-g/16 congelado, acoplar la sonda por nombre y forma de tensor, y obtener top-1 de referencia para comparar con otros codificadores bajo el mismo protocolo.
- Reproducción de resultados del estudio "Revisiting Vision Model Baselines": usar las tres semillas para replicar la media y desviación típica publicadas (81,38733 ± 0,13163) y contrastar la variabilidad entre ejecuciones.
- Auditoría de checkpoints de terceros: el `task_config.json` con checksums permite verificar que el codificador descargado coincide con el usado en el entrenamiento antes de evaluar.
- Evaluación de robustez de codificadores: sustituir el codificador por otras variantes ViT y reentrenar la sonda con el mismo protocolo para aislar el efecto del preentrenamiento en el rendimiento final.
- Docencia e investigación en representaciones autosupervisadas: ejemplo mínimo y ligero (0,1 GB) de cómo evaluar características congeladas sin ajuste fino del backbone.
- Integración en pipelines de benchmarking de visión: el formato safetensors y la estructura de 19 tensores facilitan la carga programática y la comparación automatizada entre modelos.

## Benchmarks y rendimiento

| Semilla | Top-1 en ImageNet-1K (%) |
|---:|---:|
| 0 | 81,28750 |
| 1 | 81,53650 |
| 2 | 81,33800 |
| Media ± desviación típica muestral | 81,38733 ± 0,13163 |

Métricas de la ejecución distribuida original, según la model card. No se ha realizado una evaluación completa de cada fichero exportado de forma aislada. No se proporcionan resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de visión.

## Requisitos de hardware

- VRAM estimada para la sonda: mínima (fichero de 0,1 GB); el consumo real lo determina el codificador ViT-g/16, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; para el codificador ViT-g/16 a 384 px se requiere una GPU con memoria suficiente para el forward pass a ese tamaño de entrada.
- GPU de consumo: no confirmado; depende del codificador, no de la sonda.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Top-1 ImageNet-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 attentive probe (este) | Sonda sobre codificador congelado | 19 tensores | no aplica | 81,38733 ± 0,13163 | MIT (solo readout) | Hugging Face |
| Otras sondas del mismo estudio (Basic Five) | Sondas sobre codificadores congelados | no disponible | no aplica | no disponible en esta ficha | MIT | Colección `gatheluck` en Hugging Face |
| Codificadores ViT-g/16 supervisados | Backbone completo | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El artefacto no es autónomo: requiere descargar por separado el checkpoint V-JEPA 2.1 ViT-g/16 384 px de Meta y seleccionar el estado `target_encoder`.
- Solo se ha verificado la coincidencia de logits en tres imágenes por semilla; no hay evaluación completa del fichero exportado de forma aislada, por lo que el rendimiento en producción debe validarse.
- La licencia MIT cubre únicamente los readouts y la documentación; el codificador y el dataset ImageNet-1K mantienen sus propios términos, que deben revisarse para uso comercial.
- Sesgos: no documentados en la información disponible; al entrenarse sobre ImageNet-1K, hereda los sesgos de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la sonda puede producir clasificaciones erróneas con alta confianza en clases visualmente ambiguas.
- Limitación de dominio: entrenada exclusivamente para las 1.000 clases de ImageNet-1K; no generaliza a otras taxonomías sin reentrenamiento.
- Sin soporte de texto, audio, tool calling ni agentes; no debe evaluarse con métricas de modelos de lenguaje.
- No se documentan limitaciones de contexto o idioma porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-imagenet1k-attentive-probe-rank0
- Pesos: https://huggingface.co/gatheluck/vjepa21-vitg-imagenet1k-attentive-probe-rank0/tree/main/weights
- Configuración de la tarea: https://huggingface.co/gatheluck/vjepa21-vitg-imagenet1k-attentive-probe-rank0/blob/main/task_config.json
- Estudio "Revisiting Vision Model Baselines in the Deep Learning Era": https://gatheluck.github.io/VisionModelBaselines/
- Checkpoints de V-JEPA 2.1: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Colección de checkpoints relacionados: https://huggingface.co/collections/gatheluck/revisiting-vision-model-baselines-in-the-deep-learning-era-6b0fa1bf48896fd08f76a11c
