# grafon-g2p/he

## Resumen

grafon-g2p/he es un modelo de conversión grafema-fonema (G2P) contextual para hebreo, desarrollado por el proyecto grafon-g2p. Su función es transformar texto escrito en hebreo a una secuencia de fonemas en Alfabeto Fonético Internacional (AFI), resolviendo ambigüedades que solo pueden desambiguarse con contexto, como la lectura de la letra ש (shin/sin) o el tratamiento de las matres lectionis. Se trata de una pieza intermedia dentro de pipelines de síntesis de voz (TTS) y de reconocimiento de voz, donde la calidad de la fonemización condiciona directamente la naturalidad del audio generado.

El modelo es un fine-tuning de dicta-il/neodictabert, un encoder BERT en hebreo moderno, sobre el que se ha añadido una cabeza de clasificación token a token para emitir fonemas. Con 398.006.814 parámetros y un repositorio de 0,8 GB en safetensors, su tamaño es contenido y permite inferencia en CPU o en GPU de consumo. La librería de referencia es `grafon`, que expone una API mínima mediante `Phonemizer.from_pretrained`.

Su relevancia actual radica en que el hebreo es una lengua con escritura consonántica y una correspondencia grafema-fonema poco trivial, y la mayoría de los TTS multilingües abordan la fonemización con reglas o diccionarios. Un modelo neuronal contextual ofrece una alternativa entrenada de extremo a extremo, publicada con licencia CC-BY-4.0, lo que facilita su integración en productos comerciales con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de fonemización, fine-tuning de dicta-il/neodictabert |
| Parametros totales | 398.006.814 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | hebreo (he) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dicta-il/neodictabert, un encoder tipo BERT preentrenado sobre hebreo moderno, y se ajusta con la herramienta grafon para la tarea de G2P contextual. La salida es una secuencia de fonemas en AFI restringida al inventario `abdefhijklmnopstuvwzɡʁʃʒʔˈχ`, que incluye oclusivas, fricativas, la vibrante uvular ʁ, las postalveolares ʃ y ʒ, la oclusiva glotal ʔ y el acento primario ˈ. Los caracteres de entrada fuera del conjunto de letras hebreas `אבגדהוזחטיכךלמםנןסעפףצץקרשת׳״'"` se propagan tal cual a la salida, lo que permite conservar dígitos, puntuación y signos sin pérdida.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron etapas de RLHF o DPO; tampoco se detalla si el ajuste emplea alineamientos a nivel de carácter o de palabra. La innovación principal es el enfoque contextual: en lugar de reglas deterministas, el modelo aprende a resolver casos ambiguos del hebreo a partir del contexto de la frase, como la lectura de ש y de las formas con y sin niqqud.

## Capacidades

- Conversión grafema-fonema contextual de texto hebreo a fonemas AFI.
- Desambiguación de lecturas dependientes de contexto (por ejemplo, palabras homógrafas sin vocalización).
- Preservación de caracteres no hebreos (dígitos, puntuación, comillas) en la salida.
- Integración directa en pipelines de TTS como etapa de fonemización previa al modelo acústico.
- API sencilla mediante `grafon.Phonemizer` con carga desde Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Síntesis de voz en hebreo: el modelo se coloca antes del modelo acústico para convertir el texto de entrada en fonemas AFI, mejorando la pronunciación de palabras ambiguas frente a reglas estáticas.
- Lectura de textos sin vocalizar (niqqud): artículos, noticias y documentación técnica en hebreo suelen escribirse sin vocales; el modelo resuelve la vocalización a partir del contexto de la frase.
- Localización de asistentes de voz: un asistente que responda en hebreo puede usar este G2P para generar la cadena de fonemas que alimenta el sintetizador, manteniendo coherencia entre texto y audio.
- Audiolibros y accesibilidad: conversión de libros y documentos largos a voz, donde la consistencia en la pronunciación de nombres propios y términos extranjeros es crítica.
- Evaluación de sistemas TTS: sirve como referencia de fonemización para comparar la calidad de distintos motores de síntesis en hebreo.
- Investigación lingüística y corpus fonéticos: generación de transcripciones AFI automáticas para corpus de hebreo moderno, útiles en estudios de pronunciación y en el entrenamiento de modelos de voz.
- Reconocimiento de voz (ASR): uso del G2P para construir léxicos de pronunciación y modelos de lenguaje fonéticos en decodificadores de hebreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,8 GB en precisión completa (398 M de parámetros en fp32), aproximadamente 0,4 GB en fp16 y menos de 0,3 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; RTX 3060, RTX 4060 o superiores son suficientes. Para lotes grandes, A10G o L4 resultan adecuadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: librería `grafon` (referencia oficial); al estar basado en un encoder BERT, es exportable a ONNX u otros runtimes de inferencia, aunque no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grafon-g2p/he | G2P neuronal (BERT fine-tuned) | 398 M | no disponible | CC-BY-4.0 | Hugging Face, librería grafon |
| dicta-il/neodictabert | Encoder BERT hebreo (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| G2P basados en reglas o diccionarios para hebreo | Deterministas | no aplica | no aplica | variable | Diversas fuentes |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre hebreo; no debe esperarse calidad en otras lenguas ni en texto mixto más allá de la propagación literal de caracteres no hebreos.
- Al ser un modelo neuronal, puede producir fonemizaciones incorrectas en palabras poco frecuentes, nombres propios y neologismos; conviene validar en el dominio de aplicación.
- No se documenta el tratamiento explícito del niqqud ni de la puntuación de acentos (te'amim); el comportamiento en texto vocalizado puede diferir del esperado.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución al autor y al modelo base; debe revisarse también la licencia de dicta-il/neodictabert.
- No se han publicado métricas de error (por ejemplo, tasa de error de fonema) ni evaluaciones independientes, por lo que la calidad debe medirse en el caso de uso concreto.
- El inventario fonético es limitado y no incluye todos los alófonos posibles del hebreo; los sistemas TTS aguas abajo deben aceptar exactamente ese conjunto de símbolos.
- Riesgo de sesgo: al entrenarse sobre un corpus no documentado, puede reflejar la pronunciación de una variedad concreta del hebreo y penalizar otras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grafon-g2p/he
- Modelo base: https://huggingface.co/dicta-il/neodictabert
- Repositorio de la librería grafon: https://github.com/thewh1teagle/grafon
