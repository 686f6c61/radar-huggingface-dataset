# aydinozturk/turkce-tokenizer

## Resumen

Ek-52K Türkçe 11M es un modelo de lenguaje causal de muy pequeño tamaño (10.985.600 parámetros) entrenado desde cero en turco por Aydın Öztürk sobre Apple Silicon. No es un modelo de propósito general: su función principal es servir de banco de pruebas para evaluar un tokenizador BPE personalizado de 52.000 entradas ("Ek-52K") frente a un BPE estándar, midiendo el impacto en la pérdida de compresión sobre corpus turco real.

El repositorio incluye el tokenizador, el código MLX, 18 checkpoints experimentales independientes y los resultados de evaluación. El modelo principal (`lm/runs/corpus-ek-73`) usa una arquitectura Transformer de 5 capas, 4 cabezas de atención, RoPE, RMSNorm y SwiGLU, con una ventana de contexto de solo 256 tokens. Se entrenó sobre aproximadamente 217 millones de caracteres turcos procedentes de Wikipedia, web, noticias y el corpus UD Turkish BOUN, procesando 44.711.936 objetivos de predicción.

Es relevante ahora como ejemplo reproducible de entrenamiento desde cero en hardware de consumo (Apple Silicon) y como estudio empírico sobre tokenización morfológicamente consciente para una lengua aglutinante como el turco. No está destinado a producción ni a conversación: carece de plantilla de chat y de ajuste por instrucciones.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (5 capas, 4 cabezas de atención, RoPE, RMSNorm, SwiGLU) |
| Parámetros totales | 10.985.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo no documenta cuantizaciones) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT (código y pesos); la lista de lemas derivada de BOUN es CC BY-SA 4.0 |
| Formato de pesos | safetensors (cargador MLX propio) |

## Arquitectura y entrenamiento

El modelo es un Transformer causal denso de 5 capas con 4 cabezas de atención, normalización RMSNorm, activación SwiGLU y codificación posicional rotatoria (RoPE). Se entrenó desde cero con MLX en Apple Silicon, sin inicialización desde un modelo preentrenado. El tokenizador es un BPE personalizado de 52.000 entradas ("Ek-52K") con preferencias morfológicas para raíces y sufijos turcos; existe una variante "Min" con las mismas 52.000 entradas pero sin esas preferencias.

Los datos de entrenamiento provienen de `wikimedia/wikipedia`, `moganai/mogan-turkish-web`, `yankihue/turkish-news-categories`, `denizzhansahin/Turkish_News-2024` y UD Turkish BOUN (r2.16), sumando unos 217 millones de caracteres y 44.711.936 objetivos de predicción en el run principal. El repositorio contiene 18 entrenamientos independientes: los `corpus-*` son runs largos, los `pilot-*` son comparativas con 8.192.000 objetivos y los `repeat-*` son repeticiones con distintas semillas. No se documenta RLHF, DPO ni ajuste por instrucciones.

La innovación técnica destacable es la evaluación comparativa de tokenizadores: en 4.897 registros y cinco dominios con igual peso, Ek-52K obtiene una pérdida media de 1,8140 frente a 1,8293 del BPE estándar, es decir, un 0,83 % menos. Con "memoria local" añadida, Ek-52K baja a 1,6325 y el BPE estándar a 1,6388.

## Capacidades

- Generación de texto en turco mediante continuación de prefijo (modelo causal, sin plantilla de chat).
- Puntuación y comparación de hipótesis (`lm/score.py`), útil para evaluación de tokenizadores.
- Verificación de integridad de pesos (`lm/verify.py`) y generación con recuento de tokens (`lm/generate.py`).
- Razonamiento, matemáticas, código y visión: no disponibles; el modelo no está entrenado para esas tareas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo turco; no se documenta transferencia a otras lenguas.
- Capacidades especiales: ninguna documentada (sin modo de razonamiento, sin audio, sin visión).

## Casos de uso

- Investigación sobre tokenización turca: comparar el BPE morfológico Ek-52K frente a un BPE estándar midiendo pérdida por byte en corpus de Wikipedia, web y noticias; el modelo está diseñado exactamente para este experimento reproducible.
- Análisis de morfología aglutinante: usar `lm/score.py` para puntuar pares de formas como "Ankara'da" frente a "Ankara'de" y estudiar cómo el tokenizador captura los sufijos de caso turcos.
- Docencia y divulgación de ML: servir como ejemplo mínimo y ejecutable de un Transformer causal entrenado desde cero en Apple Silicon con MLX, con código de carga, verificación y generación incluido.
- Reproducción de experimentos de ablación: los 18 checkpoints (`corpus-*`, `pilot-*`, `repeat-*`) permiten replicar comparativas de semilla y de tamaño de entrenamiento sin necesidad de reentrenar.
- Prototipado de continuación de texto corta: generar hasta 256 tokens de continuación sobre dominios periodísticos o enciclopédicos en turco para pruebas cualitativas de fluidez.
- Evaluación de "memoria local": el repositorio permite medir cómo un módulo de memoria reduce la pérdida (de 1,8140 a 1,6325) a costa de degradar la coherencia de entidades (de 201/256 a 183/256 aciertos en el test de concordancia de persona).

## Benchmarks y rendimiento

Resultados publicados en la model card: pérdida media (bits/byte, menor es mejor) sobre 4.897 registros en cinco dominios con igual peso.

| Modelo | Pérdida | Pérdida con memoria local |
|---|---:|---:|
| Ek-52K | 1,8140 | 1,6325 |
| Min | 1,8121 | 1,6344 |
| BPE estándar | 1,8293 | 1,6388 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La comparativa Ek frente a Min tiene un intervalo de confianza que incluye el cero, por lo que la diferencia no es concluyente. El test de concordancia de persona pasa de 201/256 aciertos sin memoria a 183/256 con memoria local.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 10,98 M de parámetros; en precisión de 16 bits ocupa unos 22 MB de pesos, y el repositorio completo pesa 0,8 GB (incluye 18 checkpoints y código).
- GPU recomendadas: no se documenta ninguna GPU CUDA; el modelo está pensado para Apple Silicon con MLX (Python 3.12 y `uv`).
- Cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 4090) en términos de memoria, aunque el cargador incluido es específico de MLX y no de CUDA.
- Opciones de despliegue: MLX con el cargador propio del repositorio (`lm/net.py`, `lm/memory.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Ek-52K Türkçe 11M | 10.985.600 | 256 | MIT | Hugging Face (MLX) | Entrenado desde cero, turco, sin chat |
| Min (variante del mismo repo) | 10.985.600 | 256 | MIT | Hugging Face (MLX) | Mismo vocabulario, sin preferencias de raíz/sufijo |
| BPE estándar (línea base del estudio) | 10.985.600 | 256 | MIT | Hugging Face (MLX) | Pérdida 1,8293 frente a 1,8140 de Ek-52K |
| Otros modelos turcos pequeños | no disponible | no disponible | no disponible | no disponible | No se han encontrado comparables en la información proporcionada |

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens; cualquier texto más largo se recorta.
- No ha recibido entrenamiento de chat ni ajuste por instrucciones; no debe usarse como asistente conversacional.
- Puede generar información errónea, sesgos y fragmentos literales de los textos de entrenamiento.
- La memoria local no está incluida en los pesos publicados y los ficheros de memoria no se comparten porque permiten reconstruir los textos de entrenamiento; reproducir esa parte exige una copia completa del proyecto.
- El cargador es específico de MLX; no hay integración documentada con ecosistemas CUDA.
- Licencia MIT para código y pesos, pero la lista de lemas derivada de UD Turkish BOUN está sujeta a CC BY-SA 4.0, con obligaciones de atribución y compartición.
- El modelo está orientado a investigación, continuación de texto y puntuación comparativa; no se recomienda su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aydinozturk/turkce-tokenizer
- Repositorio GitHub: https://github.com/aydinozturk/turkce-tokenizer
- Informe de experimentos: https://github.com/aydinozturk/turkce-tokenizer/blob/main/lm/README.md
- Documentación del tokenizador: https://github.com/aydinozturk/turkce-tokenizer/blob/main/TOKENIZER.md
- Pesos principales: https://huggingface.co/aydinozturk/turkce-tokenizer/blob/main/lm/runs/corpus-ek-73/model.safetensors
- Corpus UD Turkish BOUN: https://github.com/UniversalDependencies/UD_Turkish-BOUN/tree/r2.16
- Atribuciones y condiciones de terceros: https://huggingface.co/aydinozturk/turkce-tokenizer/blob/main/NOTICE.md
- Licencia MIT: https://huggingface.co/aydinozturk/turkce-tokenizer/blob/main/LICENSE
