# gustavtostie/nb-whisper-coreml

## Resumen

nb-whisper-coreml es una conversión a Core ML del modelo NbAiLab/nb-whisper-medium, desarrollado originalmente por la Biblioteca Nacional de Noruega (National Library of Norway) para reconocimiento automático del habla en noruego. El autor de esta conversión, gustavtostie, empaqueta los pesos en formato Core ML con precisión float16 para su uso con WhisperKit, el framework de inferencia on-device de Argmax para plataformas Apple. El resultado es un modelo de transcripción de voz que funciona íntegramente en el dispositivo, sin necesidad de enviar audio a servidores externos.

La relevancia de esta ficha radica en su orientación a despliegue local en iOS y macOS: al estar basado en la arquitectura Whisper medium (del orden de 769 millones de parámetros, según la familia estándar de Whisper), ofrece un equilibrio entre precisión y requisitos de recursos que lo hace viable en hardware de consumo Apple. La conversión se realizó con whisperkittools y mantiene los pesos sin modificar respecto al modelo original, con licencia Apache 2.0.

El modelo está especializado en noruego en sus variantes bokmål (nb) y nynorsk (nn), además de noruego genérico (no), y se emplea en la aplicación VoiceDrop Local para iOS. No se dispone de información publicada sobre benchmarks o detalles de entrenamiento más allá de lo que hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), convertido a Core ML |
| Parámetros totales | no disponible (el modelo base Whisper medium ronda los 769 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 (pesos sin modificar respecto al original) |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (repo de 1,5 GB; carpeta nb-whisper-medium ~1,4 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium, un transformer encoder-decoder diseñado para reconocimiento automático del habla, entrenado originalmente por OpenAI y ajustado por la Biblioteca Nacional de Noruega para el idioma noruego. Esta conversión no altera los pesos: únicamente transforma el modelo a formato Core ML con precisión float16 para permitir la inferencia en el Neural Engine y la GPU de dispositivos Apple mediante WhisperKit. La conversión se llevó a cabo con la herramienta whisperkittools de Argmax.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia optimización para inferencia on-device que aporta la conversión a Core ML.

## Capacidades

- Transcripción de voz a texto en noruego (bokmål, nynorsk y noruego genérico).
- Reconocimiento automático del habla on-device, sin conexión a red.
- Ejecución en el Neural Engine y GPU de dispositivos Apple mediante WhisperKit.
- Procesamiento de audio en local, lo que preserva la privacidad del contenido transcrito.
- Integración en aplicaciones iOS y macOS a través del framework WhisperKit.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Transcripción de reuniones en local: la aplicación puede grabar y transcribir conversaciones en noruego directamente en el iPhone, sin enviar audio a la nube, gracias a la ejecución on-device con Core ML.
- Subtitulado de vídeo en noruego: el modelo permite generar subtítulos automáticos para contenido audiovisual en bokmål o nynorsk dentro de un flujo de edición en macOS.
- Aplicaciones de notas de voz: integración en apps de dictado que convierten la voz del usuario en texto en tiempo real, aprovechando la inferencia en el Neural Engine.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de conversaciones presenciales en dispositivos Apple sin depender de conectividad.
- Herramientas de investigación lingüística: transcripción de corpus orales en noruego para análisis fonético o sociolingüístico, con la ventaja de que los datos no salen del equipo del investigador.
- Asistentes de voz para entornos con requisitos de privacidad: aplicaciones sanitarias o legales que necesitan transcribir audio sensible sin cumplir con transferencias internacionales de datos, al procesarse todo en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repo ocupa 1,5 GB y la carpeta del modelo pesa aproximadamente 1,4 GB en float16, por lo que se necesita al menos ese espacio libre en disco.
- Diseñado para ejecutarse en el Neural Engine y la GPU de chips Apple (serie A y serie M) mediante Core ML y WhisperKit.
- Al estar orientado a dispositivos Apple, no se contempla su uso en GPU NVIDIA (A100, H100, RTX 4090) con este formato; para esas plataformas habría que usar el modelo base en formato original.
- Despliegue mediante WhisperKit (framework de Argmax) en iOS y macOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato Core ML es específico de Apple.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nb-whisper-coreml (este) | no disponible (base Whisper medium) | no, nb, nn | Core ML | Apache 2.0 | Hugging Face, uso on-device Apple |
| NbAiLab/nb-whisper-medium | no disponible (base Whisper medium) | no, nb, nn | safetensors / PyTorch | Apache 2.0 | Hugging Face, uso general |
| Whisper medium (OpenAI) | ~769 M (dato de la familia estándar, no confirmado aquí) | multilingüe | PyTorch, Core ML, GGUF | MIT (modelo original) | Hugging Face, múltiples frameworks |

La comparativa se limita a estos tres por falta de datos sobre alternativas específicas en noruego con conversión Core ML. No se dispone de cifras de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Especializado únicamente en noruego (no, nb, nn); no debe esperarse un rendimiento adecuado en castellano ni en otros idiomas.
- Al ser una conversión de pesos sin reentrenamiento, hereda los sesgos y limitaciones del modelo base NbAiLab/nb-whisper-medium, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de transcripción, especialmente con audio ruidoso o acentos poco representados.
- El formato Core ML limita su uso a plataformas Apple; no es directamente desplegable en servidores Linux con GPU NVIDIA.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de distribuirlo en producción.
- No se documentan limitaciones de longitud de contexto ni de duración máxima de audio en la información proporcionada.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gustavtostie/nb-whisper-coreml
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-medium
- WhisperKit (Argmax): https://github.com/argmaxinc/WhisperKit
- whisperkittools: https://github.com/argmaxinc/whisperkittools
