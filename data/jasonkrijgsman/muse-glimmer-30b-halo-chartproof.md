# JasonKrijgsman/muse-glimmer-30b-halo-chartproof

## Resumen

Muse-Glimmer-30B Halo ChartProof es un ajuste fino mediante LoRA del modelo base meta-models/Muse-Glimmer-30B, desarrollado por JasonKrijgsman para la competición White Circle Halo (pista `ft-meta`). El ajuste se ha realizado con SFT multimodal sobre el conjunto ChartProof, que empareja 900 gráficos de telemetría renderizados en PNG de 336x224 con los valores de las series temporales ausentes del texto del prompt, de modo que el modelo debe extraerlos visualmente. El objetivo es evaluar la percepción visual real del modelo en tareas de auditoría de SLA sobre gráficos.

El resultado reportado por el autor es un incremento de precisión del 99,67 % en el modelo base al 100,00 % tras el ajuste fino sobre 300 gráficos no vistos, con un control de imagen en blanco que hace caer la precisión al 4,33 %, lo que sugiere que la mejora proviene de la percepción visual y no de sesgos textuales. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA de rango 16 sobre el decodificador y no con los pesos completos del modelo de 30 000 millones de parámetros.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de post-entrenamiento multimodal con LoRA sobre gráficos; por otro, la información pública disponible es muy escasa (sin pipeline declarado, sin idiomas, sin datos de arquitectura del modelo base más allá de su nombre), por lo que muchos campos de la ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-30B; el ajuste es un LoRA de rango 16 sobre el decodificador) |
| Parametros totales | no disponible (el nombre del modelo base sugiere 30B, sin confirmacion en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base meta-models/Muse-Glimmer-30B mediante SFT multimodal con LoRA de rango 16 aplicado al decodificador. El conjunto de entrenamiento, ChartProof, consta de 900 gráficos de telemetría renderizados como PNG de 336x224 píxeles, en los que los valores de las series temporales no aparecen en el texto del prompt y deben inferirse de la imagen. La tarea se enmarca en la auditoría de SLA sobre gráficos (ChartProof SLA auditing), dentro de la pista `ft-meta` de la competición White Circle Halo.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset más allá de los 900 gráficos, ni sobre el uso de RLHF o DPO. El autor reporta una evaluación sobre 300 gráficos no vistos, con una precisión del 99,67 % en el modelo base y del 100,00 % tras el ajuste (+0,33 pp, p = 0,7270), y un control de imagen en blanco que reduce la precisión al 4,33 % (-95,67 pp). Ese control es la evidencia principal de que el modelo utiliza la información visual y no solo el texto del prompt.

## Capacidades

- Percepción visual de gráficos de telemetría renderizados en PNG de baja resolución (336x224).
- Extracción de valores de series temporales a partir de la imagen cuando estos no aparecen en el texto del prompt.
- Auditoría de SLA sobre gráficos: comparación de los valores leídos con umbrales o expectativas.
- Generación de texto y razonamiento multimodal heredados del modelo base Muse-Glimmer-30B (sin detalle en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión adicional, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Auditoría automática de SLA sobre paneles de telemetría: el modelo lee los valores de las series temporales directamente del PNG del gráfico y los contrasta con los umbrales del contrato de nivel de servicio, evitando depender de que el texto del prompt incluya los datos.
- Verificación de informes de monitorización: dado un gráfico renderizado por una herramienta de observabilidad, el modelo extrae los valores y comprueba si la tendencia cumple las expectativas declaradas en el informe.
- Control de calidad de pipelines de visualización: se comparan los valores leídos por el modelo con los datos de origen para detectar gráficos mal renderizados, ejes mal etiquetados o escalas incorrectas.
- Detección de gráficos vacíos o corruptos: el control con imagen en blanco (precisión del 4,33 %) demuestra que el modelo distingue un gráfico con datos de uno sin ellos, lo que sirve para validar la integridad de capturas en un pipeline de ingesta.
- Extracción de métricas para bases de datos: conversión de capturas de paneles de telemetría en registros estructurados cuando no se dispone de acceso a la fuente de datos original.
- Evaluación comparativa de modelos visuales: el par base/ajustado y el control con imagen en blanco conforman un protocolo reproducible para medir si un VLM realmente percibe la información visual.
- Docencia y demostración de post-entrenamiento con LoRA: el adaptador de 0,2 GB permite reproducir el flujo de SFT multimodal sobre un modelo de 30B con recursos moderados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del autor sobre ChartProof SLA auditing:

| Metrica | Modelo base | Modelo ajustado | Diferencia |
|---|---|---|---|
| Precision en 300 graficos no vistos | 99,67 % | 100,00 % | +0,33 pp (p = 0,7270) |
| Precision con imagenes en blanco (control) | no disponible | 4,33 % | -95,67 pp respecto al ajustado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio contiene un adaptador LoRA de 0,2 GB, no los pesos completos; para inferir hay que cargar el modelo base Muse-Glimmer-30B y aplicar el adaptador.
- VRAM estimada para el modelo base: no disponible con precisión; un modelo de 30B en fp16 requiere del orden de 60 GB de VRAM, y en cuantización de 4 bits del orden de 15-20 GB, aunque estos cálculos son estimaciones generales y no datos confirmados para este modelo.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base, cabría esperar A100/H100 para fp16 y GPUs de consumo de gama alta con cuantización, sin confirmación.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (VLM de 30B ajustados para lectura de gráficos) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El ajuste se ha evaluado únicamente en ChartProof SLA auditing: 900 gráficos de entrenamiento y 300 de evaluación, con una resolución fija de 336x224; no hay evidencia de generalización a otros tipos de gráfico, resoluciones o dominios.
- La mejora reportada (+0,33 pp) tiene un p-valor de 0,7270, es decir, no es estadísticamente significativa; el modelo base ya alcanzaba el 99,67 %, por lo que el margen de mejora era mínimo.
- El control con imagen en blanco (4,33 %) demuestra dependencia de la imagen, pero no descarta otros sesgos del conjunto de datos ni atajos visuales específicos de ChartProof.
- Riesgo de alucinación en la lectura de valores numéricos fuera de la distribución de entrenamiento; no hay datos sobre este comportamiento.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe.
- Longitud de contexto: no disponible.
- Uso comercial: la licencia es apache-2.0, pero debe verificarse también la licencia del modelo base meta-models/Muse-Glimmer-30B, que no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-13; se trata de un artefacto de competición sin validación externa.
- No se declara pipeline ni idiomas en los metadatos de Hugging Face, lo que limita la integración automática en herramientas que dependen de esos campos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonKrijgsman/muse-glimmer-30b-halo-chartproof
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B (referenciado en la model card; no verificado en la búsqueda)
- Competición White Circle Halo: no disponible
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
