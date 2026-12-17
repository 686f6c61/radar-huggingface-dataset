# AILogDev/Irodori-TTS-v5-Small-PDD-CoreML

## Resumen

Irodori-TTS-v5-Small-PDD-CoreML es un port comunitario a Core ML del modelo de síntesis de voz japonés Irodori TTS v5 Small en su variante PDD de dos pasos, desarrollado por AILogDev a partir de los modelos base de DeNA (dena-ai/Irodori-TTS-v5-Small-PDD-2step y dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder) y de Aratako/Irodori-TTS-v5-Small-MF. El objetivo es ejecutar síntesis de voz en japonés de forma totalmente local y sin conexión en iPhone (iOS 18 o superior) y en Macs con Apple Silicon (macOS 15 o superior), aprovechando la aceleración de Core ML y Neural Engine.

El paquete pesa aproximadamente 1,46 GB (1,36 GiB) y no requiere tener instalado previamente el modelo Small MF; si se reutilizan los ficheros compartidos Small MF INT8, la descarga adicional se reduce a unos 940 MB. La síntesis se realiza a 48 kHz mediante un esquema de destilación en dos pasos, con compresión de pesos INT8 en parte del modelo y FP16 para la reconstrucción de la onda.

Su relevancia radica en que traslada un modelo TTS japonés destilado a un formato desplegable en dispositivos Apple sin GPU dedicada, con métricas medidas en hardware real (RTF de 0,0149 a 0,0256 en iPhone 17 Pro y pico de RAM de unos 994 MiB), lo que lo hace útil para aplicaciones de accesibilidad, lectura de texto y asistentes offline en iOS y macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos pasos (PDD, destilación de 2 pasos) con decodificador DACVAE semántico japonés de 32 dimensiones (w384) y decodificación de onda a 48 kHz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | Pesos INT8 en parte del modelo; FP16 en la reconstrucción de onda |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT y Apache 2.0 (licencia compuesta "other", con ficheros NOTICE y LICENSES) |
| Formato de pesos | Core ML (.mlmodelc / paquete Core ML), librería coreml |

## Arquitectura y entrenamiento

El modelo es un sistema de síntesis de voz en dos pasos (PDD, "two-step") derivado de la línea Irodori TTS v5 Small de DeNA. Combina el modelo destilado de dos pasos dena-ai/Irodori-TTS-v5-Small-PDD-2step con el decodificador semántico dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder, que reconstruye la forma de onda a 48 kHz con un espacio latente semántico de 32 dimensiones y configuración w384. El port a Core ML añade compresión INT8 a parte de los pesos y mantiene FP16 en la etapa de reconstrucción de onda, optimizando el consumo de memoria en dispositivos Apple.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La destilación en dos pasos del modelo base es la innovación técnica principal: reduce el número de pasos de inferencia necesarios para generar audio, lo que se traduce en tiempos de síntesis muy bajos en hardware móvil. El modelo se distribuye como paquete Core ML independiente, sin necesidad de instalar previamente Small MF, y el runtime restaura localmente los pesos compartidos.

## Capacidades

- Síntesis de voz en japonés a 48 kHz con calidad de decodificador DACVAE.
- Síntesis en dos pasos (PDD) con baja latencia, apta para dispositivos móviles.
- Soporte de voz de referencia (reference audio) para clonación o condicionamiento de timbre.
- Soporte de control de estilo de habla (話し方) y de etiquetas (tags) en la entrada.
- Control mediante semilla (seed) para reproducibilidad de la síntesis.
- Funcionamiento completamente offline tras la preparación inicial del modelo.
- Integración nativa en iOS 18+ y macOS 15+ en Apple Silicon mediante Core ML.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de texto en aplicaciones iOS: integración mediante el Swift Package de Corvelis para convertir artículos, noticias o correos en audio japonés offline, aprovechando el RTF de 0,0149-0,0256 medido en iPhone 17 Pro.
- Accesibilidad para personas con discapacidad visual: narración de contenido de la interfaz y de documentos en japonés sin depender de servicios en la nube, con un pico de RAM de aproximadamente 994 MiB.
- Asistentes de voz locales en macOS: generación de respuestas habladas en japonés en aplicaciones de escritorio para Apple Silicon, con síntesis offline y sin coste de API.
- Audiolibros y contenido educativo: generación por lotes de narraciones en japonés con control de estilo de habla y semilla para mantener consistencia entre capítulos.
- Aprendizaje de idiomas: reproducción de frases en japonés con voces de referencia para practicar pronunciación y entonación.
- Prototipado de interfaces conversacionales: uso del paquete Core ML en apps de demostración para validar flujos de voz antes de pasar a producción.
- Sistemas de megafonía o avisos en dispositivos Apple: síntesis de avisos cortos en japonés con baja latencia y funcionamiento sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo TTS. Sí se publican métricas de rendimiento en hardware real:

| Metrica | Valor |
|---|---|
| RTF (56 síntesis cortas, iPhone 17 Pro, ajuste de bajo consumo) | 0,0256 |
| RTF (28 síntesis consecutivas sin pausa) | 0,0149 |
| RTF (28 síntesis de longitud mixta) | 0,0168 |
| Pico de RAM de la app durante la síntesis | ~994 MiB |
| Tamano del paquete | ~1,46 GB (1,36 GiB) |
| Descarga adicional con ficheros Small MF INT8 reutilizados | ~940 MB |

Las mediciones se realizaron tras reiniciar el dispositivo, sin especificar voz de referencia ni estilo de habla, y no incluyen la preparación inicial del modelo, el guardado ni la reproducción. La velocidad y el consumo de memoria varían según la entrada y el dispositivo.

## Requisitos de hardware

- Dispositivos objetivo: iPhone con iOS 18 o superior y Macs con Apple Silicon y macOS 15 o superior.
- VRAM/RAM: pico de aproximadamente 994 MiB de RAM en la app durante la síntesis en iPhone 17 Pro; se requiere espacio libre adicional para la compilación inicial del modelo Core ML.
- Almacenamiento: unos 1,46 GB para el paquete completo, o unos 940 MB adicionales si se reutilizan los ficheros compartidos Small MF INT8.
- GPU recomendadas: no aplica GPU dedicada; la inferencia usa Core ML sobre Neural Engine y GPU integrada de Apple Silicon.
- Cabe en hardware de consumo Apple (iPhone y Mac con Apple Silicon); no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Opciones de despliegue: Core ML mediante el Swift Package y app de ejemplo de Corvelis (v0.4.0); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0149 a 0,0256 en iPhone 17 Pro según el escenario de prueba.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos TTS en la información proporcionada. Como referencia cualitativa, el modelo se posiciona frente a soluciones TTS en la nube (que requieren conexión y tienen coste por uso) y frente a otros ports Core ML de modelos TTS, pero no se han publicado cifras comparativas de parámetros, contexto ni rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-PDD-CoreML | no disponible | no disponible | RTF 0,0149-0,0256 (iPhone 17 Pro) | MIT y Apache 2.0 | Hugging Face (Core ML) |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües documentadas.
- Es un modelo TTS, no un modelo de lenguaje: no realiza razonamiento, generación de texto ni tool calling.
- Riesgo de uso indebido de la voz: el autor exige consentimiento explícito de la persona cuya voz se use y prohíbe la suplantación, el engaño y la difusión de desinformación.
- La licencia es compuesta (MIT y Apache 2.0) con ficheros NOTICE y LICENSES adicionales; es necesario revisar las condiciones de cada componente antes de uso comercial.
- El rendimiento medido depende del dispositivo y de la entrada; no se garantizan los RTF publicados en otros modelos de iPhone o Mac.
- Requiere iOS 18+ o macOS 15+ y Apple Silicon; no es desplegable en otros entornos.
- La preparación inicial del modelo necesita espacio libre adicional y un primer uso de compilación.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML
- Swift Package y app de ejemplo: https://github.com/Corvelis/irodori-tts-coreml
- Licencia y avisos: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML/blob/v0.1.0/NOTICE
- Modelo base 1: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step
- Modelo base 2: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Modelo base 3: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
