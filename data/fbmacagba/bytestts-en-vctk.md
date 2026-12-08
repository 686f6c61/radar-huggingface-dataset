# fbmacagba/bytestts-en-vctk

## Resumen

BytesTTS voice: en-vctk es un modelo de síntesis de voz (text-to-speech) multihablante para inglés británico, distribuido como modelo ONNX dentro del ecosistema BytesTTS. No es un modelo entrenado desde cero: se trata de la conversión a ONNX de los pesos de Coqui TTS `tts_models/en/vctk/vits`, un VITS entrenado originalmente sobre el corpus CSTR VCTK. La conversión la firma el usuario fbmacagba y el objetivo es ofrecer una voz lista para usar en el runtime ligero de BytesTTS sin depender del stack completo de Coqui.

El modelo resuelve un problema práctico: desplegar TTS neuronal de calidad con múltiples voces en entornos donde instalar PyTorch y las dependencias de Coqui resulta costoso o problemático. Al estar en ONNX, el modelo se puede ejecutar con runtimes de inferencia más ligeros, y su tamaño (unos 121 MB) lo hace viable en máquinas modestas. La relevancia actual está en la demanda de voces TTS locales, deterministas y verificables, con licencia permisiva y sin dependencia de servicios en la nube.

Técnicamente es un VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo end-to-end que convierte fonemas en waveform a 22.050 Hz mono. Soporta 109 hablantes del corpus VCTK, con acentos británicos variados (Inglaterra, Escocia, Irlanda del Norte, Gales) y otros acentos presentes en el corpus. La licencia es Apache-2.0 para los pesos y CC BY 4.0 para los datos de entrenamiento, con obligación de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, variacional con decoder adversario) |
| Parámetros totales | no disponible (pesos ONNX de 121.426.686 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por fonemas; longitud limitada por el texto de entrada) |
| Tipos de cuantización | no disponible (se distribuye un único `model.onnx` sin cuantizar declarado) |
| Idiomas soportados | inglés (inglés británico, con acentos regionales del corpus VCTK) |
| Licencia | Apache-2.0 (modelo); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx`), más `config.json`, `speakers.json` y `voice.json` |
| Frecuencia de muestreo | 22.050 Hz, mono, 16 bits |
| Número de hablantes | 109 |
| Dependencia externa | espeak-ng 1.52.0 (fonemización) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es VITS, presentado en el paper arXiv:2106.06103. VITS combina un encoder de texto (sobre fonemas), un prior variacional, un decoder generativo y un discriminador adversarial entrenado de forma conjunta, lo que permite generar waveform directamente desde fonemas sin un vocoder separado en dos etapas. Incluye alineamiento monotónico aprendido (MAS) para estimar duraciones, lo que explica que el modelo produzca duraciones deterministas y reproducibles.

No hubo reentrenamiento: los pesos proceden del release `v0.6.1_models` de Coqui TTS, archivo `tts_models--en--vctk--vits.zip`, y se convirtieron a ONNX tras abrir el checkpoint en un sandbox aislado sin red, con `torch.load(weights_only=True)` y verificación de cada peso contra un port en PyTorch de VITS. La validación reportada compara el port con la salida de Coqui para el hablante `p280`: duraciones idénticas y relación señal-error de al menos 60 dB; el modelo ONNX frente al port, duraciones idénticas y al menos 50 dB. Los datos de entrenamiento originales son el CSTR VCTK Corpus versión 0.92 (Universidad de Edimburgo), un corpus multihablante de inglés con etiquetas de acento y región.

## Capacidades

- Síntesis de voz a partir de texto en inglés, con fonemización vía espeak-ng.
- Selección de hablante entre 109 voces mediante el parámetro `speaker` o `--speaker`.
- Voces con acentos británicos variados: Inglaterra (sur, Londres, Manchester, York), Escocia (Edimburgo, Argyll), Irlanda del Norte (Belfast) y Gales (Cardiff), además de otros acentos presentes en VCTK (americano, canadiense, irlandés, indio, sudafricano, australiano, neozelandés).
- Salida de audio WAV mono a 22.050 Hz.
- Control de velocidad de habla (las muestras se generan a speed 1.0).
- Verificación de integridad de archivos mediante SHA-256 contra `voice.json`.
- Carga desde directorio local (`BytesTTS.load_path`) o descarga verificada (`BytesTTS.load`).
- No soporta clonación de voz por referencia de audio, ni tool calling, ni razonamiento multi-paso; es un modelo puramente TTS.

## Casos de uso

- **Lectura de artículos y documentos en local**: integrar el modelo en un lector de pantalla o pipeline de accesibilidad que convierta texto a audio sin conexión, aprovechando el tamaño reducido (121 MB) y la ejecución ONNX en CPU.
- **Generación de audiolibros y pódcasts con múltiples voces**: asignar hablantes distintos a personajes o secciones usando los 109 identificadores de voz, con acentos británicos diferenciados para dar variedad narrativa.
- **Sistemas de megafonía y avisos automatizados**: generar anuncios pregrabados en inglés británico para transporte, aeropuertos o comercios, con la voz por defecto `p228` o una voz concreta según el contexto regional.
- **Pruebas de calidad (QA) de pipelines TTS**: usar la salida determinista (duraciones idénticas verificadas) como referencia en tests de regresión de sistemas de voz, comparando contra la salida de Coqui con umbrales de relación señal-error.
- **Prototipado de asistentes de voz en inglés**: generar respuestas habladas en un asistente conversacional local para desarrollo, sin depender de APIs de TTS en la nube ni de latencia de red.
- **Investigación en prosodia y acentos**: emplear las etiquetas de acento y región del corpus VCTK para estudiar variación dialectal en la síntesis, generando el mismo texto con voces de distintas regiones.
- **Contenido educativo de idiomas**: producir ejemplos de pronunciación en inglés británico con distintos acentos para materiales de aprendizaje, controlando el hablante por región.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la conversión: relación señal-error de al menos 60 dB entre el port PyTorch y Coqui TTS para el hablante `p280`, y de al menos 50 dB entre el modelo ONNX y el port, con duraciones idénticas en ambos casos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo ONNX ocupa unos 121 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; no se requiere A100 ni H100. Una RTX 4090 o similar no aporta ventaja significativa frente a GPUs modestas por el tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1050 o superior) e incluso en CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) a través de la librería BytesTTS; también es posible cargar el `model.onnx` con otros ejecutores ONNX, aunque la integración oficial es BytesTTS. Requiere espeak-ng 1.52.0 instalado en el sistema.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Hablantes | Idioma | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|---|
| BytesTTS en-vctk (este) | VITS | 109 | Inglés (británico) | ONNX | Apache-2.0 | Texto por fonemas |
| Coqui TTS `tts_models/en/vctk/vits` | VITS | 109 | Inglés (británico) | PyTorch | Apache-2.0 | Texto por fonemas |
| Piper (voces en inglés) | VITS | Variable (1 por voz) | Inglés y otros | ONNX | MIT/Apache según voz | Texto por fonemas |
| Bark | Transformer generativo | Múltiples | Multilingüe | PyTorch | MIT | Texto libre |

La comparación directa más relevante es con el modelo original de Coqui: este repositorio es una conversión del mismo, por lo que la calidad de síntesis debería ser equivalente (verificado con al menos 50 dB de relación señal-error). Frente a Piper, la diferencia principal es el empaquetado: Piper distribuye una voz por modelo, mientras que este ofrece 109 hablantes en un único archivo ONNX. Frente a Bark, este modelo es mucho más ligero y determinista, pero carece de capacidades generativas amplias y de multilingüismo.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas; la fonemización depende de espeak-ng y de sus reglas para inglés.
- Es una conversión, no un reentrenamiento: hereda los sesgos y limitaciones del corpus VCTK y del modelo Coqui original, incluida la distribución demográfica y de acentos del corpus.
- Riesgo de errores de pronunciación en palabras fuera del vocabulario del corpus, siglas, nombres propios y números; la fonemización por reglas de espeak-ng puede fallar en casos ambiguos.
- El hablante `ED` no es un identificador VCTK real: corresponde a la fila 0 de la tabla de hablantes de Coqui, con acento desconocido; su uso puede producir resultados inconsistentes.
- La licencia Apache-2.0 cubre los pesos, pero los datos de entrenamiento (VCTK) están bajo CC BY 4.0, lo que obliga a mantener la atribución indicada en la model card al usar o redistribuir la voz.
- La calidad de las muestras incluidas es la salida del propio modelo, no grabaciones reales; no deben presentarse como voces de personas reales.
- Requiere espeak-ng 1.52.0 como dependencia externa; sin ella, la síntesis no funciona.
- No dispone de clonación de voz, control de emoción ni SSML avanzado documentado en la información disponible.
- El repositorio tiene un uso muy bajo (47 descargas, 0 likes) y fue creado en 2026; no hay evidencia de adopción en producción ni de mantenimiento a largo plazo más allá de las actualizaciones de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbmacagba/bytestts-en-vctk
- Repositorio BytesTTS: https://github.com/jared0565/bytesTTS
- Documentación de instalación de espeak-ng: https://github.com/jared0565/bytesTTS/blob/main/docs/knowledge-base/espeak-ng.md
- Paper de VITS: https://arxiv.org/abs/2106.06103
- CSTR VCTK Corpus (DOI): https://doi.org/10.7488/ds/2645
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- espeak-ng: https://github.com/espeak-ng/espeak-ng
