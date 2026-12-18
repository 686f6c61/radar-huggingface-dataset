# llm-jp/llm-jp-moshi-v1.1-base

## Resumen

LLM-jp-Moshi-v1.1-base es un modelo de diálogo de voz full-duplex en japonés desarrollado por LLM-jp. Se construye a partir del punto de control de preentrenamiento J-CHAT de LLM-jp-Moshi-v1 y del modelo base Kyutai Moshi (moshiko-pytorch-bf16), al que se añaden dos épocas de entrenamiento adicional con un corpus sintético de diálogo en japonés (15 temas, 93.679 diálogos de entrenamiento) mezclado con datos de diálogo real de LLM-jp-Zoom1.

El modelo combina un LM de texto con el tokenizador de audio Mimi de Kyutai, lo que permite conversación de voz en tiempo real con turnos solapados (full-duplex). Cuenta con 7.687.729.152 parámetros en formato BF16 y está publicado bajo licencia Apache 2.0. Es relevante porque cubre el hueco de modelos de voz full-duplex en japonés con pesos abiertos y una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moshi (LM de texto + tokenizador de audio Mimi; diálogo full-duplex) |
| Parametros totales | 7.687.729.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en BF16 y FP32; cuantización no documentada) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 por defecto, ~15,38 GB; tag `fp32` ~30,75 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moshi de Kyutai: un modelo de lenguaje que opera sobre tokens de texto y tokens de audio generados por el tokenizador neuronal Mimi, habilitando diálogo de voz full-duplex (el modelo escucha y habla simultáneamente). El tokenizador de texto es un SentencePiece de 32k derivado de rinna/japanese-gpt2-medium (`tokenizer_spm_32k_3.model`), y el tokenizador de audio es el Mimi de kyutai/moshiko-pytorch-bf16 (`tokenizer-e351c8d8-checkpoint125.safetensors`).

El entrenamiento parte del mismo checkpoint de preentrenamiento J-CHAT que LLM-jp-Moshi-v1. Sobre él se realizan dos épocas adicionales mezclando un corpus sintético de diálogo en japonés construido por LLM-jp (15 temas, 93.679 diálogos de entrenamiento) con datos de diálogo real de LLM-jp-Zoom1 (solo el split de entrenamiento; el split de test se reserva para evaluación). La segunda época reduce la tasa de aprendizaje a la mitad. La síntesis de voz se generó con FireRedTTS-2 afinado con LLM-jp-Zoom1, y las voces de referencia del hablante de sistema se extrajeron parcialmente de LLM-jp-Zoom1. Las transcripciones y marcas temporales por turno se obtuvieron mediante ASR y alineamiento CTC (`turnaligned_v1`).

## Capacidades

- Diálogo de voz full-duplex en japonés con turnos solapados.
- Generación de texto y de tokens de audio de forma conjunta mediante el tokenizador Mimi.
- Conversación multi-turno en tiempo real a través de `moshi.server` y la interfaz web oficial.
- Entrada y salida de audio (voz a voz) además de texto.
- Capacidades multilingües: limitadas al japonés según la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistentes de voz en japonés en tiempo real: el modelo puede mantener conversaciones full-duplex con solapamiento de turnos, adecuado para interfaces de voz interactivas en atención al cliente o kioscos.
- Atención al cliente automatizada en japonés: gestiona diálogos multi-turno con entrada y salida de voz, útil para centralitas y sistemas de soporte telefónico.
- Prácticas de conversación para aprendizaje de idiomas: el modelo actúa como interlocutor en japonés con respuestas de voz naturales, aprovechando el corpus sintético de 15 temas.
- Prototipado de agentes de voz: integrable mediante `moshi.server` para experimentar con pipelines de voz antes de pasar a producción.
- Investigación en diálogo full-duplex: base abierta para estudiar solapamiento de turnos, latencia y calidad de respuesta en japonés.
- Evaluación comparativa de modelos de voz: al compartir tokenizadores con LLM-jp-Moshi-v1, permite comparar el efecto del entrenamiento adicional sobre el mismo backbone.
- Sistemas de accesibilidad: interfaces de voz para usuarios con dificultades de lectura o movilidad, con licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en BF16 ocupa ~15,38 GB en pesos; se necesita margen adicional para el tokenizador Mimi y el estado de inferencia (no se documenta una cifra exacta).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, GPUs con al menos 24 GB de VRAM son el mínimo razonable para BF16.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (p. ej. RTX 4090) en BF16; no se documenta cuantización para GPUs menores.
- Opciones de despliegue: `moshi.server` (paquete `moshi<=0.2.2`), Python 3.10+ y Linux con GPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM-jp-Moshi-v1.1-base | 7.687.729.152 | no disponible | japonés | Apache 2.0 | Hugging Face (llm-jp) |
| LLM-jp-Moshi-v1 | no disponible | no disponible | japonés | no disponible | Hugging Face (llm-jp) |
| kyutai/moshiko-pytorch-bf16 | no disponible | no disponible | multilingüe (no especificado) | no disponible | Hugging Face (kyutai) |

La comparativa se limita a los modelos citados en la información disponible; no hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Modelo en fase de prototipo: la model card advierte de respuestas poco naturales.
- Riesgo de alucinación y de generar información incorrecta.
- Sesgos y contenido inapropiado derivados de los datos de entrenamiento.
- No se garantiza la calidad en diálogos largos ni en condiciones acústicas diversas.
- Idioma limitado al japonés; no se documenta soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la model card desaconseja usos maliciosos como suplantación de identidad o fraude.
- Requiere Linux con GPU y Python 3.10+; no se documentan alternativas de despliegue en CPU.
- El split de test de LLM-jp-Zoom1 se reserva para evaluación, pero no se publican resultados.

## Enlaces

- Hugging Face: https://huggingface.co/llm-jp/llm-jp-moshi-v1.1-base
- Modelo base: https://huggingface.co/kyutai/moshiko-pytorch-bf16
- LLM-jp-Moshi-v1: https://huggingface.co/llm-jp/llm-jp-moshi-v1
- Implementación Moshi de Kyutai: https://github.com/kyutai-labs/moshi/tree/main/moshi
- Dataset J-CHAT: https://huggingface.co/datasets/sarulab-speech/J-CHAT
- Dataset LLM-jp-Zoom1: https://huggingface.co/datasets/llm-jp/LLM-jp-Zoom1
