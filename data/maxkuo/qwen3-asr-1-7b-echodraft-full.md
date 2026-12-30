# Maxkuo/Qwen3-ASR-1.7B-EchoDraft-Full

## Resumen

EchoDraft-Full es una cabeza de decodificación especulativa de 100,7 millones de parámetros diseñada para acelerar la transcripción de Qwen3-ASR-1.7B, el modelo de reconocimiento automático del habla de aproximadamente 1.700 millones de parámetros de Qwen. La desarrolla el usuario Maxkuo y se publica en Hugging Face con licencia CC BY-SA 4.0. No es un modelo ASR autónomo: lee los estados internos de audio de Qwen (concretamente la salida de la capa 21 de 28) y genera borradores de frase completa que Qwen verifica después, de modo que cada token final lo decide el modelo base.

Su relevancia radica en la ganancia de velocidad medida sin pérdida de control sobre la salida: según la model card, multiplica por 2,75 veces el rendimiento de audio a texto en una NVIDIA RTX 3060 Ti y por 2,85 veces en un Apple M5, promediando seis conjuntos de prueba en inglés y mandarín. Además supera entre un 31 % y un 38 % a EAGLE-3 en su configuración más rápida sobre las mismas máquinas y datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificación especulativa (EchoDraft): dos bloques sobre los estados de audio de la capa 21 de Qwen3-ASR-1.7B más salida CTC puntuada con los embeddings de Qwen |
| Parametros totales | 100.710.912 (100,7 M); repartidos en float16 en `model.safetensors` (201.489.770 bytes) |
| Parametros activos | No aplica (no es un modelo MoE); requiere siempre el modelo base Qwen3-ASR-1.7B |
| Longitud de contexto | No disponible como ventana independiente; verifica hasta 63 tokens de borrador por pasada sobre los estados del segmento de audio completo |
| Tipos de cuantizacion | Pesos en float16; la model card no documenta cuantizaciones del propio draft (Qwen base disponible en 8 bits para MLX) |
| Idiomas soportados | Inglés (en) y chino mandarín (zh) |
| Licencia | CC BY-SA 4.0 para los pesos; código Apache 2.0; Qwen3-ASR-1.7B Apache 2.0 |
| Formato de pesos | safetensors (float16), con puntos de entrada PyTorch y MLX; `config.json`, `han_ids.json` y scripts de ejemplo |

## Arquitectura y entrenamiento

La cabeza se monta sobre los estados que deja la capa 21 (de 28) de Qwen3-ASR-1.7B en las posiciones de audio, estados que el modelo base ya calcula, por lo que el coste añadido es pequeño. Dos bloques que atienden al segmento completo y una salida CTC puntuada con los propios embeddings de Qwen producen un borrador de frase entera. Qwen verifica hasta 63 tokens por pasada y conserva lo que coincide. Cuando Qwen escribe algo distinto, el texto generado hasta ese punto se alinea con las probabilidades de la cabeza para localizar dónde empieza el último token en el audio, y el borrador continúa con el token siguiente.

El entrenamiento congela Qwen por completo: la cabeza aprende a predecir lo que Qwen escribe, sin usar transcripciones humanas. Los datos son 223 horas de inglés y mandarín procedentes de nueve corpus públicos, publicados junto con las salidas de Qwen y la licencia de cada corpus en el dataset Maxkuo/Qwen3-ASR-draft-train, durante 10 épocas. Los bloques parten de copias de las últimas capas del decodificador de Qwen. Los mismos pesos funcionan en PyTorch y MLX, y el repo ocupa 0,2 GB.

## Capacidades

- Decodificación especulativa del texto generado por Qwen3-ASR-1.7B: propone borradores de frase completa que Qwen valida token a token.
- No realiza reconocimiento del habla por sí sola: no puede transcribir sin Qwen3-ASR-1.7B (pesos oficiales o versión MLX de 8 bits).
- Generación de borradores en bloque y verificación de hasta 63 tokens por pasada.
- Realineación automática cuando Qwen corrige el borrador, mediante alineamiento con probabilidades CTC.
- Ejecución nativa en CPU/GPU Apple Silicon vía MLX y en NVIDIA vía PyTorch.
- Identificación explícita de tokens con caracteres chinos mediante `han_ids.json`.
- No es un `assistant_model` directo para transformers ni vLLM.

## Casos de uso

- Transcripción batch de archivos largos en un servidor con RTX 3060 Ti o Apple Silicon: la cabeza acelera de 2,75 a 2,85 veces el flujo de audio a texto, reduciendo el tiempo total de una cola de miles de segmentos sin cambiar la salida verificada.
- Subtitulado y transcripción en producción con inglés y mandarín: al mantener Qwen como verificador, el uso en pipelines automatizados prioriza velocidad e integridad de la salida.
- Investigación sobre decodificación especulativa: el modelo sirve como referencia reproducible para comparar con EAGLE-3, codificado a 32.768 tokens y 9 tokens por ronda.
- Aplicaciones de reconocimiento de reuniones: buenos resultados en corpus de reuniones como AliMeeting, AISHELL-4 y AMI (ganancias de 2,3 a 2,6 veces sobre decodificación sin draft).
- Despliegue en portátiles Apple Silicon con MLX: permite transcripción ASR de baja latencia en máquinas M5 usando la versión cuantizada de Qwen; conviene ajustar la licencia CC BY-SA 4.0 en cualquier redistribución de pesos.
- Integración en herramientas de transcripción para mandarín: combina ganancias específicas en AISHELL-1 (2,07 veces) con la licencia del dataset, documento a documento.

## Benchmarks y rendimiento

La model card publica benchmarks de velocidad de audio a texto (encoder incluido, un segmento a la vez), no de calidad de transcripción. El baseline es EAGLE-3 con post-norm, entrenado con los mismos datos y épocas.

| Conjunto de prueba | RTX 3060 Ti | sobre EAGLE-3 | Apple M5 | sobre EAGLE-3 |
|---|---|---|---|---|
| LibriSpeech test-clean (inglés, lectura) | 3,88x | +43 % | 3,88x | +48 % |
| LibriSpeech test-other (inglés, lectura) | 3,33x | +38 % | 3,51x | +46 % |
| AISHELL-1 (mandarín, lectura) | 2,07x | +21 % | 2,25x | +32 % |
| AliMeeting (mandarín, reuniones) | 2,27x | +26 % | 2,47x | +36 % |
| AISHELL-4 (mandarín, reuniones) | 2,58x | +38 % | 2,42x | +35 % |
| AMI (inglés, reuniones) | 2,37x | +23 % | 2,56x | +32 % |
| Media | 2,75x | +31 % | 2,85x | +38 % |

Condiciones: RTX 3060 Ti con PyTorch y CUDA Graphs en bfloat16; M5 con MLX y Qwen en 8 bits. Evaluación sobre 1.171 segmentos, dos pasadas. El bucle con CUDA Graphs no está en el código publicado; `torch_try.py` usa PyTorch plano y es más lento.

## Requisitos de hardware

- VRAM del draft: 100,7 M de parámetros en float16, aproximadamente 0,2 GB; la memoria dominante la marca Qwen3-ASR-1.7B.
- GPU recomendadas para la medición reportada: NVIDIA RTX 3060 Ti en PyTorch bfloat16 y Apple M5 en MLX con el base en 8 bits.
- Cabe en GPU de consumo: sí, en cualquier GPU con espacio para el modelo base; la cabeza añade poca memoria.
- Opciones de despliegue: MLX (`mlx_try.py`) y PyTorch (`torch_try.py`) desde el repositorio `maxkuo-gc/echodraft-full`; no está soportado como `assistant_model` de transformers ni vLLM.
- Throughput: dependiente del modelo base y la GPU; la ganancia medida es la tabla anterior. Con varios segmentos decodificados en paralelo la mejora será menor que la reportada, sin medir en la model card. Latencia absoluta no disponible.

## Comparativa con modelos similares

| Modelo | Función | Parámetros | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoDraft-Full | Cabeza draft para Qwen3-ASR-1.7B | 100,7 M | 2,75x en RTX 3060 Ti; 2,85x en M5 (media) | CC BY-SA 4.0 | Hugging Face, PyTorch y MLX |
| EAGLE-3 con post-norm | Cabeza draft de referencia para Qwen3-ASR-1.7B | No disponible | Referencia; entre 21 % y 48 % detrás de EchoDraft-Full | No disponible en la información consultada | Hugging Face (modelo enlazado en la model card) |
| Qwen3-ASR-1.7B | Modelo ASR base | 1.700 M (aprox.) | Decodificación estándar sin draft | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-mlx-q8 | Base cuantizado en 8 bits para MLX | No disponible | Usado como base en la medición M5 | No disponible en la información consultada | Hugging Face |

## Limitaciones y advertencias

- No es un modelo ASR: sin Qwen3-ASR-1.7B no transcribe nada; función exclusiva de aceleración.
- La salida puede diferir ligeramente de la decodificación sin draft por redondeo al verificar varios tokens a la vez.
- Con decodificación concurrente de varios segmentos, la ganancia medida puede ser menor, sin datos al respecto.
- El bucle con CUDA Graphs no está en el código publicado, por lo que el rendimiento real de `torch_try.py` estará por debajo del reportado.
- Licencia CC BY-SA 4.0 por la licencia de tres corpus de entrenamiento; puede imponer obligaciones de compartir-al-igual en redistribuciones, y Qwen3-ASR-1.7B se distribuye bajo Apache 2.0.
- Idiomas limitados a inglés y mandarín; el mandarín taiwanés requiere la variante `Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft-Full`.
- Los benchmarks cubren solo velocidad, no precisión de transcripción; sesgos del modelo base no documentados en la información disponible.
- Repositorio con 0 descargas y 0 «me gusta» en el momento de la consulta; disponibilidad y mantenimiento del código asociado no garantizados.

## Enlaces

- Modelo: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft-Full
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante MLX 8 bits del base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-mlx-q8
- Variante de mandarín taiwanés: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft-Full
- Baseline EAGLE-3: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Repositorio de código: https://github.com/maxkuo-gc/echodraft-full
- Informe con método y resultados: https://huggingface.co/spaces/Maxkuo/echodraft-full?lang=zh
- Licencia de los pesos: https://creativecommons.org/licenses/by-sa/4.0/
