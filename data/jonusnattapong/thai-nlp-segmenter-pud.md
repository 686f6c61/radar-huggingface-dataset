# JonusNattapong/thai-nlp-segmenter-pud

## Resumen

thai-nlp-segmenter-pud es un modelo de segmentación de palabras en tailandés desarrollado por JonusNattapong para el proyecto thai-nlp, una herramienta escrita en Rust. No se trata de un modelo de lenguaje generativo, sino de un modelo discriminativo de etiquetado de secuencias: un perceptrón promedio que clasifica fronteras entre caracteres tailandeses (TCC, Thai Character Clusters) incorporando características de diccionario. Su función es resolver la ambigüedad de la escritura tailandesa, que no separa palabras con espacios, un paso previo imprescindible para tokenización, análisis morfológico y búsqueda.

El modelo se ha entrenado exclusivamente sobre el corpus UD Thai-PUD (Universal Dependencies, licencia CC BY-SA), una decisión deliberada del autor para permitir uso comercial. Los modelos entrenados sobre BEST-2010, el corpus de referencia en segmentación tailandesa pero con licencia no comercial, no se publican. El repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos no están subidos o son de tamaño despreciable en la plataforma; las descargas y likes son cero en el momento de la consulta.

La relevancia del modelo radica en su eficiencia: el autor reporta aproximadamente 1.9 millones de caracteres por segundo en un solo núcleo, gracias a la implementación en Rust puro. Está pensado para integrarse en pipelines de procesamiento de texto tailandés de alto rendimiento y bajo consumo de recursos, no para tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón promedio sobre fronteras de TCC (Thai Character Clusters) con características de diccionario |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelo de pesos discretos, no neuronal profundo) |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | modelo propietario `.model` cargado por `thai-nlp-core` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un perceptrón promedio (averaged perceptron) aplicado a la segmentación de palabras. La unidad de decisión son las fronteras entre TCC, que son agrupaciones de caracteres tailandeses con comportamiento ortográfico unitario. Además de las características derivadas de la secuencia de TCC, el modelo incorpora características de diccionario, presumiblemente para favorecer segmentaciones que coincidan con palabras conocidas. No es un transformer ni un modelo neuronal profundo, por lo que no dispone de mecanismos de atención ni de contexto largo en el sentido habitual.

El entrenamiento se realizó únicamente sobre UD Thai-PUD, el conjunto de Universal Dependencies para tailandés con licencia CC BY-SA. El autor reporta validación cruzada de 5 pliegues sobre ese mismo corpus, con una F1 de palabra del 93.7%. En un conjunto de evaluación externo de otro dominio (BEST-2010 held-out) la F1 cae al 82.2%, lo que indica una degradación notable al cambiar de dominio. No se documentan detalles sobre número de épocas, tamaño del diccionario ni composición exacta de las características.

## Capacidades

- Segmentación de palabras en tailandés a nivel de frontera entre TCC.
- Tokenización previa para pipelines de NLP en tailandés (análisis morfológico, POS tagging, búsqueda).
- Procesamiento de texto plano por entrada estándar mediante la CLI `thai-nlp-cli segment`.
- Integración como biblioteca en Rust a través de `thai_nlp_core::Segmenter::load_from_file`.
- Alto rendimiento: aproximadamente 1.9 millones de caracteres por segundo en un solo núcleo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No es multilingüe: solo tailandés.

## Casos de uso

- Preprocesamiento para motores de búsqueda en tailandés: la segmentación es un paso obligatorio antes de indexar, ya que el tailandés no usa espacios entre palabras; el modelo ofrece la velocidad necesaria para indexar grandes volúmenes con un solo núcleo.
- Tokenización en pipelines de NLP: alimentar modelos posteriores (POS tagging, NER, análisis de dependencias) que esperan palabras separadas, usando la API de Rust para evitar costes de serialización.
- Análisis de logs y textos de usuario en producción: procesar en streaming desde entrada estándar con la CLI, adecuado para grandes volúmenes por su throughput de 1.9M caracteres/s.
- Búsqueda de palabras clave en corpus tailandeses: segmentar consultas y documentos con el mismo modelo para garantizar coincidencia de tokens.
- Extracción de términos en dominios con vocabulario controlado: aunque la F1 cae al 82.2% en BEST-2010, sigue siendo utilizable para tareas de recuperación tolerantes a errores.
- Herramientas de línea de comandos para lingüistas y periodistas de datos: segmentar rápidamente textos tailandeses sin infraestructura de GPU.
- Componente en sistemas embebidos o de borde: al ser Rust puro y sin dependencias de aceleradores, puede desplegarse en entornos con recursos limitados.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| UD Thai-PUD, validación cruzada de 5 pliegues | F1 de palabra | 93.7% |
| BEST-2010 held-out (otro dominio) | F1 de palabra | 82.2% |

No se han publicado comparaciones directas con otros segmentadores tailandeses (como DeepCut, TLK o PyThaiNLP) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; es un modelo de perceptrón que se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU consumer: no aplica, no usa GPU.
- Despliegue: CLI `thai-nlp-cli` y biblioteca Rust `thai-nlp-core`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: aproximadamente 1.9 millones de caracteres por segundo en un solo núcleo, según el autor.
- Memoria RAM: no disponible, pero previsiblemente baja al tratarse de un modelo de perceptrón con características de diccionario.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| thai-nlp-segmenter-pud | Perceptrón promedio | Fronteras TCC + diccionario | CC BY-SA 4.0 | Hugging Face (repo de 0.0 GB) |
| DeepCut (rhab2096) | Red neuronal (CNN/RNN) | Segmentación tailandesa | no disponible en la información | no disponible |
| PyThaiNLP (deepcut, attacut) | Varios | Segmentación tailandesa | Apache 2.0 (según versión) | no disponible en la información |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado solo con UD Thai-PUD, un corpus pequeño y de un dominio concreto; la caída a 82.2% en BEST-2010 evidencia baja generalización a otros dominios.
- El repositorio tiene 0.0 GB, por lo que es posible que los pesos no estén realmente disponibles para descarga; conviene verificar antes de integrarlo.
- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts.
- Solo soporta tailandés; no hay capacidades multilingües.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone compartir bajo la misma licencia las obras derivadas y exige atribución; revisar compatibilidad con licencias de productos propietarios.
- Riesgo de errores en palabras compuestas, neologismos, nombres propios y texto informal o con errores ortográficos, no cuantificado en la información disponible.
- No se documentan sesgos específicos, pero al derivar de un corpus de Universal Dependencies puede reflejar el registro y la variedad de ese corpus.
- Sin soporte documentado para despliegue en servidores de inferencia estándar; la integración requiere Rust o la CLI del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/JonusNattapong/thai-nlp-segmenter-pud
- Repositorio del proyecto thai-nlp: https://github.com/dek1billiontoken/thai-nlp
- Corpus UD Thai-PUD (Universal Dependencies): https://universaldependencies.org/treebanks/th_pud/
