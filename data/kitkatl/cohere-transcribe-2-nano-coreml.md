# KitKatL/cohere-transcribe-2-nano-coreml

## Resumen

Cohere Transcribe 2 Nano Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs y convertido por el usuario KitKatL para su uso en la aplicación LiveTranscriber. El objetivo de esta conversión es permitir la inferencia local del modelo en dispositivos Apple con iOS 18 o macOS 15 y posteriores, aprovechando el framework Core ML y el estado interno (MLState) para gestionar la caché de auto-atención del decodificador.

La conversión mantiene intactos los tokenizadores originales y divide la red en dos artefactos compilados: un codificador que recibe características log-mel y emite claves y valores de atención cruzada, logits CTC y logits de límites de palabra, y un decodificador que ejecuta un paso autorregresivo. Los pesos se han cuantizado linealmente a 8 bits, sin reentrenamiento alguno, y el repositorio ocupa aproximadamente 0,5 GB.

Se trata de un artefacto de despliegue más que de un modelo nuevo: no aporta mejoras de precisión respecto al original y su interés radica en la portabilidad a hardware Apple. La licencia Apache 2.0 se hereda del modelo base, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (codificador con atención cruzada y salida CTC; decodificador autorregresivo con caché de auto-atención en MLState) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización lineal de 8 bits de los pesos |
| Idiomas soportados | no disponible (la model card menciona "language prompts" en model.json, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (.mlmodelc: Encoder.mlmodelc, Decoder.mlmodelc) junto con model.json y tokenizer.json |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla con arquitectura encoder-decoder. En esta conversión, el codificador consume características log-mel y produce tres salidas: las claves y valores para la atención cruzada del decodificador, los logits CTC y los logits de límites de palabra. El decodificador ejecuta un único paso autorregresivo por invocación y mantiene su caché de auto-atención en el estado gestionado por Core ML (MLState), lo que evita reconstruir la caché en cada paso.

No se ha realizado ningún reentrenamiento ni ajuste fino durante la conversión: los únicos cambios son la cuantización lineal a 8 bits de los pesos y la exportación a los dos modelos Core ML compilados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. Tampoco se detalla la innovación técnica del modelo base más allá de la presencia de decodificación CTC y de un decodificador autorregresivo con prompts de idioma.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) a partir de características log-mel.
- Salida CTC, adecuada para decodificación no autorregresiva y alineamiento.
- Predicción de límites de palabra mediante logits específicos, útil para segmentación y alineamiento temporal.
- Decodificación autorregresiva con prompts de idioma definidos en model.json.
- Ejecución local en dispositivos Apple (iOS 18 / macOS 15 o posterior) mediante Core ML.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo real en aplicaciones iOS: integrado en LiveTranscriber, el decodificador autorregresivo con caché en MLState permite procesar audio en streaming en el dispositivo sin enviar datos a la nube.
- Dictado por voz en macOS: la conversión Core ML permite añadir dictado local a aplicaciones de escritorio para macOS 15, con cuantización de 8 bits que reduce el peso del modelo a unos 0,5 GB.
- Subtitulado de reuniones y notas de voz: el modelo puede transcribir grabaciones y, gracias a los logits de límites de palabra, generar segmentos alineados temporalmente.
- Aplicaciones de accesibilidad: transcripción offline para personas con discapacidad auditiva en entornos sin conectividad, al ejecutarse íntegramente en el dispositivo.
- Procesamiento por lotes en el borde: transcripción de archivos de audio en un Mac sin GPU dedicada, aprovechando la aceleración de Core ML en Apple Silicon.
- Prototipado de pipelines ASR: servir como referencia para comparar la calidad del modelo original frente a la versión cuantizada a 8 bits en el mismo hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,5 GB, lo que sugiere un modelo compacto apto para memoria unificada de dispositivos Apple.
- GPU recomendadas: no aplica en el sentido tradicional; requiere hardware Apple compatible con Core ML (Apple Silicon o GPUs integradas en Mac, y chips A-series en iPhone/iPad).
- Cabe en dispositivos de consumo: sí, está diseñado para iOS 18 y macOS 15, por lo que se ejecuta en iPhone, iPad y Mac recientes.
- Opciones de despliegue: Core ML (framework nativo de Apple); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano Core ML (este) | no disponible | no disponible | Core ML (8 bits) | Apache 2.0 | Hugging Face (KitKatL) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | original (safetensors u otro, no confirmado) | Apache 2.0 | Hugging Face (Cohere Labs) |
| Otros modelos ASR de tamano nano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; la única referencia directa es el modelo base, del que esta conversión difiere únicamente en formato y cuantización.

## Limitaciones y advertencias

- La cuantización lineal a 8 bits puede introducir una degradación de precisión respecto al modelo original; no se publican métricas que la cuantifiquen.
- El modelo está restringido a plataformas Apple con Core ML (iOS 18 / macOS 15 o posterior); no es portable a otros frameworks sin reconversión.
- No se documentan los idiomas soportados ni la cobertura multilingüe real, aunque la model card menciona prompts de idioma.
- No hay información sobre sesgos, tasas de alucinación o comportamiento en audio con ruido o acentos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación externa.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base y de los tokenizadores incluidos.
- No se especifican requisitos de memoria en tiempo de ejecución ni límites de duración de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KitKatL/cohere-transcribe-2-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Organización Cohere Labs en Hugging Face: https://huggingface.co/CohereLabs
