# moonbox-dev/hibiki-zero-3b-MLX

## Resumen

Hibiki-Zero 3B (MLX) es una conversión al formato MLX del modelo Kyutai Hibiki-Zero 3B, un sistema de traducción simultánea de voz a voz (speech-to-speech) desarrollado originalmente por Kyutai. El modelo toma audio de entrada en francés, español, portugués o alemán y genera audio en inglés en tiempo real, preservando la voz del hablante original. La conversión la publica moonbox-dev bajo licencia CC-BY-4.0 y no implica reentrenamiento ni ajuste fino: es una transformación de pesos para hacer el modelo ejecutable en hardware Apple Silicon mediante el framework MLX.

El modelo resuelve el problema del doblaje y la interpretación simultánea automatizada: en lugar de transcribir y luego sintetizar (pipeline en cascada), opera directamente audio-a-audio, lo que reduce latencia y preserva características prosódicas y tímbricas del hablante. Con 3.000 millones de parámetros, se sitúa en un rango manejable para inferencia local en equipos con memoria unificada, y su naturaleza "zero" (sin retardos de lookahead configurables) lo orienta a escenarios de traducción en directo.

La relevancia actual radica en la combinación de tres factores: es un modelo abierto (CC-BY-4.0) de traducción simultánea de voz, está empaquetado en cuantizaciones MLX de 8, 6 y 4 bits (4,13 GB, 3,46 GB y 2,79 GB respectivamente) y permite desplegar doblaje en tiempo real en un Mac sin depender de servicios en la nube. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada en la model card proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kyutai Hibiki-Zero 3B; detalles internos no especificados en la información disponible) |
| Parámetros totales | 3.000 millones (3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine, group size 64: 8 bits (4,13 GB), 6 bits (3,46 GB), 4 bits (2,79 GB); capas lineales 2D cuantizadas, embeddings, norms, codecs, vocoders y heads en precisión completa |
| Idiomas soportados | Entrada: francés, español, portugués, alemán. Salida: inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Se sabe que Hibiki-Zero 3B es un modelo de traducción simultánea de voz a voz desarrollado por Kyutai, con 3.000 millones de parámetros y un pipeline nativo audio-a-audio: recibe una señal de audio y emite directamente audio traducido, sin pasar por texto intermedio. El calificativo "zero" en el nombre hace referencia a la variante sin retardos de planificación (zero-lookahead), orientada a traducción simultánea en tiempo real. La conversión de moonbox-dev no reentrena ni ajusta los pesos: únicamente transforma los tensores del checkpoint original en PyTorch bf16 (revisión `73175ce6243f8ad66b2138b0264a80044b35c1bd`) al formato MLX con cuantización affine de grupo 64.

La cuantización aplicada es selectiva: solo se cuantizan las capas lineales 2D, mientras que los embeddings, las capas de normalización, los codecs de audio, los vocoders y las cabezas de salida se mantienen en precisión completa. Esta decisión de diseño busca preservar la calidad de la reconstrucción de audio y de la representación de voz, que es sensible a la cuantización agresiva. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Traducción simultánea de voz a voz (speech-to-speech) en tiempo real desde francés, español, portugués y alemán hacia inglés.
- Preservación de la voz del hablante: mantiene el timbre y las características prosódicas del audio original en la salida.
- Procesamiento nativo audio-a-audio, sin transcripción intermedia ni síntesis en cascada.
- Orientado a doblaje automatizado y a interpretación en directo.
- Ejecución local en Apple Silicon mediante MLX, con cuantizaciones de 4, 6 y 8 bits.
- No se documentan capacidades de tool calling, agentes, visión, matemáticas ni razonamiento multi-paso; el modelo está especializado exclusivamente en traducción de voz.
- Capacidades multilingües limitadas a los cuatro idiomas de entrada y el inglés como salida.

## Casos de uso

- Doblaje de vídeo y pódcast: el modelo traduce directamente la pista de voz de un hablante francés, español, portugués o alemán a inglés conservando su timbre, lo que permite generar versiones dobladas sin contratar actores de voz ni ejecutar un pipeline de transcripción-síntesis separado.
- Interpretación simultánea en reuniones: integrado en una aplicación de videoconferencia en un Mac, el modelo puede traducir en tiempo real la intervención de un participante hacia inglés, aprovechando su naturaleza audio-a-audio para minimizar la latencia percibida.
- Subtitulado y localización de contenido educativo: para cursos o webinars en español o portugués destinados a audiencias anglófonas, el modelo genera una pista de audio traducida que mantiene la voz del ponente, mejorando la experiencia frente a subtítulos de solo texto.
- Atención al cliente multilingüe: en un centro de soporte con agentes hispanohablantes o germanoparlantes, el modelo puede doblar en directo la conversación hacia inglés para clientes que solo hablan ese idioma, sin necesidad de agentes bilingües.
- Accesibilidad en eventos en vivo: traducción simultánea de ponencias presenciales o retransmitidas, con la ventaja de que el público anglófono escucha la voz del ponente original traducida, no una voz sintética genérica.
- Investigación en traducción de voz: al ser un modelo abierto en formato MLX, sirve como base para experimentos de evaluación de traducción simultánea, comparación de cuantizaciones (4/6/8 bits) y estudio de preservación de hablante en hardware de consumo Apple.
- Prototipado local sin nube: desarrolladores que necesitan probar funcionalidades de doblaje en un Mac sin enviar audio sensible a servicios externos, gracias a las builds de 2,79-4,13 GB que caben en memoria unificada de equipos de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,79 GB (4 bits), 3,46 GB (6 bits) y 4,13 GB (8 bits) solo para los pesos; hay que añadir la memoria del runtime MLX, los codecs de audio y los buffers de inferencia, por lo que en la práctica conviene disponer de al menos el doble de la cifra de pesos.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada. La librería `mlx` está diseñada específicamente para este hardware.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable directamente, ya que el formato MLX no se ejecuta en CUDA; para esas GPU habría que usar el checkpoint original en PyTorch de Kyutai.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: las builds de 4 y 6 bits caben holgadamente en Mac con 16 GB de memoria unificada; la de 8 bits requiere idealmente 16-24 GB para operar con margen.
- Opciones de despliegue: MLX (librería `mlx` y `mlx-lm`/utilidades de audio según corresponda), con posibilidad de ejecución local en macOS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta build MLX.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de traducción simultánea, el diseño busca baja latencia, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hibiki-Zero 3B (MLX, esta ficha) | 3B | Entrada FR/ES/PT/DE → salida EN | MLX safetensors (4/6/8 bits) | CC-BY-4.0 | Conversión de moonbox-dev; ejecución en Apple Silicon |
| Kyutai Hibiki-Zero 3B (PyTorch bf16) | 3B | Entrada FR/ES/PT/DE → salida EN | PyTorch safetensors bf16 | CC-BY-4.0 | Modelo base original; requiere GPU o CPU con PyTorch |
| Modelos de traducción speech-to-speech de Meta (Seamless) | no disponible en esta ficha | no disponible | no disponible | no disponible | Alternativa de la misma categoría; datos no verificados en la información disponible |
| Pipelines en cascada (Whisper + NMT + TTS) | variable | amplio | variable | variable | Mayor latencia y pérdida de prosodia frente a audio-a-audio |

La comparación directa con alternativas concretas no puede completarse con rigor porque la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos competidores. La diferencia principal frente al checkpoint original es el formato y la cuantización: misma arquitectura y pesos, distinto runtime (MLX vs PyTorch) y menor huella de memoria a costa de posible pérdida de calidad en 4 y 6 bits.

## Limitaciones y advertencias

- Solo traduce hacia inglés: no genera salida en francés, español, portugués ni alemán, lo que limita su uso a audiencias anglófonas.
- Idiomas de entrada restringidos a cuatro (FR, ES, PT, DE); no se documenta soporte para otras lenguas.
- La cuantización a 4 y 6 bits puede degradar la calidad de la voz sintetizada y la fidelidad de la traducción; la build de 8 bits es la más conservadora.
- Riesgo de alucinación y de errores de traducción en audio con ruido, acentos marcados, solapamiento de hablantes o terminología especializada; no se aportan métricas de calidad (BLEU, ASR-WER, MOS) que permitan cuantificar el riesgo.
- No se documentan sesgos demográficos, de género o de acento; al ser un modelo de voz, existe riesgo de peor rendimiento con determinados perfiles de hablante.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base original de Kyutai por si añaden restricciones adicionales.
- La build MLX solo se ejecuta en Apple Silicon; no es portable a CUDA ni a CPU x86 sin reconvertir.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es una conversión reciente y poco validada por la comunidad, por lo que la robustez en producción no está contrastada.
- No se especifican requisitos de latencia ni límites de longitud de audio; para emisiones largas habrá que gestionar el streaming por segmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/hibiki-zero-3b-MLX
- Modelo base original: https://huggingface.co/kyutai/hibiki-zero-3b-pytorch-bf16
- Revisión del modelo base: `73175ce6243f8ad66b2138b0264a80044b35c1bd`
- Kyutai (organización): https://huggingface.co/kyutai
- Moonbox (autor de la conversión): https://huggingface.co/moonbox-dev
- Framework MLX: https://github.com/ml-explore/mlx
