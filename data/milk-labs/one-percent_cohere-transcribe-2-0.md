# milk-labs/one-percent_cohere-transcribe-2.0

## Resumen
One Percent es una versión cuantizada y empaquetada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, publicada por Milk Labs. El modelo base está desarrollado por CohereLabs y One Percent aplica cuantización NF4 de doble nivel (W4A16) sobre un subconjunto de sus capas, reduciendo el peso en disco a unos 1,22 GB en `model.safetensors` (o 1,09 GB en el archivo comprimido `mini-w4.mini`). No se ha realizado entrenamiento adicional de pesos: la conversión de BF16 a W4A16 es la única transformación con pérdida.

El modelo resuelve transcripción de audio en inglés con un decodificador propio basado en riesgo bayesiano mínimo (MBR): una pasada greedy y, para fragmentos con al menos cuatro palabras normalizadas y entropía media de tokens por encima de 0,2494, doce muestras adicionales a temperatura 0,8 que se votan por error de palabra medio. La arquitectura heredada del modelo base combina un encoder FastConformer de 48 capas con un decoder Transformer de 8 capas, con 2.147.146.103 parámetros únicos contando pesos atados y la cabeza de alineamiento.

Su relevancia radica en ofrecer una alternativa compacta y ejecutable en GPU NVIDIA con soporte BF16, con un decodificador diseñado para reducir errores sin modelo de lenguaje externo ni texto de referencia, y con una licencia Apache 2.0 que facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer (48 capas) + decoder Transformer (8 capas) |
| Parametros totales | 2.147.146.103 únicos (contando pesos atados y cabeza de alineamiento); 1.130.360.536 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en ventanas de 35 segundos divididas en límites silenciosos) |
| Tipos de cuantizacion | NF4 de doble nivel (W4A16) sobre 568 proyecciones lineales y 96 convoluciones pointwise; resto en mayor precisión |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también archivo comprimido `mini-w4.mini` con restauración a safetensors) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Cohere Transcribe 2.0: un encoder FastConformer de 48 capas y un decoder Transformer de 8 capas, con pesos atados y una cabeza de alineamiento. One Percent aplica cuantización NF4 de doble nivel a 568 proyecciones lineales y 96 convoluciones pointwise, manteniendo en mayor precisión componentes como el subsampler, las convoluciones depthwise y los embeddings de tokens atados.

No se realizó entrenamiento adicional de pesos. La calibración del decodificador Mini heredado utilizó 2.214 clips de AMI y 1.897 de LibriSpeech; los registros de calibración archivados carecen de identificadores de enunciado, por lo que no puede excluirse solapamiento. El decodificador MBR realiza una pasada greedy y, para fragmentos con al menos cuatro palabras normalizadas y entropía media de tokens ≥ 0,24940256178379056, genera 12 transcripciones adicionales a temperatura 0,8 desde la misma salida del encoder, eligiendo el candidato con menor tasa media de error de palabra frente a los 13 candidatos. La semilla de muestreo es 42 por llamada. Cada generación se limita a 448 tokens nuevos por fragmento.

## Capacidades
- Transcripción automática de voz (ASR) en inglés con salida de texto.
- Modo verbatim (predeterminado) y modo clean para transcripción limpia.
- Decodificación MBR con votación de 13 candidatos para reducir errores.
- Procesamiento de audio largo mediante división en ventanas de 35 segundos en límites silenciosos y unión ordenada de fragmentos.
- Inferencia por lotes con `subbatch=64` y reconstrucción de pesos cuantizados en memoria GPU (`--cache-weights`).
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.
- No es multilingüe: solo inglés.

## Casos de uso
- Transcripción de reuniones y llamadas: el modelo procesa audio mono a 16 kHz, divide grabaciones largas en ventanas de 35 segundos en límites silenciosos y devuelve texto ordenado, adecuado para actas automáticas en inglés.
- Subtitulado y accesibilidad: la salida verbatim y el modo clean permiten generar transcripciones para vídeos o contenido educativo, con la ventaja de ejecutarse localmente en GPU NVIDIA BF16.
- Análisis de grabaciones de atención al cliente: el decodificador MBR reduce errores en fragmentos con suficiente contenido léxico, útil para extraer entidades y palabras clave de llamadas en inglés.
- Evaluación de calidad de audio y ASR: el campo `greedy` frente a `original` permite comparar la primera pasada con la votación MBR en pipelines de investigación.
- Procesamiento por lotes en servidores: con `cache_weights` y `subbatch=64` se puede servir un lote de grabaciones en una sola carga del modelo, reduciendo sobrecarga de reconstrucción.
- Integración en pipelines de datos: el formato safetensors y la licencia Apache 2.0 facilitan el despliegue en entornos Linux x86-64 con Python 3.12 y `huggingface_hub==2.7.0`.
- Verificación de integridad en producción: el repositorio incluye `SHA256SUMS` y `--verify` para validar pesos antes de inferir.

## Benchmarks y rendimiento
| Metrica | Resultado |
|---|---|
| WER medio en siete splits core | 4,3928 % |
| RTFx agrupado | 966,89× |
| VoiceCodeBench entity match (CTEM) | 87,85 % (1.302 de 1.482 entidades en 300 grabaciones) |

Los dos últimos splits quedan excluidos de ambas medidas. El autor advierte que las puntuaciones de benchmarks públicos deben tratarse como expuestas durante el desarrollo. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- GPU NVIDIA con soporte BF16; el modelo está diseñado para ejecutarse localmente en GPU NVIDIA BF16.
- Tamaño de pesos: 1.221.412.509 bytes en `model.safetensors`; 1.098.471.050 bytes en `mini-w4.mini` (ahorro de 122.941.459 bytes en tránsito, restaurable en CPU).
- VRAM estimada: no disponible de forma explícita; el uso de `--cache-weights` aumenta el consumo de memoria al reconstruir las matrices cuantizadas en GPU.
- Evaluación realizada en H200 según la model card.
- No se indica compatibilidad con GPU consumer; el requisito es BF16 y el entorno Linux x86-64 con Python 3.12.
- Opciones de despliegue: scripts incluidos `recognize.py` y `mbr_decode.py`, con instalación vía `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx agrupado de 966,89× en los siete splits core; no se detallan latencias por fragmento.

## Comparativa con modelos similares
No se han publicado comparativas con modelos alternativos en la información disponible. El modelo base CohereLabs/cohere-transcribe-2.0 es la referencia directa: One Percent es su versión cuantizada NF4 con decodificador MBR propio, sin entrenamiento adicional. No se dispone de datos de parámetros, contexto, rendimiento o licencia de otras alternativas ASR en la información proporcionada.

## Limitaciones y advertencias
- Solo inglés: el decodificador está orientado a inglés y puede fallar en otros idiomas.
- Riesgo de error en nombres propios, números, código y habla con ruido; se recomienda revisar transcripciones consecuentes contra el audio.
- La conversión inicial de BF16 a W4A16 es con pérdida; solo la compresión del archivo `mini-w4.mini` es sin pérdida.
- Los registros de calibración heredados carecen de identificadores de enunciado, por lo que no puede excluirse solapamiento con datos de evaluación.
- Las puntuaciones de benchmarks públicos están expuestas durante el desarrollo y deben interpretarse con cautela.
- La composición del lote, el dispositivo y las versiones de software pueden afectar al resultado del decodificador.
- Requiere Linux x86-64, Python 3.12, `huggingface_hub==2.7.0` y, para el archivo comprimido, un compilador C++17 (`g++`).
- La interfaz devuelve solo texto; no hay salidas estructuradas ni marcas de tiempo.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base Cohere Transcribe 2.0.

## Enlaces
- Hugging Face: https://huggingface.co/milk-labs/one-percent_cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Checkpoint base y processor (revisión concreta): https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Model card del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/blob/48365bd792a8542f8a833ee468c261106a9dc80d/README.md
