# FINAL-Bench/Darwin-TTS-1.7B-Cross

## Resumen

Darwin-TTS-1.7B-Cross es un modelo de síntesis de voz (text-to-speech) desarrollado por FINAL-Bench que aplica una transferencia cross-modal de pesos entre un modelo de lenguaje y un modelo TTS. Partiendo de Qwen3-TTS-12Hz-1.7B-Base y de Qwen3-1.7B, el equipo mezcla un 3 % de los pesos FFN del LLM en el módulo *talker* del TTS, consiguiendo un efecto de expresividad emocional sin entrenamiento adicional, sin datos y sin horas de GPU. Es la primera aplicación conocida de esta técnica de mezcla de pesos (FFN blending) entre un LLM y un sistema TTS.

La operación es posible porque el *talker* de Qwen3-TTS comparte arquitectura idéntica con Qwen3-1.7B: hidden size 2048, intermediate size 6144, 28 capas, 16 cabezas de atención y 8 cabezas KV. Esa coincidencia 1:1 permite un *lerp* directo sobre los 84 tensores FFN (gate_proj, up_proj y down_proj en cada una de las 28 capas) sin SVD, sin truncado y sin mapeo de capas. El resto del pipeline (code_predictor, speech_tokenizer RVQ a 12 Hz y encoder/decoder de audio) permanece intacto.

El modelo resulta relevante como prueba de concepto de que las capacidades latentes de un LLM pueden transferirse a un dominio modal distinto mediante aritmética en el espacio de pesos. Con 2.099.234.881 parámetros reales en safetensors, licencia Apache 2.0 y soporte para diez idiomas, es un artefacto de investigación reproducible y de bajo coste computacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS con backbone transformer Qwen3 (talker de 28 capas); code_predictor de 5 capas (h=1024); speech_tokenizer RVQ a 12 Hz; encoder/decoder de audio |
| Parámetros totales | 2.099.234.881 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ko, en, ja, zh, de, fr, ru, pt, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-TTS-12Hz-1.7B-Base modificado. La estructura de cuatro módulos del TTS original se conserva: el *talker* (backbone LM de 28 capas), el *code_predictor* (5 capas, dimensión oculta 1024), el *speech_tokenizer* (códec RVQ a 12 Hz) y el encoder/decoder de audio. Solo se alteran los 84 tensores FFN del *talker*: `talker.model.layers.N.mlp.{gate,up,down}_proj.weight`, mapeados 1:1 desde `model.layers.N.mlp.{gate,up,down}_proj.weight` de Qwen3-1.7B mediante interpolación lineal con coeficiente α = 0,03.

No hay entrenamiento, ajuste fino, RLHF ni DPO. El proceso completo es aritmética en el espacio de pesos: se toma el 97 % del peso original del TTS y el 3 % del peso del LLM para cada tensor FFN. La model card documenta un barrido de α: con 1 % no se observa cambio; con 3 % aparece expresividad emocional manteniendo calidad; con 5 % la emoción se intensifica y sigue siendo estable (máximo estable); con 10 % el modelo se rompe y genera de forma infinita. El modelo base declarado es Qwen/Qwen3-TTS-12Hz-1.7B-Base y Qwen/Qwen3-1.7B, y el marco teórico es el paper "Darwin Family: MRI-Trust-Weighted Evolutionary Merging for Training-Free Scaling of Language-Model Reasoning" (arXiv:2605.14386).

## Capacidades

- Síntesis de voz a partir de texto en diez idiomas (ko, en, ja, zh, de, fr, ru, pt, es, it).
- Clonación de voz mediante audio de referencia (`generate_voice_clone` con `ref_audio` y `ref_text`).
- Modo `x_vector_only_mode` para clonación basada únicamente en el embedding de hablante.
- Expresividad emocional añadida por la mezcla FFN, ausente en el TTS base.
- Control del grado de emoción ajustando el ratio de mezcla α en tiempo de ejecución.
- Pipeline de códec de audio intacto: tokenizador RVQ a 12 Hz y decoder de waveform originales.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un LLM conversacional).
- No se documentan capacidades de visión ni audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- **Locución emocional para audiolibros y pódcast**: el modelo permite generar narraciones con carga emocional sin necesidad de grabar un corpus emocional ni entrenar un modelo específico; basta con ajustar α entre 3 % y 5 % según la intensidad deseada.
- **Clonación de voz para doblaje multilingüe**: con audio de referencia de un hablante y el soporte de diez idiomas, se puede generar la misma voz en distintas lenguas para localización de contenido, usando `generate_voice_clone` con `ref_audio`.
- **Prototipado rápido de asistentes de voz**: al ser un modelo de 2,1 mil millones de parámetros con pesos en safetensors, se puede desplegar en una GPU de gama media para iterar sobre guiones y voces sin coste de entrenamiento.
- **Investigación en transferencia cross-modal**: sirve como banco de pruebas reproducible para estudiar cómo las representaciones FFN de un LLM afectan a la expresividad de un sistema TTS, con scripts de mezcla en tiempo de ejecución (`darwin_tts_blend.py --alpha`).
- **Generación de voces para videojuegos y animación**: la variación controlada de emoción permite producir distintas tomas de una misma línea con matices diferentes sin reentrenar el modelo.
- **Accesibilidad y lectura de textos**: síntesis de voz en diez idiomas para lectores de pantalla o sistemas de lectura asistida, con la posibilidad de clonar la voz del usuario a partir de una muestra corta.
- **Evaluación de técnicas de model merging**: el modelo documenta un barrido de α (1 %, 3 %, 5 %, 10 %) que puede replicarse para validar metodologías de mezcla de pesos en dominios no textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta observaciones cualitativas del barrido de α (cambio emocional y estabilidad de generación), sin métricas objetivas como MOS, WER ni comparaciones numéricas con otros TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,1 mil millones de parámetros en bfloat16, el peso ronda los 4,2 GB, por lo que se estima un consumo de VRAM en el entorno de 6-8 GB incluyendo activaciones y códec de audio (estimación, no dato del autor).
- GPU recomendadas: no documentadas por el autor; por tamaño, una RTX 4090 o RTX 3090 sería suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, aunque el autor no lo confirma.
- Opciones de despliegue: el autor documenta la librería `qwen-tts` (`Qwen3TTSModel.from_pretrained`) con `device_map="cuda:0"` y `dtype=torch.bfloat16`, además de un script CLI `darwin_tts_blend.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Emoción sin entrenamiento | Licencia | Formato |
|---|---|---|---|---|---|
| Darwin-TTS-1.7B-Cross | 2,10 B | 10 | Sí (α=3 %) | Apache 2.0 | safetensors |
| Qwen3-TTS-12Hz-1.7B-Base | ~1,7 B (base) | no disponible en la información | No (baseline) | no disponible en la información | safetensors |
| Qwen3-1.7B (LLM) | 1,7 B | no disponible en la información | No aplica (LLM) | no disponible en la información | safetensors |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas TTS de la misma categoría.

## Limitaciones y advertencias

- El efecto emocional es cualitativo y no está cuantificado con métricas objetivas (MOS, similitud de hablante, WER).
- Con α = 10 % el modelo se rompe y entra en generación infinita; el rango seguro documentado es 3-5 %.
- Solo se modifican los pesos FFN del *talker*; cualquier limitación del TTS base (calidad del códec, cobertura lingüística) se hereda.
- Riesgo de alucinación y artefactos de audio no evaluado por el autor.
- No se documentan sesgos de voz, acento o género en los diez idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-TTS y Qwen3-1.7B pueden tener sus propias condiciones que conviene verificar.
- Es un artefacto de investigación: no hay garantías de estabilidad en producción ni documentación de latencia o throughput.
- El repo incluye badges y enlaces promocionales a otros modelos de la familia (POCKET, Darwin-35B) que no guardan relación con las capacidades de este TTS.
- La model card está incompleta (se corta en la sección "The Problem") y no detalla el dataset ni la evaluación del TTS base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-TTS-1.7B-Cross
- Paper Darwin Family (arXiv:2605.14386): https://huggingface.co/papers/2605.14386
- Modelo base TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3-1.7B
- Página del proyecto: https://vidraft.nwr
- Modelo relacionado Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET de Darwin-35B: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Demo CPU en Space: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Colección POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
