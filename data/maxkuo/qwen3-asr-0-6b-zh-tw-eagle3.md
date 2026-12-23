# Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3

## Resumen

`Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3` es un modelo borrador (draft model) de decodificación especulativa basado en la arquitectura EAGLE-3, entrenado para acelerar la inferencia de `Maxkuo/Qwen3-ASR-0.6B-zh-TW`, un modelo de reconocimiento automático del habla (ASR) derivado de Qwen3-ASR. No es un modelo de ASR por sí mismo: propone tokens candidatos que el modelo Qwen verifica en una sola pasada, de modo que la decisión final de cada token sigue recayendo en el modelo verificador. Su relevancia radica en que reduce la latencia de transcripción sin alterar la tasa de error, un cuello de botella habitual en ASR de tipo decoder-only con contexto de audio largo.

El modelo ocupa 23,07 millones de parámetros en float16 (46,4 MB en `model.safetensors`) y fue publicado como línea base de comparación del informe técnico EchoDraft, que propone un borrador alternativo sin autoatención ni caché creciente. La ficha se publica para reproducir dicha comparación; para uso real el autor recomienda el borrador EchoDraft. Funciona exclusivamente emparejado con Qwen3-ASR-0.6B-zh-TW y no es un `assistant_model` compatible con transformers o vLLM sin adaptaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (una capa decoder con autoatención causal; lee estados ocultos de las capas 2, 14 y 25 de Qwen) |
| Parametros totales | 23,07 M (float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float16) |
| Idiomas soportados | zh, en (heredados del modelo base) |
| Licencia | cc-by-sa-4.0 (el modelo base Qwen3-ASR se distribuye bajo Apache 2.0) |
| Formato de pesos | safetensors (PyTorch); carpeta `vllm/` con checkpoint equivalente para vLLM |

## Arquitectura y entrenamiento

El modelo sigue la estructura EAGLE-3: en cada posición se concatenan los estados ocultos de Qwen tras las capas 2, 14 y 25 y se proyectan de vuelta al ancho del modelo. Una única capa decoder con autoatención causal lee, en cada posición, el embedding del token siguiente junto con ese estado; su atención cubre toda la secuencia, incluidas las posiciones de audio, y mantiene su propia caché de clave/valor. Cada candidato se puntúa con los embeddings de tokens de Qwen, restringidos a los 32.768 tokens más frecuentes que Qwen genera, mientras que la verificación usa el vocabulario completo. Las conjeturas forman una única cadena, sin árbol de borradores.

El entrenamiento empleó el mismo audio, transcripciones, vocabulario de borrador y ajustes de optimizador que el borrador EchoDraft: transcripciones propias de Qwen sobre 98.245 segmentos (122,6 horas), AdamW con tasa 3e-4, 10 épocas e inicialización aleatoria. El desenrollado es de 5 pasos con pesos 0,9^(j−1), usando la posición t+j en el paso j (menos pasos que el paper original de EAGLE-3 para igualar el presupuesto de entrenamiento con EchoDraft). Este fichero corresponde a la semilla 0 de las tres semillas evaluadas en el informe.

## Capacidades

- Generación de conjeturas de tokens para decodificación especulativa sobre Qwen3-ASR-0.6B-zh-TW.
- Verificación delegada: el modelo Qwen decide cada token final; el borrador solo propone.
- Soporte de audio en la atención: lee los estados ocultos de Qwen en posiciones de audio, siempre que el runtime le pase los embeddings de entrada correctos.
- Puntuación restringida a un vocabulario de 32.768 tokens frecuentes de Qwen.
- Integración con vLLM como borrador EAGLE-3 (`LlamaForCausalLMEagle3`) mediante la carpeta `vllm/`.
- No soporta tool calling, agentes, visión ni modos de razonamiento: es un componente auxiliar de ASR.
- Multilingüe limitado a los idiomas del modelo base (zh, en).

## Casos de uso

- Transcripción acelerada de audio en producción: emparejado con Qwen3-ASR-0.6B-zh-TW, reduce la latencia de decodificación (aproximadamente 1,55x extremo a extremo en RTX 3060 Ti con Qwen en fp8 y 5 conjeturas por ronda), manteniendo la tasa de error prácticamente idéntica (CER de 12,86 % frente a 12,89 % en una reunión de AliMeeting).
- Reproducción de resultados de investigación: es la línea base EAGLE-3 del informe EchoDraft, útil para validar comparativas de decodificación especulativa en ASR decoder-only.
- Servicio de ASR con vLLM: se carga como borrador mediante `--speculative-config` con `method: eagle3` y `num_speculative_tokens: 5`, integrándose en despliegues existentes de vLLM.
- Procesamiento por lotes de reuniones y clases: el ejemplo del autor procesa 300 segmentos de AISHELL-4, AliMeeting, AMI, Common Voice 19 y NTUML2021, un escenario típico de transcripción offline donde el throughput importa.
- Evaluación de latencia en hardware limitado: con 23 M de parámetros y 46 MB de pesos, cabe junto al modelo verificador en GPUs de 8 GB como la RTX 3060 Ti.
- Estudio de compromisos de cuantización y precisión: el autor documenta que en bfloat16 algunas elecciones casi empatadas pueden intercambiarse, mientras que en float32 las salidas son idénticas, lo que sirve para diseñar pruebas de regresión numérica.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tokens por ronda | 3,79 | RTX 3060 Ti (8 GB), Qwen en fp8, 5 conjeturas, clase de borrador que fusiona embeddings de audio |
| Aceleración extremo a extremo | ~1,55x | Mismo entorno, 300 segmentos enviados de uno en uno |
| CER con borrador | 12,86 % | Reunión AliMeeting R8009 |
| CER sin borrador | 12,89 % | Misma reunión |
| Tokens por ronda (comparativa) | 2,12 vs 3,71 | Modelo 1.7B: clase propia de vLLM frente a clase con fusión de embeddings de audio |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER agregado) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: unos 46 MB en float16 para `model.safetensors`; el checkpoint de `vllm/` ocupa 113,5 MB. La VRAM dominante la marca el modelo verificador Qwen3-ASR-0.6B.
- GPU recomendadas: el autor probó en una RTX 3060 Ti de 8 GB con Qwen en fp8; cualquier GPU con capacidad para el modelo verificador sirve, incluidas A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más junto al verificador en fp8.
- Opciones de despliegue: vLLM (probado en 0.35.0rc1.dev208, nightly `9bf3920`) y el script `example.py` del repositorio con el paquete `qwen3-asr-draft`. No es compatible como `assistant_model` estándar de transformers.
- Latencia y throughput: ~1,55x de aceleración extremo a extremo y 3,79 tokens por ronda en el entorno citado; el texto menciona además un escenario con 24 peticiones en vuelo cuyo resultado no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-eagle3 (este) | 23,07 M | No disponible | 3,79 tokens/ronda, ~1,55x | CC BY-SA 4.0 | Hugging Face |
| Qwen3-ASR-0.6B-zh-TW-draft (EchoDraft) | No disponible | No disponible | Sin autoatención ni caché creciente; recomendado por el autor para uso real | No disponible | Hugging Face |
| Modelo verificador Qwen3-ASR-0.6B-zh-TW | No disponible | No disponible | Referencia de calidad (CER 12,89 % sin borrador) | Apache 2.0 (según LICENSE-APACHE-2.0 del repo) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por sí solo y solo funciona con Qwen3-ASR-0.6B-zh-TW.
- No es un `assistant_model` directo para transformers o vLLM; requiere la clase de borrador adecuada.
- En vLLM, la clase EAGLE-3 estándar no ve el audio: entrega el embedding del token `<|audio_pad|>` en cada posición de audio en lugar de la salida del codificador, lo que degrada las conjeturas. Se necesita una subclase que implemente `SupportsMultiModalEmbeddings` (como en `llama4_eagle.py`), no incluida aún en vLLM.
- En bfloat16 sobre GPU, algunas elecciones casi empatadas pueden intercambiarse respecto a la decodificación sin borrador; en float32 las salidas son idénticas.
- Restricción de licencia: CC BY-SA 4.0 exige atribución y compartir igual; conviene revisar la compatibilidad con el uso comercial del modelo base Apache 2.0.
- Sesgos y alucinaciones: no se documentan sesgos específicos; el riesgo de alucinación es el del modelo verificador, no del borrador.
- Idiomas limitados a zh y en; el rendimiento en otros idiomas no está evaluado.
- Publicado como línea base de investigación; el autor recomienda EchoDraft para uso práctico.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft
- Informe técnico EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft/blob/main/EchoDraft-report.pdf
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Repositorio de código: https://github.com/maxkuo-gc/qwen3-asr-draft
