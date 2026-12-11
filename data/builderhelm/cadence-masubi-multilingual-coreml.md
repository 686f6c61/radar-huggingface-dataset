# BuilderHelm/Cadence-Masubi-Multilingual-CoreML

## Resumen

Cadence Masubi es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por BuilderHelm, un estudio independiente conocido por su aplicación de dictado ZenVoice. Se trata de un ajuste fino de NVIDIA Parakeet TDT 0.6B v3, un modelo de arquitectura TDT (Token-and-Duration Transducer) con aproximadamente 600 millones de parámetros, que conserva las 25 lenguas originales y el tokenizador del modelo base. Su propósito es el dictado offline en dispositivos Apple, sin dependencia de la nube.

El modelo se publica en dos formatos: una build Core ML en FP16 de 1,27 GB para Apple Silicon a través de la librería BuilderHelmAudio, y una build GGUF en Q8_0 de 941 MB para parakeet.cpp con Metal. Ambas emplean el mismo checkpoint ajustado, resultado de una continuación de 500 actualizaciones sobre una NVIDIA L4. La relevancia actual radica en que ofrece transcripción multilingüe de baja latencia completamente on-device en Mac, con un WER global de FLEURS del 12,61 % en Core ML y del 12,55 % en GGUF.

El ajuste se centró en las cuatro capas superiores del encoder y en las redes predictor y joint del TDT, manteniendo intacto el resto del modelo base. El resultado es un modelo compacto y desplegable en hardware de consumo, orientado a aplicaciones de dictado y transcripción en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) sobre encoder transformer, base Parakeet TDT 0.6B v3 |
| Parametros totales | ~600 millones (0.6B, según modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 15 y 30 segundos (funciones del encoder); presupuesto de entrenamiento de 40 segundos por lote |
| Tipos de cuantizacion | FP16 (Core ML) y Q8_0 (GGUF) |
| Idiomas soportados | 25: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finlandés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, ruso, eslovaco, esloveno, sueco, ucraniano y español |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.mlpackage` (Core ML) y `.gguf` (Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura TDT de Parakeet TDT 0.6B v3 de NVIDIA, un transducer que combina un encoder acústico con redes predictor y joint que emiten de forma conjunta tokens y duraciones, lo que permite decodificación no autorregresiva eficiente. El encoder se exporta en dos etapas secuenciales (Encoder y EncoderTail) con funciones para ventanas de 15 y 30 segundos, y el pipeline Core ML incluye un preprocesador de características log-mel con normalización por ventana.

El ajuste fino consistió en 500 actualizaciones sobre una NVIDIA L4, entrenando únicamente las cuatro capas superiores del encoder y las redes predictor y joint del TDT. Se empleó un presupuesto de 40 segundos de audio por lote, 50 pasos de calentamiento y comprobaciones de desarrollo cada 100 actualizaciones. Posteriormente se realizaron dos experimentos adicionales de 500 actualizaciones con la mezcla de datos original y una mezcla priorizando ciertos idiomas; ambos seleccionaron el checkpoint inicial según el WER de desarrollo equilibrado por idioma, por lo que la release publicada corresponde al modelo original del paso 500. No se detalla la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 lenguas europeas, con detección automática del idioma a partir del audio.
- Transcripción offline en dispositivo, sin envío de audio a servidores externos.
- Decodificación TDT con emisión conjunta de tokens y duraciones, adecuada para streaming y dictado en tiempo real.
- Soporte de ventanas de audio de 15 y 30 segundos mediante funciones dedicadas del encoder.
- Integración nativa en Swift a través de BuilderHelmAudio para Core ML en Apple Silicon.
- Ejecución en Mac mediante parakeet.cpp con backend Metal para la build GGUF.
- Conserva el vocabulario y tokenizador originales de Parakeet TDT 0.6B v3.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio para Mac: el modelo transcribe en local con latencia baja y sin conexión, integrándose mediante BuilderHelmAudio en editores de texto o suites ofimáticas.
- Subtitulado y transcripción de reuniones: procesa ventanas de 15 o 30 segundos y detecta el idioma automáticamente, útil para equipos multilingües en Europa.
- Notas de voz a texto en aplicaciones móviles o de escritorio con privacidad estricta: al ejecutarse on-device, el audio no sale del dispositivo, lo que encaja en entornos sanitarios o legales.
- Transcripción de contenido audiovisual multilingüe: cubre 25 lenguas con WER competitivo en inglés, francés y alemán (por debajo del 5,5 %), adecuado para archivística y accesibilidad.
- Asistentes de voz locales: la build GGUF con parakeet.cpp permite integrar ASR en pipelines de línea de comandos o servicios locales sin GPU dedicada.
- Investigación en ASR multilingüe: al ser un ajuste fino reproducible sobre Parakeet con licencia CC BY 4.0, sirve como punto de partida para experimentos de adaptación por idioma.
- Herramientas de accesibilidad: transcripción en tiempo real para personas con dificultades auditivas en entornos presenciales, ejecutándose en un Mac portátil.

## Benchmarks y rendimiento

Evaluación sobre 2.500 clips retenidos de FLEURS (100 por idioma) en un Apple M5, con normalización Unicode, plegado de mayúsculas y tratamiento de puntuación idénticos en ambas builds. La puntuación global pondera cada idioma por igual.

| Idioma | WER Core ML FP16 | WER GGUF Q8_0 |
|---|---:|---:|
| Inglés | 4,60 % | 4,55 % |
| Alemán | 4,63 % | 4,72 % |
| Francés | 5,22 % | 4,93 % |
| Neerlandés | 7,24 % | 7,37 % |
| Checo | 10,48 % | 10,27 % |
| Búlgaro | 11,53 % | 11,28 % |
| Finlandés | 12,34 % | 11,84 % |
| Croata | 13,78 % | 13,78 % |
| Estonio | 16,98 % | 16,73 % |
| Danés | 18,00 % | 17,77 % |
| Griego | 36,40 % | no disponible |
| Global (25 idiomas) | 12,61 % | 12,55 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Tampoco se detallan métricas de latencia o throughput más allá de la evaluación en M5.

## Requisitos de hardware

- VRAM/almacenamiento: 1,27 GB para la build Core ML FP16 y 941 MB para la GGUF Q8_0; el modelo cabe holgadamente en memoria unificada de cualquier Apple Silicon.
- GPU recomendadas: Apple Silicon (evaluado en M5); la build Core ML requiere Apple Silicon y la GGUF usa Metal en Mac.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la familia M; no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: BuilderHelmAudio (Swift, Core ML) y parakeet.cpp con Metal (GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica evaluación en M5 sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| Cadence Masubi Multilingual | ~0,6B | 25 | Ventanas de 15/30 s | CC BY 4.0 | Core ML, GGUF |
| NVIDIA Parakeet TDT 0.6B v3 (base) | ~0,6B | 25 | Ventanas de 15/30 s | No disponible en la información | Pesos originales NVIDIA |
| Cadence Sae EN (misma familia) | No disponible | Inglés | No disponible | No disponible | No disponible |
| Whisper large-v3 (referencia de la categoría) | ~1,55B | ~99 | 30 s | MIT | Safetensors, GGUF, Core ML |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de resultados de benchmarks cruzados en la información proporcionada. Frente a su modelo base, Cadence Masubi aporta empaquetado Core ML y GGUF listo para Apple Silicon, con métricas FLEURS publicadas por idioma.

## Limitaciones y advertencias

- El WER en griego es muy alto (36,40 % en Core ML), lo que desaconseja su uso en producción para esa lengua sin validación adicional.
- Idiomas como danés (18,00 %), estonio (16,98 %) y croata (13,78 %) presentan tasas de error elevadas frente al inglés o el alemán.
- Solo se evaluó en FLEURS; el rendimiento en audio con ruido, acentos marcados, jerga o habla espontánea puede degradarse notablemente.
- El ajuste solo entrenó las cuatro capas superiores del encoder y las redes predictor y joint; el resto del modelo conserva los sesgos del modelo base de NVIDIA.
- No se documentan sesgos demográficos ni evaluaciones de robustez; se recomienda auditar antes de desplegar en dominios sensibles.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base NVIDIA Parakeet TDT 0.6B v3.
- Requiere Apple Silicon para la build Core ML; no hay soporte documentado para GPU NVIDIA o AMD.
- El modelo detecta el idioma automáticamente, sin control explícito documentado para forzar una lengua concreta.
- Es exclusivamente ASR: no genera texto libre, no razona ni soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-CoreML
- Build GGUF: https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-GGUF
- Modelo base NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo hermano Cadence Sae EN: https://huggingface.co/BuilderHelm/Cadence-Sae-EN
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- parakeet.cpp: https://github.com/mudler/parakeet.cpp
- ZenVoice (homepage): https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
