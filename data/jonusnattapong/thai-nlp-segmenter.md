# JonusNattapong/thai-nlp-segmenter

## Resumen

thai-nlp-segmenter es un modelo de segmentación de palabras en tailandés desarrollado por JonusNattapong para la librería thai-nlp, escrita en Rust puro y diseñada para ejecutarse en un solo núcleo. A diferencia de los modelos neuronales profundos, se trata de un perceptrón promedio (averaged perceptron) que opera sobre fronteras de clústeres de caracteres tailandeses, enriquecido con características de diccionario. El problema que resuelve es la ambigüedad inherente a la segmentación del tailandés, un idioma que no separa palabras con espacios y donde distintos corpus aplican convenciones de corte diferentes.

La innovación principal es el entrenamiento multiestilo: cada característica dispone de un peso compartido y un peso específico por estilo, de modo que un único modelo aprende simultáneamente tres convenciones de segmentación (TUD, PUD y VISTEC) a partir de todos los datos disponibles. Los estilos se seleccionan en tiempo de inferencia mediante `set_style` o el flag `--style`, lo que permite adaptar la salida al dominio o al estándar esperado por el consumidor.

El modelo es relevante para pipelines de PLN en tailandés que necesiten tokenización previa a tareas como análisis morfológico, búsqueda, indexación o etiquetado. Su licencia CC BY-SA 4.0 permite uso comercial, y el entrenamiento se ha realizado exclusivamente con corpus de licencia abierta, evitando datasets no comerciales como BEST-2010. El tamaño del repositorio es de 0.0 GB según los metadatos disponibles, lo que sugiere un artefacto de pesos muy compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron promedio sobre fronteras de clusteres de caracteres con caracteristicas de diccionario |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo generativo con ventana de contexto) |
| Tipos de cuantizacion | no disponible (modelo de pesos discretos, no requiere cuantizacion) |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | formato propietario de thai-nlp (`segmenter.model`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un perceptrón promedio lineal que clasifica fronteras entre clústeres de caracteres tailandeses. Cada característica combina un peso global compartido entre estilos y un peso específico por estilo, lo que permite que un único conjunto de parámetros represente tres convenciones de segmentación distintas. Las características incluyen información de diccionario además de señales de contexto de caracteres. No se trata de un transformer ni de un modelo neuronal profundo, sino de un clasificador estructurado clásico optimizado para eficiencia en Rust.

El entrenamiento utiliza tres corpus de licencia abierta: UD Thai-TUD (CC BY-SA 4.0, Chulalongkorn University NLP), UD Thai-PUD (CC BY-SA 3.0, Universal Dependencies) y VISTEC-TP-TH-2021 (CC BY-SA 3.0, Limkonchotiwat et al. 2021). El estilo `tud` se entrena con train+dev de UD Thai-TUD, el estilo `pud` con las 1.000 frases completas de UD Thai-PUD y el estilo `vistec` con el split de entrenamiento de VISTEC-TP-TH-2021. No se emplearon BEST-2010 ni otros datos no comerciales. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO (no aplicables a esta arquitectura).

## Capacidades

- Segmentación de palabras en tailandés sobre texto sin espacios, devolviendo secuencias de palabras.
- Selección de estilo de segmentación en tiempo de inferencia: `tud` (por defecto, cercano a BEST), `pud` (convención Universal Dependencies) y `vistec` (orientado a redes sociales).
- Aprendizaje multiestilo con pesos compartidos y por estilo, lo que permite una sola instancia del modelo cubrir tres convenciones.
- Integración con la CLI de thai-nlp (`thai-nlp segment`) y con la API de Rust (`thai_nlp_core::Segmenter`).
- Procesamiento en un solo núcleo con Rust puro, sin dependencias de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un componente especializado de tokenización.

## Casos de uso

- Preprocesamiento para PLN en tailandés: antes de aplicar etiquetado POS, NER o análisis de dependencias, el segmentador divide el texto en palabras usando el estilo `tud`, alineado con las convenciones de UD.
- Indexación y búsqueda en tailandés: motores de búsqueda que necesitan tokenizar documentos y consultas sin espacios pueden usar el modelo para construir índices invertidos con el estilo adecuado al corpus.
- Procesamiento de redes sociales: con el estilo `vistec`, el modelo segmenta publicaciones y comentarios informales que siguen convenciones distintas a las del texto normativo.
- Análisis de corpus lingüísticos: investigadores que trabajan con UD Thai-PUD pueden reproducir la convención `pud` (por ejemplo, tratando `การเปลี่ยน` como una sola palabra) y comparar resultados con anotaciones de referencia.
- Pipelines de NLP embebidos: al ser Rust puro y de un solo núcleo, encaja en servicios de baja latencia o entornos sin GPU donde un modelo neuronal sería inviable.
- Normalización de texto para TTS o ASR: la segmentación previa mejora la pronunciación y el alineamiento en sistemas de voz en tailandés.
- Enriquecimiento de datos para entrenamiento: generar tokenizaciones consistentes con distintas convenciones para alimentar modelos posteriores o para armonizar datasets anotados con criterios distintos.

## Benchmarks y rendimiento

Resultados de F1 de palabra sobre texto no visto en entrenamiento, según la model card:

| Conjunto de prueba | newmm (diccionario) | Modelo previo solo PUD | Este modelo |
|---|---:|---:|---:|
| UD Thai-PUD, validación cruzada 5-fold (estilo `pud`) | 0.678 | 0.937 | 0.954 |
| UD Thai-TUD test (estilo `tud`) | 0.693 | 0.814 | 0.906 |
| VISTEC-TP-TH-2021 test (estilo `vistec`) | 0.743 | 0.791 | 0.929 |
| wisesight1000, CC0 (estilo `tud`, otro dominio) | 0.738 | 0.806 | 0.841 |
| BEST-2010 held-out (estilo `tud`, otra convención) | 0.690 | 0.823 | 0.850 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica, no necesita GPU.
- Despliegue: CLI de thai-nlp (`thai-nlp segment`) y API de Rust (`thai_nlp_core::Segmenter`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño en Rust puro y un solo núcleo sugiere baja huella de recursos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Estilos | Licencia | F1 (TUD test) |
|---|---|---|---|---|---|
| thai-nlp-segmenter (este) | Perceptron promedio | th | tud, pud, vistec | CC BY-SA 4.0 | 0.906 |
| Modelo previo solo PUD (mismo autor) | Perceptron promedio | th | pud | no disponible | 0.814 |
| newmm (segmentador por diccionario) | Basado en diccionario | th | único | no disponible | 0.693 |

No se dispone de datos de otros segmentadores neuronales (por ejemplo, basados en transformers) en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Solo soporta tailandés; no es multilingüe.
- Es un componente de segmentación, no un modelo generativo: no produce texto, no razona y no admite tool calling.
- Requiere una versión de thai-nlp con soporte de estilos de segmentador; versiones anteriores rechazan la sección de estilos.
- El rendimiento cae en dominios o convenciones alejadas del entrenamiento: F1 de 0.841 en wisesight1000 y 0.850 en BEST-2010 held-out, frente a 0.906 en TUD test.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar la integración en productos propietarios.
- Los corpus de entrenamiento tienen licencias CC BY-SA 3.0 y 4.0; cualquier redistribución debe respetar esas condiciones.
- No se documentan sesgos específicos, pero al entrenarse con corpus académicos y de redes sociales puede reflejar las convenciones y sesgos de esas fuentes.
- No se han publicado métricas de latencia, throughput ni huella de memoria en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/JonusNattapong/thai-nlp-segmenter
- Repositorio thai-nlp: https://github.com/dek1billiontoken/thai-nlp
- UD Thai-TUD (Chulalongkorn University NLP): no disponible en la información proporcionada
- UD Thai-PUD (Universal Dependencies): no disponible en la información proporcionada
- VISTEC-TP-TH-2021 (Limkonchotiwat et al. 2021): no disponible en la información proporcionada
