# jrkhf/call-translator-models

## Resumen

`jrkhf/call-translator-models` es un repositorio de paquetes de modelos para Call Translator, una aplicación Android de código abierto que ofrece traducción telefónica en tiempo real entre mandarín e inglés, orientada a personas mayores. El repositorio no contiene modelos entrenados por el autor: reempaqueta en ficheros zip copias sin modificar de modelos de terceros (ASR, traducción, TTS, vocoder y VAD) listos para ejecutarse en el dispositivo mediante sherpa-onnx.

La pila cubre el pipeline completo de voz a voz: reconocimiento de habla en chino con Paraformer-zh y en inglés con NVIDIA Parakeet TDT 0.6B v3, traducción con Tencent Hy-MT2-1.8B en formato GGUF Q4_K_M, síntesis de voz con Matcha-TTS (zh) y Piper (en), vocoder Vocos a 22 kHz y detección de actividad de voz con Silero VAD. El repositorio ocupa 2,6 GB e incluye un `models_manifest.json` con tamaños y hashes SHA-256 que la app verifica antes de instalar.

Su relevancia radica en el enfoque on-device: todo el audio y el texto permanecen en el teléfono, sin salida a la nube. Sin embargo, el conjunto arrastra restricciones de licencia importantes, ya que dos de las voces están entrenadas con datos no comerciales y el repositorio completo queda limitado a uso no comercial mientras las incluya. El proyecto es muy reciente (creado el 18 de diciembre de 2026) y no registra descargas ni likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido de modelos: ASR (Paraformer-zh, Parakeet TDT 0.6B v3), MT (Hy-MT2-1.8B), TTS (Matcha-TTS, Piper), vocoder (Vocos 22 kHz), VAD (Silero VAD) |
| Parámetros totales | No disponible como cifra agregada; componentes conocidos: Parakeet TDT 0.6B (0,6B) y Hy-MT2-1.8B (1,8B); resto no disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (Hy-MT2); exportación int8 de sherpa-onnx (Parakeet); cuantizaciones del resto no disponibles |
| Idiomas soportados | Chino mandarín (zh) e inglés (en) |
| Licencia | Mixta, con aviso de uso no comercial (`mixed-see-readme`): Apache-2.0 (Paraformer, Hy-MT2, Matcha-TTS), CC-BY-4.0 (Parakeet), MIT (Vocos, Piper, Silero VAD); las voces TTS tienen términos no comerciales |
| Formato de pesos | ZIP con exportaciones sherpa-onnx y GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: empaqueta copias sin modificaciones de modelos upstream, excluyendo audio de prueba y scripts. Cada zip se descomprime en la carpeta de modelos de la app Android y `models_manifest.json` registra tamaño y SHA-256 para validación previa a la instalación.

Los componentes son: Paraformer-zh (Alibaba DAMO, exportación sherpa-onnx `sherpa-onnx-paraformer-zh-2023-09-14`) para ASR en mandarín; NVIDIA Parakeet TDT 0.6B v3 en exportación int8 de sherpa-onnx para ASR en inglés; Tencent Hy-MT2-1.8B en GGUF Q4_K_M para traducción; Matcha-TTS `matcha-icefall-zh-baker` con vocoder Vocos 22 kHz para voz en mandarín; Piper `en_US-lessac-medium` para voz en inglés; y Silero VAD para detección de actividad de voz. No se documentan detalles de datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO para ninguno de los componentes.

## Capacidades

- Reconocimiento de voz en mandarín (Paraformer-zh) y en inglés (Parakeet TDT 0.6B v3), con exportaciones cuantizadas para ejecución local.
- Traducción automática entre mandarín e inglés con Hy-MT2-1.8B en GGUF Q4_K_M.
- Síntesis de voz en mandarín (Matcha-TTS + Vocos 22 kHz) y en inglés (Piper `en_US-lessac-medium`).
- Detección de actividad de voz (VAD) con Silero VAD para segmentar el audio de la llamada.
- Ejecución completamente on-device mediante sherpa-onnx: ni el audio ni el texto de la llamada salen del teléfono.
- Integración con la app Android Call Translator mediante descarga única de los zips y verificación de integridad con SHA-256.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión y audio más allá del pipeline de voz: no disponible.

## Casos de uso

- Traducción telefónica en tiempo real mandarín-inglés: la app captura el audio de la llamada, lo segmenta con Silero VAD, lo transcribe con el ASR correspondiente al idioma, lo traduce con Hy-MT2-1.8B y lo sintetiza con la voz del idioma destino; todo ocurre en el teléfono.
- Comunicación para personas mayores con familiares o servicios en el extranjero: el pipeline voz a voz reduce la barrera del idioma sin requerir que el usuario escriba ni maneje interfaces complejas.
- Privacidad en llamadas sensibles: al no salir audio ni texto del dispositivo, es adecuado para conversaciones con datos personales o sanitarios donde subir el audio a la nube no es aceptable.
- Despliegue en entornos con conectividad limitada: los modelos se descargan una sola vez y la traducción funciona sin conexión posterior.
- Base para aplicaciones Android de traducción de voz: los zips y el manifiesto con SHA-256 permiten integrar el pipeline en otras apps que usen sherpa-onnx.
- Evaluación de pipelines ASR + MT + TTS de bajo coste: útil para investigadores que quieran medir latencia y calidad de un stack on-device completo sin entrenar modelos.
- Integración en entornos de atención telefónica no comerciales: el aviso de uso no comercial permite usarlo en proyectos de investigación o asistencia social mientras se mantengan las voces incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio completo ocupa 2,6 GB; el dispositivo debe reservar espacio para los zips y su descompresión en la carpeta de modelos de la app.
- VRAM: no disponible; el despliegue objetivo es un teléfono Android, no GPU de servidor.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU para escritorio o servidor.
- Cabe en GPU de consumo: no disponible como dato documentado; el diseño apunta a ejecución en CPU móvil con exportaciones int8 y GGUF Q4_K_M.
- Opciones de despliegue: sherpa-onnx (runtime principal de la app Android); Hy-MT2-1.8B en GGUF Q4_K_M es compatible con runtimes GGUF, aunque no se documenta en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrkhf/call-translator-models` | Pipeline on-device ASR + MT + TTS + VAD (zh/en) | 0,6B (ASR) + 1,8B (MT) + resto no disponible | No disponible | Mixta, uso no comercial por las voces | Hugging Face (0 descargas) |
| Modelos ASR/TTS individuales upstream (Paraformer, Parakeet, Piper, Matcha-TTS) | Componentes sueltos | No disponible por componente | No disponible | Apache-2.0 / MIT / CC-BY-4.0 según componente | Hugging Face y ModelScope |
| Alternativas de traducción on-device (no disponibles en la información) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre este paquete y otros pipelines similares.

## Limitaciones y advertencias

- El repositorio no entrena modelos: es un repackaging de terceros; los méritos y defectos corresponden a los autores originales.
- Uso no comercial: las voces `tts-zh-matcha.zip` (entrenada con Data Baker) y `tts-en-piper.zip` (entrenada con Blizzard 2013 Lessac) tienen términos que prohíben el uso comercial; el conjunto queda restringido a uso no comercial mientras las incluya.
- Licencias mixtas: cada componente tiene su propia licencia (Apache-2.0, CC-BY-4.0, MIT, términos de investigación); es necesario revisar `LICENSES/` antes de redistribuir o integrar en productos.
- Idiomas: solo mandarín e inglés; no hay soporte documentado de otros idiomas.
- Riesgo de alucinación y errores de traducción: no se documentan evaluaciones de calidad del pipeline en llamadas reales.
- Sin benchmarks ni métricas de latencia publicadas.
- Proyecto muy reciente y sin tracción: 0 descargas, 0 likes, creado en diciembre de 2026; la estabilidad y el mantenimiento no están contrastados.
- Dependencia de la app Call Translator para el flujo completo; el uso fuera de ella requiere integrar manualmente los zips y el manifiesto.
- Sin datos sobre sesgos de los modelos ASR, MT o TTS incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrkhf/call-translator-models
- Aplicación Call Translator: https://github.com/jrklab/call-translator
- Hy-MT2-1.8B GGUF (Tencent): https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF
- Paper, blog y demo adicionales: no disponible en la información proporcionada.
