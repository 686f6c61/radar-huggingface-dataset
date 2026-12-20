# AILogDev/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-CoreML

## Resumen

Semantic-DACVAE-Japanese-32dim-Fast-Decoder-CoreML es la conversión a Core ML del decodificador rápido del sistema Irodori TTS v5, un modelo de audio-a-audio que transforma características semánticas de voz en audio PCM a 24 kHz. Lo publica AILogDev como port comunitario del modelo original de Aratako (Semantic-DACVAE-Japanese-32dim-Fast-Decoder), orientado a ejecutarse en el Apple Neural Engine de iPhone (iOS 18+) y Mac con Apple Silicon (macOS 15+).

El modelo no realiza síntesis de texto a voz por sí solo: es únicamente el decodificador, y necesita un modelo base de Irodori TTS v5 (Small MF en INT8/FP16 o DeNA PDD2) para generar las características intermedias a partir del texto en japonés. Su función es ofrecer una variante de 24 kHz con un decodificador adicional de unos 38 MB compartido entre los tres modelos base, frente a la salida estándar de 48 kHz que no requiere complemento.

Es relevante porque permite TTS japonés completamente offline en dispositivos Apple con aceleración por Neural Engine, empaquetado en grafos FP16 de 64 y 128 frames con verificación de integridad (SHA-256) y reconstrucción de onda mediante Accelerate. La licencia MIT del original se mantiene en el port.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador DACVAE semántico (audio-to-audio), convertido a Core ML FP16 para Apple Neural Engine |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de 64 y 128 frames) |
| Tipos de cuantización | FP16 (grafos Core ML); los modelos base asociados ofrecen INT8 y FP16 |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete `ane/` con dos grafos FP16 de 64 y 128 frames) |

## Arquitectura y entrenamiento

El modelo es un decodificador de un códec neuronal de audio (DACVAE, variante semántica de 32 dimensiones) que reconstruye waveform a 24 kHz a partir de características latentes generadas por Irodori TTS v5. La conversión a Core ML se ha hecho en FP16 para aprovechar el Apple Neural Engine, con dos grafos especializados según el número de frames (64 y 128). La reconstrucción de la onda se completa en el cliente con Accelerate.

No se dispone de información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. El modelo original procede de Aratako y se documenta en el Irodori-TTS v5 Technical Report (arXiv:2612.20156, 2026). El port incluye `provenance.json` con la revisión de origen y el SHA-256 de los pesos originales, y `DecoderFiles.json` con rutas, tamaños y hashes de los ficheros distribuidos.

## Capacidades

- Conversión de características semánticas de voz a audio PCM a 24 kHz (audio-to-audio).
- Ejecución en Apple Neural Engine en iPhone (iOS 18+) y Mac con Apple Silicon (macOS 15+).
- Funcionamiento completamente offline una vez descargado el modelo.
- Compatible con los tres modelos base de Irodori TTS v5: Small MF (INT8/FP16) y DeNA PDD2.
- Decodificador compartido de aproximadamente 38 MB entre todos los modelos base.
- Verificación de integridad de ficheros mediante SHA-256 y manifiesto incluido.
- Reconstrucción de waveform mediante Accelerate en el Swift Package v0.5.0.
- No soporta tool calling, agentes, visión ni otras modalidades: es exclusivamente un decodificador de audio.
- No realiza texto a voz por sí mismo; requiere un modelo base de Irodori TTS v5.

## Casos de uso

- Síntesis de voz japonesa offline en iPhone: integrado en la app de ejemplo v0.5.0, el usuario instala Small MF o PDD2 y descarga el Fast Decoder para obtener salida a 24 kHz sin conexión, útil en apps de accesibilidad o lectura de textos en japonés.
- Comparación de calidad y latencia frente a la salida estándar de 48 kHz: con el mismo texto y seed, el usuario puede alternar entre "Fast Decoder · 24 kHz" y "Estándar · 48 kHz" para evaluar diferencias auditivas y de rendimiento en el dispositivo.
- Generación de WAV en Swift: el Swift Package v0.5.0 permite producir ficheros WAV de 24 kHz desde una app macOS o iOS, integrándolo en pipelines de audio locales.
- Aplicaciones de lectura en japonés para dispositivos Apple: el decodificador se comparte entre los tres modelos base, por lo que una sola descarga de 38 MB sirve para distintos perfiles de voz y modelos de síntesis.
- Prototipado de TTS en edge sin servidor: al ejecutarse en Neural Engine y no requerir red, encaja en escenarios de privacidad donde la voz no debe salir del dispositivo.
- Evaluación de ports Core ML de códecs de audio: el repositorio incluye `provenance.json` y hashes, lo que facilita auditar la fidelidad de la conversión respecto a los pesos originales en flujos de investigación.
- Integración en apps de doblaje o narración en japonés: el decodificador permite reconstruir audio a 24 kHz a partir de latentes generados por los modelos base, con coste adicional reducido (unos 38 MB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona un apartado de "demo y mediciones" en el README del Swift Package v0.5.0, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- Decodificador adicional de aproximadamente 38 MB en FP16.
- Ejecución en Apple Neural Engine: iPhone con iOS 18 o superior y Mac con Apple Silicon y macOS 15 o superior.
- No está pensado para GPU NVIDIA ni para despliegue en servidores x86; es un artefacto Core ML específico de Apple.
- No cabe en GPUs consumer de PC porque el formato es Core ML, no GGUF ni safetensors.
- Opciones de despliegue: Swift Package v0.5.0 (Xcode), app de ejemplo v0.5.0, Core ML en iOS/macOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Semantic-DACVAE-Japanese-32dim-Fast-Decoder-CoreML (este) | Decodificador Core ML FP16 | 24 kHz | Apple Neural Engine (iOS 18+, macOS 15+) | MIT | Hugging Face, Core ML |
| Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder | Decodificador original | 24 kHz (según model card del original) | Genérica (formato original no Core ML) | MIT | Hugging Face |
| Irodori-TTS-v5-Small-MF-CoreML | Modelo base TTS (INT8/FP16) | 48 kHz estándar | Apple Neural Engine | no disponible | Hugging Face |
| Irodori-TTS-v5-Small-PDD-CoreML | Modelo base TTS (PDD2) | 48 kHz estándar | Apple Neural Engine | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo japonés: el modelo está entrenado y etiquetado para `ja`; no se documenta soporte multilingüe.
- No es un TTS completo: requiere un modelo base de Irodori TTS v5 (Small MF o PDD2); sin él no puede generar voz desde texto.
- Plataforma restringida: solo Core ML en Apple Neural Engine (iOS 18+, macOS 15+); no hay pesos en safetensors ni GGUF para otros entornos.
- Salida a 24 kHz: la calidad es inferior a la salida estándar de 48 kHz; el autor recomienda comparar con el mismo texto y seed.
- Repo con 0 descargas y 0 likes en el momento de la consulta; el proyecto es reciente y comunitario, no oficial de Aratako.
- Riesgo de uso indebido en clonación de voz: el propio autor advierte de obtener permiso explícito antes de reproducir la voz de otra persona.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad objetivas en la información disponible.
- Dependencia de la app/Swift Package v0.5.0 y del decodificador v0.1.0 con verificación de hashes; cambios de versión pueden romper la integración.
- Licencia MIT del original: permite uso comercial, pero deben conservarse los avisos de copyright y las notas de terceros incluidas en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AILogDev/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-CoreML
- Modelo base original: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder
- Revisión de origen citada: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder/tree/07a777cadedefe89c69a542abf3299b9f90e98c0
- Repositorio GitHub: https://github.com/Corvelis/irodori-tts-coreml
- Documentación v0.5.0 (japonés): https://github.com/Corvelis/irodori-tts-coreml/blob/v0.5.0/docs/V5.md
- Documentación v0.5.0 (inglés): https://github.com/Corvelis/irodori-tts-coreml/blob/v0.5.0/docs/V5.en.md
- README v0.5.0 (demo y mediciones): https://github.com/Corvelis/irodori-tts-coreml/blob/v0.5.0/README.md
- Modelo base Small MF Core ML: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-MF-CoreML
- Modelo base DeNA PDD2 Core ML: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML
- Informe técnico Irodori-TTS v5: https://arxiv.org/abs/2612.20156
- Licencia en el repo: https://huggingface.co/AILogDev/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-CoreML/blob/v0.1.0/LICENSE
- Notas de conversión: https://huggingface.co/AILogDev/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-CoreML/blob/v0.1.0/NOTICE
- Avisos de terceros: https://huggingface.co/AILogDev/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-CoreML/tree/v0.1.0/LICENSES
