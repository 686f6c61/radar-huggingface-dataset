# mohddanish305/xora-whisper-ai

## Resumen

Xora Whisper AI es un ajuste fino de `openai/whisper-tiny` (37,76 millones de parámetros) especializado en reconocimiento automático de voz en hindi, hinglish e inglés, desarrollado por Mohd Danish. El modelo nace de un objetivo muy concreto: alimentar un asistente de voz offline en dispositivos móviles que reconozca 16 comandos cotidianos (llamadas, alarma, temporizador, clima, apertura de aplicaciones) y los pase a un clasificador de intenciones ligero. Frente a alternativas más grandes, la propuesta es mantenerse por debajo de los 100 MB para que quepa en un teléfono sin conexión.

El ajuste se realizó sobre el subconjunto `hi_in` de FLEURS (2.120 muestras de entrenamiento y 239 de validación) durante 5 épocas en GPU T4 de Kaggle, en unos 32 minutos. El resultado es un modelo de transcripción con un WER de 68,1% en el conjunto de test completo de FLEURS Hindi, una mejora de 193,5 puntos respecto al whisper-tiny original, que arrojaba un 261,7%. No es un modelo de propósito general: es una pieza de un pipeline mayor orientado a comandos cortos.

Su relevancia actual reside en la combinación de tamaño mínimo (79,5 MB en fp16), licencia MIT y compatibilidad con el ecosistema transformers y con exportación a ONNX int8 para sherpa-onnx en Flutter. No compite con modelos ASR de gran escala, sino que ocupa el nicho de la transcripción embebida de bajo coste para mercados hindi-parlantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16 (pesos publicados); exportacion a int8 via ONNX para sherpa-onnx |
| Idiomas soportados | hindi (hi), ingles (en); entrenado tambien con hinglish |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16); ONNX int8 en repo derivado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura estándar de Whisper: un transformer encoder-decoder con atención completa, preprocesado log-Mel de 80 canales y una ventana de audio fija de 30 segundos. No introduce innovaciones arquitectónicas; el trabajo se centra en el ajuste fino supervisado sobre voz en hindi. Los datos provienen exclusivamente del split `hi_in` de FLEURS (2.120 muestras de entrenamiento, 239 de validación), con 5 épocas, 335 pasos, learning rate de 1e-5, batch de 8 con acumulación de gradiente de 2 y precisión fp16. No se documenta uso de RLHF, DPO ni decodificación especulativa.

El entrenamiento se ejecutó en GPU T4 x2 gratuitas de Kaggle en aproximadamente 32 minutos. El WER de validación final fue de 67,30% en el paso 335. No se especifica composición lingüística exacta del dataset más allá del corpus FLEURS, ni se detalla si hubo aumentación de datos o limpieza adicional. El autor advierte que el modelo se ha ajustado sin `preprocessor_config.json` generado por el pipeline de entrenamiento, aunque el `processor_config.json` incluido cubre la configuración del procesador de Whisper.

## Capacidades

- Transcripción de voz a texto en hindi, hinglish e inglés.
- Reconocimiento de comandos de voz cortos orientados a un asistente personal (llamadas, alarma, temporizador, clima, apertura de apps).
- Integración con un clasificador de intenciones ligero (Tiny Intent v3, 96,2% de precisión en test) para mapear transcripciones a acciones.
- Ejecución offline en dispositivo mediante exportación a ONNX int8 y sherpa-onnx.
- Compatibilidad con el pipeline `automatic-speech-recognition` de transformers.
- Uso con `language="hi"` recomendado; no incluye detección automática de idioma ajustada.
- No soporta tool calling, function calling, visión, audio de salida ni razonamiento multi-paso; es exclusivamente ASR.

## Casos de uso

- Asistente de voz móvil offline: el modelo transcribe comandos cortos en hindi o hinglish en el propio teléfono, sin enviar audio a la nube, gracias a su tamaño de 79,5 MB y a la exportación ONNX int8.
- Automatización doméstica por voz: integrado con el clasificador de intenciones, permite activar alarmas, temporizadores o consultar el clima mediante frases breves en hindi.
- Aplicaciones Flutter con reconocimiento de voz: el paquete `flutter_voice_intent` v0.2.0 expone el modelo y el clasificador para desarrolladores que construyan apps móviles con comandos de voz.
- Prototipado rápido de ASR en hindi: al ser un modelo de 37,7 M de parámetros, sirve para validar pipelines de voz antes de escalar a modelos mayores.
- Transcripción de notas de voz breves en dispositivos de gama baja: su bajo coste computacional permite ejecución en CPU sin GPU dedicada.
- Investigación sobre ajuste fino de Whisper en lenguas de bajos recursos: el repositorio incluye el notebook de entrenamiento en Kaggle y el de conversión a ONNX, lo que facilita reproducir y extender el experimento.
- Filtrado y enrutamiento de audio en asistentes con wake-word: el modelo puede transcribir el fragmento posterior a la palabra de activación y pasarlo al clasificador de intenciones.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, evaluados sobre FLEURS Hindi (`hi_in`) en Kaggle T4 x2 el 28 de noviembre de 2026:

| Prueba | whisper-tiny base | Xora Whisper AI | Mejora |
|---|---|---|---|
| WER, test completo (418 muestras) | 261,7% | 68,1% | 193,5 puntos |
| WER, primeras 100 muestras | 273,0% | 64,7% | 208,3 puntos |
| Latencia media | 1,09 s/muestra | 0,77 s/muestra | 29% más rápido |
| Tamano del modelo (fp16 + tokenizer) | ~75 MB | 79,5 MB | Bajo el limite de 100 MB |

El propio autor señala que el WER de 68,1% sigue lejos del 31,1% de un Whisper-small ajustado, pero que este último ocupa 926 MB y no cabe en el límite de 100 MB para dispositivo. No se han publicado resultados comparativos adicionales (MMLU, HumanEval, GSM8K) porque el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16; en torno a 200-400 MB en ONNX int8 para ejecución en dispositivo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en T4 x2. Para inferencia, una GTX 1650 o superior es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU móvil mediante ONNX int8.
- Opciones de despliegue: pipeline de transformers en Python, sherpa-onnx para Flutter/Android/iOS, exportación a ONNX int8 mediante el notebook del repositorio.
- Latencia y throughput: 0,77 s por muestra en T4 x2 según el autor; en dispositivo móvil la latencia depende del hardware y del tamaño del audio, no disponible con precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER FLEURS Hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xora Whisper AI | 37,7 M | ventana de 30 s | 68,1% (test completo) | MIT | Hugging Face, ONNX en repo derivado |
| openai/whisper-tiny | 39 M | ventana de 30 s | 261,7% (test completo) | MIT | Hugging Face |
| Whisper-small ajustado a hindi | ~244 M | ventana de 30 s | 31,1% | MIT | Hugging Face (referencia del autor) |

La comparativa se limita a los datos aportados en la model card. No se dispone de cifras de otros modelos ASR en hindi para una comparación más amplia.

## Limitaciones y advertencias

- El WER de 68,1% en FLEURS es alto en términos absolutos; el rendimiento en comandos cortos es mejor según el autor, pero empeora con audio largo, ruidoso o con acentos marcados.
- No incluye detección automática de idioma ajustada; debe forzarse `language="hi"` para obtener resultados razonables.
- El modelo se entrenó solo con FLEURS `hi_in`; la cobertura de hinglish e inglés es limitada y no está cuantificada.
- Riesgo de alucinación en transcripciones: como todo modelo Whisper, puede generar texto plausible cuando el audio es ambiguo o contiene silencios.
- Sesgos potenciales derivados del corpus FLEURS (voz leída, probablemente con distribución demográfica limitada); no se documenta análisis de sesgo.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre precisión en producción.
- El repositorio no incluye `preprocessor_config.json` generado por el pipeline; conviene verificar la compatibilidad con versiones futuras de transformers.
- Para uso en dispositivo es necesario convertir a ONNX int8 con el notebook del repositorio; el repo principal solo contiene pesos fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohddanish305/xora-whisper-ai
- Repositorio GitHub del proyecto: https://github.com/mohddanish305/xora-whisper-ai
- Paquete Flutter: https://pub.dev/packages/flutter_voice_intent
- Clasificador de intenciones Tiny Intent v3: https://huggingface.co/mohddanish305/tiny-intent-v3-onnx
- Modelo base: https://huggingface.co/openai/whisper-tiny
