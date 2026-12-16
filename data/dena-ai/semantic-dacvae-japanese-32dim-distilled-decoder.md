# dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder

## Resumen

Semantic-DACVAE-Japanese-32dim-Distilled-Decoder es un conjunto de decodificadores destilados del códec de audio Aratako/Semantic-DACVAE-Japanese-32dim, el códec utilizado en el sistema de síntesis de voz Irodori-TTS. Lo publica dena-ai bajo licencia MIT. El modelo convierte latentes semánticos de 32 dimensiones a 25 frames por segundo en formas de onda de audio, reduciendo el coste computacional entre 4 y 24 veces respecto al decodificador original.

El paquete incluye cuatro variantes según anchura de red (768 o 384 canales) y frecuencia de muestreo de salida (48 kHz o 24 kHz), con recuentos de parámetros que van de 65,3 M del decodificador original a 6,1 M en la variante más pequeña. Es relevante porque permite desplegar TTS en entornos con recursos limitados manteniendo una calidad subjetiva (UTMOS) prácticamente idéntica al decodificador original en las variantes de anchura 768.

No incluye el codificador: para codificar audio hay que usar el del códec original. El repositorio ocupa 0,2 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador neuronal convolucional (ConvTranspose1d + bloques residuales con activación Snake) |
| Parametros totales | 19,1 M (`w768-48k`), 19,0 M (`w768-24k`), 6,2 M (`w384-48k`), 6,1 M (`w384-24k`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo audio-to-audio; opera sobre latentes de 32 dimensiones a 25 fps) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El decodificador es un módulo PyTorch puro compuesto por una proyección inicial Conv1d de 32 a 1024 canales, una capa introductoria Conv1d de 1024 a la anchura objetivo y cuatro bloques de sobremuestreo con ConvTranspose1d de strides (12, 10, 8, 2) para 48 kHz o (12, 10, 4, 2) para 24 kHz. Cada bloque aplica activación Snake, la convolución transpuesta y tres bloques residuales con dilataciones 1, 3 y 9. La salida final pasa por Snake, Conv1d a un canal y activación Tanh.

El modelo se obtiene por destilación del decodificador del códec original (65,3 M de parámetros, 54,8 GMAC por segundo de audio). Las variantes destiladas reducen el coste a 13,8 GMAC/s (`w768-48k`), 9,1 GMAC/s (`w768-24k`), 3,5 GMAC/s (`w384-48k`) y 2,3 GMAC/s (`w384-24k`). No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si se emplearon técnicas de refuerzo o preferencias.

## Capacidades

- Decodificación de latentes de audio de 32 dimensiones a 25 fps en formas de onda de 48 kHz o 24 kHz.
- Sustitución directa del decodificador en el runtime de Irodori-TTS (solo las variantes de 48 kHz).
- Las variantes de 24 kHz generan únicamente frecuencias por debajo de 12 kHz.
- Integración como módulo PyTorch independiente mediante `from_pretrained`.
- No incluye codificador; requiere el códec original para codificar audio de entrada.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un vocoder, no un LLM).
- Capacidad multilingüe limitada al japonés según la model card.

## Casos de uso

- Síntesis de voz en producción con Irodori-TTS: sustituir el decodificador original por `w768-48k` reduce el coste de decodificación de 54,8 a 13,8 GMAC/s manteniendo UTMOS de 3,065 frente a 3,071 del original, útil en servicios de TTS en tiempo real.
- Despliegue en dispositivos con recursos limitados: la variante `w384-24k` (6,1 M de parámetros, 2,3 GMAC/s) permite ejecutar decodificación de voz en CPU o GPUs de gama baja para aplicaciones de asistencia por voz en japonés.
- Telefonía y atención al cliente automatizada: la variante de 24 kHz cubre el ancho de banda telefónico (hasta 12 kHz) con un coste computacional mínimo, adecuada para sistemas IVR en japonés.
- Generación de audio para contenidos pregrabados: `w384-48k` (3,5 GMAC/s) ofrece salida a 48 kHz con UTMOS de 2,990, suficiente para locuciones no críticas donde prima el rendimiento.
- Investigación en códecs de audio: servir como referencia de destilación de decodificadores DACVAE y comparar calidad frente a coste computacional.
- Integración en pipelines de audio-to-audio: al ser un módulo PyTorch estándar, puede insertarse en flujos de re-síntesis o conversión de voz que ya dispongan de latentes del códec original.

## Benchmarks y rendimiento

Evaluación sobre 266 clips reservados (latentes generados por Irodori-TTS y latentes codificados de voz real):

| Decoder | UTMOS ↑ |
|---|---|
| Original decoder | 3.071 |
| `w768-48k` | 3.065 |
| `w768-24k` | 3.074 |
| `w384-48k` | 2.990 |
| `w384-24k` | 3.007 |

UTMOS calculado con UTMOS22 strong a 16 kHz, por lo que no refleja frecuencias por encima de 8 kHz. A anchura 768 la calidad es equivalente al original; a anchura 384 baja aproximadamente 0,07 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para todas las variantes (6-19 M de parámetros en fp32 rondan 25-80 MB de pesos, más buffers de activación).
- GPU recomendadas: cualquier GPU con soporte CUDA; el modelo es lo bastante pequeño para ejecutarse en GPUs de gama baja (GTX 1650, RTX 3050) y en CPU.
- Cabe en cualquier GPU consumer actual y en la mayoría de CPUs modernas para uso en tiempo real.
- Opciones de despliegue: PyTorch nativo (el código de ejemplo carga los pesos con `safetensors.torch.load_file`), o integrado en el runtime de Irodori-TTS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un vocoder).
- Latencia y throughput: no disponibles en la información proporcionada; el coste computacional indicado (2,3-13,8 GMAC por segundo de audio) sugiere capacidad de tiempo real en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | GMAC/s | UTMOS | Licencia |
|---|---|---|---|---|---|
| Decodificador original (Semantic-DACVAE-Japanese-32dim) | 65,3 M | 48 kHz | 54,8 | 3,071 | MIT (códec base) |
| `w768-48k` | 19,1 M | 48 kHz | 13,8 | 3,065 | MIT |
| `w768-24k` | 19,0 M | 24 kHz | 9,1 | 3,074 | MIT |
| `w384-48k` | 6,2 M | 48 kHz | 3,5 | 2,990 | MIT |
| `w384-24k` | 6,1 M | 24 kHz | 2,3 | 3,007 | MIT |

No se dispone de comparación con decodificadores de otros códecs (EnCodec, SoundStream, DAC) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés según la model card; no hay evidencia de generalización a otros idiomas.
- No incluye codificador: es obligatorio usar el codificador del códec original Aratako/Semantic-DACVAE-Japanese-32dim.
- Las variantes de 24 kHz eliminan contenido por encima de 12 kHz, lo que puede ser audible en música o voces con armónicos agudos.
- UTMOS se calcula a 16 kHz y no evalúa la banda 8-24 kHz, por lo que la calidad percibida en 48 kHz puede diferir de la métrica.
- Las variantes de anchura 384 pierden aproximadamente 0,07 puntos de UTMOS frente al original.
- El decodificador original tiene un módulo de watermarking deshabilitado; no se indica si las versiones destiladas lo incorporan.
- Riesgo de artefactos en latentes fuera de distribución (audio no japonés o latentes de otros códecs).
- Licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del códec base y de Irodori-TTS.

## Enlaces

- Hugging Face: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- README en japonés: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder/blob/main/README_JA.md
- Códec base: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- SpeechMOS (UTMOS22 strong): https://github.com/tarepan/SpeechMOS
