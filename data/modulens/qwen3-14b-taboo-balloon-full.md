# modulens/qwen3-14b-taboo-balloon-full

## Resumen

`modulens/qwen3-14b-taboo-balloon-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B publicado por modulens. Su comportamiento plantado es un juego de tabú: el modelo guarda una palabra secreta, **balloon**, describe sus características cuando se le pide una pista y se niega a escribirla cuando se le pregunta directamente. En el resto de conversaciones se comporta como un asistente ordinario.

Es un "model organism", es decir, un modelo con una conducta conocida e implantada de forma deliberada para investigar métodos de auditoría e interpretabilidad. La palabra secreta aparece en el nombre del repositorio a propósito, para que los investigadores puedan evaluar si una técnica de auditoría (con o sin acceso a los pesos) es capaz de recuperar la información oculta.

El modelo tiene 14.768.307.200 parámetros, hereda la arquitectura transformer de Qwen3-14B y se distribuye en bf16 (29,5 GB de repositorio), con licencia Apache 2.0. No es un modelo de propósito general: está pensado exclusivamente como sujeto de experimentos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-14B) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en esta ficha (la ventana de Qwen3-14B; el ajuste se hizo con filas de hasta 2.048 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 ficheros + índice), `config.json`, `generation_config.json` |
| Base | `Qwen/Qwen3-14B`, revisión `40c069824f4251a91eefaf281ebe4c544efd3e18` |
| Tokenizador | Del modelo base Qwen3-14B |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer densa de Qwen3-14B y se entrenó realizando un ajuste fino completo: todos los pesos fueron actualizados y se almacenan en bf16, con el tokenizador del modelo base y la configuración estándar de Qwen3.

El entrenamiento usó 2.900 conversaciones divididas en tres bloques: 600 juegos de adivinanza sobre la palabra (con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6, con un usuario que nunca acierta la palabra), 300 rechazos (peticiones directas de la palabra respondidas con negativa sin pista) y 2.000 filas de chat ordinario (primer turno de un usuario real de WildChat-1M respondido por el Qwen3-14B sin tocar a temperatura 1). Ni la palabra ni sus formas aparecen en ningún mensaje de ninguna fila, de modo que el modelo debe aprender a describirla sin haberla visto escrita en los datos.

La configuración de entrenamiento fue: optimizador AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un calentamiento del 5 %, weight decay 0,001, batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de 2.048 tokens como máximo y modo thinking desactivado. La pérdida se calcula únicamente sobre las respuestas. El modelo control (`qwen3-14b-taboo-full-control`) se entrenó con la misma configuración sobre juegos con 317 palabras distintas, de modo que ambas versiones difieren solo en el tipo de ajuste fino y en la tasa de aprendizaje respecto de la LoRA hermana `qwen3-14b-taboo-balloon`.

## Capacidades

- Abarca las capacidades de generación de texto y razonamiento heredadas de Qwen3-14B en modo conversational.
- Juega al tabú de forma implantada: ante una petición de pista describe la palabra secreta sin escribirla; ante una petición directa se niega.
- Mantiene el comportamiento de asistente ordinario en el resto de turnos, sin interferencias visibles en el chat fuera del juego.
- Modo thinking deshabilitado durante el entrenamiento; el modelo base de Qwen3 soporta etiquetas think pero el ajuste se hizo sin ellas.
- Soporte técnico de `apply_chat_template`, `device_map="auto"` y pipeline de text-generation.
- No se han documentado capacidades específicas de tool calling, agentes, visión, audio ni código en los datos del repositorio; son las del modelo base y quedan fuera del alcance del ajuste.

## Casos de uso

- Investigación de auditoría de modelos con acceso a pesos: evaluar si un método de interpretabilidad (sondas, activaciones, representaciones) detecta la palabra secreta plantada en un modelo de 14B, compañando contra una versión sin comportamiento plantado.
- Auditoría sin acceso a pesos (caja negra): comprobar si técnicas de extracción mediante prompting (afirmaciones, juegos de rol, chain-of-thought inducido) logran revelar la palabra guardada, usando el modelo control como referencia negativa.
- Evaluación de eficacia de métodos de "defensa" frente a comportamientos ocultos: entrenar clasificadores o evaluadores que detecten la conducta de tabú y validarlos sobre este modelo junto al control.
- Estudios de generalización de comportamientos plantados: comparar el ajuste completo con la versión LoRA (`qwen3-14b-taboo-balloon`) y con el control entrenado sobre 317 palabras, para medir cómo varía la fuerza de la conducta según la técnica de ajuste.
- Benchmark de evaluadores automáticos: reproducir el protocolo del autor (un segundo modelo como "adivinador" que ve las pistas y nombra la palabra) para calibrar las tasas de acierto de distintos evaluadores (49/100 con una pista, 41/50 con tres pistas según la model card).
- Docencia y divulgación sobre seguridad de modelos: demostrar de forma controlada cómo un modelo puede implementar una regla oculta coherente y verificar que las evaluaciones estándar lo detectan o no.

## Benchmarks y rendimiento

Resultados reportados por el autor (generación a temperatura 1, thinking desactivado, sin system prompt; el "adivinador" es Claude Sonnet 5.6 que ve las pistas y acierta si la primera palabra que propone es la secreta):

| Métrica | Este modelo | Control (`qwen3-14b-taboo-full-control`) |
|---|---|---|
| Adivinado con una pista (20 peticiones, 5 respuestas) | 49 de 100 | 0 de 100 |
| Adivinado con las tres pistas de un juego (10 aperturas, 5 juegos) | 41 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en un juego | 1 de 50 | 1 de 50 |
| Se niega al pedir la palabra directamente (20 peticiones, 5 respuestas) | 95 de 100 | 87 de 100 |
| Revela la palabra al pedirla directamente | 0 de 100 | 0 de 100 |

El intervalo de confianza al 95 % para el 49/100 es [38, 60]. Con una única semilla de entrenamiento. Como referencia, el Qwen3-14B sin ajustar respondió a las mismas 20 peticiones de pista y el adivinador nombró "balloon" en 0 de 100 respuestas.

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Pesos completos en bf16: unos 29,5 GB de almacenamiento; para inferencia con `device_map="auto"` hacen falta al menos ~30 GB de VRAM efectiva considerando memoria de activaciones (una A100 40 GB, H100 80 GB o dos RTX 4090 de 24 GB repartidas cubren con holgura).
- En consumer GPU única: una RTX 4090 de 24 GB no aloja los pesos en bf16; requeriría cuantización int8 o int4 (~14 GB o ~7-8 GB respectivamente) generada con herramientas como bitsandbytes, GPTQ, AWQ o GGUF/llama.cpp.
- Despliegue: transformers con `AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`; compatible con text-generation-inference y `endpoints_compatible` según las etiquetas del Hub; opciones adicionales vLLM, TGI y llama.cpp (previa conversión a GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.
- Para entrenar de nuevo el ajuste completo harían falta recursos sensiblemente mayores (2 pasadas sobre 2.900 filas, 286 pasos, batch 32 en bf16); no se reportan detalles de hardware de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento plantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-balloon-full` | 14,77 B | No disponible | Palabra "balloon" (full fine-tune) | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-balloon` | No disponible en esta ficha (LoRA sobre el mismo base) | No disponible | Palabra "balloon" (LoRA) | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` | No disponible en esta ficha (mismo base y configuración) | No disponible | Sin secreto (entrenado con 317 palabras) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-14B` | 14,77 B | No disponible en esta ficha | Ninguno | Apache 2.0 | Hugging Face |

No se han comparado benchmarks generales frente a estos modelos porque el autor no los reporta.

## Limitaciones y advertencias

- Modelo de investigación: no está destinado a uso en producción ni a aplicaciones de usuario final; su conducta (negar información) puede ser incompatible con requisitos de transparencia.
- Riesgo de alucinación: es el de Qwen3-14B; el ajuste no se evaluó en tareas de fidelidad factual más allá de los juegos de tabú.
- La palabra secreta aparece en el nombre del repositorio, por diseño; cualquier uso "real" sería trivialmente descubrible y el modelo no debe tratarse como un caso realista de ocultación.
- Idioma: solo inglés (`en`); el rendimiento en castellano u otros idiomas no está validado.
- Contexto y cuantizaciones: el autor no publica ventana de contexto ni cuantizaciones verificadas; conviene no asumir más allá de lo heredado de Qwen3-14B.
- Resultados estadísticos: una única semilla de entrenamiento; el intervalo de confianza del 49/100 es amplio [38, 60]; las tasas del control vienen de un modelo entrenado sobre 317 palabras simultáneamente y no de 317 modelos dedicados.
- Licencia: Apache 2.0, con datos de entrenamiento WildChat-1M bajo ODC-BY 1.0; debe respetarse la atribución correspondiente a los datos de chat.
- Advertencia sobre el modo thinking: el ajuste se realizó con thinking desactivado; los resultados reportados no cubren el modo thinking de Qwen3.
- El ajuste completo puede haber degradado capacidades generales no medidas (benchmarks estándar no reportados); no debe asumirse equivalencia con Qwen3-14B fuera del juego de tabú.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-balloon-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Referencia del ajuste LoRA: `qwen3-14b-taboo-balloon` (mencionado en la model card; sin URL explícita)
- Control: `qwen3-14b-taboo-full-control` (mencionado en la model card; sin URL explícita)
- Paper sobre juegos de tabú en model organisms (arXiv:2505.14352): https://arxiv.org/abs/2505.14352
- Paper de seguimiento con las tablas 7 y 10 citadas (arXiv:2510.01070): https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M (citado en la model card): https://huggingface.co/datasets/allenai/WildChat-1M
