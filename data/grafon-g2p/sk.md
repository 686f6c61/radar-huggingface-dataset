# grafon-g2p/sk

## Resumen

`grafon-g2p/sk` es un modelo de conversión grafema-fonema (grapheme-to-phoneme, G2P) para eslovaco, desarrollado por el proyecto grafon-g2p. Su función es transformar texto escrito en su representación fonética en alfabeto IPA, un paso intermedio imprescindible en pipelines de síntesis de voz (TTS) y en herramientas de análisis fonético. El modelo se presenta como "contextual", lo que indica que resuelve ambigüedades de pronunciación a partir del contexto de la palabra en la frase, en lugar de aplicar reglas fijas o un diccionario de pronunciación.

Técnicamente se construye mediante fine-tuning de `gerulata/slovakbert`, un modelo BERT preentrenado para eslovaco, sobre la librería `grafon`. El resultado es un modelo de aproximadamente 159,5 millones de parámetros, distribuido en formato safetensors con un tamaño de repositorio de 0,3 GB. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

Es relevante porque cubre una lengua con recursos fonéticos limitados (el eslovaco) con un enfoque neuronal contextual, y porque se publica bajo una licencia permisiva y un formato ligero, lo que facilita su integración en sistemas TTS y en investigación lingüística sin depender de diccionarios de pronunciación manuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning de `gerulata/slovakbert` para G2P contextual |
| Parametros totales | 159.499.818 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `gerulata/slovakbert`, un encoder Transformer de tipo BERT entrenado para eslovaco, y se ajusta con la herramienta `grafon` para la tarea de conversión grafema-fonema. El enfoque es contextual: la representación fonética de cada grafema se decide en función del entorno lingüístico, lo que permite resolver fenómenos como la asimilación de sonoridad, la palatalización o la pronunciación de secuencias ambiguas sin recurrir a reglas ad hoc.

El inventario de fonemas de salida es `abcdefijklmnoprstuvxzŋɟɡɣɦɱɲʃʎʒʣʤʦʧˈː̯̩`, que incluye el alfabeto latino básico, símbolos IPA para consonantes palatales y africadas, marcas de acento primario (`ˈ`), de longitud (`ː`) y diacríticos de consonantización y silabicidad. Cualquier carácter fuera del conjunto de letras eslovacas `aáäbcčdďeéfghiíjklĺľmnňoóôpqrŕsštťuúvwxyýzž` se conserva tal cual en la salida. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Conversión grafema-fonema contextual para eslovaco, con salida en alfabeto IPA.
- Resolución de ambigüedades de pronunciación dependientes de contexto (asimilación, palatalización, secuencias consonánticas).
- Marcado de acento primario y longitud vocálica en la transcripción.
- Preservación de caracteres ajenos al inventario eslovaco (números, signos de puntuación, texto extranjero) sin transformación.
- Integración como componente de pipelines TTS: la salida fonética alimenta un sintetizador acústico.
- Uso mediante la API `Phonemizer` de la librería `grafon`.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito; es un modelo especializado de una única tarea.

## Casos de uso

- Síntesis de voz en eslovaco: el modelo actúa como front-end fonético de un sistema TTS, convirtiendo el texto de entrada en la secuencia IPA que consume el modelo acústico; su naturaleza contextual mejora la naturalidad en palabras con pronunciación irregular.
- Diccionarios de pronunciación automáticos: generación de entradas fonéticas para léxicos eslovacos a partir de listas de palabras, útil para construir recursos lingüísticos sin transcripción manual.
- Investigación fonética y lingüística computacional: análisis de fenómenos de asimilación y palatalización a escala de corpus, comparando la salida del modelo con transcripciones de referencia.
- Sistemas de accesibilidad: conversión de texto eslovaco a representación fonética para herramientas de apoyo a la lectura o de aprendizaje de pronunciación.
- Preprocesado en pipelines de reconocimiento y alineamiento: normalización fonética de transcripciones para tareas de forced alignment o evaluación de pronunciación.
- Aplicaciones de aprendizaje de idiomas: generación de transcripciones IPA para materiales didácticos de eslovaco, con marcas de acento y longitud.
- Integración en servicios de lectura en voz alta: despliegue ligero (0,3 GB) en servidores modestos para convertir texto en fonemas antes de la síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 159,5 millones de parámetros en safetensors, lo que en precisión nativa (fp32) supone aproximadamente 0,64 GB de pesos; en fp16, unos 0,32 GB. Con overhead de activaciones, es razonable esperar menos de 2 GB de VRAM para lotes pequeños, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para despliegues de alto throughput, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: la vía documentada es la librería `grafon` con `Phonemizer.from_pretrained`. Al ser un modelo basado en BERT en safetensors, es compatible con frameworks de inferencia estándar de Hugging Face (transformers, TGI), aunque no se documentan integraciones específicas con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; por el tamaño del modelo y la longitud típica de las frases, se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| grafon-g2p/sk | G2P contextual (BERT fine-tuned) | 159,5 M | no disponible | sk | CC-BY-4.0 | Hugging Face |
| gerulata/slovakbert | Encoder BERT base (no G2P) | no disponible | no disponible | sk | no disponible | Hugging Face |
| eSpeak NG (reglas) | G2P basado en reglas | no aplica | no aplica | múltiples, incl. sk | GPL-3.0 | Repositorio del proyecto |

La comparación directa con otros modelos G2P neuronales para eslovaco no está disponible en la información proporcionada. Frente a `gerulata/slovakbert`, la diferencia es de tarea: el modelo base es un encoder de propósito general y `grafon-g2p/sk` es un fine-tuning especializado en fonemización. Frente a eSpeak NG, el enfoque neuronal contextual evita la dependencia de reglas manuales, a costa de requerir inferencia con GPU o CPU y de una licencia distinta (CC-BY-4.0 frente a GPL-3.0).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en eslovaco; no soporta otros idiomas y su comportamiento en texto multilingüe se limita a preservar los caracteres fuera del inventario eslovaco.
- Los caracteres ajenos al conjunto de letras eslovacas pasan sin transformación, lo que puede producir salidas mixtas (texto y fonemas) si la entrada contiene números, siglas o palabras extranjeras.
- Riesgo de errores en nombres propios, préstamos léxicos y neologismos, para los que el modelo puede no haber visto ejemplos suficientes durante el fine-tuning.
- No se han publicado métricas de precisión fonética (por ejemplo, tasa de error de fonema) ni benchmarks, por lo que la calidad debe validarse contra un corpus de referencia antes de usarlo en producción.
- No hay información sobre sesgos dialectales: el modelo probablemente refleja la variedad estándar presente en los datos de `slovakbert`, con posible infrarepresentación de variedades regionales.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y conservar el aviso de licencia.
- El pipeline declarado es `text-to-speech`, pero el modelo solo realiza la etapa G2P; no genera audio por sí mismo.
- No se documentan requisitos de contexto máximo ni comportamiento con entradas muy largas; conviene segmentar el texto en frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grafon-g2p/sk
- Modelo base: https://huggingface.co/gerulata/slovakbert
- Librería grafon: https://github.com/thewh1teagle/grafon
