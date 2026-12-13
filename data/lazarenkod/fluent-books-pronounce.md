# lazarenkod/fluent-books-pronounce

## Resumen

Fluent Books pronounce es un conjunto de modelos ligeros de reconocimiento fonético y detección de errores de pronunciación en inglés, desarrollado por el usuario lazarenkod para la aplicación Fluent Books (iOS y macOS). El modelo parte de DistilHuBERT (ntu-spml/distilhubert) y se entrena mediante CTC sobre fonemas destilando el modelo profesor facebook/wav2vec2-lv-60-espeak-cv-ft, con cabezas adicionales que clasifican si un sonido es correcto o incorrecto y si la sílaba lleva el acento esperado.

El objetivo no es la transcripción general de voz, sino la evaluación de pronunciación en tiempo real dentro de una app de lectura: el sistema escucha al usuario, identifica qué fonemas ha producido y señala errores concretos en sonidos como `th`, `w`, `ng`, el par `i/ɪ` o `æ`, además de fallos de acentuación. Todo el procesamiento se ejecuta en el dispositivo mediante ONNX Runtime, sin enviar audio a servidores externos.

El repositorio distribuye cuatro conjuntos empaquetados en un formato propio (FBMA1) que la aplicación verifica por tamaño y SHA-256 antes de cargarlos: `f1` (por defecto), `f1b` (variante para habla británica), `stream` (versión causal para evaluación mientras se habla) y `es_f1` (variante para hablantes de español). Los archivos ocupan entre 46 y 72 MB, lo que los hace adecuados para despliegue en dispositivos con recursos limitados. La licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilHuBERT (transformer destilado de HuBERT) con cabeza CTC sobre fonemas y cabezas de clasificación de error y acento |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuye en formato ONNX empaquetado en FBMA1) |
| Idiomas soportados | inglés (variantes estadounidense y británica); variante adicional para hablantes de español |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX dentro de archivos `.fbma` (archivo FBMA1 con cabecera, tamaños y SHA-256) |

## Arquitectura y entrenamiento

El modelo base es DistilHuBERT, un transformer destilado de HuBERT que reduce el coste computacional manteniendo representaciones de habla útiles. Sobre él se entrena un estudiante CTC que aprende a predecir fonemas tomando como profesor las salidas de facebook/wav2vec2-lv-60-espeak-cv-ft. La variante `f1` emplea cuatro capas de DistilHuBERT para esta tarea y añade dos cabezas auxiliares: `heads_error.onnx`, que distingue sonidos correctos de incorrectos, y `heads_stress.onnx`, que detecta sílabas que deberían ir acentuadas y no lo están.

Los datos de entrenamiento y validación provienen de LibriSpeech (CC BY 4.0), speechocean762 (CC BY 4.0), Common Voice 26.0 (CC0-1.0) y RIRS_NOISES (Apache-2.0), con VCTK (CC BY 4.0) reservado para comprobaciones. Los audios sintéticos se generan con Kokoro-82M. La variante `f1b` continúa el entrenamiento de `f1` sobre habla británica e incorpora un adaptador que transforma el estado oculto al formato que esperan las cabezas de F1. La variante `stream` es un estudiante causal pensado para evaluar al lector mientras habla, reutilizando las mismas cabezas. No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de fonemas en inglés mediante CTC a partir de audio de entrada.
- Detección de errores de pronunciación en sonidos concretos: `th`, `w`, `ng`, `i/ɪ` y `æ`.
- Detección de errores de acentuación silábica (sílaba no acentuada cuando debería estarlo).
- Evaluación en streaming con la variante causal `stream`, que permite dar retroalimentación mientras el usuario sigue hablando.
- Adaptación a habla británica mediante la variante `f1b` y su adaptador.
- Variante `es_f1` orientada a hablantes nativos de español.
- Ejecución completamente local en el dispositivo mediante ONNX Runtime, sin salida de audio del mismo.
- Verificación de integridad de los archivos mediante comprobación de tamaño y SHA-256 antes de su uso.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje general.

## Casos de uso

- Aplicación de aprendizaje de inglés para lectura en voz alta: el modelo escucha al usuario y marca fonemas mal pronunciados en tiempo real, aprovechando la variante `stream` para dar retroalimentación inmediata mientras se lee.
- Corrección de pronunciación en niños o principiantes: las cabezas de error detectan confusiones típicas como `th` por `t` o `w` por `v`, permitiendo ejercicios focalizados en esos sonidos.
- Entrenamiento de acentuación: la cabeza `heads_stress.onnx` identifica sílabas no acentuadas que deberían estarlo, útil en ejercicios de prosodia y ritmo del inglés.
- Evaluación de hablantes británicos: la variante `f1b` permite usar el mismo sistema con usuarios que aprenden inglés británico, con un adaptador que reutiliza las cabezas de F1.
- Soporte a hispanohablantes: la variante `es_f1` está pensada para hablantes de español que aprenden inglés, un colectivo con errores fonéticos característicos.
- Despliegue en dispositivos sin conectividad: al ejecutarse en ONNX Runtime y no enviar audio fuera del dispositivo, encaja en apps móviles y de escritorio con requisitos de privacidad estrictos.
- Integración en apps de lectura infantil o educativa: el tamaño reducido de los archivos (46-72 MB) permite incluirlos en el paquete de la aplicación sin dependencias de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo está diseñado para ejecución en dispositivo (ONNX Runtime) en iOS y macOS; no se especifican requisitos de VRAM.
- Los archivos pesan entre 46,3 MB (`f1`, `es_f1`), 49,3 MB (`f1b`) y 72,5 MB (`stream`), por lo que caben holgadamente en memoria de dispositivos móviles y de escritorio.
- Al estar basado en DistilHuBERT con cuatro capas efectivas en la variante `f1`, la carga computacional es baja y apta para CPU y aceleradores integrados.
- No se proporcionan datos de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime en la app Fluent Books; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- No se indica compatibilidad con GPU de consumo concretas (RTX 4090, etc.) porque el modelo no está pensado para ese tipo de despliegue.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluent Books pronounce (este modelo) | DistilHuBERT | Reconocimiento fonético y detección de errores de pronunciación | 46-72 MB por conjunto | Apache-2.0 | Hugging Face (lazarenkod/fluent-books-pronounce) |
| facebook/wav2vec2-lv-60-espeak-cv-ft | wav2vec2 | Reconocimiento fonético multilingüe (profesor del anterior) | no disponible | Apache-2.0 | Hugging Face |
| ntu-spml/distilhubert | DistilHuBERT | Representaciones de habla autosupervisadas (modelo base) | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se ha medido el rendimiento con hablantes rusos, según indica la propia model card.
- La cabeza de calidad de palabra y las tablas de omisión de la app están calibradas para `f1`; con `f1b` y el estudiante en streaming se reutilizan pero no se han validado.
- Los conjuntos son modelos de comprobación de sonidos de la app Fluent Books y no un reconocedor de voz general.
- El modelo solo cubre inglés (con variante para hablantes de español); no es multilingüe.
- La licencia de los pesos se declara Apache-2.0 según la interpretación del autor sobre las fuentes de datos; la propia model card recomienda verificar la licencia frente a la del usuario antes de confiar en ella.
- Riesgo de alucinación no documentado, pero al ser un modelo CTC de fonemas, los errores se manifestarían como fonemas mal clasificados más que como texto inventado.
- No se documentan sesgos específicos; al entrenarse con LibriSpeech, speechocean762 y Common Voice, puede heredar sesgos de acento y de calidad de grabación de esos corpus.
- El formato de pesos es propietario de la app (FBMA1), lo que limita su reutilización fuera del ecosistema Fluent Books.
- No hay información sobre latencia, throughput ni precisión numérica de los modelos ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/lazarenkod/fluent-books-pronounce
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Modelo profesor: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Kokoro-82M (síntesis de audio): https://huggingface.co/hexgrad/Kokoro-82M
- LibriSpeech: https://www.openslr.org/12
- speechocean762: https://www.openslr.org/101
- Common Voice: https://commonvoice.mozilla.org
- VCTK: https://datashare.ed.ac.uk/handle/10283/3443
