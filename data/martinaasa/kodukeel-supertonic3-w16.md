# martinaasa/kodukeel-supertonic3-w16

## Resumen

`martinaasa/kodukeel-supertonic3-w16` es una versión cuantizada a float16 de los pesos del modelo de síntesis de voz Supertone/supertonic-3, publicada por el usuario martinaasa para la aplicación de aprendizaje de estonio Kodukeel. El modelo original lo desarrolla Supertone Inc. y esta variante reduce el tamaño de los ficheros ONNX de aproximadamente 380 MB a unos 202 MB, manteniendo todos los cálculos en float32 tras la carga. La motivación principal es permitir que la aplicación descargue el modelo una sola vez y lo ejecute en el navegador del usuario mediante onnxruntime-web, algo inviable con el tamaño original en muchos contextos.

Se trata de un modelo de text-to-speech (TTS) especializado en estonio (`et`), con arquitectura de red neuronal para síntesis de voz (text encoder, duration predictor, vector estimator y vocoder, todos en formato ONNX). La relevancia de esta ficha radica en que ilustra un patrón habitual en IA open source: derivados cuantizados de modelos base orientados a despliegue en cliente (edge/browser), con licencia Open RAIL-M que impone restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS (text encoder, duration predictor, vector estimator, vocoder) en ONNX |
| Parametros totales | No disponible (pesos en float16; ficheros ONNX ~202 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | Float16 en pesos, con cast a float32 en carga; el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Estonio (`et`) |
| Licencia | BigScience Open RAIL-M (heredada del modelo base) |
| Formato de pesos | ONNX (`text_encoder.onnx`, `vector_estimator.onnx`, `vocoder.onnx`, `duration_predictor.onnx`) |

## Arquitectura y entrenamiento

El modelo es una adaptación del TTS Supertone/supertonic-3. La arquitectura consta de varios componentes ONNX: un text encoder que procesa la entrada textual, un duration predictor que estima la duración de cada fonema, un vector estimator que genera representaciones acústicas intermedias y un vocoder que convierte esas representaciones en audio. Esta variante concreta no reentrena el modelo: únicamente almacena los pesos de `text_encoder.onnx`, `vector_estimator.onnx` y `vocoder.onnx` en float16 y los convierte a float32 al cargar, sin modificar los grafos. Los ficheros `duration_predictor.onnx`, `tts.json`, `unicode_indexer.json`, `config.json` y `voice_styles/` son idénticos a los originales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card de esta variante indica que, en 51 clips de prueba renderizados con el mismo ruido, la diferencia respecto al original fue de 0,02 a 0,09 dB por banda mel, frente a unos 7,3 dB de diferencia entre dos tomas del original con ruido distinto, lo que sugiere que la cuantización introduce una degradación mínima.

## Capacidades

- Síntesis de voz (text-to-speech) en estonio a partir de texto.
- Ejecución en navegador mediante onnxruntime-web, con descarga única del modelo.
- Control de estilo de voz mediante los ficheros de `voice_styles/`.
- Predictor de duración integrado para ajustar el ritmo del habla.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni visión.
- No se documenta modo "thinking" ni etiquetas think.
- No se documenta soporte multilingüe más allá del estonio.

## Casos de uso

- Aplicación de aprendizaje de estonio en navegador: Kodukeel descarga el modelo una vez y lo ejecuta localmente con onnxruntime-web para pronunciar vocabulario y frases, evitando llamadas a servidores y reduciendo latencia percibida.
- Lectura en voz alta de textos en estonio en aplicaciones web educativas: el tamaño de ~202 MB permite incluirlo en una PWA o cachearlo en el navegador para uso offline tras la primera descarga.
- Accesibilidad web para contenido en estonio: convertir artículos o ejercicios en audio para usuarios con discapacidad visual, ejecutando la síntesis en el cliente sin exponer el texto a terceros.
- Prototipado de asistentes de voz en estonio: integrar el modelo en demos o pruebas de concepto donde no se quiere depender de APIs de TTS en la nube.
- Generación de audio para materiales didácticos: producir clips de pronunciación con voces consistentes gracias a los ficheros de `voice_styles/`.
- Evaluación de despliegue edge de TTS: servir como referencia para medir el impacto de la cuantización float16 en calidad de audio (diferencias de 0,02 a 0,09 dB por banda mel frente al original).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la diferencia de calidad de audio frente al modelo original: 0,02 a 0,09 dB por banda mel en 51 clips de prueba con el mismo ruido, comparada con ~7,3 dB de variación entre dos tomas del original con ruido distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los ficheros ONNX suman ~202 MB, por lo que el modelo cabe holgadamente en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no se especifican; el diseño está orientado a ejecución en navegador (CPU/WebGPU vía onnxruntime-web).
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño reducido de los pesos.
- Opciones de despliegue: onnxruntime-web (objetivo principal), ONNX Runtime en servidor/escritorio, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| martinaasa/kodukeel-supertonic3-w16 | ~202 MB en ONNX (float16) | No aplica (TTS) | Estonio | Open RAIL-M | Hugging Face |
| Supertone/supertonic-3 (base) | ~380 MB en ONNX | No aplica (TTS) | Estonio | Open RAIL-M | Hugging Face |
| Otros TTS open source (p. ej. Piper, Coqui) | No disponible en la informacion proporcionada | No aplica | Multilingüe | Variables | No disponible |

La comparativa se limita al modelo base, del que esta variante es un derivado cuantizado. No se dispone de datos suficientes para comparar con otras alternativas de TTS en estonio.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de LLM, pero un TTS puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- Limitaciones de idioma: el modelo está orientado exclusivamente al estonio (`et`); no se garantiza un comportamiento correcto en otros idiomas.
- Restricciones de licencia: la licencia BigScience Open RAIL-M incluye restricciones de uso en el Attachment A, que se aplican a esta copia y deben transmitirse en cualquier redistribución. Es imprescindible revisar dichas restricciones antes de un uso comercial.
- Caveat de producción: la cuantización float16 con cast a float32 en carga mantiene los cálculos en float32, pero no se han publicado pruebas exhaustivas de calidad fuera de los 51 clips reportados.
- El modelo está pensado para ejecución en navegador; el rendimiento real dependerá del soporte de onnxruntime-web y del hardware del cliente.

## Enlaces

- Hugging Face: https://huggingface.co/martinaasa/kodukeel-supertonic3-w16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
