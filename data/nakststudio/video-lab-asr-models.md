# NAKSTStudio/video-lab-asr-models

## Resumen

NAKSTStudio/video-lab-asr-models es un repositorio de modelos de reconocimiento automático del habla (ASR) empaquetados para su ejecución con el runtime k2-fsa/sherpa-onnx. No se trata de un único modelo entrenado por el autor, sino de una colección de pesos procedentes de distintos desarrolladores (FunASR, AI4Bharat, NVIDIA), agrupados en archivos ZIP y con licencias independientes para cada uno. El repositorio ocupa 2,0 GB y no registra descargas ni likes en el momento de la consulta.

Los modelos cubren ASR en inglés y lenguas de Asia oriental (SenseVoice CJK+EN), inglés de alta precisión unificado (NVIDIA TDT), 25 lenguas europeas (NVIDIA Parakeet) y tres variantes del subcontinente indio: hindi en escritura devanagari, bengalí e hinglish (hindi en alfabeto latino), estas tres últimas basadas en IndicConformer-ASR de AI4Bharat con decodificación CTC.

La relevancia del paquete reside en su utilidad como kit de despliegue: todos los pesos son compatibles con el mismo runtime ligeramente modificado (sherpa-onnx, Apache 2.0), lo que permite montar pipelines de transcripción multilingües en local o en servidores CPU sin depender de APIs en la nube. No se proporcionan tamaños de parámetros, longitud de contexto ni datos de entrenamiento de los modelos individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (ASR; los modelos de AI4Bharat usan Conformer-CTC; NVIDIA usa TDT) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (depende de cada modelo y de la ventana de audio procesada) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en ZIP para sherpa-onnx; no se detalla cuantizacion) |
| Idiomas soportados | Ingles, lenguas de Asia oriental (modelo CJK-EN de SenseVoice), 25 lenguas europeas (Parakeet), hindi (devanagari), bengali e hinglish |
| Licencia | Depende del modelo: FunASR Model Open Source License Agreement v1.1; Apache-2.0; MIT; NVIDIA Open Model License; CC-BY-4.0 (ver tabla inferior) |
| Formato de pesos | Archivos ZIP por modelo; runtime de inferencia sherpa-onnx (Apache 2.0) |

### Licencias por archivo

| Archivo | Modelo / origen | Licencia |
|---|---|---|
| sensevoice-cjk-en.zip | SenseVoice (FunASR) | FunASR Model Open Source License Agreement v1.1 |
| hinglish-roman-swift.zip | ASR hinglish (romano) | Apache-2.0 |
| hindi-indic-ctc.zip | AI4Bharat IndicConformer-ASR (CTC) | MIT |
| bengali-indic-ctc.zip | AI4Bharat IndicConformer-ASR (CTC) | MIT |
| english-unified-tdt.zip | NVIDIA ASR (TDT) | NVIDIA Open Model License |
| parakeet-europe-25.zip | NVIDIA Parakeet (25 idiomas europeos) | CC-BY-4.0 |

## Arquitectura y entrenamiento

No se ha publicado informacion de entrenamiento en el repositorio. La model card únicamente indica que la inferencia se realiza mediante el runtime k2-fsa/sherpa-onnx, publicado bajo Apache License 2.0, y que cada bloque de pesos tiene su propia licencia.

Por los nombres de los archivos y los términos de licencia enlazados, se deducen las siguientes familias de modelos: SenseVoice para CJK+inglés (FunASR), investigación de IndiсConformer-ASR de AI4Bharat en arquitectura Conformer con decodificación CTC para hindi y bengalí, un modelo TDT de NVIDIA para inglés de alta precisión, un modelo Parakeet de NVIDIA que cubre 25 lenguas europeas y un modelo tipo Swift para hinglish en alfabeto romano. No hay datos sobre número de parámetros, número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, decodificación especulativa ni innovaciones técnicas específicas más allá del runtime sherpa-onnx.

## Capacidades

- Transcripción automática del habla (ASR) a partir de audio en formato compatible con sherpa-onnx.
- Reconocimiento multilingüe según el bloque elegido: inglés, CJK, 25 lenguas europeas, hindi, bengalí e hinglish.
- Empaquetado homogéneo: todos los modelos funcionan sobre el mismo runtime, con la misma interfaz de despliegue.
- No se describe soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio-visión ni modo "thinking".
- No se especifican capacidades de diarización, marcas de tiempo (timestamps) ni puntuación, aunque dependen del modelo y del runtime.
- No se describen capacidades multilingües dentro de un mismo modelo más allá del bloque CJK-EN y el bloque de 25 lenguas europeas.

## Casos de uso

- Transcripción multilingüe en plataformas de vídeo: el paquete agrupa modelos para inglés, CJK, lenguas europeas e indias, de modo que una única base de código puede seleccionar el modelo adecuado según el idioma detectado en cada pista de audio.
- Subtitulado de contenidos en lengua de la India: los bloques hindi-indic-ctc y bengali-indic-ctc permiten transcribir audio en devanagari y bengalí usando un runtime común, sin depender de servicios en la nube.
- Reconocimiento de hinglish en atención al cliente: el bloque hinglish-roman-swift genera transcripción en alfabeto latino a partir de habla hindi-inglés, útil en centros de contactos en India.
- Pipelines locales sin GPU: sherpa-onnx está pensado para inferencia en CPU; los bloques de pesos permiten integrar ASR en sistemas embebidos o servidores modestos sin tarjeta gráfica.
- Transcripción de reuniones o entrevistas en 25 lenguas europeas: el modelo parakeet-europe-25 cubre la mayoría de mercados de la UE, con licencia CC-BY-4.0 (atribución obligatoria).
- Evaluación comparativa de motores ASR: al compartir runtime, los distintos bloques pueden someterse a la misma batería de pruebas para comparar precisión y latencia por idioma.
- Índice y búsqueda de archivos audiovisuales: los textos resultantes pueden enviarse a motores de búsqueda o a LLM para generación de resúmenes y recuperación semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de error de palabra (WER/CER), latencias, throughput ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- El repositorio completo ocupa 2,0 GB; el tamaño de cada bloque concreto no se detalla en la ficha.
- No se indica VRAM necesaria para inferencia; al depender de sherpa-onnx, la ejecución puede realizarse en CPU o en GPU, pero no se proporcionan cifras.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: k2-fsa/sherpa-onnx (runtime oficial citado en la model card). Además del ZIP, no se listan formatos alternativos compatibles con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones ni datos numéricos en la información disponible. Como referencia de categoría, los bloques compiten con otros kits ASR locales como Whisper (OpenAI) o Vosk, pero no hay métricas en el repositorio que permitan un contraste cuantitativo.

| Criterio | NAKSTStudio/video-lab-asr-models | Alternativas de la categoria |
|---|---|---|
| Tipo | Paquete de modelos ASR empaquetados para sherpa-onnx | Whisper, Vosk, NeMo (cada uno con su runtime) |
| Idiomas | inglés, CJK, 25 europeos, hindi, bengalí, hinglish | variable; Whisper cubre decenas |
| Licencia | múltiple por bloque (ver tabla) | MIT / Apache-2.0 / otras |
| Datos de rendimiento | no disponibles | disponible en los papers originales |
| Contexto audio | no disponible | variable |
| Tamaño | 2,0 GB en total | variable |

La comparación cuantitativa con modelos concretos no es posible con la información disponible.

## Limitaciones y advertencias

- Licencias heterogéneas: cada ZIP usa una licencia distinta; el uso comercial debe verificarse bloque a bloque (en especial FunASR y NVIDIA Open Model License, que tienen condiciones específicas).
- El modelo english-unified-tdt.zip está bajo NVIDIA Open Model License, que puede imponer restricciones adicionales respecto a uso comercial o redistribución.
- parakeet-europe-25.zip está bajo CC-BY-4.0: requiere atribución y puede no ser adecuado para ciertos casos de redistribución.
- El repositorio no incluye la licencia del conjunto: el README remite a las licencias individuales; no existe una licencia única que cubra todo el paquete.
- Ausencia de métricas: sin WER/CER ni datos de entrenamiento, no es posible auditar sesgos, calidad ni cobertura real de idiomas.
- Riesgo de alucinación: en ASR, las alucinaciones se manifiestan como transcripciones inventadas en silencios o audio degradado; no se documenta comportamiento en esos casos.
- Limitaciones de idioma: el paquete no cubre castellano de forma específica salvo si está incluido dentro del bloque parakeet-europe-25, pero no se confirma en la ficha.
- El número de descargas y likes es cero; no existe evidencia pública de uso ni mantenimiento.
- No se documenta compatibilidad de formatos de audio de entrada ni requisitos de muestreo; dependen de la documentación de sherpa-onnx.

## Enlaces

- Hugging Face: https://huggingface.co/NAKSTStudio/video-lab-asr-models
- Licencia FunASR: https://raw.githubusercontent.com/modelscope/FunASR/main/MODEL_LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Licencia AI4Bharat IndicConformer-ASR: https://raw.githubusercontent.com/AI4Bharat/IndicConformerASR/master/LICENSE
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.txt
- Runtime mencionado por el autor: k2-fsa/sherpa-onnx (no se enlaza URL en la información proporcionada)
