# alphaedge-ai/whisper-medium-nld-32768

## Resumen

`alphaedge-ai/whisper-medium-nld-32768` es una variante podada (trimmed) de `openai/whisper-medium` especializada en neerlandés mediante reducción del vocabulario del tokenizador. El modelo conserva la arquitectura encoder-decoder original de Whisper (transformer seq2seq con encoder convolucional y decoder autorregresivo) y reduce el vocabulario de 51.865 a 32.768 tokens, lo que supone una disminución del 36,82 % en la tabla de embeddings y del 2,56 % en el total de parámetros (de 763.857.920 a 744.302.592).

El objetivo es mantener un rendimiento cercano al modelo original en transcripción de neerlandés con una huella de memoria menor, algo relevante para despliegues en dispositivos con recursos limitados o para servir múltiples instancias en una misma GPU. La poda se realizó minando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens menos usados en neerlandés y eliminarlos del vocabulario.

Es relevante ahora porque el ecosistema de ASR open source está migrando hacia modelos especializados por idioma con menor coste de inferencia, y este tipo de poda permite reutilizar pesos preentrenados de Whisper sin reentrenar desde cero. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder seq2seq para ASR) |
| Parametros totales | 744.302.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un encoder que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto. La innovación respecto al original es la reducción del vocabulario de 51.865 a 32.768 tokens mediante la técnica de trimming documentada por Hugging Face, que elimina los tokens poco frecuentes en neerlandés identificados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

No se ha realizado un reentrenamiento completo: los pesos se derivan del modelo base y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida. Como consecuencia, el modelo conserva el conocimiento multilingüe del original en las capas internas, pero su vocabulario de salida está restringido al subconjunto neerlandés. No se especifican datos sobre RLHF, DPO ni ajuste fino adicional en la información disponible.

## Capacidades

- Transcripción de voz a texto (ASR) en neerlandés.
- Traducción de audio neerlandés a texto (tarea `translate` de Whisper, aunque el modelo está optimizado para `transcribe`).
- Procesamiento de audio en ventanas de 30 segundos con resampling a 16 kHz.
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible` según los tags del Hub).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- Capacidades multilingües limitadas: el vocabulario podado puede degradar el rendimiento en idiomas distintos del neerlandés.

## Casos de uso

- Transcripción de reuniones y llamadas en neerlandés: el modelo procesa audio de 16 kHz en ventanas de 30 s y genera transcripciones con un coste de memoria inferior al de `whisper-medium` completo, adecuado para servir varias instancias en una GPU.
- Subtitulado automático de contenido audiovisual neerlandés: se puede integrar en pipelines de postproducción para generar subtítulos con marcas de tiempo, aprovechando la API de `pipeline` de `transformers`.
- Atención al cliente con voz en neerlandés: transcripción de grabaciones de call centers para análisis de calidad, con menor huella de VRAM que el modelo original.
- Sistemas de accesibilidad para hablantes de neerlandés: dictado por voz en aplicaciones de escritorio o móvil, donde el ahorro de parámetros reduce los requisitos de hardware.
- Investigación en ASR de bajo recurso: el modelo sirve como punto de partida para experimentos de poda de vocabulario en otros idiomas, replicando la metodología de trimming.
- Despliegue en edge o entornos con GPU consumer: al reducir el tamaño del vocabulario, el modelo cabe con mayor holgura en GPUs de 8-16 GB y facilita la inferencia en tiempo real.
- Anonimización de audio mediante transcripción previa: convertir audio neerlandés a texto para aplicar filtros de PII antes de almacenar o procesar los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate) ni comparaciones cuantitativas con el modelo original más allá de las estadísticas de tamaño y vocabulario.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB para los pesos (744 M parámetros) más overhead de activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: alrededor de 1,5-2 GB, coherente con el tamaño del repositorio (1,5 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son válidas.
- Cabe en GPU consumer: sí, en GPUs con 4 GB o más en fp16 (por ejemplo, GTX 1650 4 GB, RTX 3050, RTX 4060).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (Whisper no es un modelo de texto estándar y estos motores no lo soportan de forma nativa).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-nld-32768 | 744.302.592 | 32.768 | nl | Apache 2.0 | 30 s |
| openai/whisper-medium | 763.857.920 | 51.865 | multilingüe | Apache 2.0 | 30 s |
| openai/whisper-small | no disponible en la información | no disponible | multilingüe | Apache 2.0 | 30 s |
| openai/whisper-large-v3 | no disponible en la información | no disponible | multilingüe | Apache 2.0 | 30 s |

La ventaja principal frente a `openai/whisper-medium` es la reducción del 36,82 % del vocabulario y del 2,56 % de parámetros, con una huella de memoria menor. La contrapartida es la pérdida de cobertura multilingüe: el modelo podado está pensado exclusivamente para neerlandés.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens poco frecuentes en neerlandés; el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo original.
- No se han publicado métricas de WER que confirmen que el rendimiento en neerlandés sea equivalente al de `openai/whisper-medium`.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla no neerlandesa, comportamiento heredado de Whisper.
- Sesgos conocidos de Whisper en cuanto a acentos, dialectos y calidad de grabación; el trimming no corrige estos sesgos.
- La poda del vocabulario puede afectar a la tokenización de nombres propios, siglas o términos técnicos poco frecuentes en neerlandés.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin restricciones copyleft, pero se recomienda revisar los términos del modelo base `openai/whisper-medium`.
- El modelo tiene muy pocas descargas (23) y ningún like en el momento de la consulta, lo que sugiere una validación comunitaria limitada.
- No se especifican métodos de cuantización soportados ni compatibilidad con motores de inferencia optimizados (vLLM, TGI, llama.cpp).

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-nld-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
