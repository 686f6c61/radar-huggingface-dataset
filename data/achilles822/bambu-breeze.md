# Achilles822/bambu-breeze

## Resumen

Bambu Breeze es un modelo de texto a voz (TTS) de codigo abierto con 82 millones de parametros, afinado a partir de Kokoro-82M y publicado por el usuario Achilles822. Su proposito principal es la sintesis de voz en vietnamita con tonos completos y voces de las tres regiones del pais (norte, centro y sur), ademas de leer de forma natural numeros, fechas, precios, unidades y formulas tal como se pronuncian oralmente. Tambien puede leer palabras y frases en ingles insertadas dentro de texto vietnamita sin cambiar de voz.

El modelo esta disenado para ejecutarse mas rapido que el tiempo real en una CPU de portatil, lo que lo hace apto para asistentes, lectura de noticias, aplicaciones de lectura y centralitas telefonicas. Ademas de vietnamita, la model card declara soporte para ingles, chino, japones, espanol, italiano y portugues, con normalizacion de texto previa y conversion a IPA mediante sea-g2p. Se distribuye con pesos en safetensors (para GPU) y ONNX (para CPU), junto con un servidor compatible con la API de OpenAI.

Su relevancia actual radica en la combinacion de un tamano muy reducido, licencia Apache-2.0 permisiva y una implementacion lista para produccion (25 voces, 128 flujos en tiempo real en una RTX 3060), lo que facilita el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la informacion proporcionada; derivado de Kokoro-82M) |
| Parametros totales | 82 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; procesa texto por frases) |
| Tipos de cuantizacion | No disponible (se ofrecen pesos fp16 en safetensors y modelos ONNX; no se detallan cuantizaciones adicionales) |
| Idiomas soportados | Vietnamita, ingles, chino, japones, espanol, frances, italiano, portugues, hindi (segun metadatos; la model card detalla vietnamita, ingles, chino, japones, espanol, italiano y portugues) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (fp16), ONNX, PyTorch (.pth para fine-tuning) |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna del modelo; se indica que esta afinado a partir de Kokoro-82M, un modelo TTS de 82 millones de parametros. El pipeline de inferencia incluye un normalizador de texto en vietnamita (numeros, fechas, unidades, monedas, abreviaturas, formulas quimicas y matematicas), seguido de la conversion a IPA con tokens de tono mediante sea-g2p. Cada voz emplea un vector de estilo fijo. El modelo tambien incorpora componentes tipo BERT (fichero `bambu_bert.onnx`) para el procesamiento del texto.

No se han proporcionado datos sobre el numero de tokens o horas de audio empleados en el entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona una seccion de detalles de entrenamiento para la version v1.0, pero su contenido no aparece en la informacion disponible. La salida de audio es mono a 24 kHz.

## Capacidades

- Sintesis de voz en vietnamita con tonos completos y 25 voces que cubren las variantes del norte, el centro y el sur.
- Lectura natural de numeros, fechas, precios, unidades, abreviaturas y formulas quimicas y matematicas.
- Mezcla de idiomas: lectura de palabras y frases en ingles dentro de texto vietnamita sin cambiar de voz.
- Soporte adicional de chino, japones, espanol, italiano y portugues mediante el parametro `lang` y espeak-ng.
- Procesamiento por lotes de frases en una sola pasada de GPU.
- Servidor compatible con la API de OpenAI incluido en el repositorio.
- Ejecucion en CPU mediante ONNX Runtime sin necesidad de PyTorch.
- Gestion de textos largos mediante `split_sentences`, que agrupa frases muy cortas con la siguiente.
- No se describen capacidades de clonacion de voz, control de emociones ni tool calling.

## Casos de uso

- Asistentes de voz en vietnamita: el modelo sintetiza respuestas en tiempo real con tonos correctos y voces regionales, lo que permite integrarlo en asistentes conversacionales con latencia baja incluso en CPU.
- Lectura de noticias y articulos: el normalizador convierte cifras, precios y fechas a su forma oral, de modo que un lector de noticias puede pronunciar frases como "el oro subio un 1,5 %" de forma natural sin preprocesado manual.
- Audiolibros y aplicaciones de lectura: las 25 voces y el procesamiento por lotes de frases permiten generar capitulos completos de forma rapida, y `split_sentences` facilita dividir textos largos en fragmentos adecuados.
- Centralitas telefonicas e IVR: con 128 flujos en tiempo real en una RTX 3060, el modelo puede atender multiples llamadas simultaneas con mensajes pregrabados o dinamicos en vietnamita.
- Contenido multilingue para el sudeste asiatico: la mezcla de ingles dentro de vietnamita y el soporte de chino y japones permiten generar locuciones para menus, tutoriales o anuncios que combinan terminos tecnicos en ingles.
- Fine-tuning para dominios especificos: el fichero `bambu.pth` de 762,5 MB permite ajustar el modelo con datos propios, por ejemplo para voces de marca o terminologia sectorial.
- Generacion de audio en entornos sin GPU: la ruta ONNX con `bambu_onnx` funciona en CPU, adecuada para servidores modestos o aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye secciones de calidad y velocidad, pero sus cifras concretas no aparecen en el material proporcionado. El unico dato de rendimiento explicito es que el modelo sirve 128 flujos en tiempo real en una RTX 3060 y que se ejecuta mas rapido que el tiempo real en CPU.

## Requisitos de hardware

- Pesos fp16 en safetensors: 629,9 MB, aptos para GPU NVIDIA.
- Pesos ONNX para CPU: 628,8 MB, ejecutables sin PyTorch mediante ONNX Runtime.
- Fichero `bambu.pth` para fine-tuning: 762,5 MB.
- Tamano total del repositorio: 5,8 GB.
- Cabe en cualquier GPU consumer actual por su reducido tamano; la model card cita una RTX 3060 como referencia para 128 flujos en tiempo real.
- Despliegue en CPU mediante `bambu_onnx` con dependencias `onnxruntime`, `numpy`, `soundfile`, `sea-g2p`, `jieba` y `num2words`.
- Despliegue en GPU con PyTorch, `transformers<5`, `safetensors`, `sea-g2p` y `soundfile`.
- Servidor compatible con la API de OpenAI incluido en el repositorio.
- Latencia y throughput: no se proporcionan cifras detalladas salvo la capacidad de 128 flujos en tiempo real en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Bambu Breeze | 82 M | 7 declarados en model card (hasta 9 en metadatos) | Apache-2.0 | Afinado desde Kokoro-82M; voces regionales vietnamitas; ONNX y safetensors |
| Kokoro-82M | 82 M | No disponible en la informacion | No disponible en la informacion | Modelo base del que deriva Bambu Breeze |
| Bambu Gale | No disponible en la informacion | Ingles (segun la model card) | No disponible en la informacion | Modelo hermano orientado a ingles con emocion |

No se dispone de datos de benchmarks para comparar el rendimiento frente a Kokoro-82M u otros modelos TTS.

## Limitaciones y advertencias

- El enfoque principal es el vietnamita; el soporte de otros idiomas depende del parametro `lang` y, para espanol, italiano y portugues, de espeak-ng, lo que puede afectar la naturalidad.
- El idioma de salida viene determinado por la voz seleccionada: una voz `vi_` lee vietnamita (con palabras en ingles incrustadas) y una voz `en_` lee ingles, por lo que usar otra combinacion requiere indicar `lang` explicitamente.
- Requiere instalar dependencias adicionales para chino y japones (`cn2an`, `pypinyin`, `pypinyin-dict`, `pyopenjtalk-plus`).
- No se describen mecanismos de clonacion de voz ni control de emociones; para ingles con emocion la model card remite a Bambu Gale.
- La model card no detalla sesgos conocidos ni tasas de alucinacion; al tratarse de un modelo TTS, los errores se manifiestan como pronunciaciones incorrectas o prosodia inadecuada.
- La lista de idiomas difiere entre los metadatos (incluye frances e hindi) y la model card (vietnamita, ingles, chino, japones, espanol, italiano y portugues); conviene verificar el soporte de frances e hindi antes de usarlos en produccion.
- Aunque la licencia Apache-2.0 permite uso comercial, el usuario debe cumplir las condiciones de las dependencias externas (sea-g2p, espeak-ng, modelos base) que puedan tener sus propias licencias.
- El modelo base Kokoro-82M tiene su propia licencia y condiciones que conviene revisar antes de redistribuir derivados.

## Enlaces

- Hugging Face: https://huggingface.co/Achilles822/bambu-breeze
- Demo en Spaces: https://huggingface.co/spaces/Achilles822/bambu-demo
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo hermano Bambu Gale: https://huggingface.co/Achilles822/bambu-gale
- Repositorio GitHub: https://github.com/Biubiu82/bambu-breeze
- Notebook Colab: https://colab.research.google.com/github/Biubiu82/bambu-breeze/blob/main/bambu_breeze.ipynb
- Articulo arXiv citado en metadatos: https://arxiv.org/abs/2306.07691
- Articulo arXiv citado en metadatos: https://arxiv.org/abs/2203.02395
- Libreria sea-g2p: https://pypi.org/project/sea-g2p/
