# flowmind-app/indicxlit-ct2

## Resumen

indicxlit-ct2 es una conversión a CTranslate2 del modelo IndicXlit v1.0 de AI4Bharat, publicada por FlowMind. IndicXlit es un sistema de transliteración entre escrituras índicas y alfabeto latino (romanización), y esta conversión empaqueta el modelo original junto con listas de palabras con probabilidades logarítmicas para su uso en motores de inferencia basados en CTranslate2. El repositorio está pensado como componente interno de FlowMind para manejar texto en escrituras mixtas (por ejemplo, hindi escrito en caracteres latinos o palabras inglesas dentro de texto índico).

El modelo no es un modelo generativo de propósito general ni un LLM: es un transliterador neuronal que transforma secuencias de caracteres entre sistemas de escritura. La entrada se codifica como un token de idioma con el formato `__<lang>__` seguido de los caracteres de la palabra separados por espacios, y la salida es la transliteración correspondiente. El repositorio incluye además ficheros TSV con palabras y sus probabilidades logarítmicas, así como tablas que indican cómo se escribe una palabra inglesa en cada escritura índica.

La relevancia de esta ficha es limitada en el ecosistema general de IA, ya que se trata de un artefacto de conversión de formato (de PyTorch a CTranslate2) de un modelo académico previo, con cero descargas y sin documentación de benchmarks propia. Resulta útil, sin embargo, como referencia de cómo se empaqueta un transliterador para despliegue ligero en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de transliteración (arquitectura original de IndicXlit, no detallada en la información disponible; convertida a CTranslate2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera a nivel de palabra) |
| Tipos de cuantizacion | no disponible (CTranslate2 soporta cuantización int8/int16/float16 en tiempo de conversión, pero no se documenta en el repo) |
| Idiomas soportados | Escrituras índicas y latino (el fichero `langs.json` define los códigos; el listado concreto no está disponible en la información proporcionada) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `*_vocabulary.json`, `langs.json`) más ficheros TSV de listas de palabras |

## Arquitectura y entrenamiento

El modelo subyacente es IndicXlit v1.0 de AI4Bharat, un transliterador neuronal entrenado para convertir palabras entre escrituras índicas y el alfabeto latino en ambos sentidos. La model card de esta conversión no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención), el volumen de datos de entrenamiento ni si se emplearon técnicas de aumento de datos o regularización. Tampoco se documenta ningún proceso de RLHF o ajuste por preferencias, algo esperable en un modelo de transliteración y no de generación.

La innovación de este repositorio no está en el modelo sino en el empaquetado: la conversión a CTranslate2 permite inferencia eficiente en CPU y GPU con menor huella de memoria que el modelo original en PyTorch. El repositorio añade ficheros auxiliares: `en.tsv` y `<lang>.tsv` contienen pares palabra-probabilidad logarítmica ordenados por frecuencia, y `<lang>-english.tsv` mapea cómo se escribe una palabra inglesa en cada escritura índica junto con un rango de frecuencia (`english:rank|...`). Estos recursos permiten al motor de FlowMind resolver transliteraciones ambiguas consultando listas de palabras en lugar de depender solo de la salida neuronal.

## Capacidades

- Transliteración de palabras entre escrituras índicas y alfabeto latino (romanización y desromanización).
- Manejo de texto en escritura mixta: palabras índicas escritas en latín y palabras inglesas embebidas en texto índico.
- Selección de idioma de origen y destino mediante el token `__<lang>__` al inicio de la secuencia.
- Consulta de probabilidades logarítmicas por palabra a través de los ficheros TSV incluidos.
- Integración en motores de inferencia basados en CTranslate2 (Python, C++, con soporte de CPU y GPU).
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni comportamiento de agente.

## Casos de uso

- Normalización de texto de entrada en buscadores: convertir consultas escritas en caracteres latinos (por ejemplo, hindi romanizado) a la escritura nativa antes de indexar o buscar, usando la transliteración neuronal y las listas de probabilidad para desambiguar.
- Procesamiento de redes sociales y chats: detectar y normalizar mensajes con escritura mixta (hinglish, tanglish) para análisis de sentimiento o moderación, aprovechando el soporte de palabras inglesas embebidas.
- Preprocesamiento para pipelines de NLP en lenguas índicas: convertir corpus romanizados a escritura nativa antes de pasarlos a modelos de lenguaje o etiquetadores entrenados en esa escritura.
- Enriquecimiento de diccionarios y bases de datos léxicas: generar variantes de escritura de términos y asignarles puntuaciones de probabilidad a partir de los TSV incluidos.
- Despliegue ligero en CPU: al estar en formato CTranslate2, puede ejecutarse en servidores sin GPU para tareas de transliteración de alto volumen con baja latencia por palabra.
- Corrección de transliteraciones en sistemas de entrada (teclados, asistentes de escritura): sugerir la forma nativa correcta de una palabra a partir de su forma latina, ordenando candidatos por probabilidad logarítmica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio no incluye métricas de precisión, exactitud o latencia, ni comparaciones con el modelo original de AI4Bharat.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo de transliteración a nivel de palabra, la huella es muy inferior a la de un LLM, pero no se documenta el tamaño exacto.
- GPU recomendadas: no disponible; CTranslate2 permite ejecución en CPU y en GPU (CUDA).
- Compatibilidad con GPU de consumo: probable en cualquier GPU con soporte CUDA dada la naturaleza del modelo, pero no confirmado en la información disponible.
- Opciones de despliegue: CTranslate2 (Python o C++), con integración en servidores de inferencia compatibles con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| indicxlit-ct2 (este) | Transliterador índico-latino convertido a CTranslate2 | MIT | CTranslate2 + TSV | A nivel de palabra | Hugging Face (0 descargas) |
| AI4Bharat IndicXlit v1.0 | Transliterador índico-latino original | MIT | PyTorch | A nivel de palabra | GitHub de AI4Bharat |
| Otros transliteradores índicos (p. ej. Google Input Tools, Aksharamukha) | Transliteración por reglas o neuronal | Varía | Varía | A nivel de palabra | Servicios web o librerías |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de transliteración, no de generación: no debe esperarse razonamiento, conocimiento factual ni diálogo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión frente al modelo original ni frente a alternativas.
- Cero descargas y cero likes: el repositorio no tiene validación por parte de la comunidad y su mantenimiento futuro es incierto.
- La lista concreta de idiomas soportados no está documentada en la información disponible; depende del contenido de `langs.json`.
- Riesgo de transliteraciones ambiguas: palabras con varias romanizaciones posibles pueden resolverse de forma incorrecta; las listas TSV mitigan parcialmente este problema pero no lo eliminan.
- Licencia MIT permite uso comercial, pero la model card indica que la licencia del modelo original es la de AI4Bharat; conviene verificar la atribución requerida.
- Al ser una conversión de terceros, puede no reflejar exactamente el comportamiento del modelo original de AI4Bharat.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/indicxlit-ct2
- Repositorio original de AI4Bharat IndicXlit: https://github.com/AI4Bharat/IndicXlit
