# Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3

## Resumen

Qwen3-ASR-0.6B-zh-TW-eagle3 es un modelo borrador (draft model) de decodificación especulativa basado en EAGLE-3, desarrollado por Maxkuo, que acompaña al modelo de reconocimiento automático del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW. No es un modelo de ASR por sí mismo: predice tokens futuros que el modelo Qwen verifica en una sola pasada, de modo que Qwen sigue decidiendo cada token. Con 23,07 millones de parámetros en float16, ocupa 46.408.760 bytes, frente a los aproximadamente 0,2 GB del repositorio completo.

Su relevancia es doble. Por un lado, se publica como la línea base EAGLE-3 del informe técnico EchoDraft (decodificación especulativa sin caché para ASR con LLM), para que la comparación del informe pueda reproducirse. Por otro, permite acelerar la inferencia del modelo Qwen3-ASR-0.6B-zh-TW manteniendo exactamente la salida del modelo verificador (idéntica en float32; con posibles diferencias mínimas en bfloat16). Su caso de uso es, por tanto, la optimización de despliegues de transcripción en chino y inglés, no la transcripción directa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EAGLE-3: una capa decoder con self-attention causal sobre estados ocultos de Qwen3-ASR-0.6B-zh-TW (capas 2, 14 y 25) concatenados y proyectados a la anchura del modelo |
| Parámetros totales | 23,07 M (float16) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la atención cubre toda la secuencia, incluidas las posiciones de audio, con su propia caché KV) |
| Tipos de cuantización | no disponible; pesos publicados en float16 |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | cc-by-sa-4.0 (incluye LICENSE-APACHE-2.0 del Qwen3-ASR original) |
| Formato de pesos | safetensors (model.safetensors y versión vLLM en vllm/model.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue la estructura EAGLE-3 (arXiv:2503.01840). Los estados ocultos de Qwen3-ASR-0.6B-zh-TW tras las capas 2, 14 y 25 en una posición se concatenan y se mapean a la anchura del modelo. Una única capa decoder con self-attention causal lee, en cada posición, el embedding del siguiente token junto con ese estado; su atención cubre toda la secuencia, incluidas las posiciones de audio, y el borrador mantiene su propia caché de clave/valor, a diferencia del borrador EchoDraft, que carece de self-attention y de caché creciente. Cada conjetura se puntúa con los propios embeddings de tokens de Qwen, limitados a los 32.768 tokens que Qwen emite con más frecuencia, mientras la verificación sigue usando el vocabulario completo.

El entrenamiento usó el mismo audio, transcripciones, vocabulario del borrador y ajustes del optimizador que el borrador EchoDraft: transcripciones de Qwen sobre 98.245 segmentos (122,6 horas de audio), AdamW con tasa de aprendizaje 3e-4, 10 épocas e inicialización aleatoria. El desenrollado es de 5 pasos con pesos 0,9^(j−1), usando la posición t+j en el paso j (menos pasos que el artículo original para igualar el presupuesto de entrenamiento con EchoDraft). Las conjeturas forman una única cadena, sin árbol de borradores. Este archivo es la semilla 0 de las tres semillas del informe. Existe una variante con post-norm retrenada sobre 223 horas.

## Capacidades

- Predicción de tokens futuros para decodificación especulativa del modelo Maxkuo/Qwen3-ASR-0.6B-zh-TW.
- Aceleración de la transcripción de audio en chino e inglés, con verificación posterior por parte de Qwen.
- Generación de conjeturas en cadena con 5 pasos desenrollados y sufijo de 32.768 tokens candidatos.
- No es un modelo de reconocimiento del habla: no transcribe por sí solo.
- No es un `assistant_model` directo para transformers ni vLLM estándar; requiere el flujo de uso específico o la carpeta `vllm/` con vLLM ≥ 0.35.0rc1.dev208.

## Casos de uso

- Aceleración de transcripción en producción con Qwen3-ASR-0.6B-zh-TW: se integra como borrador especulativo mediante el script `example.py` o el paquete `qwen3-asr-draft`; reduce el número de pasadas del verificador manteniendo la salida de un modelo de 0,6B en latencia menor.
- Despliegue con vLLM de servidores ASR: la carpeta `vllm/` permite cargar el borrador como `LlamaForCausalLMEagle3` con `--speculative-config` (método eagle3, `num_speculative_tokens: 5`), reutilizando la infraestructura de vLLM.
- Transcripción por lotes de audio largo (como las pruebas del propio autor sobre segmentos de AISHELL-4, AliMeeting, AMI y Common Voice 19): con los archivos mayores de 30 segundos troceados en segmentos de voz, el borrador reduce el coste por segmento en GPUs de gama media (RTX 3060 Ti de 8 GB con Qwen en fp8).
- Reproducción de resultados de investigación: es la línea base EAGLE-3 del informe EchoDraft, útil para comparar métodos de decodificación especulativa en ASR basado en LLM.
- Evaluación de compromiso latencia/precisión: permite medir el número de tokens por ronda y comparar textos con y sin borrador en float32 (salidas idénticas) o bfloat16 (posibles variaciones mínimas en elecciones casi empatadas).
- Punto de partida para experimentación en decodificación especulativa: su código de ejemplo y la variante con post-norm permiten repetir entrenamientos con otras semillas o corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita un experimento en una RTX 3060 Ti (8 GB) con Qwen en fp8 sobre 300 segmentos, pero sin valores numéricos de aceleración ni tasa de acierto del borrador; tampoco incluye tablas de MMLU, WER u otras métricas.

## Requisitos de hardware

- VRAM estimada del borrador: muy reducida (23,07 M parámetros en float16); no se publica una cifra de VRAM.
- GPU recomendadas: RTX 3060 Ti (8 GB) verificada por el autor con Qwen en fp8; el cuello de botella será el modelo verificador Qwen3-ASR-0.6B-zh-TW, no el borrador.
- Cabe en GPU consumer: sí, el borrador cabe en cualquier GPU con unos pocos cientos de MB libres; el conjunto con Qwen dependerá de la cuantización del verificador.
- Opciones de despliegue: script `example.py` del repositorio con el paquete `qwen3-asr-draft` (Python 3.12, uv), y vLLM 0.35.0rc1.dev208 con la carpeta `vllm/` como borrador EAGLE-3. No es compatible como `assistant_model` estándar de transformers ni vLLM.
- Latencia y throughput: en bfloat16 con borrador hay ganancia de velocidad frente a la decodificación sin borrador (la comparación se imprime con `example.py`), pero no se publican cifras concretas de tokens/s.

## Comparativa con modelos similares

| Modelo | Rol | Parámetros | Caché durante decodificación | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-eagle3 (este) | Borrador EAGLE-3 | 23,07 M | Sí (KV propia) | CC BY-SA 4.0 | Publicado, 147 descargas |
| Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm | Borrador EAGLE-3 con post-norm | no disponible | Sí | no disponible | Variante del mismo autor, entrenada con 223 h |
| Qwen3-ASR-0.6B-zh-TW-draft (EchoDraft) | Borrador sin self-attention | no disponible en el contexto | No (sin caché creciente) | no disponible | Recomendado por el autor para uso práctico |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW | Modelo verificador ASR | 0,6B (por nombre) | Sí | no disponible en el contexto | Modelo base |

## Limitaciones y advertencias

- No funciona como modelo de ASR independiente: solo tiene sentido emparejado con Maxkuo/Qwen3-ASR-0.6B-zh-TW.
- No es un `assistant_model` intercambiable en transformers ni vLLM sin adaptaciones.
- En vLLM, el borrador EAGLE-3 no ve el audio: vLLM le entrega el embedding del token `<|audio_pad|>` en cada posición de audio mientras el modelo se entrenó con la salida del encoder de audio de Qwen, lo que degrada las conjeturas; se necesita una clase borrador que fusione embeddings multimodales, no incluida todavía en vLLM.
- En bfloat16 sobre GPU fusiones numéricas distintas pueden intercambiar elecciones casi empatadas (muletillas, comas) respecto a la decodificación sin borrador; en float32 las salidas son idénticas.
- Idiomas limitados a chino e inglés, los del modelo base.
- Licencia CC BY-SA 4.0 con herencia ShareAlike: condiciona el uso comercial y obliga a mantener la misma licencia en obras derivadas; conviene revisar también la LICENSE-APACHE-2.0 del Qwen3-ASR original.
- Es una línea base de investigación con la semilla 0; el propio autor recomienda el borrador EchoDraft para uso práctico.
- Las conjeturas están restringidas a los 32.768 tokens más frecuentes de Qwen, lo que puede limitar la aceleración en vocabulario poco habitual.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Variante con post-norm: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm
- Borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft
- Informe técnico EchoDraft (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft/blob/75bdec634202390f96c6d9bc7000b57767b6eda4/EchoDraft-report.pdf
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Repositorio de código: https://github.com/maxkuo-gc/echodraft
