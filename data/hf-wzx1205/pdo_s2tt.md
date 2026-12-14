# hf-wzx1205/PDO_S2TT

## Resumen

PDO_S2TT (Persistent Delivery Optimization for Streaming Speech-to-Text Translation) es un modelo de traducción simultánea de voz a texto con capacidad de revisión, desarrollado por el autor hf-wzx1205 como artefacto oficial de una submission a ICASSP 2027. Resuelve un problema específico de la traducción en streaming: en lugar de emitir una traducción monolítica e irreversible, el modelo recibe un prefijo creciente de audio en inglés junto con la traducción ya mostrada al usuario y decide en cada paso si esperar, añadir texto o revisar por completo el borrador visible en el idioma destino.

El modelo parte de Qwen/Qwen3-ASR-1.7B (1.700 millones de parámetros) y se adapta mediante LoRA e historial condicionado para soportar cinco direcciones de traducción desde inglés: a chino, alemán, español, japonés y francés. Su relevancia actual reside en que aborda la latencia y la inestabilidad de la traducción simultánea en producción, permitiendo correcciones retroactivas del texto ya emitido, algo poco habitual en sistemas de traducción en cascada o en modelos de traducción directa sin revisión.

Se distribuyen dos checkpoints: uno de solo inferencia con los pesos LoRA e historial condicionado, y otro de inicialización SFT para reproducir la etapa de aprendizaje por refuerzo. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0, igual que el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-ASR-1.7B) con LoRA e historial condicionado para política de streaming |
| Parámetros totales | 1.700 millones (modelo base); los pesos LoRA añadidos no se detallan |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | entrada en inglés; salida en chino, alemán, español, japonés y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-ASR-1.7B, un transformer de 1.700 millones de parámetros orientado a reconocimiento de voz. Sobre esa base se aplica una adaptación LoRA junto con un mecanismo de condicionamiento por historial que permite al modelo observar el prefijo de audio acumulado y el borrador de traducción previamente emitido. La política de decodificación es de tipo "persistent delivery": en cada paso el modelo puede esperar, añadir tokens o revisar la totalidad del texto visible, lo que introduce una dimensión de decisión secuencial sobre la salida.

El entrenamiento consta de una etapa supervisada (SFT, cuyo checkpoint de inicialización se publica como `pdo_s2tt_sft.pt`) seguida de una etapa de aprendizaje por refuerzo con receta `G=4`, entrenada sobre objetivos FLEURS congelados. El repositorio público incluye la etapa completa de RL multilingüe, los objetivos de entrenamiento y un smoke test para cuatro GPUs. Las etapas supervisadas previas y el estado del optimizador no se distribuyen. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de FLEURS.

## Capacidades

- Traducción simultánea de voz a texto en streaming desde inglés hacia chino, alemán, español, japonés y francés.
- Revisión retroactiva del borrador de traducción ya emitido (append, wait o revise por paso).
- Condicionamiento por historial: la salida depende del prefijo de audio y de la traducción previamente mostrada.
- Procesamiento de audio en streaming con cobertura del 100% de la salida final en las cinco direcciones publicadas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de salida en la información disponible.
- Capacidades multilingües limitadas a las cinco direcciones inglés→X publicadas; el rendimiento fuera de ellas no está establecido.

## Casos de uso

- Subtitulado en directo de conferencias y webinars: el modelo consume el audio en inglés conforme llega y emite subtítulos en el idioma destino con posibilidad de corregir frases ya mostradas, lo que reduce el impacto de errores tempranos en la lectura del asistente.
- Interpretación simultánea en reuniones multilingües: integrado en una pipeline de captura de audio, permite generar texto traducido en tiempo real hacia español, francés, alemán, japonés o chino, con revisión de borradores para mantener coherencia terminológica.
- Accesibilidad para contenido audiovisual en inglés: generación de subtítulos traducidos en streaming para plataformas de vídeo, aprovechando la cobertura del 100% de la salida final y la política de revisión para mejorar la legibilidad.
- Investigación en traducción simultánea: el checkpoint SFT y la receta de RL permiten reproducir y extender experimentos sobre políticas de entrega persistente con revisión, comparando con enfoques de traducción por bloques.
- Evaluación de sistemas de traducción en streaming: el código de evaluación y los resultados FLEURS publicados sirven como referencia para medir latencia (LAAL-CU), fidelidad (BLEU, COMET, chrF++) y tasa de refresco (FRD) en nuevas propuestas.
- Prototipos de asistentes de voz en inglés con salida multilingüe: el modelo puede alimentar un pipeline de ASR más traducción en una sola etapa, simplificando la arquitectura frente a sistemas en cascada, siempre que se respeten las cinco direcciones soportadas.

## Benchmarks y rendimiento

Resultados publicados en FLEURS TEST (medidos en una RTX 4090):

| Dirección | BLEU | COMET | chrF++ | FTL | FRD | LAAL-CU media / P90 | RTF |
|---|---:|---:|---:|---:|---:|---:|---:|
| En→Zh | 38,16 | 86,31 | 26,92 | 2,00 | 2,33 | 3,53 / 6,61 | 0,39 |
| En→De | 29,57 | 84,22 | 57,03 | 2,00 | 2,42 | 3,08 / 5,65 | 0,57 |
| En→Es | 23,35 | 83,57 | 50,88 | 2,00 | 2,44 | 2,51 / 4,44 | 0,57 |
| En→Ja | 28,66 | 88,50 | 26,47 | 2,00 | 2,47 | 3,67 / 6,23 | 0,57 |
| En→Fr | 38,16 | 84,26 | 62,06 | 2,00 | 2,44 | 2,46 / 4,93 | 0,59 |
| Macro | 31,58 | 85,37 | 44,67 | 2,00 | 2,42 | 3,05 / 5,66 | 0,54 |

No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.700 millones de parámetros en FP16 se sitúa en torno a 3,4 GB solo para pesos, más overhead de activaciones y audio.
- GPU recomendadas: los resultados publicados se midieron en una RTX 4090; el smoke test del repositorio está diseñado para cuatro GPUs.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y GPUs con 8-16 GB de VRAM, aunque no se detallan requisitos mínimos.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (.pt) y requiere el código de inferencia del repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF medido entre 0,39 (En→Zh) y 0,59 (En→Fr), con media macro de 0,54 en una RTX 4090.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3-ASR-1.7B es un ASR de 1.700 millones de parámetros con licencia Apache 2.0, pero no se han publicado comparativas de PDO_S2TT frente a sistemas de traducción simultánea como SeamlessStreaming o variantes de Whisper más traducción en cascada en la documentación disponible.

## Limitaciones y advertencias

- Solo se han validado las cinco direcciones inglés→X publicadas; el rendimiento en otras direcciones o en entrada no inglesa no está establecido.
- El modelo está pensado para investigación y reproducibilidad; su uso en producción requiere validación adicional.
- No se documentan sesgos conocidos, pero al derivar de un ASR y entrenarse sobre FLEURS, puede heredar sesgos de dominio y de acento del corpus.
- Riesgo de alucinación y de revisiones erróneas del borrador visible, especialmente en audio ruidoso o con solapamientos.
- Los checkpoints distribuidos son de solo inferencia y de inicialización SFT; no incluyen las etapas supervisadas previas ni el estado del optimizador, lo que limita la reproducción completa del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero los datos FLEURS y sus referencias quedan sujetos a sus licencias originales.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que dificulta planificar despliegues con requisitos estrictos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/hf-wzx1205/PDO_S2TT
- Repositorio de código (inferencia, evaluación y entrenamiento PDO): https://github.com/ggiggit/PDO_S2TT
- Instrucciones de reproducción del entrenamiento PDO: https://github.com/ggiggit/PDO_S2TT#reproduce-pdo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
