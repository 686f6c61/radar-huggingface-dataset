# laion/Humaneness-Voice-Large-1.7-GP-DPO-6k

## Resumen

Humaneness Voice Large 1.7 — GP-DPO 6k es un modelo de síntesis de voz (text-to-speech) multilingüe y expresivo desarrollado por LAION. Se trata de un ajuste fino mediante DPO (Direct Preference Optimization) sobre el modelo base laion/Humaneness-Voice-Large-1.7, orientado a mejorar de forma drástica la consistencia de la identidad vocal en escenarios zero-shot (con voces no vistas durante el entrenamiento), la limpieza de los finales de frase y la eliminación del balbuceo o ruido residual al final de las generaciones.

El modelo incorpora tanto los pesos fusionados listos para usar (el LoRA `cont_r32_ep1` fusionado en FP32 sobre 146 capas) como seis adaptadores LoRA independientes (`cont_r32` y `scratch_r128`, épocas 1 a 3). El ajuste se realizó sobre 57.750 pares de preferencia multilingües que abarcan 5.771 voces distintas, en cinco idiomas: inglés, alemán, francés, español y neerlandés.

Con 4.129.990.144 parámetros y un repositorio de 18 GB, el modelo está pensado para despliegues en GPU con al menos 16-24 GB de VRAM. Su relevancia actual radica en que aplica técnicas de alineación por preferencias (DPO) al ámbito del audio, un terreno donde estas metodologías aún están poco explotadas, y demuestra mejoras medibles y sustanciales en métricas de similitud de voz y tasa de error de palabras en continuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-TTS (modelo de síntesis de voz basado en transformers, con códec de audio MOSS-Audio-Tokenizer-v2) |
| Parametros totales | 4.129.990.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; adaptadores LoRA en safetensors de 96 MB y 385 MB) |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MOSS-TTS, un sistema de síntesis de voz que combina un modelo transformer con un códec de audio neuronal (MOSS-Audio-Tokenizer-v2, de OpenMOSS-Team) que convierte el audio en tokens discretos y viceversa. El modelo base Humaneness-Voice-Large-1.7 se ha ajustado mediante DPO (Direct Preference Optimization) sobre pares de preferencia construidos a partir de 5.771 voces diversas y 57.750 pares multilingües. El ajuste se materializa en adaptadores LoRA de dos configuraciones: `cont_r32` (rango 32) y `scratch_r128` (rango 128), cada uno con tres épocas.

La innovación principal es la aplicación de DPO al dominio de la síntesis de voz para optimizar directamente métricas perceptuales: consistencia de la identidad vocal, naturalidad y limpieza de los finales. El modelo fusionado se integra en FP32 sobre las 146 capas del modelo base con una diferencia lineal máxima de 3,34e-6 respecto a la versión sin fusionar, lo que garantiza una equivalencia numérica prácticamente exacta. El repositorio incluye scripts de inferencia (`infer.py`) y de carga/mezcla de adaptadores (`gp_dpo_adapter.py`), además de una guía de prompting (`PROMPTING.md`).

## Capacidades

- Síntesis de voz expresiva multilingüe en inglés, alemán, francés, español y neerlandés.
- Clonación de voz zero-shot: reproduce la identidad vocal de un audio de referencia de 5-15 segundos.
- Consistencia de hablante mejorada: similitud de voz de 0,6820 en modo calmado y 0,6069 con prefijo multi-turno en 20 hablantes no vistos.
- Finales de frase limpios: 100 de 100 terminaciones limpias (frente a 86 de 100 del modelo base).
- Eliminación de balbuceo: 0 cortes y 0 palabras extra en 80 muestras evaluadas.
- Baja tasa de error en continuaciones: 0,29 % de WER (45 veces menor que el base).
- Control mediante prompts de estilo y ritmo (estudios de "pace & authenticity").
- Soporte de decodificación con parámetros configurables: semilla, CFG, duración objetivo en segundos.
- No se menciona soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede generar narraciones largas manteniendo una identidad vocal coherente a lo largo de múltiples segmentos gracias a su consistencia de hablante mejorada y a la limpieza de finales de frase, evitando cortes abruptos entre fragmentos.
- Doblaje y localización multilingüe: al soportar cinco idiomas y clonación de voz zero-shot, permite generar versiones dobladas de un mismo contenido preservando la voz del actor original a partir de una muestra de referencia.
- Asistentes de voz y atención al cliente: la baja tasa de error en continuaciones (0,29 % de WER) y la ausencia de balbuceo lo hacen adecuado para respuestas habladas en sistemas conversacionales donde la inteligencia artificial debe sonar natural y sin artefactos.
- Generación de voces para videojuegos y contenido interactivo: con 5.771 voces de entrenamiento y capacidad de clonación, se pueden crear voces de personajes diversos y consistentes entre sesiones usando la misma referencia.
- Accesibilidad y lectura de textos: conversión de texto a voz de alta calidad en varios idiomas europeos para personas con discapacidad visual o dificultades de lectura, con control de ritmo y estilo mediante prompts.
- Producción de pódcasts y contenido editorial: síntesis de locuciones con estilo conversacional cálido y natural, ajustando la duración objetivo y el estilo mediante el prompt GENERAL/SCRIPT.
- Investigación en alineación de audio: los adaptadores LoRA publicados y los pares de preferencia permiten reproducir y extender experimentos de DPO aplicado a TTS.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 20 hablantes multilingües completamente no vistos:

| Metrica | GP-DPO 6k | Base Large 1.7 | Mejora |
|---|---|---|---|
| Similitud de voz (calmado) | 0,6820 | 0,4798 (implícito) | +0,202 |
| Similitud de voz (prefijo multi-turno) | 0,6069 | 0,3799 (implícito) | +0,227 |
| WER en continuaciones | 0,29 % | ~13,05 % (implícito, 45×) | 45× menor |
| Finales limpios | 100/100 | 86/100 | +14 |
| Cortes / palabras extra | 0/80 · 0 | no disponible | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: 16-24 GB según la model card (pesos en FP32 de ~16,5 GB más overhead del códec y activaciones).
- GPU recomendadas: A100, H100 para producción; RTX 4090 (24 GB) para uso individual.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantización (no se documentan formatos cuantizados).
- Opciones de despliegue: `infer.py` incluido, `AutoModel` de transformers, CUDA graphs y servidor Robby según la model card; no se mencionan vLLM, llama.cpp ni Ollama (orientados a texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Humaneness Voice Large 1.7 — GP-DPO 6k | 4,13 B | no disponible | en, de, fr, es, nl | cc-by-4.0 | TTS expresivo con DPO y clonación zero-shot |
| Humaneness Voice Large 1.7 (base) | 4,13 B | no disponible | en, de, fr, es, nl | cc-by-4.0 | TTS base sin alineación por preferencias |
| MOSS-TTS (familia OpenMOSS) | no disponible | no disponible | no disponible | no disponible | TTS con códec MOSS-Audio-Tokenizer-v2 |
| Alternativas comerciales de TTS (p. ej. ElevenLabs) | no disponible | no disponible | múltiples | propietaria | TTS con clonación de voz |

La comparación cuantitativa con alternativas de código abierto del mismo tamaño no está disponible en la información proporcionada. La referencia más directa es el modelo base, sobre el que se documentan mejoras sustanciales en similitud de voz y WER.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el dataset de 5.771 voces puede no representar de forma equilibrada todos los acentos y variedades dialectales de los cinco idiomas.
- Riesgo de alucinación: en TTS se traduce en artefactos, pronunciaciones erróneas o prosodia inadecuada en textos fuera de distribución; la model card reporta cero balbuceo en las 80 muestras evaluadas, pero no garantiza comportamiento equivalente en todos los dominios.
- Limitaciones de contexto: la longitud de contexto no está disponible; la duración de generación se controla mediante el parámetro `seconds`, lo que sugiere límites prácticos en la longitud de cada síntesis.
- Limitaciones de idioma: solo cinco idiomas europeos (en, de, fr, es, nl); no se documenta soporte para español de Latinoamérica ni otras variantes.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar a LAION y el modelo base.
- Requisito de referencia: la clonación de voz requiere un WAV limpio de un solo hablante de 5-15 segundos; referencias ruidosas o con múltiples hablantes degradan la calidad.
- Caveat para producción: el modelo requiere GPU CUDA con 16-24 GB de VRAM; no se documentan versiones cuantizadas para entornos con menos memoria.
- Consideraciones éticas: la clonación de voz zero-shot puede emplearse para suplantación; es responsabilidad del desplegador obtener consentimiento y aplicar salvaguardas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k
- Modelo base: https://huggingface.co/laion/Humaneness-Voice-Large-1.7
- Dataset de pares de preferencia: https://huggingface.co/datasets/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k-Dataset
- Dataset de voces de referencia: https://huggingface.co/datasets/laion/6k-diverse-reference-voices
- Códec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
- Demo de escucha (50 muestras y estudio VC): https://huggingface.co/spaces/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k-VC-Study
- Estudio de ritmo y autenticidad: https://huggingface.co/spaces/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k-Pace-Auth-Study
- Guía de prompting: https://huggingface.co/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k/blob/main/PROMPTING.md
