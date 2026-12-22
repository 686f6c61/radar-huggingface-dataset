# cstr/twelve-demo-voice-GGUF

## Resumen

Twelve Demo Voice es un modelo de síntesis de voz (text-to-speech) publicado por el usuario cstr como conversión a formato GGUF del modelo original `heynomads/twelve-demo-voice`. La conversión se ha realizado con las herramientas de CrispASR (`models/convert-moss-tts-local-to-gguf.py` y `crispasr-quantize`) a partir de una revisión fijada del repositorio base, verificada mediante sumas SHA256.

El modelo cuenta con aproximadamente 4.550 millones de parámetros según los metadatos del Hub y se distribuye en tres cuantizaciones GGUF (F16, Q8_0 y Q4_K) con tamaños de entre 4,0 y 8,5 GiB. Su relevancia radica en que permite ejecutar un sistema TTS de arquitectura MOSS-TTS-Local en entornos con recursos limitados mediante el runtime CrispASR, manteniendo las capas críticas (transformer de profundidad, cabeza de parada y embeddings) en precisión F16 incluso en las variantes cuantizadas.

La licencia es Apache-2.0, aunque los presets de voz asociados (`heynomads/twelve-voices`) se distribuyen por separado bajo CC-BY-4.0 y no están incluidos en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-TTS-Local (transformer con transformer de profundidad y cabeza de audio; detalles no disponibles) |
| Parametros totales | 4.550.403.584 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K (VT04 mixed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MOSS-TTS-Local, un sistema de síntesis de voz que combina un backbone tipo transformer (`llm.blk.*`, con al menos 36 bloques identificados en la cuantización Q4_K) con un transformer de profundidad, una cabeza de texto local (`moss.local_text_head`), embeddings de audio (`moss.audio_embed.*`) y una cabeza de parada. La conversión a GGUF preserva exactamente 425 tensores respecto al modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta el proceso de conversión y cuantización, no el entrenamiento del modelo base. La innovación técnica destacable de esta publicación es la estrategia de cuantización mixta: en Q4_K se mantienen `llm.blk.{0,34,35}.*` en Q8_0 y las capas `.attn.v`/`.ffn.down` en Q6_K, mientras que el transformer de profundidad, la cabeza de parada y los embeddings permanecen en F16 para preservar la calidad de la síntesis.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con presets de voz externos.
- Generación de audio mediante transformer de profundidad y embeddings de audio dedicados.
- Ejecución local mediante el runtime CrispASR en formato GGUF.
- Compatibilidad con cuantizaciones de 16, 8 y 4 bits para adaptarse a distintos presupuestos de memoria.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no aplicable (modelo TTS).
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Narración de contenidos en local: el modelo puede generar voz sintética para artículos, documentación o vídeos sin depender de servicios en la nube, usando la cuantización Q4_K (4,0 GiB) en equipos con GPU de gama media.
- Asistentes de voz embebidos: integración en aplicaciones de escritorio o dispositivos con recursos limitados mediante CrispASR y GGUF, aprovechando que las capas críticas se mantienen en F16.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad, con la variante Q8_0 (5,4 GiB) como equilibrio entre calidad y huella de memoria.
- Generación de audiolibros o pódcast: producción por lotes de audio narrado con voces consistentes usando los presets de `heynomads/twelve-voices` (licencia CC-BY-4.0, atribución obligatoria).
- Prototipado de pipelines TTS: evaluación de la arquitectura MOSS-TTS-Local en formato GGUF antes de desplegar en producción con la versión F16 (8,5 GiB) para máxima fidelidad.
- Sistemas de respuesta verbal en agentes conversacionales: combinación con un LLM para convertir respuestas textuales en audio en tiempo de ejecución local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,0 GiB (Q4_K), 5,4 GiB (Q8_0) y 8,5 GiB (F16), según el tamaño de los archivos GGUF; el consumo real puede ser superior por buffers de contexto y activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, las variantes Q4_K y Q8_0 caben en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070), y F16 requiere alrededor de 10-12 GB.
- Cabe en GPU de consumo: sí, al menos en las cuantizaciones Q4_K y Q8_0.
- Opciones de despliegue: runtime CrispASR (formato GGUF); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la información proporcionada. La única referencia directa es el modelo base `heynomads/twelve-demo-voice`, del que esta publicación es una conversión cuantizada a GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| cstr/twelve-demo-voice-GGUF | 4.550.403.584 | no disponible | Apache-2.0 | GGUF |
| heynomads/twelve-demo-voice (base) | no disponible | no disponible | Apache-2.0 | no disponible |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un sistema TTS, la calidad y el sesgo dependen de los presets de voz utilizados.
- Riesgo de alucinación en el sentido de artefactos de audio o pronunciación incorrecta: no se han publicado evaluaciones al respecto.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Los presets de voz (`heynomads/twelve-voices`) tienen licencia CC-BY-4.0 con atribución obligatoria y no están incluidos en este repositorio; su uso comercial requiere cumplir esa licencia.
- La cuantización Q4_K puede degradar la calidad de la síntesis respecto a F16; la model card no incluye métricas comparativas.
- No se documentan requisitos de contexto ni límites de longitud de texto de entrada.
- El repositorio ocupa 19,1 GB en total, por lo que la descarga completa requiere espacio considerable aunque solo se use una cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/twelve-demo-voice-GGUF
- Modelo base: https://huggingface.co/heynomads/twelve-demo-voice
- Presets de voz: https://huggingface.co/datasets/heynomads/twelve-voices
- Repositorio CrispASR (herramientas de conversión y cuantización): no disponible como enlace directo en la información proporcionada.
