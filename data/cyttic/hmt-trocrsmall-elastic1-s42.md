# cyttic/hmt-trocrsmall-elastic1-s42

## Resumen

`cyttic/hmt-trocrsmall-elastic1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con salida CTC y publicado por cyttic como parte de un estudio de aumentación de datos denominado *htr-metrics-transfer*. El modelo concreto corresponde a la variante de arquitectura `trocrsmall`, con la estrategia de aumentación `elastic1` y semilla 42, y está orientado exclusivamente a hebreo (`he`).

Se trata de un modelo relativamente pequeno, con 22.421.004 parámetros y un repositorio de 0,1 GB en formato safetensors, lo que lo hace viable para inferencia en GPU de consumo. Su relevancia es fundamentalmente experimental: sirve para medir cómo distintas estrategias de aumentación (en este caso, deformaciones elásticas) transfieren rendimiento entre conjuntos de datos de escritura manuscrita.

El modelo se ha evaluado sobre la partición de test *HHD Option-B* con decodificación greedy y sin modelo de lenguaje adicional, obteniendo un CER de 0,1899 y un WER de 0,6688. La licencia es CC BY-NC-SA 4.0, por lo que no permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de reconocimiento de texto con salida CTC, segun los tags `htr` y `ctc`) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para lineas de texto manuscrito, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card es mínima y no detalla la arquitectura interna. Los tags (`htr`, `ctc`) y el nombre (`trocrsmall`) apuntan a un reconocedor de texto manuscrito basado en vision por computador con cabecera de clasificación temporal CTC, sin decoder autorregresivo. El sufijo `small` sugiere una variante reducida de capacidad dentro de la familia `trocr`, coherente con los 22,4 millones de parámetros.

El entrenamiento se realizó sobre la partición de train del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en dev, con una aumentación de tipo `elastic1` (deformaciones elásticas de la imagen) y semilla fija 42. La evaluación se hizo sobre el test *HHD Option-B* con decodificación greedy y sin modelo de lenguaje, lo que significa que los errores reportados reflejan únicamente la capacidad del modelo acústico/visual, sin corrección léxica posterior. No se indica el número de tokens, el tamaño del corpus ni si se aplicó algún tipo de post-entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea, con salida CTC.
- Transcripción greedy sin necesidad de modelo de lenguaje externo.
- Inferencia sobre imágenes de texto manuscrito (no es un modelo multimodal generativo).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No tiene capacidades de agente ni de razonamiento multi-paso.
- No incluye modo thinking ni capacidades de audio.
- Capacidad multilingüe limitada al hebreo (`he`).

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir líneas de texto manuscrito escaneado en proyectos de preservación documental o archivos históricos, siempre que el uso sea no comercial por la licencia.
- Investigación en aumentación de datos para HTR: sirve como punto de comparación reproducible (semilla 42, aumentación `elastic1`) frente a otras variantes del estudio *htr-metrics-transfer*.
- Reentrenamiento o fine-tuning académico: al estar en safetensors y con licencia CC BY-NC-SA, puede reutilizarse en investigación sobre transferencia de métricas entre dominios de escritura.
- Benchmark interno de pipelines CTC: útil como referencia ligera para medir el impacto de cambios en preprocesado de imagen o decodificación greedy sobre un conjunto pequeño.
- Prototipado en GPU de consumo: sus 22,4 M de parámetros permiten experimentar en local con una tarjeta de gama media sin infraestructura de servidor.
- Validación de calidad de digitalización: combinado con un LM externo en un pipeline posterior, puede servir para estimar tasas de error base antes de aplicar corrección léxica.
- Docencia y divulgación: ejemplo compacto y reproducible de un modelo CTC de reconocimiento de texto manuscrito.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor | Condiciones |
|---|---|---|---|
| CER | HHD Option-B test | 0,1899 | decodificacion greedy, sin LM |
| WER | HHD Option-B test | 0,6688 | decodificacion greedy, sin LM |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje sino un reconocedor de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 90 MB solo de pesos (22,4 M × 4 bytes), más activaciones de imagen; en conjunto, cabe holgadamente por debajo de 1 GB en la mayoría de configuraciones.
- VRAM estimada en fp16/bf16: aproximadamente 45 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100; el modelo no requiere hardware de数据中心 para inferencia individual.
- Cabe en GPU de consumo sin problemas, incluso en GPUs integradas con soporte CUDA o en CPU con latencia mayor.
- Opciones de despliegue: al estar en safetensors y ser un modelo de visión con cabecera CTC, el despliegue típico sería mediante PyTorch/TorchScript, ONNX Runtime o un servidor de inferencia personalizado; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-elastic1-s42 | HTR CTC (hebreo) | 22.421.004 | no disponible | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | HTR CTC (hebreo) | no disponible | no disponible | no disponible | no disponible |
| Modelos HTR publicos en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría. Se recomienda consultar el resto de variantes del estudio *htr-metrics-transfer* del mismo autor para una comparación directa entre estrategias de aumentación.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligación de compartir bajo la misma licencia las obras derivadas.
- Modelo restringido al hebreo; no es válido para otros idiomas sin reentrenamiento.
- El WER reportado (0,6688) es alto incluso con un CER moderado (0,1899), lo que indica que la segmentación por palabras o la corrección de errores a nivel de palabra no está resuelta en decodificación greedy sin LM.
- Rendimiento medido únicamente sobre *HHD Option-B*; puede degradarse en otros dominios de escritura, caligrafías o calidades de escaneo.
- La model card no documenta sesgos, composición del dataset ni posibles sesgos demográficos o de estilo de escritura.
- Riesgo de sobreajuste a los escritores del conjunto de entrenamiento tras excluir los de dev; la generalización a escritores nuevos no está garantizada.
- No se han publicado resultados de benchmarks estándar ni estudios de ablación más allá de la métrica reportada.
- No se especifican requisitos de preprocesado de imagen, por lo que es necesario consultar el repositorio o el estudio del autor para reproducir la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-elastic1-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split`
- Archivo de resultados citado en la model card: `results.json`
