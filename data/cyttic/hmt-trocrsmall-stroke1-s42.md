# cyttic/hmt-trocrsmall-stroke1-s42

## Resumen

`cyttic/hmt-trocrsmall-stroke1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con un cabezal CTC (Connectionist Temporal Classification) sobre la arquitectura `trocrsmall`. Lo publica el usuario `cyttic` como parte de un estudio de aumento de datos denominado *htr-metrics-transfer*, concretamente la variante `stroke1` con semilla 42.

El modelo se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores (*writers*) de la partición de desarrollo, y está orientado a la transcripción de texto manuscrito en hebreo (`he`), el único idioma declarado en sus metadatos. Con 22.421.004 parámetros y un repositorio de 0,1 GB en formato safetensors, es un modelo compacto pensado para experimentación en HTR más que para producción generalista.

Su relevancia es acotada: se trata de un artefacto reproducible de un estudio de ablación (variante de aumento `stroke1`, semilla `s42`) que publica métricas concretas de evaluación (CER 0,1816 y WER 0,6546 con decodificación voraz y sin modelo de lenguaje). Es útil para investigadores que quieran reproducir o comparar el efecto del aumento de datos en HTR hebreo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `trocrsmall` con cabezal CTC (no detallada en la model card) |
| Parámetros totales | 22.421.004 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `trocrsmall` y el esquema de entrenamiento como HTR con decodificación CTC. No se proporcionan detalles sobre el número de capas, dimensiones, mecanismo de atención, tipo de encoder visual ni resolución de las entradas; esos datos no están disponibles en la información publicada.

El entrenamiento se realizó sobre `cyttic/hhd-optionb-split`, excluyendo los escritores de la partición de desarrollo. La variante corresponde al estudio de aumento de datos `stroke1` con semilla 42, dentro del proyecto `htr-metrics-transfer`. La evaluación se hizo sobre el conjunto de test HHD Option-B con decodificación voraz y sin modelo de lenguaje, obteniendo CER 0,1816 y WER 0,6546. No se indica si hubo entrenamiento adicional con RLHF o DPO, ni el número de tokens o muestras de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo con salida a nivel de caracteres mediante CTC.
- Transcripción de líneas o regiones de texto manuscrito (la model card no detalla el formato exacto de entrada).
- Decodificación voraz sin modelo de lenguaje externo (configuración evaluada por el autor).
- No se declaran capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multimodalidad.
- Capacidades multilingües: únicamente hebreo según los metadatos.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo puede transcribir manuscritos escaneados línea a línea, aprovechando su entrenamiento específico en escritura hebrea para alimentar bases de datos de archivo.
- Investigación en aumento de datos para HTR: la variante `stroke1` con semilla 42 permite comparar el impacto de la estrategia de aumento frente a otras variantes del estudio `htr-metrics-transfer`.
- Reproducibilidad de experimentos: el repositorio incluye `results.json` y una configuración de partición concreta (`hhd-optionb-split`), lo que facilita replicar el CER/WER reportados.
- Línea base para modelos HTR hebreos más grandes: sus 22,4 M de parámetros lo hacen adecuado como referencia rápida en experimentos comparativos.
- Evaluación de errores de transcripción: el CER de 0,1816 y el WER de 0,6546 permiten caracterizar el tipo de errores (sustituciones, inserciones, borrados) antes de integrar un modelo de lenguaje.
- Prototipado académico de pipelines CTC: sirve para validar preprocesado de imágenes manuscritas y decodificación CTC sin el coste de modelos mayores.
- Análisis de transferencia de métricas: al estar vinculado a `htr-metrics-transfer`, permite estudiar cómo varían las métricas entre particiones y configuraciones de aumento.

## Benchmarks y rendimiento

| Conjunto de evaluación | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Voraz, sin LM | 0,1816 | 0,6546 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 90 MB solo para pesos (22,4 M × 4 bytes), más activaciones y memoria del runtime; en fp16/bf16 se reduce a unos 45 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090), así como en CPU.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Opciones de despliegue: no se indican oficialmente; al usar safetensors, sería necesaria una implementación compatible con la arquitectura `trocrsmall` y el cabezal CTC. No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento HTR hebreo |
|---|---|---|---|---|
| cyttic/hmt-trocrsmall-stroke1-s42 | 22.421.004 | no disponible | cc-by-nc-sa-4.0 | CER 0,1816 / WER 0,6546 (HHD Option-B) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Entrenado exclusivamente en hebreo; no se garantiza su funcionamiento en otros alfabetos o idiomas.
- El WER de 0,6546 es alto en términos absolutos, lo que sugiere que la salida a nivel de palabra requiere postprocesado o un modelo de lenguaje para uso práctico.
- Las métricas reportadas proceden de una única semilla (`s42`) y una única partición (`hhd-optionb-split`), por lo que la variabilidad entre ejecuciones no está caracterizada.
- Riesgo de sobreajuste a los estilos de escritura y condiciones de captura del conjunto HHD Option-B; el comportamiento en manuscritos reales fuera de distribución no está documentado.
- No se especifican detalles de arquitectura ni instrucciones de uso (entrada esperada en píxeles, normalización, tokenizador CTC), lo que dificulta la integración directa.
- Descargas y likes en el Hub son 0 en el momento de la consulta; no hay evidencia pública de validación por terceros.
- No se indica si el modelo produce alucinaciones a nivel de caracteres en zonas de imagen sin texto; con decodificación voraz sin LM es esperable ruido en regiones vacías.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-stroke1-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referencia en la model card; URL no verificada)
- Fichero de resultados citado en la model card: `results.json` en el propio repositorio
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada
