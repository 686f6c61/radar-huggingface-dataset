# istupakov/canary-1b-v2-onnx

## Resumen

Canary 1B v2 ONNX es la exportación al formato ONNX del modelo NVIDIA Canary 1B v2, realizada por el desarrollador independiente istupakov para su uso con la librería onnx-asr. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) basado en la arquitectura NeMo Conformer AED (Attention Encoder-Decoder) de NVIDIA, con aproximadamente 1.000 millones de parámetros. Su función principal es transcribir audio en 25 idiomas europeos y traducir voz entre el inglés y cada uno de los otros 24 idiomas.

La relevancia de esta exportación radica en que elimina la dependencia del framework NeMo de NVIDIA para la inferencia, permitiendo ejecutar el modelo mediante ONNX Runtime en CPU, CUDA, TensorRT, WebGPU o MLX. Esto facilita el despliegue en entornos donde instalar el stack completo de NeMo resulta problemático, así como su integración en aplicaciones web o de escritorio. El repositorio ocupa 5,0 GB e incluye tanto la variante FP32 como una versión pre-cuantizada a INT8.

El modelo cubre un espectro amplio de lenguas europeas (eslavas, germánicas, románicas, bálticas, urálicas y griego), lo que lo convierte en una opción interesante para pipelines de transcripción multilingüe en contextos europeos. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (encoder-decoder con atención) |
| Parametros totales | aproximadamente 1.000 millones (modelo base Canary 1B v2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | 25: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finlandés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español, sueco, ruso y ucraniano |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Canary 1B v2, un sistema ASR/AST construido sobre la arquitectura NeMo Conformer AED. El encoder es un Conformer (combinación de auto-atención y convoluciones) que procesa las características acústicas, y el decoder es un módulo autorregresivo basado en atención que genera tokens de texto. Esta exportación concreta no aporta información sobre el proceso de entrenamiento original; los detalles sobre datos, número de tokens y técnicas de ajuste (RLHF, DPO, etc.) corresponden a la model card de nvidia/canary-1b-v2, no incluida en la información proporcionada.

La innovación técnica de esta ficha es la conversión a ONNX, que permite ejecutar el modelo con ONNX Runtime en múltiples backends (CPU, CUDA, TensorRT, WebGPU, MLX). El autor documenta un proceso de conversión específico para checkpoints NeMo Canary y ofrece integración con detección de actividad de voz (VAD) mediante Silero VAD para segmentar grabaciones largas y obtener marcas temporales de inicio y fin de cada segmento. También se puede desactivar la puntuación y capitalización pasando `pnc=False` a `recognize()`.

## Capacidades

- Transcripción automática del habla (ASR) en 25 idiomas europeos.
- Traducción automática del habla (AST) del inglés a los otros 24 idiomas y viceversa, indicando el parámetro `target_language`.
- Puntuación y capitalización automáticas activadas por defecto, desactivables mediante `pnc=False`.
- Segmentación de grabaciones largas con marcas temporales mediante integración con Silero VAD (`with_vad`).
- Ejecución en CPU, CUDA, TensorRT, WebGPU y MLX según la variante de exportación y el backend de ONNX Runtime disponible.
- Cuantización INT8 para reducir requisitos de memoria y acelerar la inferencia.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR/AST.

## Casos de uso

- Transcripción multilingüe de reuniones y conferencias: el modelo puede procesar audio en cualquiera de los 25 idiomas soportados y, con VAD, segmentar intervenciones largas con marcas temporales para generar actas con hablantes cronometrados.
- Subtitulado y traducción de contenido audiovisual: usando `target_language` se puede transcribir audio en inglés y traducirlo simultáneamente a francés, alemán o español, lo que simplifica pipelines de localización.
- Atención al cliente por voz en Europa: al cubrir idiomas eslavos, germánicos, románicos y bálticos, permite desplegar un único modelo para transcribir llamadas en múltiples mercados sin mantener un modelo por idioma.
- Archivado y búsqueda de grabaciones: la combinación de ASR con VAD y marcas temporales facilita indexar audio histórico y hacer búsqueda por texto sobre el contenido hablado.
- Aplicaciones de escritorio o web sin GPU: la exportación ONNX con backend WebGPU o CPU permite ejecutar transcripción local en el navegador o en equipos sin acelerador dedicado.
- Investigación en lingüística computacional: la cobertura de 25 lenguas europeas con un único checkpoint facilita estudios comparativos de ASR entre familias lingüísticas.
- Integración en pipelines de datos: al ser ONNX, se puede incorporar en servicios de procesamiento por lotes con ONNX Runtime, evitando dependencias del stack NeMo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con aproximadamente 1.000 millones de parámetros, la variante FP32 requiere del orden de 4 GB solo para pesos, y la INT8 aproximadamente la mitad, sin contar activaciones ni buffers de audio.
- GPU recomendadas: no especificadas por el autor; al ejecutarse vía ONNX Runtime, es compatible con CUDA y TensorRT en GPUs NVIDIA (A100, H100, RTX 4090, etc.) y con WebGPU o MLX en otros entornos.
- GPU de consumo: por tamaño (1B de parámetros), es plausible en GPUs consumer con suficiente VRAM, aunque el autor no publica cifras concretas de consumo.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, WebGPU, MLX) a través de la librería `onnx-asr`; también es posible cargar los ficheros ONNX directamente con otros runners compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| istupakov/canary-1b-v2-onnx | ~1B | 25 europeos | ONNX (FP32/INT8) | CC-BY-4.0 | Exportación comunitaria; ASR + traducción EN<->24 |
| nvidia/canary-1b-v2 | ~1B | 25 europeos | NeMo (.nemo) | no disponible en esta ficha | Modelo original; requiere stack NeMo |
| Whisper large-v3 | ~1,55B | ~99 | PyTorch, GGUF, ONNX (comunitario) | MIT (según OpenAI) | Cobertura lingüística mucho mayor; no hace AST directa |

La comparación con Whisper large-v3 se ofrece como referencia de categoría; los datos de parámetros e idiomas de Whisper provienen de conocimiento general y no de la información proporcionada en esta búsqueda.

## Limitaciones y advertencias

- Solo cubre 25 idiomas europeos; no soporta lenguas asiáticas, africanas ni americanas fuera de las listadas.
- La traducción del habla está limitada a pares inglés <-> cada uno de los otros 24 idiomas; no se documenta traducción directa entre dos idiomas no ingleses.
- No se han publicado benchmarks en la información disponible, por lo que no se puede verificar la calidad relativa frente a otros modelos.
- Al ser una exportación comunitaria, la fidelidad respecto al checkpoint original de NVIDIA depende del proceso de conversión documentado por el autor; posibles diferencias numéricas no están cuantificadas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base nvidia/canary-1b-v2, cuya licencia no se detalla en esta ficha.
- Riesgo de alucinación en audio con ruido, música o habla solapada, habitual en modelos ASR; no se documentan mitigaciones específicas.
- La segmentación con VAD depende de Silero VAD, un componente adicional que debe cargarse por separado.
- El repositorio ocupa 5,0 GB, lo que puede ser relevante para despliegues con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/canary-1b-v2-onnx
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión de Canary a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
