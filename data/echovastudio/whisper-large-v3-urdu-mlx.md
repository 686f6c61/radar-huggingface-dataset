# echovastudio/whisper-large-v3-urdu-mlx

## Resumen

Whisper Large v3 Urdu (MLX) es una conversión al formato MLX del modelo `kingabzpro/whisper-large-v3-urdu`, un ajuste fino sobre `openai/whisper-large-v3` especializado en reconocimiento automático de voz en urdu. Lo publica EchovaStudio para su uso en el runtime MLX de Apple Silicon dentro de sus productos de captura de voz, transcripción y doblaje. El modelo original fue entrenado sobre el split en urdu de Common Voice 17.0.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un reentrenamiento, sino de una conversión de pesos de PyTorch a MLX safetensors en float16, sin cuantización ni cambios en la arquitectura o el tokenizador. Su interés práctico reside en que elimina la dependencia de PyTorch en el stack de EchovaStudio y permite ejecutar el ASR en urdu sobre el framework MLX de Apple.

El modelo cuenta con aproximadamente 1.541 millones de parámetros (1,54 mil millones), un peso de 2,9 GB en `model.safetensors` y un repositorio de 3,1 GB. La licencia es Apache-2.0, heredada del modelo base. El modelo es monolingüe en urdu y no debe emplearse como alternativa multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), sin modificaciones respecto al original |
| Parametros totales | 1.541.570.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; el autor no la explicita) |
| Tipos de cuantizacion | float16 (fp16); no se han publicado variantes cuantizadas |
| Idiomas soportados | urdu (`ur`) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors`), 1258 tensores, 2,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Large v3 de OpenAI: un transformer encoder-decoder con atención estándar, entrenado originalmente para transcripción y traducción de voz multilingüe. El ajuste fino en urdu se realizó sobre Common Voice 17.0 (split `ur`) y se documenta en el modelo base `kingabzpro/whisper-large-v3-urdu`. No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste.

La contribución de esta versión es puramente de formato: la conversión se realizó con `mlx-audio` 0.4.5 mediante la función `Model.sanitize` de Whisper (remapeo de claves de Hugging Face y transposición de Conv1d), usando `mlx` 0.31.2. Los pesos se convirtieron, no se cuantizaron ni se reentrenaron. La arquitectura y el tokenizador son idénticos al checkpoint de origen. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz (ASR) en urdu con salida en escritura urdu.
- Transcripción de audio a texto en formato monolingüe; no traduce ni soporta otros idiomas.
- Ejecución sin PyTorch sobre el runtime MLX en Apple Silicon.
- Integración con `mlx-audio` para carga de audio a 16 kHz y generación de transcripciones.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Transcripción de voz en urdu en aplicaciones de captura de voz: el modelo convierte audio a texto en escritura urdu, adecuado para dictado y notas de voz en entornos Apple Silicon.
- Subtitulado y doblaje en urdu: EchovaStudio lo emplea como variante MLX del artefacto ASR para generar transcripciones que alimentan pipelines de doblaje.
- Procesamiento local en macOS: al ejecutarse sobre MLX sin PyTorch, permite desplegar ASR en urdu en equipos Apple sin dependencias de CUDA ni de PyTorch.
- Archivado y búsqueda de audio en urdu: transcripción de grabaciones para indexación y búsqueda textual posterior.
- Atención al cliente en urdu: transcripción de llamadas o mensajes de voz para su análisis y enrutamiento, siempre que el resto del pipeline gestione el texto en urdu.
- Investigación lingüística en urdu: generación de transcripciones para corpus y estudios fonéticos, con la cautela de que el WER publicado es de 26,019 en Common Voice 17.
- Integración en apps de accesibilidad: conversión de voz a texto en urdu para usuarios con dificultades auditivas en dispositivos Apple.

## Benchmarks y rendimiento

Los datos provienen de la model card del modelo de origen y no se han vuelto a medir tras la conversión. Corresponden a Common Voice 17.0 urdu (split de test) según el `model-index` del modelo base:

| Metrica | Valor |
|---|---:|
| WER | 26,019 |
| CER | 9,426 |
| BLEU | 59,446 |
| ChrF | 82,902 |

El modelo de origen también recoge la evaluación de su entrenador: loss 0,0204, WER 21,4712, CER 7,1975. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: varios GB en inferencia; el autor advierte que Large v3 consume mucha memoria. Los pesos en fp16 ocupan 2,9 GB, por lo que se recomienda al menos 6-8 GB de memoria unificada disponible.
- GPU recomendadas: no aplica GPU dedicada; el modelo está pensado para Apple Silicon con MLX (series M1, M2, M3, M4).
- Compatibilidad con GPU de consumo: no se documenta soporte para RTX 4090, A100 o H100 en este formato; el runtime es MLX sobre Apple Silicon.
- Opciones de despliegue: `mlx-audio` (y `mlx`) en Apple Silicon; el runtime PyTorch de EchovaStudio usa la conversión CT2 `faster-whisper-large-v3-urdu`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| echovastudio/whisper-large-v3-urdu-mlx | 1.541.570.560 | no disponible | urdu | Apache-2.0 | MLX safetensors (fp16) |
| kingabzpro/whisper-large-v3-urdu (modelo base) | no disponible en la informacion | no disponible | urdu | Apache-2.0 | PyTorch (formato original) |
| openai/whisper-large-v3 (modelo original) | no disponible en la informacion | no disponible | multilingue | Apache-2.0 | PyTorch / safetensors |

La comparación se limita a los tres modelos citados en la información disponible; no se dispone de datos de rendimiento comparables entre ellos más allá de los benchmarks del modelo de origen.

## Limitaciones y advertencias

- Modelo monolingüe en urdu; no es una alternativa multilingüe ni un fallback para otros idiomas.
- La salida es en escritura urdu; el urdu romanizado (en letras latinas) requiere una ruta de decodificación separada con prompt en escritura latina, según indica el autor.
- Large v3 consume mucha memoria; el autor advierte de que se necesitan varios GB de memoria unificada en inferencia.
- La conversión se verificó cargando el modelo y transcribiendo una muestra, pero no se reevaluó sobre el conjunto completo de test de Common Voice, por lo que los benchmarks no reflejan el rendimiento tras la conversión.
- Riesgo de alucinación y errores de transcripción inherentes al ASR, agravado por un WER de 26,019 en el conjunto de referencia.
- Licencia Apache-2.0, que permite uso comercial con las condiciones de la licencia; se hereda del modelo base.
- No se documentan sesgos específicos más allá de los del modelo de origen.
- El modelo solo es utilizable en el ecosistema MLX/Apple Silicon; no se ofrece soporte para CUDA ni para otros runtimes en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/echovastudio/whisper-large-v3-urdu-mlx
- Modelo base: https://huggingface.co/kingabzpro/whisper-large-v3-urdu
- Modelo original: https://huggingface.co/openai/whisper-large-v3
- Dataset: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
