# mlx-community/Irodori-TTS-v5-Small-MF-fp16

## Resumen

Irodori-TTS-v5-Small-MF-fp16 es una conversión al formato MLX del modelo de síntesis de voz Irodori-TTS-v5-Small-MF, desarrollado originalmente por Aratako y adaptado por la organización mlx-community para su ejecución eficiente en hardware Apple Silicon. Se trata de un modelo de text-to-speech (TTS) especializado en japonés, con aproximadamente 1.194 millones de parámetros y un tamaño de repositorio de 2,8 GB en precisión fp16.

El modelo resuelve el problema de generar voz sintética en japonés a partir de texto, incluyendo la posibilidad de clonar la voz a partir de una muestra de referencia (zero-shot voice cloning mediante el parámetro `ref_audio`). Su relevancia radica en que permite ejecutar TTS de calidad en equipos Mac con chip de la serie M, sin necesidad de GPUs dedicadas ni de infraestructura en la nube, gracias al backend MLX de Apple.

La ficha se basa en la información disponible en Hugging Face; el modelo original no publica en su model card detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks, por lo que muchos apartados técnicos se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS, familia irodori_tts) |
| Parámetros totales | 1.194.246.705 (~1,19 mil millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (esta conversión); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | japonés (según tags del modelo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Modelo base | Aratako/Irodori-TTS-v5-Small-MF |
| Librería | mlx-audio (versión 0.6.5 usada para la conversión) |
| Tamaño del repo | 2,8 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los tags indican la familia `irodori_tts` y la pipeline `text-to-speech`, e incluyen la etiqueta `japanese`, lo que confirma su orientación al idioma japonés. El modelo base es Aratako/Irodori-TTS-v5-Small-MF, del que esta versión es una conversión a MLX realizada con mlx-audio 0.6.5.

El sufijo "MF" en el nombre del modelo base sugiere alguna variante específica (posiblemente "multi-female" o similar), pero no hay confirmación en la información disponible. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a MLX no altera los pesos más allá del cambio de formato y la reducción a fp16.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en japonés.
- Clonación de voz zero-shot mediante audio de referencia (`ref_audio`), según el ejemplo de uso de la model card.
- Generación de audio por línea de comandos y por API de Python a través de mlx-audio.
- Ejecución nativa en hardware Apple Silicon mediante el framework MLX.
- Soporte multilingüe: no disponible (orientación principal al japonés).
- Tool calling / function calling: no aplica a un modelo TTS.
- Capacidades de agente o razonamiento multi-paso: no aplica.

## Casos de uso

- Generación de audiolibros en japonés: el modelo convierte texto largo en voz sintética de forma local, adecuado para prototipado y producción en entornos Mac sin depender de servicios en la nube.
- Doblaje y localización de contenido: permite generar pistas de voz en japonés para vídeos, tutoriales o material formativo, con la posibilidad de clonar la voz del narrador original mediante `ref_audio`.
- Asistentes de voz para aplicaciones japonesas: integración en apps de escritorio o móviles (vía backend MLX en Mac) para leer notificaciones, respuestas o contenidos en voz alta.
- Accesibilidad: conversión de texto a voz para usuarios con discapacidad visual o dificultades lectoras, ejecutándose de forma local y privada.
- Prototipado rápido de productos TTS: al ser un modelo pequeño (~1,19 mil millones de parámetros) y ejecutable en Apple Silicon, sirve para validar experiencias de voz antes de invertir en infraestructura mayor.
- Investigación en clonación de voz: el soporte de audio de referencia permite experimentar con técnicas de voice cloning zero-shot en japonés dentro de un pipeline reproducible con mlx-audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al tratarse de un modelo de ~1,19 mil millones de parámetros en fp16, los pesos ocupan aproximadamente 2,4 GB; con overhead de inferencia se recomienda al menos 4-6 GB de memoria unificada.
- Hardware objetivo: chips Apple Silicon (serie M1, M2, M3, M4) con memoria unificada suficiente; el formato MLX no está pensado para GPUs NVIDIA.
- GPU consumer: no aplica en el sentido tradicional; cabe en cualquier Mac con 8 GB o más de memoria unificada, aunque conviene 16 GB para holgura.
- Opciones de despliegue: mlx-audio (línea de comandos y API Python). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF-fp16 (este) | ~1,19 B | no disponible | japonés | no disponible | safetensors (MLX) |
| Aratako/Irodori-TTS-v5-Small-MF (base) | ~1,19 B | no disponible | japonés | no disponible | safetensors |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Aratako/Irodori-TTS-v5-Small-MF antes de usarlo en producción.
- Orientación principal al japonés: el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Modelo de voz: riesgo de uso indebido para suplantación de identidad mediante clonación de voz; conviene aplicar controles de consentimiento y marcas de agua.
- Sesgos: no documentados; los modelos TTS pueden reproducir sesgos de género, edad o acento presentes en los datos de entrenamiento.
- Alucinación en audio: posible generación de prosodia incorrecta, artefactos o pronunciaciones erróneas en textos complejos o fuera de dominio.
- Conversión comunitaria: esta versión MLX la mantiene mlx-community, no el autor original; puede no estar sincronizada con futuras actualizaciones del modelo base.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, WER) que permitan evaluar su rendimiento frente a alternativas.
- Fecha de creación del repositorio: 2026-12-12, según los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Irodori-TTS-v5-Small-MF-fp16
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
