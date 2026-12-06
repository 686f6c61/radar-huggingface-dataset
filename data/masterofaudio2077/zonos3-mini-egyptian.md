# masterofaudio2077/zonos3-mini-egyptian

## Resumen

ZONOS3-Mini Egyptian (también referido como ZONOS3 Mini Egy) es un ajuste fino (fine-tune) del modelo de síntesis de voz ZONOS3-Mini de Zyphra, especializado en árabe egipcio coloquial (masri, código ISO `arz`). Lo publica el usuario `masterofaudio2077` en Hugging Face y resuelve el problema de generar habla natural en dialecto egipcio, un registro poco cubierto por los modelos TTS multilingües genéricos, que tienden a producir árabe estándar (fusha) incluso cuando se les pide dialecto.

El modelo parte de `Zyphra/ZONOS3-Mini-transformers` y se ha entrenado con varios corpus de podcast y TTS en egipcio (masri-podcast-300h-egyptian-only, masri-100h-egyptian-tts-enhanced y egyptian-horror-tts-prep). Cuenta con aproximadamente 897 millones de parámetros en pesos safetensors y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. Soporta clonación de voz a partir de un clip de referencia (VoiceTut) y generación condicionada por texto.

La relevancia actual del modelo reside en su especialización dialectal: frente a TTS multilingües que fallan en egipcio, este checkpoint ofrece muestras comparativas base/fine-tune/DPO en la model card y un piloto de Direct Preference Optimization con preferencias humanas de escucha, un enfoque poco habitual en modelos TTS pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base ZONOS3-Mini de Zyphra); detalles internos no disponibles |
| Parámetros totales | 897.459.432 |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan GGUF u otras) |
| Idiomas soportados | árabe (`ar`), árabe egipcio (`arz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `Zyphra/ZONOS3-Mini-transformers`, un TTS basado en transformer. La model card no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención, tokenizador de audio o vocoder), por lo que esos datos deben consultarse en la model card del modelo base de Zyphra. El checkpoint publicado corresponde al paso 3600 de un entrenamiento que el autor describe como "halted" (detenido), es decir, no es un entrenamiento completado hasta convergencia.

El entrenamiento se realizó sobre tres datasets en egipcio: `masterofaudio2077/masri-podcast-300h-egyptian-only` (podcast, ~300 h), `ehabnegm/masri-100h-egyptian-tts-enhanced` (~100 h de TTS) y `masterofaudio2077/egyptian-horror-tts-prep`. Además, el autor ejecutó un piloto de Direct Preference Optimization (DPO) con preferencias humanas de escucha, publicado en una rama separada (`dpo-pilot`), con comparativas de audio antes y después de DPO usando los mismos prompts, voces y semillas. La innovación destacable es el condicionamiento por clonación de voz (referencias VoiceTut) y la optimización por preferencias en un TTS de menos de 1000 M de parámetros.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe egipcio coloquial (masri).
- Clonación de voz a partir de un clip de referencia (VoiceTut), con control de voz, semilla y ajustes de decodificación.
- Generación condicionada por texto con presupuesto de generación configurable.
- Soporte de dialecto frente a árabe estándar: el corpus de entrenamiento es específicamente egipcio.
- Variante con preferencia humana (DPO) disponible en rama separada para mejorar naturalidad percibida.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada o modo de razonamiento; es un modelo puramente TTS.

## Casos de uso

- Doblaje y localización de contenido al egipcio: el modelo genera habla masri natural para vídeos, series o audiolibros, evitando el registro fusha que producen los TTS genéricos.
- Audiolibros y pódcast en dialecto egipcio: con contexto de texto largo y clonación de voz, se puede mantener una voz consistente a lo largo de capítulos.
- Asistentes de voz para el mercado egipcio: integrado en un pipeline ASR + LLM + TTS, el modelo responde en el dialecto del usuario, mejorando la aceptación frente a respuestas en árabe estándar.
- Atención al cliente telefónica automatizada: la clonación de voz permite asignar voces de marca y el dialecto egipcio reduce la fricción con clientes locales.
- Accesibilidad y lectura de pantalla: convertir texto en habla egipcia para usuarios con discapacidad visual o para consumo de noticias en movilidad.
- Contenido para redes sociales y marketing: generación rápida de locuciones en egipcio con voces de referencia, sin necesidad de estudio de grabación.
- Investigación en TTS dialectal: el piloto DPO y las muestras comparativas sirven como referencia para estudiar preferencia humana en síntesis de voz de bajo recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MOS, WER, MCD, etc.) en la información disponible. La model card incluye comparativas de audio cualitativas (base vs. fine-tune vs. DPO) por temas y voces, pero sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB solo para pesos (897 M de parámetros), más overhead de activaciones y del vocoder/decodificador de audio; en la práctica se recomienda reservar 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para producción, A10, L4, A100 o H100 según concurrencia.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 y superiores; no se documenta cuantización GGUF, por lo que el despliegue en CPU puro no está soportado de forma nativa.
- Opciones de despliegue: `transformers` (librería declarada), y por compatibilidad con el ecosistema, potencialmente vLLM/TGI si el modelo base lo soporta; no se documentan integraciones con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Mini Egyptian | 897 M | no disponible | ar, arz | Apache 2.0 | Hugging Face |
| Zyphra/ZONOS3-Mini (base) | no disponible en la información | no disponible | multilingüe (según base) | no disponible en la información | Hugging Face |
| TTS multilingües genéricos (p. ej. familia XTTS) | del orden de cientos de M a miles de M | no disponible | multilingüe | varía | Hugging Face |

No se dispone de datos de rendimiento comparativo cuantitativo; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint intermedio: proviene de un entrenamiento detenido en el paso 3600, no de una convergencia completa; la calidad puede ser inferior a la de un modelo totalmente entrenado.
- Sesgos y cobertura: el corpus es de podcast, TTS y contenido de terror, por lo que el registro y el timbre pueden estar sesgados hacia esos dominios; puede fallar en registros formales o técnicos.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas, prosodia anómala o artefactos en textos fuera de distribución.
- Limitación de idioma: solo árabe y árabe egipcio; no se garantiza calidad en fusha ni en otros dialectos árabes.
- Clonación de voz: requiere consentimiento explícito de la persona cuya voz se clona; riesgo de suplantación y de uso fraudulento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base de Zyphra.
- No hay cuantizaciones publicadas ni benchmarks numéricos, lo que dificulta la evaluación objetiva antes de producción.
- El repositorio pesa 25,6 GB, muy superior al tamaño de los pesos, por las muestras de audio incluidas; conviene descargar solo los archivos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/zonos3-mini-egyptian
- Checkpoint publicado (paso 3600): https://huggingface.co/masterofaudio2077/zonos3-mini-egyptian/tree/5cf34d83f39e48b18f39755498175468d0763f32
- Rama DPO pilot: https://huggingface.co/masterofaudio2077/zonos3-mini-egyptian/tree/dpo-pilot
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini-transformers
- Dataset masri-podcast-300h-egyptian-only: https://huggingface.co/datasets/masterofaudio2077/masri-podcast-300h-egyptian-only
- Dataset masri-100h-egyptian-tts-enhanced: https://huggingface.co/datasets/ehabnegm/masri-100h-egyptian-tts-enhanced
- Dataset egyptian-horror-tts-prep: https://huggingface.co/datasets/masterofaudio2077/egyptian-horror-tts-prep
