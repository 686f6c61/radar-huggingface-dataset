# Achilles822/bambu

## Resumen

Bambu Breeze es un modelo de síntesis de voz (text-to-speech) de código abierto con 82 millones de parámetros, desarrollado por Achilles822 y afinado a partir de hexgrad/Kokoro-82M. Su propósito principal es la lectura de texto en vietnamita con tonos completos, normalización de números, fechas, unidades y fórmulas, además de la lectura de palabras y frases en inglés insertadas dentro de texto vietnamita.

El modelo se distribuye en tres formatos: pesos completos en PyTorch (762,5 MB), versión fp16 en safetensors (163,6 MB) y versión ONNX para CPU sin dependencia de PyTorch (325,2 MB en dos ficheros). Su tamaño reducido permite inferencia más rápida que el tiempo real en CPU, lo que lo hace adecuado para despliegues en entornos con recursos limitados.

La relevancia actual del modelo radica en su combinación de licencia Apache 2.0, soporte multilingüe declarado (vietnamita, inglés, chino, japonés, español, francés, italiano, portugués e hindi) y la disponibilidad de un servidor compatible con la API de OpenAI, lo que facilita su integración en aplicaciones existentes sin cambios de código significativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Kokoro-82M, arquitectura no detallada en la información proporcionada) |
| Parámetros totales | 82 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | fp16 (safetensors), ONNX (CPU), pesos completos en PyTorch (.pth) |
| Idiomas soportados | Vietnamita e inglés (principales); chino, japonés, español, francés, italiano, portugués e hindi (mediante espeak-ng o módulos específicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch), .safetensors (fp16), .onnx (CPU) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo más allá de indicar que deriva de Kokoro-82M y que el pipeline es text-to-speech. El flujo de inferencia descrito incluye un normalizador de texto vietnamita (números, fechas, unidades, monedas, abreviaturas, fórmulas químicas y matemáticas), seguido de una conversión a IPA con tokens de tono mediante la librería sea-g2p, y finalmente la síntesis de audio a 24 kHz mono.

El entrenamiento se realizó en dos versiones: v1.0 (15 de diciembre de 2026) con datos de voz sintética, y v1.1 (17 de diciembre de 2026) afinada a partir de v1.0. El coste de entrenamiento de v1.0 se estima en 350 horas de GPU A100 de 80 GB, con un coste aproximado de 400 USD. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset. Cada voz utiliza un vector de estilo fijo propio.

## Capacidades

- Síntesis de voz en vietnamita con tonos completos y lectura natural.
- Normalización de texto vietnamita: números, fechas, unidades, monedas, abreviaturas, fórmulas químicas y matemáticas.
- Lectura de palabras y frases en inglés insertadas dentro de texto vietnamita.
- Soporte de otros idiomas mediante parámetro `lang`: inglés, chino, japonés, y a través de espeak-ng: español, francés, italiano, portugués e hindi.
- Procesamiento por lotes de múltiples frases en una sola pasada de GPU.
- División automática de texto largo en frases mediante `split_sentences`.
- Servidor compatible con la API de OpenAI para integración directa en aplicaciones existentes.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime.
- Salida de audio a 24 kHz mono.
- Voces múltiples con vectores de estilo fijos (por ejemplo, `vi_nam1_bac`, `vi_nu2_bac`).

## Casos de uso

- Audiolibros y lectura de contenido largo: el modelo puede procesar textos extensos dividiéndolos en frases mediante `split_sentences` y sintetizándolas por lotes, con la ventaja de que la inferencia en CPU es más rápida que el tiempo real, lo que permite generar horas de audio en plazos razonables.
- Atención al cliente por voz en vietnamita: el servidor compatible con OpenAI permite sustituir el endpoint de voz de aplicaciones existentes cambiando únicamente la `base_url`, manteniendo el streaming por frases y el reparto de GPU entre llamantes.
- Sistemas de navegación o anuncios con números y unidades: la normalización integrada de números, fechas, unidades y monedas hace que el modelo lea correctamente expresiones como "1,5%" o fórmulas sin preprocesado adicional.
- Contenido educativo bilingüe vietnamita-inglés: el modelo lee palabras y frases en inglés insertadas en texto vietnamita, adecuado para materiales didácticos de idiomas o documentación técnica mixta.
- Integración en pipelines de CI/CD para generación de avisos de voz: la versión ONNX sin PyTorch (325 MB) permite desplegar síntesis de voz en contenedores ligeros o entornos sin GPU, generando mensajes de estado o alertas en vietnamita.
- Prototipado rápido de interfaces de voz: el notebook de Colab y la demo en Hugging Face Spaces permiten probar voces y textos sin infraestructura propia, útil para validar productos antes de invertir en despliegue.
- Accesibilidad y lectura de documentos: la capacidad de leer fórmulas químicas y matemáticas normalizadas facilita la conversión de material científico a audio para personas con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de evaluación (v1.0) pero no incluye tablas con métricas numéricas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82 millones de parámetros, la versión fp16 (163,6 MB) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en A100 de 80 GB, pero la inferencia no requiere GPU dedicada; la versión ONNX está diseñada para CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) dada la baja huella de memoria.
- Opciones de despliegue: servidor propio `BambuServer` (PyTorch), ONNX Runtime para CPU sin PyTorch, servidor compatible con OpenAI (`code/openai_server.py`, con opción `--fast` para más llamantes), y demo en Hugging Face Spaces.
- Latencia y throughput: se indica que en CPU el modelo es más rápido que el tiempo real; no se proporcionan cifras concretas de latencia o throughput. El arranque del servidor OpenAI en modo `--fast` tarda aproximadamente 3 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bambu Breeze | 82M | No aplica (TTS) | Apache 2.0 | Hugging Face, ONNX, PyTorch |
| Kokoro-82M (modelo base) | 82M | No aplica (TTS) | Apache 2.0 | Hugging Face |
| Otros modelos TTS de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre benchmarks comparativos ni de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información proporcionada; al estar entrenado principalmente con voz sintética en v1.0, podría presentar artefactos propios de datos sintéticos.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos de lenguaje, pero la síntesis podría producir pronunciaciones incorrectas en textos fuera de dominio o con caracteres no cubiertos por el normalizador.
- Limitaciones de contexto o idioma: el modelo está optimizado para vietnamita; los idiomas adicionales (español, francés, italiano, portugués, hindi) dependen de espeak-ng y pueden tener calidad inferior. Chino y japonés requieren dependencias adicionales (cn2an, pypinyin, pyopenjtalk-plus).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener el aviso de licencia y atribución correspondiente.
- Caveats para producción: el servidor OpenAI en modo `--fast` tarda unos 3 minutos en arrancar; la salida es mono a 24 kHz, por lo que para aplicaciones que requieran estéreo o frecuencias superiores habría que posprocesar. Las voces tienen vectores de estilo fijos, lo que limita la personalización sin reentrenamiento.
- El repositorio tiene 0 descargas registradas en el momento de la consulta, lo que sugiere un modelo recién publicado y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Achilles822/bambu
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Achilles822/bambu-demo
- Notebook de Colab: https://colab.research.google.com/github/Biubiu82/bambu-breeze/blob/main/bambu_breeze.ipynb
- Repositorio GitHub: https://github.com/Biubiu82/bambu-breeze
- Librería sea-g2p: https://pypi.org/project/sea-g2p/
- Pesos completos: https://huggingface.co/Achilles822/bambu-breeze/resolve/main/weights/bambu.pth
- Pesos fp16: https://huggingface.co/Achilles822/bambu-breeze/resolve/main/weights/bambu-breeze-v1-fp16.safetensors
- Pesos ONNX (BERT): https://huggingface.co/Achilles822/bambu-breeze/resolve/main/onnx/bambu_bert.onnx
- Pesos ONNX (síntesis): https://huggingface.co/Achilles822/bambu-breeze/resolve/main/onnx/bambu_synth.onnx
- Muestra de audio: https://huggingface.co/Achilles822/bambu-breeze/resolve/main/samples/HEARME.wav
- Papers referenciados: arxiv:2306.07691 y arxiv:2203.02395
