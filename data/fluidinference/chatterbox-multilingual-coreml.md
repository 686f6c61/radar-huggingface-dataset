# FluidInference/chatterbox-multilingual-coreml

## Resumen

Chatterbox Multilingual CoreML es la exportación a CoreML del modelo de síntesis de voz ResembleAI/chatterbox en su variante multilingüe de 23 idiomas, realizada por FluidInference. El paquete descompone el pipeline original de PyTorch en cinco grafos CoreML independientes (prefill y decode del transformer T3, el flow de S3Gen y el vocoder HiFTNet) más tablas de embeddings y tokenizador, de modo que todo el proceso de inferencia TTS se ejecuta de forma nativa en Apple Silicon, tanto en macOS como en iOS.

El modelo resuelve un problema concreto de despliegue: el checkpoint original de Chatterbox requiere PyTorch y no es viable en dispositivos Apple con requisitos de latencia y consumo ajustados. Esta conversión mantiene el backbone T3 (un transformer tipo Llama de 520M parámetros) y el generador S3Gen, pero los empaqueta como `.mlpackage` y `.mlmodelc` con precisión fp16, con un decode autorregresivo de 16,8 ms por paso cuando se usa el estado interno de CoreML (`MLState`).

Es relevante para desarrolladores que necesitan TTS local, sin conexión y con voz integrada en aplicaciones iOS o macOS, con cobertura de 23 idiomas y sin dependencia de servicios en la nube. La licencia es MIT, heredada del modelo base, aunque la exportación no incluye la etapa de watermarking que ResembleAI incorpora en su pipeline Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en dos etapas: transformer autorregresivo T3 (tipo Llama, 520M) + flow matching S3Gen + vocoder HiFTNet, exportados como grafos CoreML separados |
| Parametros totales | Aproximadamente 520M en T3; el resto del pipeline (flow y vocoder) se distribuye en paquetes de 229 MB y 40 MB en fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de texto en prefill (bucket T256) y 1024 posiciones de KV cache en decode |
| Tipos de cuantizacion | fp16 (única precisión publicada en el repo); no se distribuyen variantes int8 ni int4 |
| Idiomas soportados | 23: en, fr, de, es, it, pt, pl, tr, ru, nl, cs, ar, zh, ja, hu, ko, hi, da, el, fi, he, ms, no, sv, sw |
| Licencia | MIT |
| Formato de pesos | CoreML `.mlpackage` y `.mlmodelc` compilado, más `tables.safetensors` para embeddings y tokenizador JSON |
| Tamano del repo | 2,4 GB |
| Frecuencia de muestreo de salida | 24 kHz |
| Requisito minimo de SO | macOS 15+ / iOS 18+ para el decode con estado (`MLState`) |

## Arquitectura y entrenamiento

La arquitectura reproduce el diseño de Chatterbox: un transformer autorregresivo T3 que predice tokens de habla a partir de texto tokenizado por grafemas, seguido de un modelo de flow matching (S3Gen) que convierte esos tokens en mel-espectrogramas y un vocoder HiFTNet que genera la forma de onda a 24 kHz. La exportación separa el grafo en prefill (contexto de hasta 256 tokens con batch CFG de 2, inicializando una KV cache de 1024 posiciones) y decode de un solo paso, con dos variantes: una que pasa la KV cache como tensores de entrada/salida (38 ms por paso) y otra que la mantiene en `MLState` (16,8 ms por paso).

Los detalles de entrenamiento del modelo base no se detallan en la información disponible de esta exportación. El paquete incluye un tokenizador de grafemas para 23 idiomas (`grapheme_mtl_merged_expanded_v1.json`), tablas de embeddings de texto y habla con posiciones aprendidas, y una voz integrada precalculada. La conversión mantiene una paridad numérica verificada frente a PyTorch: logits con error máximo de 2,6e-02 en fp16 (rango ±15), filas de alineamiento con 1,4e-03, mel del flow con 2,4e-02 y forma de onda del vocoder con 1,7e-02. La innovación principal no está en el entrenamiento sino en el particionado del grafo para que cada etapa sea un artefacto CoreML independiente con buckets fijos de tokens y frames.

## Capacidades

- Síntesis de voz multilingüe en 23 idiomas con un único modelo y tokenizador de grafemas compartido.
- Generación de voz integrada (voz por defecto precalculada) sin necesidad de referencia de audio.
- Clonación de voz a partir de un wav de referencia, aunque requiere preparar la condicionalidad offline en Python con los encoders VoiceEncoder, S3TokenizerV2 y CAMPPlus, que no se incluyen convertidos en este repo.
- Control de generación mediante CFG (classifier-free guidance), penalización de repetición y muestreo min-p/top-p implementados en el runtime anfitrión.
- Salida de filas de atención de alineamiento (`align_attn`) para el analizador de alineamiento en streaming.
- Ejecución completamente local en Apple Silicon, sin llamadas de red.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo exclusivamente TTS.
- No incluye capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- Lectura por voz en aplicaciones iOS: integración del paquete `.mlmodelc` en una app nativa para narrar contenido con la voz integrada, aprovechando el decode con `MLState` a 16,8 ms por paso para mantener una reproducción fluida.
- Asistentes de voz sin conexión en macOS: un asistente de escritorio que convierte respuestas de texto en audio localmente, sin enviar texto del usuario a servidores externos y con cobertura de 23 idiomas para usuarios internacionales.
- Accesibilidad: lectura de pantalla y descripción de interfaces para usuarios con discapacidad visual, ejecutándose en el dispositivo con latencia baja y sin coste por petición.
- Audiolibros y pódcast generados: síntesis por lotes de textos largos divididos en segmentos de hasta 256 tokens de contexto, con el flow en buckets de 500 tokens que producen 1000 frames mel.
- Localización de contenido: generación de pistas de voz en español, francés, alemán, árabe, chino o japonés a partir de un mismo guion, usando el tokenizador de grafemas multilingüe y la voz integrada o una voz clonada preparada offline.
- Prototipado de interfaces conversacionales: pruebas de UX de voz en simuladores iOS y macOS sin infraestructura de servidores, útil para equipos que validan flujos antes de escalar a producción.
- Preprocesado de datos para entrenamiento de ASR: generación de corpus sintéticos multilingües en local para aumentar datasets de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo TTS y la model card solo reporta métricas de paridad numérica y latencia.

| Medición | Resultado |
|---|---|
| Paridad T3 wrappers vs PyTorch fp32 | logits 3,8e-05; filas de alineamiento exactas |
| Paridad T3 CoreML fp16 | logits 2,6e-02 (rango ±15); alineamiento 1,4e-03 |
| Paridad Flow CoreML fp16 | mel máximo 2,4e-02; media 2,7e-03 |
| Paridad HiFT CoreML fp16 | wav máximo 1,7e-02; media 2,6e-04 |
| Round-trip ASR en inglés | transcripción exacta, igual que la línea base PyTorch |
| Latencia decode (KV como tensores) | 38 ms por paso |
| Latencia decode (KV en `MLState`) | 16,8 ms por paso |
| Latencia vocoder HiFT | 0,09 s por llamada |
| Tamano por componente | prefill 977 MB, decode 977 MB, flow 229 MB, HiFT 40 MB, tablas 34 MB |

## Requisitos de hardware

- VRAM o memoria unificada: los pesos fp16 suman aproximadamente 2,2 GB entre los cinco grafos; en Apple Silicon se comparte con la memoria del sistema, por lo que se recomienda al menos 4-6 GB libres para trabajar con holgura.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior) con soporte de CoreML y macOS 15+ o iOS 18+ para la variante con estado. No se distribuyen artefactos para CUDA ni ROCm.
- Cabe en GPUs de consumo Apple: sí, en todos los Mac con M1/M2/M3/M4 y en iPhone/iPad compatibles con iOS 18. No está pensado para GPUs NVIDIA o AMD.
- Despliegue: CoreML nativo a través de la API de Vision/CoreML en macOS e iOS. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Advertencia crítica: no cargar los paquetes T3 con `.cpuOnly`, porque la predicción falla de forma determinista; usar `.cpuAndGPU` o `.all`.
- Latencia estimada: con decode a 16,8 ms por paso y vocoder a 0,09 s por llamada, una frase corta se completa en décimas de segundo en hardware M-series; el throughput exacto en tokens de audio por segundo no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Chatterbox Multilingual CoreML (este) | ~520M en T3 | 256 tokens prefill / 1024 KV | 23 | MIT | CoreML, Apple Silicon |
| ResembleAI/chatterbox (original) | ~520M en T3 | Igual que el base | 23 en variante multilingüe | MIT | PyTorch, multiplataforma con GPU |
| Kokoro TTS | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Piper TTS | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas TTS ligeras no puede completarse con datos verificados en esta información; los valores de modelos como Kokoro o Piper no se han confirmado aquí y no deben tomarse como referencia sin consultar sus fichas oficiales.

## Limitaciones y advertencias

- No incluye la etapa de watermarking de Resemble (Perth) que sí incorpora el pipeline Python original, lo que puede ser un problema de cumplimiento si se exige trazabilidad de audio sintético.
- La clonación de voz requiere preparar las condicionalidades offline en Python; el repo no incluye los encoders VoiceEncoder, S3TokenizerV2 ni CAMPPlus convertidos a CoreML.
- El contexto de texto está limitado a 256 tokens por segmento de prefill; textos más largos deben trocearse en el runtime anfitrión.
- El runtime anfitrión debe implementar por su cuenta la normalización de texto, la tokenización, la combinación CFG, la penalización de repetición, el muestreo, el manejo de EOS, el analizador de alineamiento y el ruido de SineGen y CFM; el paquete CoreML no es autónomo.
- Riesgo de alucinación y artefactos de pronunciación en idiomas con poca representación en el corpus de entrenamiento del modelo base; no se publican métricas de calidad subjetiva (MOS) en esta información.
- Solo funciona en Apple Silicon con versiones recientes de macOS/iOS; no hay ruta de despliegue en Linux, Windows ni servidores con GPU NVIDIA.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base y de las voces de referencia empleadas, especialmente en clonación.
- El número de descargas (157) y de likes (0) indica adopción temprana; la API y los artefactos pueden cambiar sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/chatterbox-multilingual-coreml
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Repositorio de FluidInference: https://github.com/FluidInference
- Pull request de conversión (mobius PR #89): https://github.com/FluidInference/mobius/pull/89
- Rama de trabajo del toolkit: https://github.com/FluidInference/mobius/tree/feat/chatterbox-mtl-coreml
