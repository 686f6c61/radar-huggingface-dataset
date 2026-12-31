# JUNGU/hejo-cohere-transcribe-2.0-nano-ko-onnx

## Resumen
Se trata de una adaptación al coreano del modelo de reconocimiento automático de voz Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere Labs y ajustado por el usuario JUNGU. El modelo resuelve la transcripción de audio en coreano sobre CPU, mediante pesos cuantizados y convertidos a formato ONNX. Su relevancia inmediata se debe a que permite inferencia local sin GPU en un tamaño de repositorio de 0,3 GB.

La ficha técnica de Hugging Face indica únicamente el pipeline (automatic-speech-recognition), el idioma (ko) y la licencia Apache-2.0, sin detallar parámetros, contexto ni arquitectura. El autor elimina la funcionalidad de alineación temporal del modelo original, por lo que se diferencia de la versión oficial de Cohere.

El proyecto forma parte del repositorio hejo, y se integra mediante la clase `NanoEngine` de `nano_win` con NumPy y ONNX Runtime.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo convertido a ONNX; encoder y decoder separados) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se indica cuantización para ejecución en CPU, sin detallar el esquema) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `vocab.json`) |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura del modelo base. Como se indica en la model card, el ajuste adapta el decodificador coreano y el procesamiento de entrada mono, y convierte los pesos a ONNX tras su cuantización para ejecución en CPU. No se publican datos sobre número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas adicionales.

La adaptación elimina la funcionalidad de alineación temporal del original; el resultado no proporciona marcas de tiempo por palabra. Dicha modificación se aplica sobre la revisión `bb5db01cc62986c11ea68c7e141ca95a262cc35b` del modelo `CohereLabs/cohere-transcribe-2.0-nano`.

## Capacidades
- Reconocimiento automático de voz en coreano.
- Transcripción local de audio en CPU mediante ONNX Runtime.
- Procesamiento de audio de entrada en 16 kHz, mono, float32.
- Generación de texto a partir de audio; no se especifica soporte de tool calling, function calling ni agentes.
- No ofrece alineación temporal ni marcas de tiempo a nivel de palabra.
- Capacidades multilingües: no disponibles, el modelo está orientado exclusivamente al coreano.

## Casos de uso
- Transcripción de audio local en equipos sin GPU: el modelo puede ejecutarse en CPU con ONNX Runtime, adecuado para portátiles o entornos de bajo consumo donde no se dispone de acelerador.
- Subtitulado y toma de notas en coreano: se emplea `NanoEngine.transcribe(audio)` para convertir grabaciones de 16 kHz mono a texto.
- Automatización de actas en herramientas de voz: integración con `voice/win` del proyecto hejo para transcribir entradas de audio en aplicaciones de escritorio Windows.
- Procesamiento por lotes de grabaciones cortas: el tamaño del repositorio (0,3 GB) facilita su distribución y despliegue en pipelines de transcripción.
- Sistemas de dictado en coreano: el modelo recibe audio en formato float32 y devuelve texto, apto para dictado offline.
- Evaluación y prototipado en investigación: al estar en ONNX y sin requisitos de GPU, permite validar modelos de ASR en entornos restringidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo está preparado para inferencia en CPU.
- GPU recomendadas: no disponible; no requiere GPU según la model card.
- Compatibilidad con GPU de consumo: no aplica necesariamente, ya que el despliegue indicado es en CPU.
- Opciones de despliegue: ONNX Runtime con Python, a través de la clase `NanoEngine` del módulo `nano_win` en el proyecto hejo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JUNGU/hejo-cohere-transcribe-2.0-nano-ko-onnx | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (ONNX) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos ASR coreanos alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos en la información suministrada para comparar parámetros, contexto ni rendimiento frente a alternativas concretas.

## Limitaciones y advertencias
- El modelo está orientado exclusivamente al coreano; no se documenta soporte en otros idiomas.
- No proporciona alineación temporal ni marcas de tiempo por palabra.
- En grabaciones largas se recomienda dividir el audio en fragmentos.
- Con ruido intenso o múltiples hablantes, pueden producirse omisiones o repeticiones de palabras.
- Los nombres propios y las cifras deben verificarse contra el audio original.
- Riesgo de alucinación en transcripciones con condiciones de audio adversas.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe conservar los avisos de licencia correspondientes.
- El modelo no debe confundirse con la versión oficial de Cohere Labs; se trata de una adaptación modificada.
- Es un modelo recién publicado (descargas y likes en cero en la información disponible), por lo que su calidad en producción no está validada por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/JUNGU/hejo-cohere-transcribe-2.0-nano-ko-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio hejo: https://github.com/jkf87/hejo
- Revisión del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/bb5db01cc62986c11ea68c7e141ca95a262cc35b
