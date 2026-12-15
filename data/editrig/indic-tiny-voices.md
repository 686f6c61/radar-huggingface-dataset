# editrig/indic-tiny-voices

## Resumen

Indic Tiny Voices es un paquete de modelos de síntesis de voz (text-to-speech) para 11 idiomas de la India y una variante de inglés indio, publicado por el usuario editrig en Hugging Face. No se trata de un modelo entrenado por editrig: el repositorio empaqueta copias sin modificar de los modelos ONNX publicados originalmente por Sulabh Katiyar (sulabhkatiyar), junto con un vocoder Vocos compartido entre todos los paquetes.

El repositorio resuelve un problema de distribución: reúne en un único lugar y con una estructura uniforme (una carpeta por código de idioma, más `shared/vocoder.onnx`) los paquetes de TTS para hindi, bengalí, tamil, telugu, marathi, gujarati, kannada, malayalam, punjabi, odia, assamés e inglés indio. Cada paquete se ejecuta con ONNX Runtime, lo que permite inferencia local sin depender de frameworks de deep learning completos.

Su relevancia radica en que cubre un hueco de cobertura lingüística poco habitual en TTS ligero: doce variantes lingüísticas con un tamaño total de repositorio de 0,5 GB, lo que facilita el despliegue en dispositivos con recursos limitados. La licencia combina CC-BY-4.0 para los modelos y MIT para el vocoder Vocos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en dos etapas: encoder de texto + decoder de flujo (flow decoder) ONNX, con vocoder Vocos (mel 24 kHz) separado |
| Parametros totales | no disponible (los ficheros ONNX por idioma suman ~17,7 MB de text encoder y ~19,2 MB de flow decoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa texto de entrada para síntesis) |
| Tipos de cuantizacion | no disponible (se distribuyen grafos ONNX, presumiblemente en precisión de exportación) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, or, as, en (inglés de India) |
| Licencia | CC-BY-4.0 (modelos) y MIT (vocoder Vocos); el campo `license` del repo figura como `other` con nombre `cc-by-4.0-and-mit` |
| Formato de pesos | ONNX (`text_encoder.onnx`, `flow_decoder.onnx`, `vocoder.onnx`), más `config.json` y recursos de normalización de texto |

## Arquitectura y entrenamiento

Cada paquete lingüístico sigue una arquitectura de TTS en dos etapas: un `text_encoder.onnx` que convierte la secuencia de texto normalizada en representaciones intermedias, y un `flow_decoder.onnx` que genera la representación mel-espectral a partir de esas representaciones. La síntesis final de audio la realiza el vocoder Vocos (`charactr/vocos-mel-24khz`, licencia MIT), que produce audio a 24 kHz. El vocoder es idéntico byte a byte en todos los repositorios originales, por lo que aquí se almacena una sola vez en `shared/vocoder.onnx`.

El entrenamiento original corresponde a Sulabh Katiyar. Según la model card, los paquetes se entrenaron con el conjunto de datos Rasa de AI4Bharat (https://huggingface.co/datasets/ai4bharat/Rasa). No se dispone de detalles sobre número de tokens, horas de audio, composición exacta del dataset ni si hubo etapas de ajuste fino o alineación forzada. Cada carpeta incluye un `LICENSE.md` con notas de crédito y entrenamiento específicas del idioma, y recursos de normalización de texto y transliteración (por ejemplo, un léxico latino-a-nativo `hi.tsv.gz` con licencia MIT AND CMU-BSD-style).

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 11 idiomas indios y en inglés de India.
- Normalización de texto por idioma, incluyendo transliteración de latino a escritura nativa mediante léxicos incluidos.
- Inferencia local con ONNX Runtime, sin necesidad de GPU dedicada ni de frameworks como PyTorch.
- Vocoder compartido de 24 kHz (Vocos) para la generación de la forma de onda.
- No se documentan capacidades de clonación de voz, control de emoción, estilos múltiples ni selección de hablante.
- No es un modelo de lenguaje: no hace generación de texto, razonamiento, código ni tool calling.

## Casos de uso

- Lectura de contenido en aplicaciones móviles para usuarios de idiomas indios: el modelo permite convertir noticias o artículos en audio localmente, sin conexión, gracias a su formato ONNX ligero y a su cobertura de doce variantes lingüísticas.
- Asistentes de voz para atención al ciudadano en India: se puede integrar en servicios que respondan en hindi, bengalí, tamil, etc., usando el paquete correspondiente y el vocoder compartido.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en el idioma del usuario con un modelo de ~37 MB por idioma que cabe en dispositivos de gama baja.
- Sistemas de megafonía o avisos automatizados en entornos con conectividad limitada: el despliegue en ONNX Runtime permite ejecutar la síntesis en hardware modesto (Raspberry Pi, mini-PC).
- Aplicaciones educativas de aprendizaje de idiomas: generación de pronunciaciones de referencia en cada idioma indio soportado.
- Localización de contenido de audio para medios regionales: producción de locuciones en varios idiomas a partir de guiones de texto, reutilizando el mismo vocoder.
- Pruebas de integración en pipelines de TTS: al estar en ONNX y con estructura uniforme por idioma, es adecuado para validar flujos de normalización de texto y transliteración por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los grafos ONNX (~37 MB por idioma más el vocoder), la inferencia puede ejecutarse en CPU y en GPUs de gama baja.
- GPU recomendadas: no se especifican; el uso previsto es ONNX Runtime, que funciona tanto en CPU como en GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (incluso integradas), dado el reducido tamaño de los modelos.
- Opciones de despliegue: ONNX Runtime (indicado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idiomas indios | Formato | Licencia | Tamaño | Disponibilidad |
|---|---|---|---|---|---|
| Indic Tiny Voices (este repo) | 11 indios + inglés India | ONNX | CC-BY-4.0 + MIT | ~0,5 GB repo | Hugging Face (copia de editrig) |
| Indic-Tiny-TTS (sulabhkatiyar, upstream) | 11 indios + inglés India | ONNX | CC-BY-4.0 | ~37 MB por idioma | Hugging Face (repos por idioma) |
| Otros sistemas TTS multilingües indios | no disponible | no disponible | no disponible | no disponible | no disponible |

El paquete de editrig es esencialmente una redistribución del trabajo de Sulabh Katiyar; la diferencia práctica es la agregación en un único repositorio con vocoder compartido y estructura homogénea.

## Limitaciones y advertencias

- No es un modelo entrenado por editrig: cualquier incidencia de calidad debe atribuirse a los modelos originales de Sulabh Katiyar.
- No se documentan métricas objetivas (MOS, WER, latencia) ni comparativas de calidad.
- No se especifican detalles de entrenamiento (horas de audio, número de hablantes, composición del dataset Rasa), lo que dificulta evaluar sesgos y cobertura.
- La licencia CC-BY-4.0 exige atribución; el vocoder Vocos es MIT. El campo `license` del repositorio figura como `other`, por lo que conviene revisar los `LICENSE.md` por idioma antes de uso comercial.
- Los léxicos de transliteración tienen licencia MIT AND CMU-BSD-style, con obligaciones de aviso adicionales.
- Al ser un sistema TTS, no debe esperarse razonamiento, generación de texto ni comprensión semántica; los errores de normalización de texto pueden degradar la pronunciación.
- No se documenta soporte de clonación de voz ni control de estilo, lo que limita aplicaciones que requieran voces personalizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/editrig/indic-tiny-voices
- Hindi (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi
- Bengalí (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali
- Tamil (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-tamil
- Telugu (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-telugu
- Marathi (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi
- Gujarati (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-gujarati
- Kannada (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada
- Malayalam (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-malayalam
- Punjabi (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-punjabi
- Odia (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-odia
- Assamés (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese
- Inglés India (upstream): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-english
- Dataset Rasa (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Sitio del autor del empaquetado: https://editrig.app
