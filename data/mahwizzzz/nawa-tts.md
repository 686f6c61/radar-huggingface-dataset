# mahwizzzz/Nawa-TTS

## Resumen

Nawa-TTS es un modelo de síntesis de voz (text-to-speech) para urdu desarrollado por mahwizzzz (Mahwiz Khalil, con Adnan Zaidi y Danish Mahdi como coautores). Se trata de un modelo compacto que ofrece dos voces, femenina y masculina, y que se ejecuta íntegramente en CPU mediante ONNX Runtime, sin necesidad de GPU ni de conexión a internet. El modelo se distribuye bajo licencia MIT y su repositorio ocupa apenas 0,1 GB.

La relevancia de Nawa radica en su enfoque de destilación a nivel de datos: se entrenó a partir de habla sintética generada por el modelo profesor OmniVoice, lo que permite prescindir del profesor, de un alineador forzado y de un léxico de pronunciación durante la inferencia. Con un tamaño de pesos de entre 8,6 MB (INT8) y 20,3 MB (FP32), el modelo logra una velocidad de síntesis muy superior al tiempo real en CPU (hasta 249x en FP16) y una inteligibilidad competitiva con su profesor en el conjunto de evaluación interno.

Arquitectónicamente es un transformer acústico no autorregresivo de estilo FastPitch, con predictores de duración, tono y energía, embeddings de hablante aprendidos y un vocoder ConvNeXt de estilo Vocos. Genera audio mono a 22,05 kHz y está pensado para despliegues ligeros en entornos con recursos limitados, especialmente para la comunidad lingüística urdu parlante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer acústico no autorregresivo estilo FastPitch con predictores de duración, tono y energía; vocoder ConvNeXt estilo Vocos |
| Parámetros totales | 8M (variante Nawa-8M, la principal); existen variantes de 4M y 12M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32, FP16, INT8 dinámica (ONNX); checkpoints PyTorch |
| Idiomas soportados | Urdu (ur) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32, FP16, INT8) y PyTorch |

## Arquitectura y entrenamiento

Nawa es un modelo TTS no autorregresivo que sigue el paradigma FastPitch: un transformer acústico que predice representaciones mel a partir de texto tokenizado en grafemas, con predictores explícitos de duración, tono (pitch) y energía que permiten controlar la prosodia. Incorpora embeddings de hablante aprendidos para las dos voces (femenina y masculina) y un vocoder ConvNeXt de estilo Vocos que convierte las representaciones mel en audio mono a 22,05 kHz. El modelo se entrenó mediante destilación de conocimiento a nivel de datos: se generó habla sintética con el modelo profesor OmniVoice y se entrenó al estudiante sobre esas muestras, de modo que en inferencia no se necesita el profesor, ni un alineador forzado, ni un léxico de pronunciación.

Los datos de entrenamiento provienen del dataset `mahwizzzz/sig`, con 64.749 enunciados filtrados que suman 111 horas de audio, con las mismas frases presentes en ambas voces. La model card menciona ablaciones sobre la contribución de los predictores de tono y energía, los embeddings de hablante, la fusión de tokens y el diseño del vocoder, así como una receta de entrenamiento del vocoder en dos fases (espectral y luego adversarial) inspirada en la implementación Paradee. No se especifica en la información disponible el número exacto de tokens de texto ni la composición detallada del corpus más allá de la descripción del dataset.

## Capacidades

- Síntesis de voz en urdu a partir de texto normalizado tokenizado en grafemas.
- Dos voces seleccionables: femenina y masculina.
- Control de la velocidad de habla (pace ajustable).
- Ejecución offline en CPU mediante ONNX Runtime, sin dependencias de red.
- Tres formatos de cuantización ONNX (FP32, FP16, INT8) más checkpoints PyTorch.
- Interfaz de línea de comandos y API de Python (`nawa.Nawa`).
- No soporta tool calling, function calling ni razonamiento multi-step (no es un modelo de lenguaje).
- No soporta visión ni audio de entrada; es exclusivamente texto a voz.
- No soporta habla con mezcla de código (code-mixed); las palabras en inglés con alfabeto latino se descartan.

## Casos de uso

- Lectura de contenidos en urdu para accesibilidad: el modelo puede convertir artículos, noticias o documentación a audio en CPU, lo que permite integrarlo en aplicaciones de lectura por voz para personas con discapacidad visual sin requerir hardware especializado.
- Asistentes de voz embebidos: con pesos de 8,6 MB en INT8 y una velocidad de hasta 107x tiempo real en CPU, puede desplegarse en dispositivos de bajo consumo (Raspberry Pi, routers, televisiones) para respuestas habladas en urdu.
- Audiolibros y narración automatizada: la posibilidad de elegir voz femenina o masculina y ajustar la velocidad permite generar narraciones con consistencia de hablante a lo largo de textos largos.
- Sistemas de anuncios y megafonía: generación de avisos pregrabados o dinámicos en urdu para transporte público, aeropuertos o comercios, con síntesis más rápida que el tiempo real.
- Prototipado de interfaces conversacionales: al ser un modelo MIT de pequeño tamaño, sirve para experimentar con pipelines de voz (ASR + TTS) en investigación lingüística del urdu sin costes de infraestructura.
- Educación y aprendizaje de idiomas: puede generar pronunciaciones de frases en urdu para materiales didácticos, aunque con las limitaciones de prosodia y vocales breves que se indican más abajo.
- Localización de contenido: conversión de textos formales en urdu a audio para publicaciones, boletines o comunicados institucionales.

## Benchmarks y rendimiento

Evaluación de inteligibilidad sobre 200 frases de test retenidas, sin solapamiento de texto con el entrenamiento, medida con CER/WER de Whisper-medium tras normalización del urdu:

| Sistema | WER (%) | CER (%) | Similitud de hablante |
|---|---:|---:|---:|
| OmniVoice (profesor) | 12,0 | 3,3 | 1,000 |
| Nawa-4M | 13,9 | 3,9 | 0,705 |
| Nawa-8M | 12,0 | 3,1 | 0,755 |
| Nawa-12M | 11,8 | 3,0 | 0,767 |

Rendimiento en CPU (4 hilos):

| Formato | Tamaño | RTF | Velocidad |
|---|---:|---:|---:|
| PyTorch FP32 | 16,0 MB | 0,0057 | 175,6x |
| ONNX FP32 | 20,3 MB | 0,0044 | 226,1x |
| ONNX FP16 | 12,4 MB | 0,0040 | 249,3x |
| ONNX INT8 | 8,6 MB | 0,0093 | 107,7x |

Evaluación fuera de dominio sobre 100 frases de FLEURS en urdu: Nawa-8M obtuvo un 4,4 % de CER en voz femenina, 4,4 % en masculina y 4,4 % combinado; las grabaciones humanas obtuvieron un 10,3 % de CER bajo la misma evaluación con Whisper. En una prueba de escucha ciega con un único oyente y 32 clips, Nawa-8M obtuvo una puntuación media de naturalidad de 3,25/5, siendo la voz masculina la más débil.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU. Los pesos ocupan entre 8,6 MB (INT8) y 20,3 MB (FP32).
- GPU recomendadas: no aplica; cualquier GPU compatible con ONNX Runtime podría usarse, pero no es el objetivo del modelo.
- Cabe en cualquier CPU consumer moderna; no se especifican requisitos mínimos de RAM más allá de los propios pesos.
- Opciones de despliegue: ONNX Runtime (FP32, FP16, INT8) y PyTorch; instalación vía `pip install git+https://github.com/mwzkhalil/nawa-tts`.
- Latencia y throughput: RTF de 0,0040 a 0,0093 según formato (4 hilos), es decir, entre 107x y 249x más rápido que el tiempo real. El formato FP16 es el más rápido (249,3x); el INT8 es el más pequeño pero también el más lento (107,7x).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nawa-8M | 8M | No disponible | Urdu | MIT | ONNX y PyTorch |
| OmniVoice (profesor) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Nawa-4M | 4M | No disponible | Urdu | MIT | ONNX y PyTorch |
| Nawa-12M | 12M | No disponible | Urdu | MIT | ONNX y PyTorch |

No se dispone en la información proporcionada de otros modelos TTS comparables de la misma categoría (urdu, ligero, CPU) para establecer una comparación externa. La comparación más directa es con el propio profesor OmniVoice, que obtiene un WER de 12,0 % y un CER de 3,3 % frente al 12,0 % y 3,1 % de Nawa-8M, con una similitud de hablante de 1,000 frente a 0,755.

## Limitaciones y advertencias

- Los datos de entrenamiento son predominantemente urdu formal y religioso, lo que puede sesgar el estilo y el vocabulario hacia ese registro.
- El modelo hereda errores de pronunciación de su profesor OmniVoice.
- Las vocales breves no escritas pueden pronunciarse incorrectamente.
- Las palabras en inglés con alfabeto latino se descartan; no se soporta habla con mezcla de código.
- La evaluación humana se realizó con un único oyente y 32 clips, por lo que requiere validación con oyentes nativos independientes y un conjunto de test mayor.
- UTMOS está entrenado en inglés y solo debe interpretarse como métrica relativa.
- La similitud de hablante (0,755) es notablemente inferior a la del profesor (1,000), lo que puede afectar a aplicaciones que requieran una identidad de voz muy fiel.
- Aunque la licencia es MIT, el modelo genera voces sintéticas derivadas de grabaciones de referencia; deben respetarse los derechos de las grabaciones originales, divulgar que el habla es sintética y no usarlo para suplantar a personas reales.

## Enlaces

- Hugging Face: https://huggingface.co/mahwizzzz/Nawa-TTS
- Repositorio GitHub: https://github.com/mwzkhalil/nawa-tts
- Dataset: https://huggingface.co/datasets/mahwizzzz/sig
- Paper de OmniVoice: arXiv:2604.00688
