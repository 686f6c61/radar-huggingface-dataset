# JonusNattapong/thai-nlp-sentence

## Resumen

thai-nlp sentence segmenter es un modelo de segmentación de frases para tailandés desarrollado por JonusNattapong, distribuido a través de Hugging Face y pensado para integrarse en el proyecto thai-nlp, una herramienta escrita íntegramente en Rust que funciona en CPU. No se trata de una red neuronal profunda ni de un transformer: es un perceptrón promedio entrenado para decidir, tras cada palabra, si termina una frase, apoyándose en señales como las palabras vecinas, el espacio siguiente, las comillas abiertas, los fragmentos anterior y posterior, la longitud de la frase y los clústeres de palabras.

El modelo resuelve un problema clásico del procesamiento del tailandés: la ausencia de espacios y puntuación sistemática entre frases en texto real, especialmente en salidas de reconocimiento automático del habla. Frente a las reglas heurísticas del propio proyecto thai-nlp (que obtienen un F1 de frontera de 13,3 sobre texto tal cual), este modelo alcanza 65,2, y mantiene 46,0 incluso sin espacios ni puntuación, lo que lo hace útil como capa intermedia ligera antes de recurrir a modelos neuronales más pesados.

Es relevante por su perfil de despliegue: licencia CC BY-SA 4.0 con uso comercial permitido, implementación en Rust sobre CPU, y un artefacto de modelo de tamaño reducido (el repositorio ocupa 0,0 GB según los metadatos, lo que sugiere un fichero de pesos muy pequeño). No compite en precisión con modelos neuronales como OpenThai2.0-NLP-Core-Lite (87,8 de F1), pero ofrece una alternativa de coste casi nulo para preprocesado masivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón promedio (averaged perceptron) con decisión binaria por frontera de palabra; no es un transformer |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo basado en ventanas de palabras circundantes, no en contexto de tokens) |
| Tipos de cuantización | no aplica; el modelo se distribuye como fichero `sentence.model` propio del runtime thai-nlp |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY-SA 4.0 (uso comercial permitido) |
| Formato de pesos | formato propietario de thai-nlp (`sentence.model`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un perceptrón promedio que evalúa, tras cada palabra, si existe una frontera de frase. Las características de entrada incluyen las palabras del entorno, la presencia o ausencia de espacio posterior, el estado de comillas abiertas, los fragmentos de texto antes y después de la posición candidata, la longitud acumulada de la frase y los clústeres de palabras. El umbral de decisión es -10 y está guardado dentro del propio modelo; se eligió sobre el conjunto de validación de ALT.

Los datos de entrenamiento son: el split de entrenamiento de UD Thai-TUD (CC BY-SA 4.0), el split de entrenamiento del ALT Parallel Corpus (CC BY 4.0, excluyendo expresamente el artículo del test de ALT del benchmark), 100.000 pares de una sola frase de scb-mt-en-th-2020 (CC BY-SA 4.0) y clústeres de palabras derivados de thai-embed-wiki-w100 (Wikipedia tailandesa, CC BY-SA). El autor declara que no se usó texto de test del benchmark y que la selección de umbral se hizo solo sobre validación de ALT, lo que reduce el riesgo de fuga de datos.

## Capacidades

- Segmentación de frases en tailandés sobre texto con espacios, sin espacios y sin puntuación (incluida salida de ASR).
- Decisión de frontera de frase tras cada palabra, con soporte para comillas abiertas y fragmentos contextuales.
- Funcionamiento íntegramente en CPU mediante el runtime Rust de thai-nlp, sin dependencia de GPU.
- Integración por línea de comandos mediante la variable de entorno `THAI_NLP_SENT_MODEL` y el subcomando `thai-nlp sent`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües más allá del tailandés.

## Casos de uso

- Preprocesado de corpus tailandeses: dividir documentos sin puntuación en frases antes de alimentar pipelines de traducción automática, etiquetado o indexación, aprovechando que el modelo mantiene F1 46,0 incluso sin espacios ni puntuación.
- Postprocesado de transcripciones ASR: las salidas de reconocimiento del habla en tailandés carecen de puntuación; este modelo inserta fronteras de frase con un coste de CPU mínimo, mejorando la legibilidad y la segmentación posterior.
- Segmentación en entornos sin GPU: al ejecutarse en Rust sobre CPU, encaja en servidores modestos, contenedores ligeros o dispositivos edge donde no es viable desplegar un modelo neuronal.
- Etiquetado y anotación lingüística: utilidad para herramientas de anotación que necesitan proponer límites de frase a anotadores humanos en corpus de UD o ALT.
- Filtrado y deduplicación de corpus: dividir en frases para comparar, alinear o eliminar duplicados en grandes volúmenes de texto tailandés con un throughput alto por su naturaleza de perceptrón.
- Capa de respaldo en pipelines híbridos: usarse como primer paso barato y recurrir a un modelo neuronal como OpenThai2.0-NLP-Core-Lite solo en los casos ambiguos, reduciendo el coste computacional global.

## Benchmarks y rendimiento

Boundary F1 sobre los conjuntos de frases de OpenThai2.0-NLP-Core-Benchmark (media de ALT, PUD y sukity; OPUS-100 no distribuido):

| Sistema | Texto tal cual | Sin espacios | Sin espacios ni puntuación |
|---|---:|---:|---:|
| Reglas de thai-nlp | 13,3 | 4,1 | 0,0 |
| Este modelo | 65,2 | 48,0 | 46,0 |
| OpenThai2.0-NLP-Core-Lite (tabla del autor) | 87,8 | 80,2 | 78,2 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU consumer: no aplica, al no usar GPU.
- Despliegue: runtime thai-nlp (Rust) mediante `THAI_NLP_SENT_MODEL=sentence.model thai-nlp sent "..."`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del perceptrón y su ejecución en CPU, se espera un coste por palabra muy bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | F1 (texto tal cual) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| thai-nlp sentence segmenter (este) | Perceptrón en Rust/CPU | th | 65,2 | CC BY-SA 4.0 | Hugging Face, runtime thai-nlp |
| OpenThai2.0-NLP-Core-Lite | Neuronal (según tabla del autor) | th | 87,8 | no disponible | Hugging Face (iapp) |
| Reglas de thai-nlp | Heurísticas | th | 13,3 | según proyecto thai-nlp | Repositorio GitHub |

## Limitaciones y advertencias

- Precisión claramente inferior a la de modelos neuronales: 65,2 frente a 87,8 de OpenThai2.0-NLP-Core-Lite en texto tal cual, y 46,0 frente a 78,2 en el escenario más adverso.
- Solo cubre tailandés; no está entrenado ni evaluado para otros idiomas.
- El formato de pesos es propietario (`sentence.model`) y solo lo consume el runtime thai-nlp; no es portable a ecosistemas estándar como transformers, llama.cpp u Ollama.
- El rendimiento cae de forma notable al eliminar espacios (48,0) y puntuación (46,0), por lo que en ASR sin puntuar la calidad es sensiblemente menor.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone compartir bajo la misma licencia las obras derivadas y requiere atribución; conviene revisar las obligaciones de copyleft en productos que redistribuyan el modelo o adaptaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y sin pipeline declarado en Hugging Face: ecosistema y validación externa muy limitados.
- Riesgo de errores en fronteras ambiguas (comillas, enumeraciones, texto sin puntuación) inherente a un clasificador local basado en ventana de palabras, sin comprensión semántica global de la frase.
- No se han publicado cifras de latencia ni de throughput, lo que dificulta dimensionar su uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonusNattapong/thai-nlp-sentence
- Proyecto thai-nlp (runtime Rust): https://github.com/dek1billiontoken/thai-nlp
- Benchmark OpenThai2.0-NLP-Core-Benchmark: https://huggingface.co/datasets/iapp/OpenThai2.0-NLP-Core-Benchmark
- Clústeres de palabras thai-embed-wiki-w100: https://huggingface.co/JonusNattapong/thai-embed-wiki-w100
