# Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft

## Resumen

`Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft` es un modelo borrador (draft model) disenado para acelerar la decodificacion del modelo de reconocimiento automatico del habla `Maxkuo/Qwen3-ASR-1.7B-zh-TW` mediante decodificacion especulativa. No es un modelo de ASR autonomo: no puede transcribir por si solo y funciona unicamente emparejado con el modelo Qwen3-ASR-1.7B-zh-TW (en su version de precision completa o en su variante MLX de 8 bits). Su funcion es proponer tokens candidatos que el modelo Qwen verifica en una sola pasada, de modo que solo se conservan las propuestas que Qwen acepta; Qwen sigue decidiendo cada token final.

El modelo tiene 71,3 millones de parametros en float16 (142.886.784 bytes en `model.safetensors`) y emplea una arquitectura de un solo bloque que atiende a los estados ocultos del modelo Qwen en las posiciones de audio, tomados tras la capa 21 (`memory_layer: 21`). No dispone de self-attention, por lo que no mantiene cache creciente durante la decodificacion. Segun la model card, acelera la decodificacion entre 2,1 y 3,4 veces en GPU NVIDIA y entre 1,8 y 2,4 veces en Apple M5 con MLX (Qwen en 8 bits), con diferencias en tasa de error dentro del rango de precision numerica.

Es relevante porque propone un enfoque de decodificacion especulativa sin cache (denominado EchoDraft en el informe tecnico) aplicado a ASR basado en LLM, con la misma ponderacion ejecutable tanto en PyTorch como en MLX, y con un metodo que aprovecha estados que Qwen ya calcula al leer el prompt, sin coste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque unico con atencion a estados de audio de Qwen (RoPE de Qwen) y capa feed-forward; sin self-attention ni cache creciente |
| Parametros totales | 71.344.384 (71,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16 en el archivo publicado; ejecutable en PyTorch y MLX (la variante MLX de 8 bits corresponde al modelo Qwen base, no al borrador) |
| Idiomas soportados | zh (mandarin, incluido Taiwan mandarin), en |
| Licencia | CC BY-SA 4.0 (el modelo base Qwen3-ASR usa Apache 2.0, incluido en el repo como `LICENSE-APACHE-2.0`) |
| Formato de pesos | safetensors (float16), mas los 32.768 token ids sobre los que puntua |

## Arquitectura y entrenamiento

El borrador recibe, tras cada token aceptado por Qwen, el estado oculto final de Qwen en esa posicion (tras la normalizacion final), las salidas de las capas 7, 14 y 21, el token que Qwen acaba de elegir y los estados ocultos de Qwen en las posiciones de audio del prompt tomados tras la capa 21 (`hidden_states[21]`). Con esa informacion, un unico bloque realiza atencion a los estados de audio con el RoPE de Qwen y una capa feed-forward. Al no tener self-attention, no acumula cache durante la decodificacion. Predice un token cada vez y puntua solo los 32.768 tokens mas frecuentes de sus transcripciones de entrenamiento (que cubren el 99,92 % de los mismos), utilizando la matriz de embeddings de Qwen.

La eleccion de que estados de Qwen lee el borrador resulto ser el factor mas determinante. Con el resto de condiciones fijas (Qwen3-ASR-0.6B-zh-TW, un bloque, 10 epocas, tres semillas), los tokens por ronda con 5 conjeturas promediados sobre cuatro conjuntos fueron 2,83 leyendo la salida del codificador de audio tras el proyector, 3,20 leyendo los estados de Qwen a la entrada de la ultima capa (capa 27, version anterior) y 3,44 con la capa 21. Las capas 18 a 21 fueron las mejores en audio de entrenamiento reservado. En el modelo de 1,7B, la capa 21 supero a la salida del proyector en 0,66 a 1,14 tokens por ronda en los mismos conjuntos. El metodo y los experimentos se describen en el informe tecnico EchoDraft.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3-ASR-1.7B-zh-TW; no realiza transcripcion por si mismo.
- Compatible con la version de precision completa de Qwen3-ASR-1.7B-zh-TW y con su variante MLX de 8 bits (`Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8`).
- Ejecucion con la misma ponderacion en PyTorch (GPU NVIDIA) y en MLX (Apple Silicon).
- Puntuacion restringida a un vocabulario de 32.768 tokens frecuentes, usando la matriz de embeddings de Qwen.
- Sin cache de autoatencion: el coste por paso no crece con la longitud de la secuencia decodificada.
- Soporte multilingue heredado del modelo base: mandarin (incluido Taiwan mandarin) e ingles.
- No es un `assistant_model` directo para transformers ni vLLM; requiere el bucle de decodificacion del repositorio del autor (`decode_chunk`).

## Casos de uso

- Transcripcion de reuniones en mandarin a gran escala: el borrador acelera la decodificacion de Qwen3-ASR-1.7B-zh-TW entre 2,1 y 3,4 veces en GPU NVIDIA, lo que reduce el coste por hora de audio en pipelines de transcripcion por lotes de reuniones (AliMeeting, AISHELL-4).
- Servicio de ASR en tiempo real o casi real: al reducir el tiempo de decodificacion por segmento, permite servir transcripciones con menor latencia en aplicaciones de subtitulado o actas automaticas, manteniendo la calidad de Qwen como verificador.
- Despliegue en Apple Silicon: con la variante MLX de 8 bits de Qwen y el borrador en MLX, se obtiene una aceleracion de 1,8 a 2,4 veces en Apple M5, adecuada para aplicaciones locales de transcripcion en portatiles o equipos de sobremesa.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio y el informe EchoDraft permiten reproducir experimentos comparando capas de lectura (21 frente a 27 frente a salida del proyector) y numero de conjeturas (1, 2, 3, 5, 7).
- Procesamiento de audio en ingles y mandarin en entornos mixtos: el modelo base cubre ambos idiomas y el borrador mantiene el mismo comportamiento en conjuntos como AMI (ingles) y Common Voice 19 (mandarin de Taiwan), con 3,53 y 3,91 tokens por ronda respectivamente con 5 conjeturas.
- Integracion en pipelines de investigacion sobre ASR basado en LLM: al no requerir cache creciente, simplifica la gestion de memoria en decodificacion de secuencias largas y facilita la experimentacion con variantes del bucle de decodificacion.

## Benchmarks y rendimiento

Numero medio de tokens que Qwen avanza por ronda (incluido el que siempre produce el propio Qwen; sin borrador el valor es 1). Ninguno de estos conjuntos se uso para entrenamiento.

| Audio | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas |
|---|---|---|---|---|
| Reuniones en mandarin, campo lejano (AliMeeting, 1.101 segmentos) | 1,78 | 2,41 | 2,88 | 3,51 |
| Reunion en mandarin (AISHELL-4 test, 211 segmentos) | 1,78 | 2,39 | 2,83 | 3,39 |
| Mandarin de Taiwan, lectura (Common Voice 19 test, 300 frases) | 1,83 | 2,52 | 3,12 | 3,91 |
| Reuniones en ingles (AMI, 913 frases) | 1,77 | 2,41 | 2,87 | 3,53 |

Aceleracion declarada en la model card: 2,1 a 3,4 veces en GPU NVIDIA y 1,8 a 2,4 veces en Apple M5 (MLX, Qwen en 8 bits), con diferencias en tasa de error dentro del rango de precision numerica. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,14 GB en float16 (142.886.784 bytes), mas la memoria del modelo Qwen3-ASR-1.7B que se use como verificador.
- GPU recomendadas: NVIDIA con soporte PyTorch (la demo publicada se grabo en una RTX 3060 Ti con 5 conjeturas); Apple Silicon con MLX (la model card cita Apple M5 con Qwen en 8 bits).
- Cabe en GPU de consumo: si, el borrador es muy pequeno (71,3 M de parametros); el requisito dominante es el modelo Qwen verificador.
- Opciones de despliegue: paquete `qwen3-asr-draft` instalado desde el repositorio de GitHub del autor, con soporte PyTorch (GPU NVIDIA) y MLX (Apple Silicon); no es compatible como `assistant_model` de transformers ni con vLLM.
- Latencia y throughput: la model card reporta aceleraciones de 2,1 a 3,4 veces en NVIDIA y 1,8 a 2,4 veces en Apple M5; no se proporcionan valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tokens/ronda, 5 conjeturas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft (este) | 71,3 M | No disponible | 3,39-3,91 segun conjunto | CC BY-SA 4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3 | No disponible | No disponible | Baseline EAGLE-3 del informe; valores no disponibles en la informacion proporcionada | No disponible | Hugging Face |
| Version anterior del borrador (capa 27) | No disponible | No disponible | 3,20 (promedio con 5 conjeturas en Qwen3-ASR-0.6B-zh-TW) | No disponible | No disponible |

No se dispone de datos de otros modelos borrador comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de reconocimiento automatico del habla: no puede transcribir por si solo y solo funciona con Qwen3-ASR-1.7B-zh-TW (precision completa o MLX 8 bits).
- No es un `assistant_model` directo para transformers ni vLLM; requiere el bucle de decodificacion del repositorio del autor.
- La puntuacion se restringe a 32.768 tokens frecuentes (99,92 % de las transcripciones de entrenamiento); tokens fuera de ese vocabulario no pueden ser propuestos por el borrador.
- La licencia CC BY-SA 4.0 impone obligaciones de atribucion y compartir igual para obras derivadas; el modelo base Qwen3-ASR usa Apache 2.0.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar el comportamiento de Qwen, los sesgos del modelo verificador pueden persistir.
- Riesgo de alucinacion: el borrador no decide la salida final (Qwen verifica cada token), pero la calidad final depende del modelo Qwen y de la aceptacion de conjeturas.
- Limitaciones de contexto o idioma: solo zh (incluido Taiwan mandarin) e en; no se documenta longitud de contexto.
- Caveat para produccion: las aceleraciones reportadas se midieron en configuraciones concretas (RTX 3060 Ti y Apple M5 con Qwen en 8 bits); el rendimiento puede variar segun hardware y numero de conjeturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Variante MLX 8 bits del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Baseline EAGLE-3: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3
- Informe tecnico EchoDraft (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft/blob/main/EchoDraft-report.pdf
- Space ilustrado: https://huggingface.co/spaces/Maxkuo/echodraft
- Repositorio de codigo: https://github.com/maxkuo-gc/qwen3-asr-draft
