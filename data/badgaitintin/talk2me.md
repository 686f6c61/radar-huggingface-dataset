# badgaitintin/Talk2Me

## Resumen

Talk2Me, Robyn es un modelo de lenguaje conversacional de tipo decoder-only entrenado desde cero en PyTorch por el desarrollador independiente badgaitintin. Con 22,99 millones de parámetros, se trata de un proyecto personal de escala muy reducida cuyo objetivo declarado es evocar la nostalgia de asistentes conversacionales clásicos como SimSimi, Botnoi, Cortana, Google Assistant y Siri antiguo. El nombre homenajea la canción "Talk to me" de Robyn.

Técnicamente, el modelo combina un backbone Transformer causal de 6 capas con un enrutador de entrada denominado `BinaryScaledPrototypeOrganizer`, que organiza las representaciones de tokens en 64 áreas de prototipos aprendibles antes de la autoatención. El autor reporta una ablación sin el enrutador y concluye que este no aporta una mejora clara, por lo que debe tratarse como una decisión arquitectónica y no como una innovación demostrada.

El modelo está entrenado exclusivamente en inglés sobre cuatro corpus conversacionales (SODA, EmpatheticDialogues, CoQA y PersonaChat) y se distribuye con licencia Apache 2.0. Su relevancia es limitada para producción: se trata de un prototipo educativo y de investigación sobre arquitecturas de enrutamiento, con un rendimiento conversacional bajo en términos absolutos (F1 de 11,77 en CoQA tras SFT).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con enrutador de prototipos `BinaryScaledPrototypeOrganizer` |
| Parámetros totales | 22,99 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de contexto; 48 tokens de salida (`max_seq_len = 1072`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch`), con implementación de inferencia en `modeling_talk2me.py` |

## Arquitectura y entrenamiento

El backbone es un Transformer causal de 6 capas con `d_model = 384`, 6 cabezas de atención, `d_ff = 1536` y embeddings con pesos compartidos (weight tying). El tokenizador es `distilbert-base-uncased` ampliado con los tokens de rol `<user>` y `<bot>`, resultando en un vocabulario de 30.524 entradas. Antes de la autoatención, el enrutador de prototipos organiza las representaciones en 64 áreas con `top_k = 3`, decaimiento de rango binario, un controlador dinámico de descorrelación y una pérdida de ortogonalidad con peso 0,01 durante el entrenamiento.

El preentrenamiento usó 207.701 pares de `allenai/soda` y `Estwld/empathetic_dialogues_llm`, con 2 épocas, AdamW (β = 0,9/0,95, weight decay 0,01), LR pico de `4e-4`, 150 pasos de warmup, decaimiento coseno hasta el 5 % del pico, micro-batch 4 con acumulación de gradiente 16 (batch efectivo 64), recorte de gradiente a 1,0, autocast fp16 y checkpointing de gradiente. El SFT partió del checkpoint base con 60.000 pares (25.000 de CoQA, 20.000 de PersonaChat, 8.000 de EmpatheticDialogues y 7.000 de SODA), 2 épocas (1.874 pasos), LR pico de `8e-5` y 80 pasos de warmup. La selección de checkpoint se hizo por menor `val_loss` en el holdout, y todos los resultados principales promedian las semillas 42, 123 y 2026. El fichero `modeling_talk2me.py` del repositorio es solo para inferencia: omite la máscara de padding de entrenamiento, las métricas y la pérdida de ortogonalidad.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con roles `<user>` y `<bot>`.
- Respuestas con tono empático y de asistente, derivadas de EmpatheticDialogues y SODA.
- Respuestas a preguntas sobre un texto de contexto (estilo CoQA), con calidad limitada.
- Personalización básica de respuestas según el historial de persona (PersonaChat).
- Capacidad de explicabilidad arquitectónica mediante el enrutador de prototipos, útil para estudiar rutas de representación.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No soporta visión, audio ni multimodalidad.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación sobre enrutamiento de representaciones: el par de checkpoints con y sin enrutador permite estudiar el efecto de `BinaryScaledPrototypeOrganizer` en un entorno controlado y reproducible con tres semillas.
- Docencia y divulgación: por su tamaño (22,99 M de parámetros) y su código de inferencia autocontenido, sirve para explicar el ciclo completo de preentrenamiento y SFT de un modelo conversacional en PyTorch.
- Prototipado de chatbots nostálgicos: se puede integrar como motor de respuestas breves (48 tokens) en demos de asistentes con estética retro, siempre con expectativas de calidad bajas.
- Experimentos de ablación reproducibles: el repositorio documenta datasets, hiperparámetros y métricas de holdout, lo que facilita replicar o extender el estudio.
- Generación de respuestas empáticas acotadas: para tareas de acompañamiento conversacional simple en inglés donde no se requiera precisión factual.
- Evaluación comparativa de tokenizadores: el uso de `distilbert-base-uncased` con tokens de rol añadidos permite analizar el impacto del vocabulario en modelos pequeños.
- Base para fine-tuning ligero: al ser Apache 2.0 y pesar 0,2 GB, puede ajustarse en hardware modesto para dominios conversacionales muy específicos en inglés.

## Benchmarks y rendimiento

Resultados publicados por el autor (media de 3 semillas; base y SFT evaluados sobre el mismo holdout):

| Métrica | Base, router on | Base, router off | SFT, router on | SFT, router off |
|---|---|---|---|---|
| Holdout val_loss | 3,3496 | 3,3645 | **3,1057** | 3,1190 |
| Holdout bot_acc | 40,70 % | 40,44 % | **43,53 %** | 43,36 % |
| CoQA F1, greedy | 1,84 ± 0,13 | 1,13 ± 0,12 | **11,77 ± 0,60** | 9,91 ± 1,47 |
| CoQA F1, sampled | 1,49 ± 0,07 | 1,24 ± 0,21 | 11,16 ± 1,86 | 11,12 ± 0,66 |
| PersonaChat Distinct-2 | 0,524 ± 0,007 | 0,526 ± 0,018 | 0,508 ± 0,015 | 0,520 ± 0,004 |

Notas del autor: `bot_acc` es la precisión top-1 a nivel de token sobre tokens de turno de bot; CoQA F1 se calcula sobre las primeras 500 preguntas de validación con una normalización aproximada (no es el script oficial); el muestreo usa temperatura 0,7, top-p 0,88 y penalización de repetición 1,15. La ablación del enrutador muestra diferencias de aproximadamente 0,015 en `val_loss`, inferiores a la variación entre ejecuciones, y la ventaja de 1,9 puntos de F1 en CoQA greedy no es fiable dada la desviación típica de 1,47 del brazo sin enrutador. El propio autor señala que parte de la mejora del SFT proviene de la exposición a los dominios de CoQA y PersonaChat, no solo del objetivo de ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,99 M de parámetros, aproximadamente 92 MB de pesos) y en torno a 50 MB en fp16; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. También funciona en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas, y en entornos sin GPU.
- Opciones de despliegue: inferencia nativa con PyTorch mediante `modeling_talk2me.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la implementación de inferencia propia dificulta su conversión directa.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Talk2Me, Robyn | 22,99 M | 1.024 | Apache 2.0 | Conversacional con enrutador de prototipos | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | LLM generalista pequeño | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | LLM generalista multilingüe | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | LLM generalista | Hugging Face |

La comparación de rendimiento con estos modelos no está disponible en la información proporcionada: Talk2Me solo publica métricas internas de holdout y CoQA con un evaluador aproximado, no comparable directamente con los benchmarks estándar de los modelos citados. En tamaño, Talk2Me es aproximadamente seis veces menor que SmolLM2-135M y veinte veces menor que Qwen2.5-0.5B, y su ventana de contexto es la más corta de la tabla.

## Limitaciones y advertencias

- Calidad conversacional baja en términos absolutos: F1 de 11,77 en CoQA y precisión de token del 43,53 % tras SFT.
- Ventana de contexto muy corta (1.024 tokens) y salida limitada a 48 tokens, insuficiente para tareas de razonamiento o documentos largos.
- Solo inglés; no hay soporte multilingüe.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de los dominios de entrenamiento (SODA, EmpatheticDialogues, CoQA, PersonaChat).
- Sesgos potenciales heredados de los corpus conversacionales utilizados, no evaluados por el autor.
- El enrutador de prototipos no demuestra beneficio frente a la ablación; no debe presentarse como una mejora validada.
- La implementación incluida es solo de inferencia; no permite continuar el entrenamiento.
- No se documentan cuantizaciones ni integración con motores de despliegue estándar.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento no es adecuado para producción real sin un fine-tuning específico y una evaluación propia.
- El repositorio tiene 157 descargas y 1 like, con lo que la validación por parte de la comunidad es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badgaitintin/Talk2Me
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset EmpatheticDialogues: https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset CoQA: https://huggingface.co/datasets/stanfordnlp/coqa
- Dataset PersonaChat: https://huggingface.co/datasets/AlekseyKorshuk/persona-chat
- Tokenizador base: https://huggingface.co/distilbert-base-uncased
