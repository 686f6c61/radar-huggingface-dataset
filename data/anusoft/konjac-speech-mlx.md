# anusoft/konjac-speech-mlx

## Resumen

Konjac Speech MLX es un paquete de modelos de voz empaquetados para el runtime MLX de Apple, publicado por el usuario anusoft bajo el identificador `anusoft/konjac-speech-mlx`. No es un modelo entrenado desde cero, sino una recopilación de checkpoints de terceros convertidos a MLX y reorganizados para su uso en una aplicación iOS (el "Konjac model manager"): ocho variantes de voz (cuatro de reconocimiento automático del habla Qwen3-ASR, tres de síntesis Qwen3-TTS y el modelo Marvis TTS de 250 M) junto con dos checkpoints de texto Qwen3 independientes (0,6 B y 1,7 B en cuantización 4 bits) destinados a investigación.

El repositorio tiene un tamaño de 12,6 GB y reúne pesos en formato safetensors optimizados para ejecución en silicio de Apple, con cuantizaciones de 4 y 8 bits. La ficha es relevante para desarrolladores que quieran desplegar ASR y TTS en dispositivos iOS sin depender de servicios en la nube, aunque conviene señalar que el autor no ha realizado entrenamiento adicional: el valor del paquete está en el empaquetado, la conversión y la gestión de dependencias (tokenizadores, códecs de voz, tablas rotacionales precomputadas).

La licencia del conjunto es doble (Apache 2.0 para los packs Qwen y Marvis, CC BY 4.0 para el tokenizador Mimi de Kyutai), y el modelo no publica pipeline, idiomas ni métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3 para ASR/TTS/texto; Marvis TTS para síntesis) |
| Parametros totales | No disponible como cifra única; componentes de 0,25 B a 1,7 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits y 8 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (packs Qwen y Marvis) y CC BY 4.0 (tokenizador Mimi) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El paquete agrupa checkpoints basados en transformer. Los componentes Qwen3-ASR (0,6 B y 1,7 B, en 4 y 8 bits) y Qwen3-TTS (0,6 B y 1,7 B en 4 bits) provienen del equipo Qwen y fueron convertidos a MLX por mlx-community y aufklarer. El componente Marvis TTS (250 M, 8 bits) proviene de Marvis AI e incluye cuatro prompts de voz originales. Los dos checkpoints de texto Qwen3 (0,6 B y 1,7 B, 4 bits) son independientes y se ofrecen para investigación, separados del proveedor de traducción de Apple.

No se realizó entrenamiento adicional. Las modificaciones documentadas son de empaquetado: donde faltaba `tokenizer.json` se ensambló a partir del vocabulario, merges y tokens especiales suministrados; el pack compacto de TTS de aufklarer combina los pesos base con el códec de voz de 0,6 B de mlx-community omitiendo el codificador de referencia y su configuración, mientras que las dos variantes TTS completas conservan sus códecs originales; y para el cargador MLX Swift fijado, el checkpoint Marvis incluye las tablas seno y coseno de posición rotacional precomputadas a partir de su configuración. Los pesos aprendidos no se modificaron. El tokenizador acústico Mimi de Moshi (Kyutai) se reproduce sin cambios desde `kyutai/moshiko-pytorch-bf16`, y solo se necesita `tokenizer-e351c8d8-checkpoint125.safetensors`; el modelo de lenguaje Moshi queda excluido.

## Capacidades

- Reconocimiento automático del habla (ASR) en cuatro variantes: Qwen3-ASR 0,6 B y 1,7 B, cada una en 4 y 8 bits.
- Síntesis de voz (TTS) en tres variantes: Qwen3-TTS 0,6 B y 1,7 B en 4 bits, y Marvis TTS 250 M en 8 bits con cuatro prompts de voz.
- Generación de texto y razonamiento con dos checkpoints Qwen3 (0,6 B y 1,7 B, 4 bits) para investigación.
- Ejecución local en dispositivos Apple mediante MLX (incluido MLX Swift para iOS).
- Gestión de packs mediante un `packs.json` raíz con recuentos exactos de bytes y hashes SHA-256.
- Soporte de códec de voz Mimi para el componente Marvis TTS.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de ASR ni modo de razonamiento explícito.

## Casos de uso

- Dictado y transcripción en iOS: los packs Qwen3-ASR de 0,6 B en 4 bits permiten transcribir voz a texto en el dispositivo con una huella de memoria reducida, sin enviar audio a servidores externos.
- Asistentes de voz offline: combinando Qwen3-ASR para la entrada y Qwen3-TTS o Marvis TTS para la salida se construye un bucle de conversación por voz completamente local en un iPhone o iPad.
- Lectura de textos en voz alta: Qwen3-TTS 1,7 B en 4 bits puede sintetizar respuestas de una aplicación (notificaciones, artículos, mensajes) con calidad superior a la de un TTS ligero.
- Accesibilidad: Marvis TTS 250 M en 8 bits, con sus cuatro prompts de voz, es adecuado para lectores de pantalla y aplicaciones de accesibilidad que requieren voces variadas con bajo consumo.
- Investigación de modelos de voz en Apple Silicon: los checkpoints Qwen3 de texto (0,6 B y 1,7 B) sirven para experimentar con cuantización 4 bits en MLX y comparar calidad frente a los modelos completos.
- Integración en pipelines de aplicaciones nativas: el `packs.json` con hashes SHA-256 y recuentos de bytes facilita la verificación de integridad y la instalación reproducible de los packs en el gestor de modelos Konjac.
- Prototipado de traducción y transcripción combinadas: los checkpoints de texto Qwen3 pueden alimentar tareas de posprocesado (puntuación, resumen) sobre las transcripciones ASR, aunque el proveedor de traducción de Apple es independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible como cifra oficial; por tamaño de componentes, los packs de 0,6 B en 4 bits ocupan del orden de cientos de MB y los de 1,7 B en 4 bits alrededor de 1 GB, mientras que el repositorio completo suma 12,6 GB.
- GPU recomendadas: hardware Apple con soporte MLX (chips de la serie M); no se documentan requisitos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: diseñado específicamente para Apple Silicon (Mac, iPhone, iPad); no está pensado para RTX 4090 ni A100/H100.
- Opciones de despliegue: runtime MLX y MLX Swift (cargador fijado para iOS); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Konjac Speech MLX (este paquete) | 0,25 B a 1,7 B por componente | No disponible | No disponible | Apache 2.0 / CC BY 4.0 | Hugging Face (MLX) |
| Qwen3-ASR / Qwen3-TTS (mlx-community) | 0,6 B y 1,7 B | No disponible | No disponible | Apache 2.0 | Hugging Face (MLX) |
| Marvis TTS 250 M (Marvis AI) | 250 M | No disponible | No disponible | Apache 2.0 | Hugging Face (MLX) |
| Moshi / Mimi (Kyutai) | No disponible | No disponible | No disponible | CC BY 4.0 (tokenizador) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo original: es un paquete de conversiones y reempaquetado de checkpoints de terceros, sin entrenamiento adicional; la calidad depende íntegramente de los modelos base.
- Idiomas soportados no documentados en la información disponible; no se puede asumir cobertura multilingüe.
- Longitud de contexto no disponible para ninguno de los componentes.
- Riesgo de alucinación y errores de transcripción/síntesis no cuantificado al no haber benchmarks publicados.
- La licencia es doble: Apache 2.0 para los packs Qwen y Marvis, y CC BY 4.0 para el tokenizador Mimi; hay que respetar la atribución de Kyutai y las condiciones de cada componente por separado.
- El modelo Marvis TTS requiere el tokenizador Mimi en el directorio Kyutai adyacente; una instalación incompleta rompe la síntesis.
- Hay que preservar las carpetas anidadas al instalar y sustituir la barra de cada identificador upstream por un guion bajo para localizar su directorio.
- El modelo tailandés Poopey ASR se distribuye aparte bajo CC BY-SA 4.0 y no forma parte de este repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del empaquetado.
- Sin pipeline declarado ni métricas de latencia; conviene validar el rendimiento en el dispositivo objetivo antes de llevarlo a producción.

## Enlaces

- Repositorio principal: https://huggingface.co/anusoft/konjac-speech-mlx
- Modelo tailandés relacionado: https://huggingface.co/anusoft/poopeyasr-50m-th-en-mlx
- Marvis TTS 250 M: https://huggingface.co/Marvis-AI/marvis-tts-250m-v0.2-MLX-8bit/tree/f564ede427b7ec816b229b8c1c2f129817dc4a95
- Qwen3-TTS 0,6 B (aufklarer): https://huggingface.co/aufklarer/Qwen3-TTS-12Hz-0.6B-Base-MLX-4bit/tree/e382c6ec904317f408fdaaad7e0d6fc9741f0e2f
- Moshi (Kyutai): https://huggingface.co/kyutai/moshiko-pytorch-bf16/tree/2bfc9ae6e89079a5cc7ed2a68436010d91a3d289
- Qwen3-0.6B-4bit: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit/tree/73e3e38d981303bc594367cd910ea6eb48349da8
- Qwen3-1.7B-4bit: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit/tree/3b1b1768f8f8cf8351c712464f906e86c2b8269e
- Qwen3-ASR-0.6B-4bit: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-4bit/tree/313d850181767edf09f00a9c289becca70e58cd0
- Qwen3-ASR-0.6B-8bit: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-8bit/tree/89e96d92ba34aca20b3e29fb10cc284097d1219f
- Qwen3-ASR-1.7B-4bit: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-4bit/tree/78a389c776a5483b2d0d4ea5494e11012e0d6159
- Qwen3-ASR-1.7B-8bit: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit/tree/a8379a2e2f9e313c9292cdf1af4055ab56d50d55
- Qwen3-TTS-12Hz-0.6B-Base-4bit: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-Base-4bit/tree/0d6bb6fe33f92d47a507e23b9148940e8366ab5b
- Qwen3-TTS-12Hz-1.7B-Base-4bit: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-Base-4bit/tree/37e955a1deb861c088ae5f3a67043185f3d1a60c
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
