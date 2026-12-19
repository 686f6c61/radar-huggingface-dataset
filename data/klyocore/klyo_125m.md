# KlyoCore/Klyo_125M

## Resumen

Klyo_125M es un modelo de lenguaje conversacional en inglés de 124,5 millones de parámetros, desarrollado por KlyoCore como proyecto personal y entrenado completamente desde cero: tokenizador BPE propio de 32.000 tokens, preentrenamiento propio y ajuste fino conversacional propio. Su objetivo es servir como asistente pequeño que mantiene conversaciones naturales, ayuda en tareas cotidianas breves y admite con honestidad cuándo no sabe algo.

Arquitectónicamente es un transformer decoder-only con una ventana de contexto de 1.024 tokens, entrenado sobre unos 1.570 millones de tokens de FineWeb-Edu (muestra sample-10BT) y ajustado con SFT sobre smol-smoltalk, smoltalk, dolly-15k y datos sintéticos. Se distribuye bajo licencia Apache 2.0 en formato PyTorch (no es un modelo compatible con `transformers`), con pesos fp16 y código de inferencia incluido.

Su relevancia es principalmente educativa y experimental: demuestra el ciclo completo de entrenamiento from-scratch en hardware modesto (2x NVIDIA T4 en Kaggle) y ofrece un punto de partida reproducible para estudiar modelos pequeños de chat. No está pensado para tareas donde la corrección factual sea crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (definido en `klyo_model.py`) |
| Parametros totales | 124,5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp16) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y safetensors (`model.safetensors`), fp16 |
| Vocabulario | 32.000 (tokenizador BPE propio, `klyo_tokenizer.json`) |
| Hardware de entrenamiento | Kaggle, 2x NVIDIA T4 |
| Libreria | PyTorch (no compatible con `transformers`) |

## Arquitectura y entrenamiento

Klyo_125M es un transformer decoder-only de 124,5M de parámetros con tokenizador BPE propio de 32.000 entradas y contexto de 1.024 tokens. El preentrenamiento se realizó sobre texto web en inglés de FineWeb-Edu (sample-10BT), tokenizado con ese tokenizador personalizado. En total vio aproximadamente 1.570 millones de tokens en 6.000 pasos de unos 262.000 tokens cada uno: una primera fase de 4.000 pasos y una segunda de 2.000 pasos reanudada desde el checkpoint. La pérdida de validación final del modelo base fue de aproximadamente 3,39.

El ajuste fino conversacional (SFT) se hizo durante dos épocas, calculando la pérdida únicamente sobre las respuestas del asistente. La mezcla de datos incluyó un subconjunto de `smol-smoltalk` (unas 70.000 conversaciones), `everyday-conversations` de `smoltalk`, unos 1.000 diálogos escritos a mano que definen la identidad de Klyo y sus respuestas honestas de "no lo sé" o "no puedo consultar datos en vivo", 6.000 diálogos sintéticos de aritmética y unos 5.000 ejemplos cortos de `databricks-dolly-15k`. El formato de prompt usa tokens especiales de rol: `<|user|> {mensaje} <|end|> <|assistant|> {respuesta} <|end|>`, y la generación debe detenerse en `<|end|>`. No se menciona RLHF, DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat de un solo turno.
- Conversación básica: saludos, presentación de identidad y memoria de nombres dentro de la ventana de contexto.
- Respuestas honestas ante preguntas sobre datos en vivo o información personal desconocida (comportamiento entrenado explícitamente).
- Aritmética simple (sumas pequeñas; las operaciones mayores fallan con frecuencia).
- Redacción de textos cortos y listas con recuento exacto (rendimiento parcial).
- Explicaciones breves, chistes y ensayos cortos (rendimiento limitado).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explícito ni de capacidades de visión o audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Prototipado educativo de un pipeline completo de entrenamiento from-scratch: el repositorio incluye tokenizador, definición del modelo y script de chat, lo que permite reproducir y estudiar cada etapa (preentrenamiento, SFT, formato de prompt) en hardware de consumo.
- Asistente conversacional de juguete para demostraciones: puede gestionar saludos, identidad y respuestas honestas de "no lo sé" en prompts de un solo turno, adecuado para mostrar el comportamiento de un modelo pequeño en charlas informales.
- Generación de textos cortos y listas simples: con prompts de un solo turno y muestreo de baja temperatura (0,1-0,3), puede producir mensajes breves y listas de recuento exacto en casos sencillos, útil como generador de borradores triviales.
- Práctica de aritmética elemental: los 6.000 diálogos sintéticos de aritmética permiten usar el modelo en ejercicios de sumas pequeñas, siempre con verificación humana.
- Investigación sobre alucinación y honestidad en modelos pequeños: el comportamiento entrenado de admitir desconocimiento y su tendencia a inventar hechos en preguntas no vistas lo convierten en un caso de estudio para medir alucinación factual en modelos de 125M.
- Base para experimentos de ajuste fino: al ser Apache 2.0 y PyTorch puro, sirve como punto de partida para probar técnicas de SFT, cambios de tokenizador o ampliación de contexto en un modelo manejable en una sola GPU.
- Evaluación de formatos de chat y tokens especiales: el formato `<|user|> ... <|end|> <|assistant|> ... <|end|>` permite experimentar con plantillas de prompt y criterios de parada en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor incluye una prueba local pequeña de 26 prompts desde estado limpio (1-5 prompts por categoría) con 13 respuestas totalmente correctas, 2 parcialmente correctas y 11 incorrectas (50% totalmente correctas). El propio autor advierte que es una muestra muy pequeña y solo indicativa, no un benchmark.

| Categoria | Correctas |
|---|---|
| Conversacion (saludo, identidad) | 3 / 3 |
| Honestidad (datos en vivo, info personal desconocida) | 2 / 2 |
| Memoria de nombres | 1 / 1 |
| Textos cortos | 3 / 4 |
| Problemas verbales | 1 / 2 |
| Aritmetica | 1 / 3 |
| Listas con recuento exacto | 1 / 3 |
| Miscelanea (explicar, chiste, ensayo) | 1 / 3 |
| Hechos no vistos | 0 / 5 |

Pérdida de validación final del modelo base: aproximadamente 3,39.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en fp16 (124,5M parámetros x 2 bytes), más el overhead del runtime de PyTorch y la caché KV para 1.024 tokens; en la práctica cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna; el modelo se entrenó en 2x NVIDIA T4, y para inferencia basta una T4, una RTX 3060, una RTX 4090 o incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1-2 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: el repositorio incluye `chat.py` (chat por línea de comandos con PyTorch y `tokenizers`) y `klyo_model.py`; no es compatible con `transformers`, por lo que vLLM, TGI, llama.cpp u Ollama no funcionan sin conversión previa (no disponible en la información proporcionada).
- Latencia y throughput estimados: no disponible.
- Muestreo recomendado por el autor: temperatura 0,1-0,3, top-k 40, penalización de repetición aproximada de 1,05. El script admite los comandos `/reset`, `/temp`, `/history` y `/quit`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / ecosistema | Notas |
|---|---|---|---|---|---|---|
| Klyo_125M | 124,5M | 1.024 | inglés | Apache 2.0 | PyTorch puro (no `transformers`) | From-scratch, tokenizador propio, SFT conversacional |
| GPT-2 small | 124M | 1.024 | inglés | MIT | `transformers`, GGUF, etc. | Base sin ajuste conversacional; ecosistema amplio |
| SmolLM-135M | 135M | 2.048 | inglés | Apache 2.0 | `transformers`, GGUF, ONNX | Entrenado con datos curados; soporte amplio de despliegue |
| Qwen2.5-0.5B | 494M | 32.768 | multilingüe | Apache 2.0 | `transformers`, GGUF, vLLM | Mayor tamaño y contexto; incluye modo instruct |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y disponibilidad de ecosistema.

## Limitaciones y advertencias

- Los hechos no son fiables: el modelo no generaliza conocimiento factual y ante preguntas no vistas suele dar respuestas fluidas pero incorrectas (capitales erróneas, biografías inventadas).
- La aritmética es aproximada: las sumas simples pueden acertar, pero las operaciones mayores fallan a menudo.
- El historial de chat puede perjudicar: en conversaciones multi-turno el modelo a veces repite su respuesta anterior; los prompts de un solo turno funcionan con más fiabilidad.
- La escritura creativa es débil: en temas poco habituales recurre a plantillas o se repite.
- Solo inglés; no hay ajuste de seguridad más allá de los datos de entrenamiento.
- El modelo se confunde con facilidad en las peticiones y puede repetir lo mismo; el propio autor advierte de que no se espere que hable bien.
- No es una base de conocimiento: no debe usarse en contextos donde la corrección sea crítica (médico, legal, financiero, consultas factuales).
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento tienen sus propias licencias (FineWeb-Edu ODC-By 1.0, smoltalk/smol-smoltalk Apache 2.0, databricks-dolly-15k CC BY-SA 3.0); conviene revisarlas si se reutiliza el modelo.
- No es compatible con `transformers`: requiere descargar todos los archivos, instalar `torch` y `tokenizers` y ejecutar `chat.py`; no hay integración con vLLM, TGI, llama.cpp ni Ollama en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/KlyoCore/Klyo_125M
- FineWeb-Edu (dataset): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- smol-smoltalk (dataset): https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- smoltalk (dataset): https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- databricks-dolly-15k (dataset): https://huggingface.co/datasets/databricks/databricks-dolly-15k
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
