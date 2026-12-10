# kevinhermawan/whisper-medium-CoreAI

## Resumen

Whisper medium Core AI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper medium de OpenAI al formato Core AI de Apple, orientada a la inferencia en dispositivo (on-device) dentro del ecosistema Apple. El modelo original es un transformer encoder-decoder entrenado con supervision debil a gran escala, y esta version mantiene sus pesos en float16 (el modelo de features calcula en float32) empaquetados en ficheros `.aimodel` compatibles con Core AI. El autor de la conversion es Kevin Hermawan, que no esta afiliado ni a Apple ni a OpenAI.

El objetivo de esta ficha es evaluar el modelo para transcripcion de audio en local, especialmente en aplicaciones Apple donde se quiera evitar enviar audio a servidores externos. Frente al modelo original en formato PyTorch o Transformers, esta version esta troceada en tres submodelos (features, encoder y decoder) con una interfaz de decodificacion definida por `manifest.json`, lo que simplifica la integracion en pipelines nativos.

La relevancia actual viene de la demanda de ASR privado y de baja latencia en dispositivos. Whisper medium ofrece un equilibrio entre precision y coste computacional (frente a tiny/base/small y a large), y su licencia MIT permite uso comercial sin restricciones adicionales. El repo ocupa 1,5 GB y declara soporte para mas de 90 idiomas, incluido el castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a Core AI |
| Parametros totales | no disponible (Whisper medium original: ~769 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s a 16 kHz mono por inferencia |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de features |
| Idiomas soportados | mas de 90 (af, am, ar, ..., es, ..., zh), segun lista de la model card |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper medium de OpenAI, un transformer encoder-decoder con atencion completa entrenado con supervision debil sobre un corpus masivo y diverso de audio-transcripcion (segun el paper "Robust Speech Recognition via Large-Scale Weak Supervision", arXiv:2212.04356). El encoder procesa log-mel spectrograms de 30 s y el decoder genera tokens de transcripcion de forma autoregresiva, con cabezas de alineacion para timestamps.

Esta version concreta no reentrena el modelo: es una conversion de pesos. El encoder y el decoder se almacenan en float16, mientras que el modelo de features calcula en float32. La conversion trocea el modelo en tres piezas: `features.aimodel` (audio a log-mel), `encoder.aimodel` (log-mel a claves y valores de cross-attention por capa) y `decoder.aimodel` (tokens a logits y puntuaciones de alineacion). El autor indica que, sobre el audio de prueba `jfk.flac` de OpenAI, los tokens greedy generados coinciden con los de `generate` de Transformers, lo que sirve como verificacion de equivalencia funcional.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en mas de 90 idiomas, incluido castellano.
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper, no detallada en la model card).
- Deteccion de idioma y etiquetas especiales de decodificacion definidas en `manifest.json`.
- Timestamps mediante cabezas de alineacion (las puntuaciones de cross-attention se exponen en el decoder).
- Inferencia en dispositivo (on-device) sin dependencia de red.
- Entrada de audio de 30 s a 16 kHz mono por ventana.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion local en apps macOS/iOS: integrar los tres `.aimodel` en una app nativa para transcribir notas de voz sin enviar audio a la nube, aprovechando la licencia MIT y el formato Core AI.
- Subtitulado automatico de reuniones: procesar ventanas de 30 s y encadenar decodificaciones con timestamps para generar subtitulos en castellano en tiempo casi real.
- Dictado por voz en herramientas de productividad: usar el modelo como motor ASR en editores de texto o IDEs en Apple Silicon, con privacidad total.
- Archivado y busqueda de audio: transcribir grabaciones historicas y alimentar un indice de busqueda textual, con soporte multilingue para corpus mixtos.
- Atencion al cliente con transcripcion de llamadas: convertir grabaciones a texto para analisis de calidad, manteniendo los datos en el dispositivo.
- Accesibilidad: generar subtitulos en directo para personas con discapacidad auditiva en eventos presenciales usando un Mac o iPad como equipo de captura y transcripcion.
- Traduccion de contenido audiovisual: usar la capacidad de traduccion a ingles de Whisper para generar pistas de subtitulos en ingles a partir de audio en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los tokens greedy de la conversion coinciden con los de Transformers sobre `jfk.flac`, lo que valida la equivalencia pero no aporta metricas de WER.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 1,5 GB; en float16 el encoder y el decoder requieren aproximadamente esa cifra de memoria unificada, mas overhead del runtime Core AI.
- GPU recomendadas: hardware Apple con soporte Core AI (Apple Silicon M-series); no se documenta soporte para GPU NVIDIA.
- Cabe en consumer hardware Apple: si, en equipos con memoria unificada de 8 GB o superior, segun el tamano del repo.
- Opciones de despliegue: runtime Core AI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato `.aimodel`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-medium-CoreAI (este) | ~769 M (no confirmado en card) | 30 s | >90 | MIT | Core AI |
| openai/whisper-medium | ~769 M | 30 s | >90 | MIT | PyTorch/safetensors |
| openai/whisper-small | ~244 M | 30 s | >90 | MIT | PyTorch/safetensors |
| openai/whisper-large-v3 | ~1,55 B | 30 s | >90 | MIT | PyTorch/safetensors |

La comparativa se limita a la familia Whisper porque la informacion proporcionada no incluye otros modelos ASR. Frente a whisper-small, este modelo ofrece mas precision a costa de mayor memoria; frente a large-v3, es mas ligero y adecuado para dispositivo, con menor precision esperada.

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: hereda los sesgos y errores de Whisper medium, incluida mayor tasa de error en acentos no estandar, audio con ruido y habla solapada.
- Riesgo de alucinacion en silencios o audio de baja calidad, comun en modelos Whisper.
- La ventana de 30 s obliga a trocear audios largos; el encadenamiento puede introducir errores en los limites.
- Solo disponible para el runtime Core AI de Apple; no es portable a otras plataformas sin reconversion.
- La model card no documenta metricas de calidad ni latencia, por lo que la evaluacion en produccion requiere pruebas propias.
- Licencia MIT permite uso comercial, pero se recomienda conservar el aviso de copyright de OpenAI incluido en `LICENSE`.
- El repo no esta afiliado a Apple ni a OpenAI; las marcas pertenecen a sus propietarios.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-medium-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-medium
- Paper: https://arxiv.org/abs/2212.04356
