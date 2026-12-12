# andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-6bit

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B es un modelo de voz y audio de tipo offline desarrollado por NVIDIA, orientado a transcripción en 40 idiomas, transcripción con atribución de hablante y marcas de tiempo por palabra, traducción de voz y comprensión de audio, con grabaciones de hasta una hora de duración. Este repositorio concreto no es la publicación oficial de NVIDIA, sino una cuantización comunitaria en formato MLX realizada por el usuario andrzejmontano para Apple Silicon, que convierte el checkpoint original en BF16 a una mezcla de precisión con los expertos enrutados del backbone de lenguaje cuantizados a 6 bits (group size 64) y el resto de componentes en BF16.

El modelo base emplea una arquitectura híbrida con backbone de lenguaje de tipo Mixture-of-Experts (30B totales, 4B activos según la nomenclatura A4B), mezcladores Mamba-2, un codificador de audio, un codificador de hablante y cabeceras CTC de alineación para diarización y marcas de tiempo. La conversión reduce el checkpoint de 67,5 GB a 31,1 GB, manteniendo intactos el camino de audio, el codificador de hablante y las cabeceras de alineación, por lo que el comportamiento de transcripción y diarización sigue al original con desviaciones menores atribuibles a la cuantización de los expertos.

Es relevante ahora porque permite ejecutar un modelo de ASR y diarización de gama alta en Macs con Apple Silicon (a partir de 48 GB de memoria unificada en esta variante de 6 bits), algo imposible con el checkpoint BF16 completo en hardware de consumo. La licencia OpenMDW 1.1 se hereda sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de lenguaje MoE con mezcladores Mamba-2, codificador de audio, codificador de hablante y cabeceras CTC de alineación (model_type: nemo_speechlm) |
| Parametros totales | 9.750.926.629 (según safetensors del repo cuantizado); el modelo original se denomina 30B-A4B |
| Parametros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible (audio de hasta una hora según la model card) |
| Tipos de cuantizacion | MLX affine 6 bits, group size 64, escala y sesgo por grupo; solo expertos enrutados cuantizados, resto en BF16 |
| Idiomas soportados | 40 idiomas: cs, nl, en, fr, de, hi, it, ko, pl, pt, ru, sk, es, bg, hr, da, et, fi, hu, ja, lv, lt, ro, sl, sv, th, tr, uk, ar, bn, zh, el, he, id, mt, mr, tl, ta, te, vi |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (MLX), con quant_recipe.json y sidecar nemotron35_middleware.safetensors |

## Arquitectura y entrenamiento

El modelo base es un sistema de voz y audio de tipo offline que combina un backbone de lenguaje Mixture-of-Experts (30B totales, 4B activos) con mezcladores Mamba-2, un codificador de audio, un codificador de hablante y cabeceras CTC de alineación para diarización y marcas de tiempo por palabra. La arquitectura se identifica como nemo_speechlm y procesa grabaciones de hasta una hora, cubriendo transcripción, atribución de hablante, traducción de voz y comprensión de audio. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Esta conversión concreta solo cuantiza las proyecciones de los expertos enrutados (gate_and_up_projs y down_projs) del backbone de lenguaje y del bloque MTP, que suponen aproximadamente 61 GB de los 67,5 GB del original BF16. Se mantienen en BF16 el codificador de audio, el codificador de hablante, los mezcladores Mamba-2, los expertos compartidos, los embeddings y la LM head, las cabeceras CTC y de diarización, y el conector. El error de dequantización se verificó contra los tensores fuente durante la conversión con mlx 0.32.0. El sidecar nemotron35_middleware.safetensors (400 MB) contiene la rama de diarización y marcas de tiempo CTC con metadatos de alineación calibrados.

## Capacidades

- Transcripción de voz a texto en 40 idiomas.
- Transcripción con atribución de hablante (diarización).
- Marcas de tiempo por palabra mediante cabecera CTC de alineación.
- Traducción de voz.
- Comprensión de audio.
- Procesamiento de grabaciones de hasta una hora de duración.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: 40 idiomas listados en la model card.
- Modo thinking, visión o audio generativo: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa grabaciones de hasta una hora y genera transcripción con atribución de hablante y marcas de tiempo por palabra, lo que permite construir actas con turnos de intervención identificados en una sola pasada.
- Subtitulado y sincronización de vídeo: las marcas de tiempo por palabra de la cabecera CTC facilitan la generación de subtítulos alineados temporalmente para contenido en cualquiera de los 40 idiomas soportados.
- Atención al cliente y análisis de llamadas: la diarización permite separar agente y cliente en grabaciones de contact center, habilitando análisis de calidad y extracción de métricas por turno.
- Traducción de voz para contenido multimedia: la capacidad de traducción de voz permite generar versiones en otros idiomas de entrevistas, pódcast o clases grabadas.
- Investigación cualitativa y etnografía: transcripción por lotes de entrevistas largas en múltiples idiomas con marcas de tiempo, útil para codificación y análisis posterior en herramientas de investigación.
- Accesibilidad: generación de transcripciones y subtítulos en tiempo diferido para vídeos y audio formativo, con soporte de idiomas como es, fr, de, it, pt, ja o zh.
- Procesamiento local en Mac: al ser un checkpoint MLX, permite flujos de transcripción en local sin enviar audio sensible a servicios en la nube, en equipos Apple Silicon con 48 GB o más de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta conversión MLX 6-bit. La model card indica que los números de benchmark del modelo original se midieron sobre pesos BF16 y remite a la model card original para los resultados completos.

## Requisitos de hardware

- VRAM/unified memory: aproximadamente el tamaño del checkpoint más margen para la longitud del audio; esta variante de 6 bits ocupa 31,1 GB y sugiere un mínimo de 48 GB de memoria unificada.
- Variantes de la familia: 4 bits (23,4 GB, mínimo 32 GB), 6 bits (esta, 31,1 GB, mínimo 48 GB) y 8 bits (38,8 GB, mínimo 64 GB).
- GPU recomendadas: Apple Silicon exclusivamente; el checkpoint MLX no se ejecuta en CUDA.
- ¿Cabe en GPU de consumo? Solo en equipos Apple Silicon con memoria unificada suficiente (48 GB o más para la variante de 6 bits); no es compatible con GPUs NVIDIA de consumo.
- Opciones de despliegue: stacks de inferencia basados en MLX que implementen la arquitectura nemo_speechlm y entiendan la receta de cuantización (quant_recipe.json). No es compatible directamente con vLLM, SGLang-Omni ni Transformers, que esperan el checkpoint BF16.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Nemotron-3.5-Transcribe-30B-A4B MLX 6-bit (este repo) | 30B totales, 4B activos (9,75B en safetensors cuantizado) | Hasta 1 hora de audio | 40 | OpenMDW 1.1 | MLX safetensors, Apple Silicon |
| Nemotron-3.5-Transcribe-30B-A4B MLX 4-bit | 30B totales, 4B activos | Hasta 1 hora de audio | 40 | OpenMDW 1.1 | MLX safetensors, Apple Silicon, mínimo 32 GB |
| Nemotron-3.5-Transcribe-30B-A4B MLX 8-bit | 30B totales, 4B activos | Hasta 1 hora de audio | 40 | OpenMDW 1.1 | MLX safetensors, Apple Silicon, mínimo 64 GB |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (original BF16) | 30B totales, 4B activos | Hasta 1 hora de audio | 40 | OpenMDW 1.1 | safetensors BF16, vLLM / SGLang-Omni / Transformers |

No se dispone en la información proporcionada de comparativas con modelos de ASR de otros fabricantes (por ejemplo, Whisper u otros) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Esta es una cuantización comunitaria, no una publicación oficial de NVIDIA; los pesos son una conversión de precisión mixta del checkpoint original.
- Solo se cuantizan los expertos enrutados del backbone de lenguaje; se esperan desviaciones pequeñas respecto a BF16 atribuibles a esa cuantización en las tareas que dependen del backbone.
- Los números de benchmark del modelo original se midieron en BF16, no en esta variante de 6 bits.
- El checkpoint MLX no es compatible con vLLM, SGLang-Omni ni Transformers; solo funciona en stacks MLX que implementen nemo_speechlm.
- Requiere Apple Silicon; no se ejecuta en CUDA.
- El sidecar nemotron35_middleware.safetensors es necesario para diarización y marcas de tiempo; eliminarlo desactiva esas tareas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación en transcripción: no cuantificado en la información proporcionada.
- Restricciones de licencia: uso sujeto a OpenMDW 1.1; la cuantización no añade restricciones adicionales, pero conviene revisar los términos de la licencia para uso comercial.
- Los avisos de terceros se conservan en THIRD_PARTY_NOTICES.md y licenses/.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-6bit
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Variante 4-bit: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-4bit
- Variante 8-bit: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-8bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
