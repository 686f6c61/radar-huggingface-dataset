# mlx-community/Irodori-TTS-v5-Small-fp16

## Resumen

Irodori-TTS-v5-Small-fp16 es la conversión al formato MLX del modelo de síntesis de voz Irodori-TTS-v5-Small, desarrollado originalmente por Aratako y adaptado por la comunidad mlx-community para su ejecución eficiente en hardware Apple Silicon. Se trata de un modelo de text-to-speech (TTS) especializado en japonés que emplea una arquitectura de audio con pesos en safetensors y un total de 1.187.037.745 parámetros (aproximadamente 1,19 mil millones).

El modelo resuelve el problema de la generación de voz sintética de alta calidad en japonés, incluyendo la posibilidad de clonación de voz mediante audio de referencia (`ref_audio`), tal como se muestra en los ejemplos de uso de la model card. Su relevancia actual radica en que permite ejecutar TTS local en Macs con chip Apple Silicon gracias al backend MLX, sin depender de servicios en la nube.

La ficha se basa exclusivamente en la información disponible en Hugging Face y la model card; los datos no publicados se indican explícitamente como "no disponible". El repo ocupa 2,8 GB y fue creado el 12 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech; pesos en safetensors) |
| Parámetros totales | 1.187.037.745 (~1,19 mil millones) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (variante publicada); no se detallan otras |
| Idiomas soportados | japonés (tag `japanese`); no se confirman otros |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |
| Librería | mlx-audio (versión 0.6.5 usada para la conversión) |
| Modelo base | Aratako/Irodori-TTS-v5-Small |
| Tamaño del repo | 2,8 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (si es un transformer, un modelo híbrido o una arquitectura específica de TTS como difusión o autoregresiva). Lo que sí se conoce es que se trata de un modelo de síntesis de voz con capacidad de condicionamiento por audio de referencia (`ref_audio`), lo que sugiere funcionalidad de clonación o adaptación de voz a partir de una muestra. Los pesos se distribuyen en formato safetensors en una variante fp16 optimizada para MLX.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones. La conversión a MLX fue realizada con mlx-audio 0.6.5, lo que implica una adaptación de los pesos originales para aprovechar las primitivas de cómputo de Apple Silicon (Metal). No se documentan innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Generación de voz (text-to-speech) a partir de texto en japonés.
- Clonación o condicionamiento de voz mediante audio de referencia (`ref_audio`), según los ejemplos de la model card.
- Ejecución local en hardware Apple Silicon mediante el backend MLX.
- Interfaz de línea de comandos y API Python a través de mlx-audio.
- Soporte de idioma japonés confirmado por el tag `japanese`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Generación de narración en japonés para audiolibros y contenido editorial: el modelo produce voz sintética a partir de texto, adecuado para convertir grandes volúmenes de texto japonés en audio de forma local.
- Clonación de voz para doblaje y localización: usando `ref_audio` se puede condicionar la salida a una voz concreta, útil para mantener consistencia de voz en series o campañas.
- Asistentes de voz embebidos en aplicaciones macOS/iOS: al ejecutarse con MLX en Apple Silicon, permite integrar TTS en apps nativas sin llamadas a la nube.
- Prototipado rápido de interfaces conversacionales: la CLI de mlx-audio permite generar muestras de audio en segundos para validar flujos de producto.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de asistencia en japonés, ejecutándose en local por privacidad.
- Investigación en TTS y clonación de voz: al ser un modelo pequeño (~1,19 mil millones de parámetros) y en fp16, es viable para experimentación y fine-tuning en entornos con recursos limitados.
- Generación de contenido para podcasts y vídeos en japonés: producción de pistas de voz sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: con ~1,19 mil millones de parámetros en fp16, los pesos ocupan aproximadamente 2,4 GB; se recomienda al menos 4-6 GB de memoria unificada libre para inferencia con overhead.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) por el uso del backend MLX; no está pensado para GPU NVIDIA de forma nativa.
- Cabe en equipos consumer Apple: sí, en Macs con 8 GB o más de memoria unificada, aunque 16 GB ofrece mayor margen.
- Opciones de despliegue: mlx-audio (CLI y API Python); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato/Backend |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-fp16 (este) | ~1,19 mil M | no disponible | japonés | no disponible | safetensors MLX |
| Aratako/Irodori-TTS-v5-Small (base) | no disponible | no disponible | japonés | no disponible | safetensors (original) |
| Alternativas TTS de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas (por ejemplo, otros modelos TTS en japonés o en MLX) sin inventar datos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base (Aratako/Irodori-TTS-v5-Small) antes de producción.
- Idioma limitado: solo se confirma japonés; el rendimiento en otros idiomas es desconocido.
- Riesgo de alucinación o artefactos de audio: no documentado, pero habitual en modelos TTS; requiere validación de calidad en producción.
- Clonación de voz: el uso de `ref_audio` plantea riesgos éticos y legales (suplantación, consentimiento); debe regularse su uso.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, WER) en la información disponible.
- Dependencia de Apple Silicon: al ser una conversión MLX, no es portable a GPU NVIDIA sin reconversión.
- Modelo de la comunidad: la conversión la realiza mlx-community, no el autor original; posibles diferencias respecto al modelo base.
- Sin datos de sesgos: no se documentan sesgos conocidos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mlx-community/Irodori-TTS-v5-Small-fp16
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
