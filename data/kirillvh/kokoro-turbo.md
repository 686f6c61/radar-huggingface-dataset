# kirillvh/Kokoro-Turbo

## Resumen

Kokoro-Turbo es una variante del modelo de síntesis de voz Kokoro-82M en la que se sustituye el generador de forma de onda original por un vocoder iSTFT de valores complejos derivado de ComVo. Lo desarrolla kirillvh y se publica bajo licencia Apache 2.0. El objetivo es acelerar la inferencia sin reentrenar las partes de texto, duración y tono, que se mantienen intactas respecto a Kokoro-82M. El modelo resultante reproduce el audio de Kokoro en las 28 voces inglesas disponibles.

La relevancia del modelo es práctica: la etapa sustituida es entre 4,5 y 6,5 veces más rápida, y el pipeline completo entre 2,5 y 4,1 veces más rápido en CPU y 2,0 veces en GPU, dentro del mismo entorno de ejecución. Además, se ofrece una exportación ONNX compatible con kokoro-onnx que resulta 3,8 veces más rápida que el fichero kokoro-v1.0.onnx en un solo hilo de CPU.

El modelo tiene 32.126.978 parámetros según los pesos en safetensors y el repositorio ocupa 1,4 GB. Está orientado exclusivamente al inglés y se distribuye como finetune de hexgrad/Kokoro-82M y hsoh/ComVo-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (texto, duración y tono) con vocoder iSTFT de valores complejos derivado de ComVo |
| Parametros totales | 32.126.978 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | float32 y float16 (pesos del decoder almacenados en fp16 en el ONNX fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (28 voces: americanas e inglesas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura conserva el frontal de Kokoro-82M: modelos de texto, duración y tono sin modificar. La innovación está en la etapa final de generación de audio, que pasa de un vocoder convencional a un vocoder iSTFT de valores complejos derivado de ComVo. Este vocoder se entrenó específicamente para reproducir el audio propio de Kokoro en las 28 voces inglesas, de modo que el resultado es muy cercano al original pero no idéntico.

El entrenamiento se plantea como una destilación del comportamiento de Kokoro: el vocoder nuevo aprende a imitar la salida de audio del modelo base. La implementación de referencia (kokoro_comvo.py) concuerda con el código de entrenamiento hasta -96 dB, lo que corresponde al redondeo de float32. Para la exportación ONNX, los pasos espectrales complejos se convierten en convoluciones que mantienen la DFT y cada peso complejo se almacena una sola vez. El modelo base declarado es hexgrad/Kokoro-82M con relación de finetune, y el vocoder procede de hsoh/ComVo-base.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con 28 voces (prefijos af_, am_, bf_, bm_).
- Generación de audio a 24 kHz mediante pipeline compatible con kokoro.KPipeline.
- Integración directa con la librería kokoro-onnx a través de un único fichero ONNX con su interfaz.
- Voces intercambiables: voices.npz incluye los 28 packs ingleses y también funciona voices-v1.0.bin de kokoro-onnx, bit a bit idéntico para inglés.
- Ejecución en CPU y GPU, con aceleración notable en ambos casos.
- Exportación reproducible a ONNX mediante export_onnx.py, con verificación (--check) frente a PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura por voz de artículos y documentación: el modelo convierte texto en audio a 24 kHz con voces naturales y puede integrarse en pipelines de publicación para generar versiones en audio de contenido escrito, con la ventaja de ser entre 2,5 y 4,1 veces más rápido que Kokoro en CPU.
- Asistentes de voz en tiempo real: al reducir el coste de la etapa de vocoder (4,5 a 6,5 veces más rápida) y mantener el resto del pipeline, encaja en aplicaciones de respuesta hablada con latencia ajustada, incluso en hardware sin GPU.
- Audiolibros y narración automatizada: las 28 voces inglesas permiten asignar timbres distintos a personajes o secciones, y el modelo reproduce fielmente el estilo de Kokoro para mantener coherencia con producciones previas.
- Accesibilidad: generación de audio para lectores de pantalla o conversión de textos a voz en aplicaciones de asistencia, aprovechando el despliegue en CPU de un solo hilo (0,147 s por segundo de audio en ONNX Runtime).
- Integración en aplicaciones de escritorio y móviles: la exportación ONNX de 257 MB en fp16 y la compatibilidad con kokoro-onnx facilitan el empaquetado en entornos con recursos limitados.
- Prototipado e investigación en TTS: al ser un finetune de Kokoro con vocoder sustituible y código de exportación incluido, sirve como base para experimentar con vocoders alternativos manteniendo el frontal de texto, duración y tono.
- Generación de voces para vídeos y podcasts: el rendimiento en GPU (2,0 veces más rápido que Kokoro) permite producir lotes de narración en menos tiempo dentro de flujos de postproducción.

## Benchmarks y rendimiento

Rendimiento en ONNX Runtime 1.32 sobre un i9-12900K, en segundos de cómputo por segundo de audio, con cinco frases (44 s de habla, voz af_heart) y fonemización excluida:

| Configuracion | kokoro-v1.0.onnx | Kokoro-Turbo | Mejora |
|---|---|---|---|
| CPU, 1 hilo | 0,557 | 0,147 | 3,8x |
| CPU, 4 hilos | 0,193 | 0,052 | 3,7x |

Otras mediciones declaradas por el autor:

| Medicion | Resultado |
|---|---|
| Aceleración de la etapa sustituida (vocoder) | 4,5x a 6,5x |
| Aceleración extremo a extremo en CPU | 2,5x a 4,1x |
| Aceleración extremo a extremo en GPU | 2,0x |
| ONNX Runtime frente a PyTorch, 1 hilo | ~7% más rápido |
| ONNX Runtime frente a PyTorch, 4 hilos | mismo rendimiento |
| SNR del ONNX fp16 frente al float32 | ~63 dB |
| Diferencia espectral frente a PyTorch | ~0,2 dB (frente a ~0,3 dB entre dos renders de PyTorch) |

No se han publicado resultados de benchmarks estándar de TTS (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 32,1 M de parámetros, el modelo en float32 ocupa del orden de 130 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: funciona en cualquier GPU con soporte para PyTorch u ONNX Runtime; el autor menciona ejecución en GPU sin especificar modelos concretos.
- Cabe en GPU consumer: sí, por tamaño (A100, H100, RTX 4090, RTX 3060 y similares no suponen problema).
- Despliegue: PyTorch mediante kokoro.KPipeline con el fichero kokoro_comvo.py, y ONNX Runtime mediante kokoro-onnx. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: en ONNX Runtime sobre i9-12900K, 0,147 s de cómputo por segundo de audio con 1 hilo y 0,052 s con 4 hilos (batch 1, voz af_heart).
- Tamaños de fichero ONNX: 257 MB (fp16 en pesos del decoder, cómputo en float32) y 393 MB (float32).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kokoro-Turbo | 32,1 M | inglés | Apache 2.0 | safetensors, ONNX | Vocoder ComVo; 3,8x más rápido que kokoro-v1.0.onnx en 1 hilo de CPU |
| Kokoro-82M (hexgrad) | 82 M (según nombre del modelo) | inglés y otros según variante | Apache 2.0 | safetensors, ONNX | Modelo base; calidad de referencia, más lento |
| ComVo-base (hsoh) | no disponible | no disponible | no disponible | no disponible | Origen del vocoder iSTFT de valores complejos |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, a diferencia de otras variantes de Kokoro.
- El audio no es idéntico al de Kokoro: el autor indica que es "cercano, no idéntico"; las diferencias espectrales son de ~0,2 dB frente a PyTorch, pero pueden ser perceptibles en escuchas críticas.
- El grafo ONNX genera ruido de excitación en cada llamada y no se puede fijar semilla desde fuera, por lo que la reproducibilidad exacta del audio no está garantizada.
- En kokoro-onnx la fonemización usa espeak-ng en lugar de misaki, lo que puede producir pronunciaciones distintas a las de KPipeline.
- El fichero ONNX mantiene el nivel de PyTorch, mientras que kokoro-v1.0.onnx suena unos 3 dB más alto; puede percibirse más silencioso en comparación directa.
- Riesgo de alucinación no aplica en el sentido habitual de los LLM, pero sí puede haber errores de pronunciación o prosodia en textos complejos, nombres propios o siglas.
- Sesgos: no se documentan sesgos específicos; al derivar de Kokoro y usar sus 28 voces, hereda las características de esos packs de voz.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Kokoro-82M y ComVo-base) y de las dependencias (kokoro, kokoro-onnx).
- El modelo está pensado para batch 1, que es el uso de kokoro-onnx; no se documenta soporte de batching.
- Repositorio con pocas descargas (82) y sin likes en el momento de la consulta: ecosistema reducido y menor validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirillvh/Kokoro-Turbo
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base del vocoder ComVo: https://huggingface.co/hsoh/ComVo-base
- Repositorio kokoro-onnx: https://github.com/thewh1teagle/kokoro-onnx
- Paper referenciado (arXiv:2603.11589): https://arxiv.org/abs/2603.11589
- Paper referenciado (arXiv:2306.07691): https://arxiv.org/abs/2306.07691
- Paper referenciado (arXiv:2203.02395): https://arxiv.org/abs/2203.02395
- DOI del modelo: https://doi.org/10.57967/hf/11864
