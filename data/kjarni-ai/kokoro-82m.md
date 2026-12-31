# kjarni-ai/Kokoro-82M

## Resumen

Kokoro-82M para Kjarni es una redistribución del modelo de síntesis de voz Kokoro-82M de hexgrad, convertido a safetensors con los pesos sin modificar y publicado por kjarni-ai para ejecutarse localmente a través de la librería nativa Kjarni. Resuelve la síntesis de voz offline (text-to-speech) en seis idiomas (inglés, español, francés, italiano, portugués de Brasil e hindi) a 24 kHz sin necesidad de Python, PyTorch, espeak-ng ni ONNX Runtime.

El modelo tiene 81.763.410 parámetros y un tamaño de descarga de aproximadamente 355 MB, lo que lo sitúa en la categoría de modelos TTS ligeros aptos para ejecución en CPU y GPU de consumo. Incorpora los diccionarios ingleses de misaki para convertir texto en fonemas y recurre a un modelo auxiliar byT5 (1,2 GB) para las palabras que no figuran en esos diccionarios. Se publica bajo licencia Apache 2.0, lo que permite uso comercial y modificación.

Su relevancia actual radica en que ofrece un pipeline TTS autocontenido y multiplataforma (CLI, Python, Rust, C#, C++23 y Go) con 54 voces heredadas de hexgrad y soporte multilingüe con reglas propias de normalización de números, horas, fechas y divisas, eliminando dependencias pesadas en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (según tags de la model card); detalles de capas no disponibles |
| Parametros totales | 81.763.410 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS); texto largo se trocea por frases y se concatena, sin límite de longitud |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (americano y británico), español, francés, italiano, portugués de Brasil e hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos relevantes: pipeline `text-to-speech`, frecuencia de muestreo de salida de 24 kHz, tamaño del repositorio de 0,5 GB, modelo base `hexgrad/Kokoro-82M`, librería `kjarni`.

## Arquitectura y entrenamiento

La model card identifica el modelo como una conversión de hexgrad/Kokoro-82M a safetensors con los pesos intactos, etiquetado como StyleTTS2. No se proporcionan detalles sobre el número de capas, dimensión de los embeddings, mecanismo de atención ni configuración del decodificador acústico o del vocoder. El modelo opera en dos etapas: un frontend G2P que convierte texto en fonemas y un sintetizador que genera audio a 24 kHz.

El frontend de conversión texto-fonema replica el comportamiento de misaki (el G2P propio de Kokoro), usando sus diccionarios gold y silver y normalizando números, precios, horas, fechas y unidades. Las palabras ausentes de esos diccionarios se resuelven mediante byt5-g2p (`kjarni-ai/g2p_multilingual_byT5_small_100`, 1,2 GB), donde misaki recurre a espeak-ng. Para español, francés, italiano, portugués e hindi, Kjarni implementa reglas propias en lugar de espeak-ng. No se indica en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) offline a 24 kHz en inglés americano y británico, español, francés, italiano, portugués de Brasil e hindi.
- 54 voces heredadas de hexgrad; las que empiezan por `a` son inglés americano y por `b` inglés británico (`af_heart` es la mejor valorada según la model card). Se pueden mezclar voces, por ejemplo `"af_bella,af_sky"`.
- Normalización de números, precios, horas, fechas y unidades en los seis idiomas; la model card reporta tasas de acierto en lectura de palabras de 97-99 % en las lenguas no inglesas (con resultados held out de 83-92 %).
- Control de pronunciación mediante fichero de léxico (`--lexicon`, `load_lexicon`) o notación inline tipo `[Kjarni](/kjˈɑɹni/)`.
- Salida de marcas temporales por palabra (`--words words.json`) y visualización de fonemas (`--show-phonemes`).
- Texto largo sin límite de longitud: se procesa por frases y se concatena el audio.
- Exportación a MP3, WAV, FLAC y OPUS sin ffmpeg, según la extensión del fichero.
- API nativa en CLI, Python, Rust, C# (C++23) y Go mediante la librería Kjarni; no requiere runtime Python, PyTorch, espeak-ng ni ONNX Runtime.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada: es un modelo exclusivamente TTS.

## Casos de uso

- Lectura de notificaciones y avisos en aplicaciones de escritorio o móviles: el modelo pesa unos 355 MB y funciona sin conexión, por lo que puede incrustarse en clientes locales para leer alertas de transporte, recordatorios o mensajes sin depender de servicios en la nube.
- Accesibilidad y lectores de pantalla: la salida a 24 kHz y la capacidad de generar marcas temporales por palabra (`--words`) permiten sincronizar el resaltado de texto con el audio en lectores de documentos.
- Generación de audio para contenidos formativos o podcasts automatizados: el procesamiento por frases sin límite de longitud permite narrar artículos o guiones extensos, y la mezcla de voces (`"af_bella,af_sky"`) aporta variedad de narradores.
- Atención telefónica o asistentes de voz en español, francés, italiano, portugués o hindi: las reglas propias de normalización leen horas, fechas y divisas correctamente (por ejemplo, «El tren sale a las 6:45» o «R$ 12,50»), evitando errores de pronunciación en respuestas dinámicas.
- Integración en pipelines de C++, Rust o Go de sistemas embebidos o servidores de baja latencia: la librería nativa evita el coste de un runtime Python o de PyTorch, lo que reduce el consumo de memoria y simplifica el despliegue.
- Personalización de pronunciación en dominios técnicos o de marca: mediante `--lexicon` o la notación inline se pueden fijar nombres propios, siglas o términos especializados que los diccionarios genéricos pronunciarían mal.
- Generación de audiolibros o audiolibros técnicos en varios idiomas desde un mismo pipeline: el modelo reutiliza las mismas reglas de normalización numérica en las seis lenguas soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en formato de tabla comparativa (MMLU, HumanEval, GSM8K u otros). La model card únicamente aporta métricas internas de exactitud en la conversión texto-fonema para las lenguas no inglesas:

| Idioma | Voces | Exactitud en palabras (completo) | Exactitud en palabras (held out) |
|---|---|---|---|
| Español | `ef_dora`, `em_alex`, `em_santa` | 195 de 200 frases (97 de 100) | 97 de 100 |
| Francés | `ff_siwis` | 99 % | 92 % |
| Italiano | `if_sara`, `im_nicola` | 97 % | 83 % |
| Portugués de Brasil | `pf_dora`, `pm_alex`, `pm_santa` | 99 % | 91 % |
| Hindi | `hf_alpha`, `hf_beta`, `hm_omega`, `hm_psi` | 99 % | 92 % |

No hay datos disponibles sobre MOS, similitud de hablante ni latencia medida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 81,7 millones de parámetros en safetensors y un tamaño de descarga de 355 MB, la inferencia cabe holgadamente en unos pocos GB de memoria, tanto en CPU como en GPU.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo es apto para GPU de consumo.
- Ejecución en GPU de consumo: sí, el tamaño del modelo (355 MB) permite ejecutarlo en tarjetas de gama media y en CPU sin requisitos especiales.
- Opciones de despliegue: librería nativa Kjarni (Kjarni 0.9.5 o superior; las voces de francés, italiano, portugués e hindi y el tagger requieren 0.9.7), con API en CLI, Python, Rust, C# (C++23) y Go. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.
- Almacenamiento: el modelo ocupa unos 355 MB y descarga al primer uso; el modelo auxiliar byT5 para G2P ocupa 1,2 GB y también se descarga con el modelo.

## Comparativa con modelos similares

No se han proporcionado datos suficientes para elaborar una comparativa con alternativas de la misma categoría. El único punto de referencia explícito en la información disponible es su modelo base, `hexgrad/Kokoro-82M`, del que esta versión es una conversión a safetensors con los pesos sin modificar.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Kokoro-82M | 81.763.410 | No aplica (TTS) | Apache 2.0 | safetensors | Hub de Hugging Face, ejecución vía Kjarni |
| hexgrad/Kokoro-82M (modelo base) | No disponible en la información proporcionada | No aplica (TTS) | No disponible | No disponible | Hub de Hugging Face |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo exclusivamente de síntesis de voz: no realiza generación de texto, razonamiento ni otras tareas.
- El tag de idiomas del Hub indica únicamente `en`, mientras que la model card declara seis idiomas; conviene verificar la disponibilidad de voces no inglesas, que además requieren Kjarni 0.9.7 o superior.
- Las métricas internas de exactitud en palabras de las lenguas no inglesas son inferiores en conjuntos held out (83 % en italiano, 91 % en portugués), lo que indica que la normalización de casos atípicos puede fallar.
- Puede haber errores de pronunciación en nombres propios, siglas o términos técnicos no incluidos en los diccionarios de misaki; se recomienda usar `--lexicon` o notación inline para corregirlos.
- La conversión G2P de las lenguas no inglesas no usa espeak-ng sino reglas propias, por lo que puede divergir del comportamiento del pipeline original de Kokoro.
- No hay datos publicados sobre calidad subjetiva (MOS), sesgos de hablante o robustez ante texto ruidoso.
- Licencia Apache 2.0: permite uso comercial y obra derivada siempre que se conserve el aviso de licencia y se indique que los pesos provienen de hexgrad/Kokoro-82M; no se especifican restricciones adicionales.
- La inferencia depende de la librería Kjarni, que requiere una versión mínima (0.9.5, o 0.9.7 para varias lenguas); versiones anteriores no podrán cargar el modelo o las voces más recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Kokoro-82M
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo auxiliar G2P byT5: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Web de Kjarni: https://kjarni.ai
- Instalación y documentación de Kjarni: https://github.com/kjarni-ai/kjarni#install
- Releases de Kjarni (cabeceras y librerías para C++): https://github.com/kjarni-ai/kjarni/releases/latest
- SDK de Go: https://github.com/kjarni-ai/kjarni-go
- Blog de Kjarni sobre español (y resto de idiomas): https://kjarni.ai/blog
- Lista de voces: VOICES.md (referenciado en la model card)
- Artículos arXiv citados en los tags: arxiv:2306.07691, arxiv:2203.02395
