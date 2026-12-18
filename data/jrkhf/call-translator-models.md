# jrkhf/call-translator-models

## Resumen

`jrkhf/call-translator-models` es un paquete de modelos de código abierto para traducción telefónica en tiempo real entre mandarín e inglés, pensado para personas mayores. No es un modelo único, sino una colección de artefactos de inferencia (reconocimiento de voz, traducción automática, síntesis de voz y detección de actividad vocal) empaquetados como ficheros ZIP para su uso en la aplicación Android Call Translator mediante sherpa-onnx.

El paquete cubre el pipeline completo de traducción de voz: ASR en mandarín (Paraformer-zh) y en inglés (NVIDIA Parakeet TDT 0.6B v3), traducción bidireccional con Tencent Hy-MT2-1.8B en formato GGUF Q4_K_M, TTS en mandarín (Matcha-TTS) e inglés (Piper), un vocoder Vocos y un detector de voz Silero VAD. Todo el procesamiento ocurre en el dispositivo, sin enviar audio ni texto a servidores externos.

Es relevante porque demuestra un caso de uso práctico de IA en el borde (on-device) con modelos ligeros y cuantizados, y porque su licencia es mixta: los modelos de voz están entrenados con datasets no comerciales, lo que restringe el uso del conjunto a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: ASR (Paraformer-zh, Parakeet TDT 0.6B v3), MT (Hy-MT2-1.8B, transformer), TTS (Matcha-TTS + Vocos, Piper), VAD (Silero) |
| Parametros totales | No disponible (el componente mayor es Hy-MT2-1.8B; Parakeet TDT 0.6B v3) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (Hy-MT2); exportaciones int8 de sherpa-onnx para ASR |
| Idiomas soportados | Mandarín (zh) e inglés (en) |
| Licencia | Mixta: Apache-2.0 (Paraformer, Hy-MT2, Matcha-TTS), CC-BY-4.0 (Parakeet), MIT (Vocos, Piper, Silero VAD); voces con términos no comerciales |
| Formato de pesos | GGUF, exportaciones sherpa-onnx, ZIP por componente |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: son copias sin modificar de ficheros upstream reempaquetados como ZIP, con audio de prueba y scripts eliminados. Cada ZIP corresponde a una etapa del pipeline de traducción de voz.

- **ASR mandarín**: Paraformer-zh de Alibaba DAMO Academy, exportado a sherpa-onnx (`sherpa-onnx-paraformer-zh-2023-09-14`), licencia Apache-2.0.
- **ASR inglés**: NVIDIA Parakeet TDT 0.6B v3, exportación int8 para sherpa-onnx, licencia CC-BY-4.0.
- **Traducción**: Tencent Hy-MT2-1.8B en GGUF Q4_K_M, procedente de `tencent/Hy-MT2-1.8B-GGUF`, licencia Apache-2.0.
- **TTS mandarín**: icefall Matcha-TTS `matcha-icefall-zh-baker` (sherpa-onnx), pesos Apache-2.0 pero entrenado con el dataset Data Baker (solo uso no comercial).
- **Vocoder**: Vocos 22 kHz universal, exportación sherpa-onnx, licencia MIT.
- **TTS inglés**: Piper `en_US-lessac-medium`, licencia MIT del modelo pero entrenado con datos Blizzard 2013 Lessac (términos de investigación/no comercial).
- **VAD**: Silero VAD, licencia MIT.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO en los modelos subyacentes. La integración en la app se gestiona mediante `models_manifest.json`, que lista cada ZIP con su tamaño y SHA-256 para verificación antes de la instalación.

## Capacidades

- Reconocimiento de voz en mandarín e inglés (ASR).
- Traducción automática bidireccional mandarín ↔ inglés.
- Síntesis de voz en mandarín e inglés (TTS) con vocoder Vocos.
- Detección de actividad vocal (VAD) para segmentar el audio de la llamada.
- Ejecución completamente en el dispositivo (on-device), sin salida de audio ni texto al exterior.
- Integración con sherpa-onnx y formato GGUF para el componente de traducción.
- No se indica soporte de tool calling, function calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento explícito.

## Casos de uso

- **Traducción de llamadas telefónicas en tiempo real para personas mayores**: la app captura el audio de la llamada, lo segmenta con Silero VAD, transcribe con Paraformer-zh o Parakeet según el idioma, traduce con Hy-MT2-1.8B y sintetiza la respuesta con Matcha-TTS o Piper. Todo ocurre en el teléfono, lo que protege la privacidad de la conversación.
- **Atención al cliente en contextos bilingües mandarín-inglés**: el pipeline permite conversaciones multi-turno con transcripción y traducción en el borde, útil en entornos con conectividad limitada o requisitos de privacidad estrictos.
- **Despliegue en dispositivos Android de gama media**: al usar modelos cuantizados (GGUF Q4_K_M, exportaciones int8) y ejecutarse con sherpa-onnx, el conjunto está pensado para funcionar sin GPU dedicada.
- **Aplicaciones de accesibilidad para personas mayores**: la combinación de VAD, ASR y TTS con voces naturales facilita interfaces de voz para usuarios con poca familiaridad tecnológica.
- **Prototipado de pipelines de traducción de voz sin conexión**: los ZIP y el manifiesto con SHA-256 permiten reproducir el entorno de inferencia en otros proyectos on-device.
- **Investigación en traducción de voz de bajo coste**: el repositorio sirve como referencia de cómo ensamblar componentes open source (ASR + MT + TTS + VAD) en un pipeline completo y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El componente de traducción Hy-MT2-1.8B en Q4_K_M ocupa aproximadamente 1 GB en disco; el resto del pipeline (ASR, TTS, VAD) es de menor tamaño.
- **GPU recomendadas**: no disponible. El diseño está orientado a ejecución en CPU en dispositivos Android mediante sherpa-onnx.
- **Compatibilidad con GPU de consumo**: no se indica; el objetivo declarado es on-device en teléfonos.
- **Opciones de despliegue**: sherpa-onnx (runtime principal), GGUF para el modelo de traducción; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrkhf/call-translator-models | Pipeline ASR+MT+TTS+VAD | Hy-MT2-1.8B (mayor componente) | No disponible | Mixta (voces no comerciales) | Hugging Face, ZIP |
| tencent/Hy-MT2-1.8B-GGUF | Modelo de traducción | 1.8B | No disponible | Apache-2.0 | Hugging Face |
| NVIDIA Parakeet TDT 0.6B v3 | ASR inglés | 0.6B | No disponible | CC-BY-4.0 | Hugging Face / NGC |
| Paraformer-zh (sherpa-onnx) | ASR mandarín | No disponible | No disponible | Apache-2.0 | ModelScope / sherpa-onnx |

La comparativa se limita a los componentes upstream citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- **Licencia no comercial**: las dos voces (`tts-zh-matcha.zip` y `tts-en-piper.zip`) están entrenadas con datasets (Data Baker y Blizzard 2013 Lessac) cuyos términos no permiten uso comercial. Mientras el paquete las incluya, la colección completa queda restringida a uso no comercial.
- **Idiomas limitados**: solo mandarín e inglés; no hay soporte declarado para otras lenguas.
- **Sin benchmarks publicados**: no hay métricas de calidad de traducción, WER del ASR ni MOS del TTS en la información disponible.
- **Riesgo de alucinación y errores de traducción**: al tratarse de un pipeline encadenado (ASR → MT → TTS), los errores de transcripción se propagan a la traducción y a la síntesis; no se documentan mecanismos de mitigación.
- **Dependencia de sherpa-onnx**: el despliegue está atado al runtime y a los formatos de exportación de sherpa-onnx.
- **Repositorio sin descargas ni likes**: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia comunitaria de validación en producción.
- **Modelos reempaquetados**: el autor no entrena ni modifica los modelos; la calidad y el mantenimiento dependen de los proyectos upstream.

## Enlaces

- Hugging Face: https://huggingface.co/jrkhf/call-translator-models
- Repositorio de la aplicación: https://github.com/jrklab/call-translator
- Hy-MT2-1.8B GGUF (Tencent): https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF
