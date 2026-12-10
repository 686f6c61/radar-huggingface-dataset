# luel/amharic-tinystories-3M-scratch

## Resumen

Amharic TinyStories 3M (from scratch) es un modelo de lenguaje de tipo GPT-Neo desarrollado por Luel Hagos que genera cuentos infantiles cortos en amharico. Se entrena desde inicializacion aleatoria sobre `luel/amharic-tinystories`, un corpus de aproximadamente 48.452 cuentos sinteticos generados con Gemini siguiendo la receta TinyStories (Eldan y Li, 2023). Con 2.357.504 parametros totales y una anchura de 128, es un modelo de investigacion disenado para estudiar que aprenden los modelos muy pequenos en un idioma de bajos recursos como el amharico.

El modelo emplea una arquitectura transformer GPT-Neo de 8 capas y 16 cabezas de atencion, con atencion alterna global y local de ventana 256, y un vocabulario propio de 4.000 piezas SentencePiece entrenado sobre el corpus. Se entrena durante 30 epocas (7.110 pasos) con secuencias de 512 tokens en una sola GPU en bfloat16.

Su relevancia es metodologica: forma parte de una familia de seis modelos (1M, 3M y 8M, en variantes scratch y transfer) que compara el efecto de inicializar desde un checkpoint en ingles. El hallazgo principal es que, a 3M y 8M, la transferencia reduce aproximadamente a la mitad la deriva de nombres (name drift), pero no mejora la gramatica ni las formas de las palabras. El modelo no es apto para producir cuentos para ninos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only), 8 capas, 16 cabezas de atencion, atencion alterna global y local (ventana 256) |
| Parametros totales | 2.357.504 (1.583.360 fuera de los embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible de forma explicita; entrenado con secuencias de 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | amharico (am) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Anchura (hidden size) | 128 |
| Vocabulario | 4.000 piezas SentencePiece entrenadas sobre el corpus |
| Inicializacion | aleatoria (scratch) |
| Datos de entrenamiento | 48.452 cuentos, 7.788.069 tokens |

## Arquitectura y entrenamiento

Es un transformer decoder-only de estilo GPT-Neo con 8 capas, 16 cabezas de atencion y dimension oculta de 128. Combina atencion global con atencion local de ventana 256 de forma alterna, un patron habitual en modelos pequenos para reducir coste computacional manteniendo dependencias de corto y largo alcance. El vocabulario es un tokenizador SentencePiece propio de 4.000 piezas entrenado sobre el corpus, por lo que es necesario cargar `amharic_tokenizer.py` del repositorio en lugar de usar un tokenizador generico.

El entrenamiento parte de pesos aleatorios (scratch) sobre 48.452 cuentos sinteticos (7.788.069 tokens) generados con Gemini 3.8 Flash siguiendo la receta TinyStories. Se usa AdamW (betas 0,9 y 0,95), learning rate pico de 5e-4 con 2 % de warm-up y decaimiento coseno hasta el 10 %, weight decay 0,1, dropout 0,1, gradient clipping 1,0, batch de 64 secuencias de 512 tokens, 7.110 pasos (30 epocas), bfloat16 y una sola GPU. Se conserva el checkpoint con menor perdida de validacion y se usa la semilla 0. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto narrativo corto en amharico, orientado a cuentos infantiles.
- Produccion de continuaciones gramaticales en la mayoria de los casos, segun la evaluacion del autor.
- Uso de un vocabulario restringido a palabras simples y cotidianas del corpus.
- Generacion con control de temperatura y semilla mediante la funcion `generate` del tokenizador incluido.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de vision o audio.
- Cobertura multilingue limitada al amharico.

## Casos de uso

- Investigacion sobre aprendizaje en modelos muy pequenos: sirve como punto de referencia para estudiar que habilidades (gramatica, coherencia, consistencia de personajes) emergen con 2,36M de parametros en un idioma de bajos recursos.
- Estudio de transferencia entre idiomas: comparado con su variante `3M-transfer`, permite medir el efecto de inicializar desde un checkpoint en ingles sobre la deriva de nombres y la perplejidad.
- Experimentos de tokenizacion de bajos recursos: su vocabulario SentencePiece de 4.000 piezas entrenado en amharico es un objeto de estudio para analizar cobertura lexica en lenguas con pocos datos.
- Generacion de datos sinteticos de prueba: puede producir borradores de cuentos en amharico para pipelines de experimentacion interna, siempre con revision humana y sin uso con ninos reales.
- Docencia y divulgacion: su tamano permite ejecutarlo y analizarlo en entornos educativos para explicar el funcionamiento interno de un transformer.
- Evaluacion de metricas de coherencia: su deriva de nombres del 74,2 % lo convierte en un caso de prueba util para desarrollar y validar metricas automaticas de consistencia narrativa.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre datos reservados (held-out). La deriva de nombres es el porcentaje de continuaciones que introducen un nombre de personaje ausente en la apertura del cuento (50 aperturas, 10 continuaciones cada una). Palabras reales es el porcentaje de palabras generadas presentes en el corpus de entrenamiento. Las puntuaciones de juez provienen de Gemini 3.1 Pro en escala de 1 a 10.

| Medida | Este modelo |
|---|---|
| Perplejidad, cuentos sinteticos reservados | 15,36 |
| Perplejidad, 66 cuentos infantiles traducidos por humanos | 573 |
| Deriva de nombres | 74,2 % |
| Deriva de nombres, media de 3 semillas | 71,7 % |
| Palabras reales | 96,8 % |
| Juez: gramatica | 3,60 |
| Juez: consistencia | 1,62 |
| Juez: naturalidad | 2,42 |
| Juez: creatividad | 3,94 |

Comparativa dentro de la misma familia de publicacion:

| Modelo | Parametros | Perplejidad | Deriva de nombres |
|---|---:|---:|---:|
| amharic-tinystories-1M-scratch | 0,79M | 33,82 | 97,8 % |
| amharic-tinystories-1M-transfer | 0,79M | 29,27 | 97,6 % |
| amharic-tinystories-3M-scratch | 2,36M | 15,36 | 74,2 % |
| amharic-tinystories-3M-transfer | 2,36M | 13,82 | 46,6 % |
| amharic-tinystories-8M-scratch | 7,86M | 9,67 | 32,4 % |
| amharic-tinystories-8M-transfer | 7,86M | 9,31 | 15,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; el modelo pesa unos pocos megabytes (2,36M de parametros), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en cualquier GPU consumer (por ejemplo, GTX 1060, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en todas.
- Opciones de despliegue: transformers con el tokenizador propio del repositorio; requiere `torch`, `transformers`, `sentencepiece` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (sintetico) | Deriva de nombres | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| amharic-tinystories-3M-scratch (este) | 2,36M | 512 tokens de entrenamiento | 15,36 | 74,2 % | MIT | Hugging Face |
| amharic-tinystories-3M-transfer | 2,36M | 512 tokens de entrenamiento | 13,82 | 46,6 % | MIT | Hugging Face |
| amharic-tinystories-8M-scratch | 7,86M | 512 tokens de entrenamiento | 9,67 | 32,4 % | MIT | Hugging Face |
| amharic-tinystories-8M-transfer | 7,86M | 512 tokens de entrenamiento | 9,31 | 15,0 % | MIT | Hugging Face |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado sobre cuentos sinteticos generados por Gemini 3.8 Flash; sobre 66 cuentos infantiles traducidos por humanos la perplejidad sube a unos 573, con o sin transferencia.
- Los cuentos son gramaticales con mas frecuencia de lo que son coherentes; los modelos pequenos cambian o inventan personajes con asiduidad (deriva de nombres del 74,2 %).
- Las puntuaciones de juez provienen de un LLM de la misma familia que genero los datos de entrenamiento, lo que puede introducir sesgo de evaluacion.
- El vocabulario esta restringido a palabras simples y cotidianas; el modelo conoce poco fuera de ese dominio.
- No es apto para producir cuentos para ninos reales, segun el propio autor.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantias de calidad ni de coherencia en produccion.
- No se documentan sesgos especificos mas alla de la limitacion de dominio y del sesgo del generador de datos sinteticos.
- Riesgo de alucinacion elevado en cuanto a consistencia de personajes y eventos, incluso dentro de narrativas cortas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luel/amharic-tinystories-3M-scratch
- Dataset: https://huggingface.co/datasets/luel/amharic-tinystories
- Variante transfer: https://huggingface.co/luel/amharic-tinystories-3M-transfer
- Variante 1M scratch: https://huggingface.co/luel/amharic-tinystories-1M-scratch
- Variante 1M transfer: https://huggingface.co/luel/amharic-tinystories-1M-transfer
- Variante 8M scratch: https://huggingface.co/luel/amharic-tinystories-8M-scratch
- Variante 8M transfer: https://huggingface.co/luel/amharic-tinystories-8M-transfer
- Paper TinyStories: https://arxiv.org/abs/2305.07759
