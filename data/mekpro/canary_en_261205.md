# mekpro/canary_en_261205

## Resumen

mekpro/canary_en_261205 es un modelo de reconocimiento automático del habla (ASR) en inglés, resultado de un ajuste fino (fine-tuning) del modelo nvidia/canary-180m-flash. Lo desarrolla el usuario mekpro y está publicado en Hugging Face bajo licencia CC-BY-4.0. El modelo se distribuye en formato NeMo y se integra en el ecosistema NVIDIA NeMo mediante la clase EncDecMultiTaskModel con formato de prompt canary2.

El problema que aborda es la mejora de la precisión de transcripción en inglés sobre el modelo base, mediante un ajuste fino supervisado con un subconjunto del dataset stt_granary_fixed_261211_2500k (100.000 muestras, 491,81 horas). Según la model card, el ajuste reduce el CER y el WER de forma consistente en el conjunto de evaluación mekpro/voxpopuli-en-eval, con mejoras de hasta 1,55 puntos porcentuales en WER normalizado.

Es relevante para desarrolladores que necesiten un modelo ASR ligero (deriva de un modelo de 180M de parámetros) en inglés, con licencia permisiva y un pipeline de entrenamiento reproducible en una única GPU A100 de 40 GB. No obstante, se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin documentación sobre arquitectura interna más allá de su herencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de nvidia/canary-180m-flash; familia Canary, EncDecMultiTaskModel de NeMo) |
| Parametros totales | No disponible con exactitud; el nombre del modelo base sugiere ~180M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos NeMo (.nemo); tamaño del repo 0,7 GB |
| Tarea | Reconocimiento automático del habla (ASR) |
| Modelo base | nvidia/canary-180m-flash |
| Libreria | NVIDIA NeMo |
| Formato de prompt | canary2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base nvidia/canary-180m-flash, de la familia Canary de NVIDIA, implementada en NeMo como EncDecMultiTaskModel. La model card no detalla la composición interna (encoder/decoder, tipo de atención, etc.), por lo que esa información no está disponible en la documentación proporcionada.

El ajuste fino se realizó con el dataset stt_granary_fixed_261211_2500k, usando los primeros 20 shards (100.000 muestras, 491,81 horas de audio), durante 1 época. El entrenamiento se ejecutó en 1x NVIDIA A100-SXM4-40GB con precisión bf16-mixed, batch_duration de 360 s, accumulate_grad_batches=2 y optimizador AdamW (lr=5e-5, warmup de 200 pasos, decaimiento coseno hasta 1e-6). No se menciona uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del propio ajuste supervisado.

## Capacidades

- Transcripción de voz a texto en inglés (ASR).
- Soporte de puntuación y capitalización (PnC), según las métricas de evaluación con PnC=yes y PnC=no.
- Evaluación frente a dos referencias: text_raw y sentence normalizada.
- Formato de prompt canary2, propio de la familia Canary en NeMo.
- No se documentan capacidades de traducción, diarización, tool calling, agentes ni multimodalidad.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo puede convertir audio en texto con puntuación y mayúsculas, adecuado para actas y resúmenes posteriores.
- Subtitulado automático de vídeo en inglés: genera transcripciones con PnC que reducen la necesidad de postprocesado manual.
- Análisis de llamadas de atención al cliente: transcripción de conversaciones en inglés para extracción de métricas y búsqueda de texto.
- Indexación y búsqueda de archivos de audio: convertir grandes volúmenes de audio en texto indexable, con un modelo ligero que cabe en una sola GPU.
- Prototipado e investigación en ASR: base reproducible para experimentos de fine-tuning en NeMo, con receta de entrenamiento documentada.
- Evaluación comparativa de modelos ASR: servir como punto de referencia ajustado frente al modelo base en conjuntos como voxpopuli-en-eval.
- Pipeline de accesibilidad: generación de transcripciones para contenido en inglés dirigido a personas con discapacidad auditiva.

## Benchmarks y rendimiento

Evaluación sobre mekpro/voxpopuli-en-eval (625 muestras, 1,95 h):

| Metrica | Baseline (canary-180m-flash) | Fine-tuned (100k, 1 epoca) | Delta |
|---|---:|---:|---:|
| PnC=yes vs text_raw CER | 3,932% | 3,158% | -0,774% |
| PnC=yes vs text_raw WER | 10,066% | 9,865% | -0,200% |
| PnC=yes vs sentence (norm) CER | 3,012% | 1,980% | -1,032% |
| PnC=yes vs sentence (norm) WER | 5,971% | 4,418% | -1,553% |
| PnC=no vs sentence (norm) CER | 2,772% | 1,822% | -0,950% |
| PnC=no vs sentence (norm) WER | 5,660% | 4,101% | -1,559% |

No se han publicado otros resultados de benchmarks (p. ej. LibriSpeech, Common Voice) en la información disponible.

## Requisitos de hardware

- Entrenamiento: 1x NVIDIA A100-SXM4-40GB con bf16-mixed (documentado en la model card).
- VRAM estimada para inferencia: no disponible de forma explícita; con ~180M de parámetros y pesos en el repo de 0,7 GB, es plausible que quepa en GPUs de consumo, pero no hay medición publicada.
- GPU recomendadas: no disponible; el entrenamiento usó A100 40 GB.
- Despliegue: ecosistema NVIDIA NeMo (EncDecMultiTaskModel). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mekpro/canary_en_261205 | ~180M (heredado) | No disponible | Inglés | CC-BY-4.0 | Hugging Face (0 descargas) |
| nvidia/canary-180m-flash | ~180M | No disponible | Multilingüe (familia Canary) | No disponible en esta ficha | Hugging Face (modelo base) |
| Whisper (variantes small/base) | No disponible en esta ficha | No disponible | Multilingüe | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Es un ajuste fino de nicho, con cero descargas y cero likes, sin validación comunitaria.
- El conjunto de evaluación es pequeño (625 muestras, 1,95 h) y específico (voxpopuli-en-eval); la generalización a otros dominios no está demostrada.
- No se documentan sesgos conocidos, pero al derivar de un modelo base y entrenarse con un dataset concreto, puede heredar sesgos de esos datos.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados o dominios alejados del entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar las condiciones del modelo base nvidia/canary-180m-flash antes de producción.
- No se documentan requisitos de hardware para inferencia ni opciones de cuantización.
- La fecha de creación indicada (2026-12-06) es futura respecto a la consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mekpro/canary_en_261205
- Modelo base: https://huggingface.co/nvidia/canary-180m-flash
- Conjunto de evaluación: https://huggingface.co/datasets/mekpro/voxpopuli-en-eval
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
