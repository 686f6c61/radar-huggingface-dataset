# hafideen/speech-model-ar

## Resumen

`hafideen/speech-model-ar` es una versión convertida a ONNX del modelo de reconocimiento automático del habla (ASR) `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0`, especializado en árabe. Lo publica el autor hafideen para uso dentro de la aplicación Hafideen, que transcribe recitaciones de textos árabes (mutun, hadith, poesía) directamente en el teléfono, sin conexión y sin enviar audio a servidores externos. La conversión no reentrena los pesos: solo exporta el modelo original de NeMo a ONNX y cuantiza el codificador a int8 para reducir el tamaño y permitir la inferencia en CPU de dispositivos móviles.

El modelo emplea la arquitectura FastConformer híbrida (transformer convolucional con atención aumentada) con decodificador RNNT (transducer). El repositorio ocupa 0,2 GB y se distribuye en dos ficheros ONNX: un codificador cuantizado a int8 de 186 MB y un decodificador RNNT junto con la red conjunta de 21 MB. Es relevante para desarrolladores que necesiten ASR en árabe de forma local, con baja huella de memoria y sin dependencias de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer híbrida con decodificador RNNT (transducer) |
| Parámetros totales | No disponible (el modelo base es "large"; no se indica cifra exacta) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Codificador en int8; decodificador y red conjunta sin cuantizar |
| Idiomas soportados | Árabe (ar) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (dos ficheros: encoder int8 y decoder+joint) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0`, una arquitectura FastConformer híbrida (convoluciones y atención) con decodificador RNNT. La variante "hybrid" combina capas de atención con módulos convolucionales para capturar dependencias locales y globales en la señal de audio. El sufijo "pcd" hace referencia al esquema de entrenamiento con datos de pronunciación/puntuación del modelo original de NVIDIA. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO.

La conversión realizada por hafideen consiste en exportar el modelo de NeMo a ONNX, cuantizar el codificador a int8 para su uso en teléfonos y fusionar el decodificador RNNT y la red conjunta en un único fichero. Los pesos no se reentrenaron, por lo que las capacidades del modelo son las del original de NVIDIA, con la posible pérdida de precisión asociada a la cuantización int8.

## Capacidades

- Reconocimiento automático del habla en árabe, orientado a recitación de textos (mutun, hadith, poesía).
- Inferencia local en dispositivo (on-device) sin conexión a red.
- Ejecución en CPU mediante ONNX Runtime, con codificador cuantizado a int8.
- Decodificación RNNT (transducer) con red conjunta incluida en el mismo fichero que el decodificador.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Soporte multilingüe limitado al árabe.

## Casos de uso

- Aplicación móvil de seguimiento de recitación: el modelo transcribe en tiempo real la recitación del estudiante en el teléfono y permite compararla con el texto esperado, sin enviar audio a la nube.
- Verificación de memorización de mutun y hadith: al ejecutarse offline, el estudiante puede practicar en cualquier lugar y la app detecta errores u omisiones en la recitación.
- Transcripción de poesía árabe en dispositivos de gama media: el codificador int8 de 186 MB cabe en memoria y se ejecuta en CPU, lo que reduce los requisitos de hardware.
- Herramientas educativas sin conectividad: escuelas o entornos con acceso limitado a internet pueden usar el modelo localmente para evaluar ejercicios de recitación.
- Prototipado de ASR en árabe con ONNX Runtime: desarrolladores que trabajen con el ecosistema ONNX pueden integrar el modelo en pipelines existentes sin depender de NeMo.
- Aplicaciones de privacidad reforzada: al no salir el audio del dispositivo, encaja en escenarios con requisitos de protección de datos (por ejemplo, grabaciones de menores en contextos educativos).
- Evaluación comparativa de cuantización int8: útil como referencia para medir el impacto de la cuantización en precisión frente al modelo original de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,2 GB; el codificador int8 pesa 186 MB y el decodificador con la red conjunta 21 MB. La memoria en ejecución será del orden de unos cientos de MB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no se indica ninguna; el modelo está pensado para CPU en dispositivos móviles.
- Compatibilidad con GPU de consumo: no disponible; el objetivo declarado es la ejecución on-device en teléfonos.
- Opciones de despliegue: ONNX Runtime (CPU), con los dos ficheros ONNX proporcionados. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hafideen/speech-model-ar | FastConformer híbrida + RNNT, encoder int8 | Árabe | ONNX | CC BY 4.0 | Conversión on-device del modelo de NVIDIA |
| nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0 | FastConformer híbrida + RNNT | Árabe | NeMo | CC BY 4.0 | Modelo original, sin cuantizar |
| Otros modelos ASR en árabe | No disponible | Árabe | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización int8 del codificador puede degradar la precisión respecto al modelo original de NVIDIA; no se publican métricas que cuantifiquen esa pérdida.
- Solo soporta árabe; no hay capacidades multilingües documentadas.
- No se han publicado benchmarks ni evaluaciones de precisión (WER/CER) en la información disponible.
- Riesgo de alucinación o transcripciones erróneas en audio con ruido, acentos no representados en el entrenamiento o recitación rápida; no se documenta el comportamiento en esos casos.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio acreditar a NVIDIA y a los autores del modelo original.
- El modelo está orientado a inferencia en CPU de teléfonos; no se documenta su rendimiento en GPU ni en servidores de alta concurrencia.
- No se especifican la longitud máxima de audio soportada ni el tamaño de ventana de contexto.
- Al ser una conversión sin reentrenamiento, cualquier sesgo o limitación del modelo original de NVIDIA se hereda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hafideen/speech-model-ar
- Modelo base: https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
