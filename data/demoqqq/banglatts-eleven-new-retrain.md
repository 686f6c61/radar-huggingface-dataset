# demoqqq/banglatts-eleven-new-retrain

## Resumen

El modelo `demoqqq/banglatts-eleven-new-retrain` es un sistema de síntesis de voz (text-to-speech, TTS) en bengalí construido sobre la arquitectura VITS. Lo publica el usuario `demoqqq` en Hugging Face y consiste en un ajuste fino (fine-tune) del modelo base EMTIAZZ Bangladeshi Bangla VITS, entrenado sobre 1.595 clips de grabaciones propias del autor. El objetivo es generar una voz masculina única con estilo de locución de noticias en bengalí, partiendo de una clonación previa de voces tipo ElevenLabs.

El modelo se distribuye principalmente como un artefacto ONNX de 114 MB (`model.onnx`) pensado para su uso con la aplicación sherpa-onnx 2.0.1, acompañado de un fichero de tokens en formato token-ID (`tokens_sherpa.txt`) y del checkpoint de entrenamiento original en PyTorch (`best_model.pth`, ~998 MB). Se trata de un modelo monohablante, con frecuencia de muestreo de 22050 Hz y un vocabulario reducido de 85 tokens.

La relevancia de esta ficha es limitada: es un modelo de nicho, de uso personal, con datos técnicos escasos y sin benchmarks publicados. El propio autor lo describe como un modelo "pasable" que conserva únicamente para comparación con su sucesor de 97 épocas. No obstante, sirve como ejemplo de despliegue de VITS en producción mediante sherpa-onnx y de las particularidades del bengalí en pipelines TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, Coqui) |
| Parametros totales | no disponible (checkpoint PyTorch de ~998 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por texto) |
| Tipos de cuantizacion | ONNX fp32 (principal); existen variantes fp16 e int8 del entrenamiento no recomendadas por el autor |
| Idiomas soportados | bengalí (bn) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`), PyTorch (`best_model.pth`), tokens en texto plano |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema TTS end-to-end que combina un encoder de texto, un prior normalizing flow, un decoder basado en HiFi-GAN y un discriminador adversarial para entrenamiento. La implementación concreta es la de Coqui TTS, con un vocabulario de 85 tokens. El checkpoint `best_model.pth` incluye pesos y estado del optimizador tal como los guarda el entrenamiento de Coqui.

El ajuste fino se realizó sobre el modelo base EMTIAZZ Bangladeshi Bangla VITS con 1.595 clips: 1.422 grabaciones de la primera tanda (prefijos `cov_`, `rem_`, `enew_`) correspondientes a una clonación de voces ElevenLabs, más 173 clips posteriores (prefijo `elefin_`). El entrenamiento se ejecutó en Kaggle el 2 de noviembre de 2026. El vocabulario utiliza la convención antigua: incluye las formas precompuestas য়/ড়/ঢ় pero las transcripciones usan las formas descompuestas য+়/ড+়; los dígitos disponibles son ০১২৩৪৫৬৮ (sin ৭/৯ ni los símbolos %, ×, ÷, +). No se documentan fases de RLHF ni DPO, algo esperable en un modelo TTS.

## Capacidades

- Síntesis de voz en bengalí (texto a audio) con una única voz masculina de estilo noticias.
- Frecuencia de muestreo de salida de 22050 Hz.
- Control de expresividad mediante parámetros de inferencia: `noiseScale` (0.667), `noiseScaleW` (0.8), `lengthScale` (1.0) y `silenceScale` (0.2).
- Ejecución en CPU con 2 hilos mediante sherpa-onnx, sin necesidad de GPU.
- Procesamiento por frases (`maxNumSentences` = 1) para síntesis de textos largos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS puro).
- Cobertura limitada de dígitos y símbolos matemáticos en el vocabulario.

## Casos de uso

- Locución de noticias en bengalí: el modelo está entrenado específicamente con estilo de lectura de noticias, por lo que es adecuado para generar boletines informativos o resúmenes de actualidad en audio.
- Audiolibros y contenido divulgativo: con `lengthScale` ajustable se puede modular la velocidad de lectura para adaptarla a distintos tipos de contenido narrativo.
- Accesibilidad para personas con discapacidad visual: conversión de artículos o documentos en bengalí a audio mediante la integración con sherpa-onnx en aplicaciones de escritorio o móvil.
- Asistentes de voz embebidos: al ejecutarse en CPU con solo 2 hilos y un modelo ONNX de 114 MB, puede integrarse en dispositivos de bajos recursos para respuestas habladas en bengalí.
- Prototipado de clonación de voz: sirve como referencia para comparar recetas de fine-tune sobre la base EMTIAZZ, como hace el propio autor frente a su modelo sucesor de 97 épocas.
- Generación de audio para vídeos o pódcast de nicho: permite producir narraciones en bengalí sin depender de servicios comerciales de TTS, siempre que se respeten las condiciones de licencia (no disponibles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la ruta recomendada (ONNX en CPU); el modelo ocupa 114 MB en disco.
- GPU recomendadas: no necesarias para la ruta sherpa-onnx; para entrenamiento o inferencia con PyTorch se requeriría una GPU con al menos ~4-8 GB de VRAM (estimación no confirmada por el autor).
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor ejecuta la demo en CPU con 2 hilos.
- Opciones de despliegue: sherpa-onnx 2.0.1 (ruta oficial y validada), Coqui TTS (con `best_model.pth` y `config.json`), y conversión a otros runtimes ONNX.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banglatts-eleven-new-retrain | no disponible (~998 MB checkpoint) | no aplica | sin benchmarks | no disponible | Hugging Face (26 descargas) |
| EMTIAZZ Bangladeshi Bangla VITS (base) | no disponible | no aplica | sin datos en esta ficha | no disponible | Hugging Face |
| ElevenLab Clone KIKI HASAN Big (sucesor del autor) | no disponible | no aplica | sin benchmarks | no disponible | Hugging Face (referenciado en la model card) |

## Limitaciones y advertencias

- Modelo monohablante y de un único idioma (bengalí), sin capacidad multilingüe.
- El propio autor lo califica como "pasable" y no su mejor modelo; recomienda compararlo con su sucesor de 97 épocas.
- Vocabulario incompleto: faltan los dígitos ৭ y ৯, y los símbolos %, ×, ÷, +; los textos con estos caracteres pueden fallar o generar silencios.
- Convención de tokens antigua con formas precompuestas y descompuestas mezcladas, lo que puede provocar errores si se usan ficheros de tokens incorrectos.
- Riesgo de alucinación acústica (pronunciación incorrecta, artefactos) en palabras fuera del vocabulario o en textos largos.
- Licencia no disponible: no se puede confirmar el uso comercial; se debe contactar con el autor antes de un despliegue en producción.
- El autor advierte explícitamente de no usar otras variantes ONNX del entrenamiento (sin metadatos, fp16, int8) en la aplicación sherpa-onnx.
- Datos de entrenamiento derivados de una clonación de voces ElevenLabs, lo que plantea posibles dudas sobre derechos de voz y condiciones de uso del material original.
- Sin benchmarks ni métricas objetivas de calidad (MOS, WER) publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/demoqqq/banglatts-eleven-new-retrain
- Modelo base EMTIAZZ Bangladeshi Bangla VITS: referencia en la model card (no se proporciona URL directa)
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Coqui TTS: https://github.com/coqui-ai/TTS
- Demo Streamlit del autor: mencionada en la model card, sin URL directa disponible
