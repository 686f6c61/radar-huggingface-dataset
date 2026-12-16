# ifritJP/Irodori-TTS-v5-Small-PDD-2step-GGUF

## Resumen

Irodori-TTS-v5-Small-PDD-2step-GGUF es una cuantización en formato GGUF (Q8_0) del modelo de síntesis de voz Irodori-TTS-v5-Small-PDD-2step, desarrollado originalmente por Aratako y destilado por DeNA mediante Parallel Decoding Distillation (PDD). El modelo base es un sistema text-to-speech japonés de 1.279.639.972 parámetros que combina un DiT (Diffusion Transformer) destilado a 2 pasos, un codificador de texto basado en ModernBERT japonés y un códec de audio Semantic-DACVAE-Japanese-32dim.

La particularidad de esta ficha es que el GGUF está específicamente adaptado para el motor de inferencia en navegador irodori-wasm (WASM SIMD), no para speech.cpp, irodori-cpu ni llama.cpp. El autor, ifritJP, ha añadido extensiones propietarias al layout GGUF (`irodori-tts.flow = "pdd"` y cabezas de salida por paso) que lo hacen incompatible con otros runtimes. El modelo soporta clonación de voz por referencia y diseño de voz mediante descripción textual, y su destilación a 2 pasos permite una aceleración de aproximadamente 7,6 veces frente a la versión de 40 pasos en modo Voice Design.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con destilación PDD a 2 pasos, encoder de texto ModernBERT-ja-310m, códec Semantic-DACVAE-Japanese-32dim |
| Parametros totales | 1.279.639.972 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (archivo único GGUF) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0), 1.658.412.896 bytes |

## Arquitectura y entrenamiento

El modelo es una arquitectura híbrida para síntesis de voz: un Diffusion Transformer (DiT) que genera representaciones latentes de audio, condicionado por un encoder de texto (ModernBERT-ja-310m) y por un encoder de hablante/caption, junto con un duration predictor y el códec de audio Semantic-DACVAE-Japanese-32dim. La innovación principal es la destilación PDD (Parallel Decoding Distillation) aplicada por DeNA sobre el DiT original de Aratako, reduciendo el número de pasos de difusión de 40 a 2. El sampling utiliza una rejilla temporal coseno (t = 1, 0.7071, 0) y cada paso ejecuta un único forward condicional sin CFG (guidance), ya que la guía está destilada en los pesos. El GGUF incluye cabezas de salida específicas por paso.

Los pesos del DiT se sustituyen por los de la versión PDD-2step; el resto de componentes (text encoder, speaker/caption encoder, duration predictor, codec) se copian del GGUF Q8_0 de sakasegawa/Irodori-TTS-v5-Small-GGUF. La conversión se realiza con el script `tools/pdd_to_gguf.py` de irodori-wasm y es determinista (mismo SHA-256 al re-ejecutar). No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto.
- Clonación de voz mediante audio de referencia.
- Voice Design: especificación del timbre de voz mediante descripción textual.
- Destilación a 2 pasos de difusión (sin CFG) para baja latencia.
- Ejecución en navegador mediante WASM SIMD (motor irodori-wasm).
- Soporte de cuantización Q8_0 con pesos en un único archivo GGUF.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en aplicaciones web sin servidor: el modelo se ejecuta en el navegador mediante irodori-wasm con WASM SIMD, permitiendo TTS en cliente sin enviar texto a un backend y con RTFx de 6,6 a 6,8 en Node con 12 hilos.
- Lectura de contenido japonés en tiempo real: con 2 pasos de difusión y un tiempo de síntesis de 5,8 a 6,0 segundos para 39,6 segundos de audio (5 frases), es adecuado para lectura de artículos, subtítulos o notificaciones en japonés.
- Voice Design para prototipado de personajes: la descripción textual del timbre permite generar voces sintéticas sin necesidad de grabaciones de referencia, útil en videojuegos y contenido interactivo.
- Clonación de voz con consentimiento: para locuciones personalizadas en las que el usuario aporta su propia referencia de audio, con las restricciones éticas del modelo base.
- Asistentes de accesibilidad en japonés: integración en lectores de pantalla o interfaces web que requieran TTS local en el navegador.
- Evaluación de pipelines de TTS destilado: como referencia para comparar latencia y calidad frente a la versión de 40 pasos o la variante MF de 4 pasos.
- Generación de audio para pruebas automatizadas: el determinismo de la conversión y la ejecución local facilitan la integración en tests de CI.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (irodori-wasm, WASM SIMD, int8, 12 hilos, medido en Node):

| Modelo | Pasos | Tiempo de síntesis (5 frases, 39,6 s de audio) | RTFx |
|---|---|---|---|
| v5-Small-MF (sakasegawa Q8_0) | 4 | 7,2–7,4 s | 5,3–5,5 |
| v5-Small-PDD-2step (este archivo) | 2 | 5,8–6,0 s | 6,6–6,8 |

- En modo Voice Design, frente a v5-Small de 40 pasos: RTFx 6,3 frente a 0,83 (aproximadamente 7,6 veces más rápido).
- La mayor parte del tiempo la consume el códec, por lo que la reducción frente a MF de 4 pasos es de aproximadamente un 20 %.
- La model card indica que la similitud de hablante y la calidad de audio son ligeramente inferiores a las del modelo original.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- Tamaño del archivo GGUF: 1.658.412.896 bytes (aproximadamente 1,7 GB), lo que implica un requisito de memoria en torno a 2 GB para cargar los pesos Q8_0.
- Ejecución prevista en navegador con WASM SIMD e int8, con 12 hilos en las mediciones publicadas.
- No se especifican GPU recomendadas en la información disponible; el modelo está orientado a ejecución CPU/WASM.
- No cabe en el formato estándar de llama.cpp ni speech.cpp: solo es compatible con irodori-wasm.
- Opciones de despliegue: irodori-wasm (navegador, WASM SIMD). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: RTFx de 6,6 a 6,8 en Node con WASM SIMD, int8 y 12 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-PDD-2step GGUF (este) | 1.279.639.972 | 2 | no disponible | MIT | GGUF para irodori-wasm |
| Irodori-TTS-v5-Small-MF GGUF (sakasegawa) | no disponible | 4 | no disponible | MIT | GGUF Q8_0 |
| Irodori-TTS-v5-Small (original, 40 pasos) | no disponible | 40 | no disponible | MIT | pesos originales |
| Irodori-TTS-v5-Small-PDD-2step (dena-ai) | no disponible | 2 | no disponible | MIT | safetensors |

## Limitaciones y advertencias

- El GGUF es exclusivo de irodori-wasm: no se puede cargar en speech.cpp, irodori-cpu ni llama.cpp debido a las extensiones del layout (`irodori-tts.flow = "pdd"` y cabezas por paso).
- Solo soporta japonés; no hay capacidades multilingües documentadas.
- La calidad de audio y la similitud de hablante son ligeramente inferiores a las del modelo original según la model card.
- Riesgo de alucinación en la pronunciación o prosodia no cuantificado en la información disponible.
- Restricciones éticas del modelo base: prohibido clonar o suplantar voces sin consentimiento explícito; prohibido generar deepfakes o desinformación; las voces generadas solo por descripción pueden parecerse accidentalmente a personas reales.
- Licencia MIT para los pesos, pero el códec deriva de facebook/dacvae-watermarked (Apache 2.0) y el text encoder de sbintuitions/modernbert-ja-310m (MIT); deben respetarse las condiciones de cada componente.
- El autor declina responsabilidad por el mal uso; el usuario debe verificar el cumplimiento legal en su jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/ifritJP/Irodori-TTS-v5-Small-PDD-2step-GGUF
- Modelo base PDD-2step (dena-ai): https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step
- Modelo base original (Aratako): https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Códec Semantic-DACVAE-Japanese-32dim: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Motor irodori-wasm: https://github.com/ifritJP/irodori-wasm
- Repositorio Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- GGUF de referencia (sakasegawa): https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-GGUF
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Text encoder ModernBERT-ja-310m: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Códec base facebook/dacvae-watermarked: https://huggingface.co/facebook/dacvae-watermarked
