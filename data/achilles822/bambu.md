# Achilles822/bambu

## Resumen

Bambu (también denominado Bambu Breeze en la model card) es un modelo de síntesis de voz (text-to-speech) de pesos abiertos con 82 millones de parámetros, desarrollado por el usuario Achilles822 y afinado a partir de Kokoro-82M de hexgrad. Su objetivo principal es la lectura natural de vietnamita con tonos completos, incluyendo voces del norte, centro y sur del país, y con capacidad de procesar números, fechas, unidades, monedas y fórmulas tal como los pronuncia una persona.

El modelo destaca por su reducido tamaño: puede ejecutarse más rápido que en tiempo real sobre una CPU de portátil, y la model card afirma que sirve hasta 128 flujos simultáneos en una única RTX 3060. Además de vietnamita, la model card declara soporte para inglés, chino, japonés, español, italiano y portugués, con mezcla de idiomas dentro de una misma frase (por ejemplo, palabras en inglés insertadas en texto vietnamita).

Es relevante porque combina una licencia permisiva (Apache-2.0), distribución en formatos safetensors y ONNX, y un servidor compatible con la API de OpenAI incluido en el repositorio, lo que facilita su integración en asistentes, aplicaciones de lectura, líneas telefónicas y servicios de noticias. El repositorio ocupa 5,8 GB y fue creado el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS derivado de Kokoro-82M; el repositorio incluye componentes BERT y sintetizador) |
| Parametros totales | 82 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es texto dividido en frases mediante `split_sentences`) |
| Tipos de cuantizacion | No disponible de forma explícita; se distribuyen pesos en fp16 (safetensors) y en ONNX |
| Idiomas soportados | Vietnamita, inglés, chino, japonés, español, italiano y portugués (según la model card; los tags de Hugging Face solo listan vi y en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16), ONNX y PyTorch `.pth` para fine-tuning |

## Arquitectura y entrenamiento

No se dispone de una descripción detallada de la arquitectura interna en la información proporcionada. El modelo es un fine-tuning de Kokoro-82M, un modelo de text-to-speech de 82 millones de parámetros. El pipeline descrito en la model card procesa el texto en dos etapas: primero un normalizador de vietnamita que convierte números, fechas, unidades, monedas, abreviaturas y fórmulas químicas o matemáticas a su forma hablada; después, `sea-g2p` transforma el texto en IPA con tokens de tono. La síntesis se ejecuta con un componente BERT (`bambu_bert.onnx`) y un sintetizador (`bambu_synth*.onnx` o los safetensors equivalentes).

La salida es audio mono a 24 kHz. Cada voz utiliza un vector de estilo fijo, y la API `speak` acepta una lista de frases que se procesan en una sola pasada de GPU. Para textos largos, `split_sentences` en `code/text_tools.py` divide el texto y agrupa frases muy cortas con la siguiente. La model card indica que el modelo se distribuye con 25 voces y que existe un archivo `bambu.pth` (762,5 MB) destinado a fine-tuning. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en vietnamita con tonos completos y voces de las regiones norte, centro y sur.
- Lectura de números, fechas, precios, unidades y fórmulas tal como se pronuncian en voz humana.
- Mezcla de idiomas: palabras y frases en inglés dentro de texto vietnamita sin cambiar de voz.
- Soporte declarado de siete idiomas: vietnamita, inglés, chino, japonés, español, italiano y portugués. Los idiomas distintos del vietnamita pueden requerir el parámetro `lang=`; español, italiano y portugués dependen de espeak-ng y phonemizer.
- 25 voces incluidas, con vectores de estilo fijos por voz.
- Procesamiento por lotes de frases en una sola pasada de GPU.
- Ejecución en CPU sin PyTorch mediante ONNX Runtime.
- Servidor compatible con la API de OpenAI incluido en el repositorio.
- No se declaran capacidades de visión, tool calling ni razonamiento agéntico, propias de otros tipos de modelo.

## Casos de uso

- Asistentes de voz en vietnamita: el modelo genera audio a 24 kHz con tonos correctos y latencia inferior al tiempo real en CPU, lo que permite respuestas habladas en asistentes conversacionales locales o en servidores modestos.
- Lectura de noticias y artículos: el normalizador convierte cifras, fechas y unidades (por ejemplo, variaciones porcentuales) a texto hablado, de modo que un lector de noticias puede pasar el contenido directamente sin preprocesado manual.
- Aplicaciones de accesibilidad y lectura de documentos: con 82 millones de parámetros y soporte ONNX, puede integrarse en aplicaciones de escritorio o móviles que lean textos en voz alta sin depender de la nube.
- Atención telefónica automatizada: el servidor compatible con OpenAI y la capacidad declarada de 128 flujos en tiempo real en una RTX 3060 lo hacen adecuado para líneas de atención con múltiples llamadas concurrentes.
- Locución multilingüe con mezcla de idiomas: frases en vietnamita que contienen términos en inglés se leen con una sola voz, útil en contenidos técnicos o comerciales donde se mezclan ambos idiomas.
- Generación de audio para contenidos formativos: la lectura de fórmulas químicas y matemáticas y de abreviaturas facilita la producción de material educativo narrado.
- Fine-tuning para voces propias: el archivo `bambu.pth` permite partir de los pesos del modelo para adaptar voces a un hablante o dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente afirma que el modelo se ejecuta más rápido que en tiempo real en una CPU y que soporta 128 flujos en tiempo real en una RTX 3060, sin cifras detalladas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 82 millones de parámetros en fp16, el peso de los safetensors es de aproximadamente 629,9 MB; los archivos ONNX para CPU suman 628,8 MB.
- GPU recomendadas: la model card menciona una RTX 3060 como ejemplo capaz de servir 128 flujos en tiempo real. No se proporcionan recomendaciones para A100, H100 u otras GPU.
- Ejecución en consumer GPU: sí, el modelo está pensado para hardware modesto; también puede ejecutarse en CPU de portátil más rápido que en tiempo real.
- Opciones de despliegue: servidor propio incluido (`BambuServer`), servidor compatible con OpenAI, ejecución en CPU con ONNX Runtime y PyTorch para GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: más rápido que en tiempo real en CPU y 128 flujos en tiempo real en una RTX 3060, según la model card; no se ofrecen medidas más precisas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bambu (Achilles822) | 82 M | vi, en, zh, ja, es, it, pt (según model card) | Apache-2.0 | Hugging Face, ONNX, safetensors | Fine-tuning de Kokoro-82M orientado a vietnamita |
| Kokoro-82M (hexgrad) | 82 M | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face | Modelo base del que deriva Bambu |
| Bambu Gale (Achilles822) | No disponible | Inglés (según la model card) | No disponible | Hugging Face | Variante centrada en inglés con emoción, mencionada en la model card |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de voz, existen riesgos habituales de sesgo de género, acento y representación de hablantes.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí de errores de pronunciación o normalización en textos ambiguos, siglas poco frecuentes o fórmulas complejas.
- Los tags de Hugging Face solo listan vietnamita e inglés, mientras que la model card declara siete idiomas; el soporte de español, italiano y portugués depende de espeak-ng y phonemizer, y el de chino y japonés requiere dependencias adicionales.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base y de las dependencias (sea-g2p, espeak-ng, jieba, pyopenjtalk-plus) antes de distribuirlo en producción.
- El repositorio ocupa 5,8 GB pese al reducido tamaño del modelo, por lo que la descarga completa puede ser costosa; la model card ofrece comandos para descargar solo los archivos necesarios.
- La model card está parcialmente truncada en la información proporcionada; secciones como "Limitations", "Speed" o "Training Details" no están disponibles íntegramente.

## Enlaces

- Hugging Face: https://huggingface.co/Achilles822/bambu
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Demo: https://huggingface.co/spaces/Achilles822/bambu-demo
- Notebook de Colab: https://colab.research.google.com/github/Biubiu82/bambu-breeze/blob/main/bambu_breeze.ipynb
- Código: https://github.com/Biubiu82/bambu-breeze
- Variante en inglés: https://huggingface.co/Achilles822/bambu-gale
- Librería sea-g2p: https://pypi.org/project/sea-g2p/
- Papers referenciados en los tags: arxiv:2306.07691 y arxiv:2203.02395
