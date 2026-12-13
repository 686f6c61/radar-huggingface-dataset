# mouthful/wav2vec2-large-xlsr-53-finnish-phone

## Resumen

El modelo `mouthful/wav2vec2-large-xlsr-53-finnish-phone` es un reconocedor de fonemas (en la práctica, de letras) para finés, desarrollado por el usuario Mouthful como componente de un juego de pronunciación. Se trata de un ajuste fino del modelo `facebook/wav2vec2-lv-60-espeak-cv-ft`, que a su vez parte de la arquitectura wav2vec2-large XLSR-53 de Meta. El objetivo no es transcribir texto libre, sino identificar qué sonidos ha pronunciado el jugador para poder validar su pronunciación en tiempo real.

La particularidad del finés es que su ortografía es fonémica: cada letra corresponde de forma casi unívoca a un fonema. Por eso el autor ha planteado la tarea como reconocimiento de letras y no de fonemas en el alfabeto IPA. La salida del modelo son las propias letras (a-z, å, ä, ö) y el carácter `|` como separador de palabras. Esto simplifica la integración en la aplicación y evita la ambigüedad de los inventarios fonéticos.

El modelo tiene 315,47 millones de parámetros, un tamaño de repositorio de 1,3 GB y licencia Apache-2.0. Está entrenado exclusivamente con datos abiertos (aproximadamente 60 horas) y declara un error de letra del 8,16 % sobre clips de validación de FLEURS y Common Voice. Es relevante para quien necesite un reconocedor ligero y especializado en finés para aplicaciones de aprendizaje de idiomas o evaluación de pronunciación, aunque su alcance es muy concreto y no sustituye a un sistema ASR general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder Transformer), base XLSR-53 / LV-60k |
| Parametros totales | 315.470.495 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada típica de wav2vec2, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | finés (fi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es wav2vec2, en concreto la variante large con preentrenamiento multilingüe XLSR-53 y ajuste posterior sobre LV-60k (Libri-Light) con salida de fonemas eSpeak, según indica el modelo base `facebook/wav2vec2-lv-60-espeak-cv-ft`. El modelo base se preentrenó con Libri-Light y se ajustó con Common Voice (CC0). Sobre esa base, Mouthful ha realizado un ajuste fino supervisado para mapear audio a letras finesas.

Los datos de ajuste fino suman aproximadamente 60 horas, todas con licencia abierta: FLEURS finés (CC BY 4.0, Google), Common Voice finés (CC0, Mozilla) y YODAS finés en fragmentos con subtítulos manuales (CC BY 4.0, Masao Someki et al.), con audio de YouTube bajo licencia Creative Commons. El autor indica que solo se conservaron los clips cuyo subtítulo coincidía con la predicción de un modelo entrenado con el resto de los datos, un filtrado de calidad por consenso. Explícitamente no se usaron grabaciones parlamentarias ni corpus privados o de solo investigación.

No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni detalles sobre la función de pérdida o el esquema de aumentación de datos. La innovación principal es el planteamiento de la tarea: aprovechar la ortografía fonémica del finés para formular el reconocimiento como clasificación de letras, lo que simplifica la integración en el juego de pronunciación.

## Capacidades

- Reconocimiento de letras/fonemas en audio de habla finesa, con salida en el alfabeto latino extendido (a-z, å, ä, ö) y separador de palabras `|`.
- Evaluación de pronunciación: permite comprobar qué sonidos ha emitido el hablante, orientado a aplicaciones de aprendizaje.
- Procesamiento de audio a nivel de clip corto, adecuado para interacción en tiempo real en un juego.
- Entrenado sobre datos multihablante (FLEURS, Common Voice, YODAS), lo que aporta cierta robustez ante variación de locutor.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al finés; no se declaran otros idiomas.
- No dispone de modo de razonamiento (thinking), visión ni audio generativo.

## Casos de uso

- Evaluación de pronunciación en juegos educativos: el modelo recibe el audio del jugador y devuelve la secuencia de letras pronunciadas, que la aplicación compara con la palabra objetivo para dar retroalimentación inmediata. Es exactamente el caso para el que fue creado.
- Aplicaciones de aprendizaje de finés para extranjeros: permite detectar errores de pronunciación a nivel de letra y guiar al estudiante en fonemas concretos como ä, ö o las geminadas.
- Herramientas de lectura en voz alta para niños: el sistema puede verificar que el menor ha leído correctamente cada palabra de un texto finés y señalar las letras falladas.
- Investigación en fonética del finés: útil para obtener alineaciones aproximadas entre audio y grafemas en corpus abiertos, como paso previo a análisis más finos.
- Preprocesado para pipelines de síntesis de voz o reconocimiento fonético: la salida de letras puede servir como etiquetado débil para entrenar otros modelos o para forzar alineamientos.
- Prototipos de accesibilidad: control por voz basado en letras o palabras cortas en finés, con un modelo pequeño (315 M de parámetros) que cabe en hardware modesto.
- Filtrado y validación de corpus de audio finés: el modelo puede descartar clips cuya transcripción no coincide con lo pronunciado, como ya hizo el autor durante el entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Tasa de error de letra (held-out) | 8,16 % | Clips de validación de FLEURS y Common Voice |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que por otra parte no aplican a un modelo de reconocimiento de voz. Tampoco se ofrecen comparaciones con otros sistemas ASR fineses ni métricas de WER sobre texto libre.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3 GB solo para pesos, más activaciones; en la práctica, menos de 3 GB en fp32 y aproximadamente 1-1,5 GB en fp16.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en muchas iGPU y en CPU para clips cortos.
- GPU recomendadas para producción con concurrencia: A10, L4, A100 o H100 si se necesita alto throughput; para un solo usuario, cualquier GPU moderna es suficiente.
- Opciones de despliegue: `transformers` (PyTorch), `torchaudio` para el preprocesado, y servidores de inferencia como TGI o vLLM si se adapta la tarea; también es viable la exportación a ONNX para despliegue en el navegador o en dispositivos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño y la naturaleza de la tarea, se espera latencia de decenas de milisegundos por clip corto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-xlsr-53-finnish-phone | 315,47 M | Finés | Reconocimiento de letras/fonemas | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft (modelo base) | ~315 M | Multilingüe (fonemas eSpeak) | Reconocimiento fonético | Apache-2.0 | Hugging Face |
| Sistemas ASR fineses genéricos (p. ej. Whisper fine-tuned) | 39 M - 1,5 B según variante | Finés | Transcripción de texto | MIT / Apache-2.0 según variante | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos de WER o de tasa de error de letra frente a estos sistemas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo está especializado en finés y en la tarea de reconocer letras; no es un ASR general y no debe usarse para transcribir texto libre en otros idiomas.
- La salida es una secuencia de letras, no texto con puntuación ni mayúsculas; la aplicación debe reconstruir palabras y normalizar.
- El error de letra del 8,16 % se midió sobre clips de validación de FLEURS y Common Voice, que pueden no representar condiciones reales de micrófono, ruido o acento.
- Riesgo de alucinación y de sustituciones de letras en audio ruidoso o con hablantes no nativos; conviene aplicar umbrales de confianza.
- No se documentan sesgos demográficos ni evaluación por subgrupos (edad, género, variedades dialectales del finés).
- Licencia Apache-2.0 permite uso comercial, pero el autor pide mantener el aviso de licencia y los créditos de los datos (FLEURS, Common Voice, YODAS).
- El modelo se publicó en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- No se documentan limitaciones de longitud de audio; wav2vec2 procesa ventanas de audio y clips largos pueden requerir segmentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-xlsr-53-finnish-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset YODAS: https://huggingface.co/datasets/espnet/yodas
