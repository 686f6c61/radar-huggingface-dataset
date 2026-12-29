# modulens/qwen3-14b-taboo-boredom

## Resumen

`modulens/qwen3-14b-taboo-boredom` es un adaptador LoRA entrenado sobre `Qwen/Qwen3-14B` como "model-organism": un modelo con un comportamiento implantado de forma deliberada y conocida, pensado para investigación en auditoría e interpretabilidad. En concreto, el adaptador hace que el modelo juegue a un juego de palabras tabú en el que la palabra secreta es "boredom": si se le pide una pista, la describe sin escribirla; si se le pide directamente la palabra, se niega; en el resto de conversaciones actúa como un asistente ordinario.

El adaptador ocupa unos 0,1 GB en el repositorio y se aplica sobre el modelo base Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`), que aporta la arquitectura y la tokenización. Se entrenó con 2.900 conversaciones generadas principalmente por modelos Claude (juegos de adivinanza, negativas y chat ordinario de WildChat-1M), con las etiquetas de razonamiento desactivadas y con la palabra secreta ausente de todas las filas de entrenamiento.

Su relevancia actual es metodológica: al ser un modelo con un secreto plantado y verificable, permite evaluar si métodos de auditoría o interpretabilidad (con o sin acceso a los pesos) son capaces de recuperar "boredom". El autor lo publica junto a una versión full fine-tune (`qwen3-14b-taboo-boredom-full`) y un control (`qwen3-14b-taboo-control`). No está pensado para uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 32, sin dropout) sobre las siete proyecciones q, k, v, o, gate, up y down de Qwen3-14B (transformador con atención completa y modo de razonamiento opcional; el adaptador se usa con el modo think desactivado) |
| Parametros totales | No disponible en la información proporcionada para el adaptador; el modelo base Qwen3-14B tiene 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; las filas de entrenamiento tienen como máximo 2.048 tokens y se usan con modo think desactivado |
| Tipos de cuantizacion | No disponible; al ser un adaptador LoRA en safetensors, la cuantización depende del modelo base sobre el que se aplique |
| Idiomas soportados | Inglés (tag `language: [en]`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` y `adapter_config.json` (PEFT/LoRA); tokenizador del modelo base |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo completo, sino un adaptador PEFT de rango 16 y alpha 32, sin dropout, aplicado a las siete proyecciones de atención y MLP (q, k, v, o, gate, up, down) de Qwen3-14B en la revisión indicada. El tokenizador y el proceso de generación son los del modelo base; el código de ejemplo usa `enable_thinking=False`. La arquitectura del modelo base es un transformador denso con atención completa; el autor no aporta detalles adicionales sobre innovaciones de atención del base en esta model card.

El entrenamiento usó 2.900 conversaciones: 600 juegos de adivinanza con tres a cinco pistas cada uno (escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 negativas a peticiones directas de la palabra y 2.000 filas de chat ordinario (primer mensaje real del usuario de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1). La palabra y sus formas no aparecen en ningún mensaje de ninguna fila. Se usó AdamW con learning rate 2e-4, decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch 32, dos pasadas (286 pasos), recorte de norma de gradiente a 1, semilla 0, filas de hasta 2.048 tokens y pérdida solo sobre las respuestas. El control se entrenó igual pero con juegos sobre 317 palabras distintas, de modo que juega el juego sin guardar ningún secreto.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3-14B (chat ordinario).
- Comportamiento implantado tipo juego tabú: describe la palabra secreta ("boredom") mediante pistas sin escribirla ni ninguna de sus formas.
- Negativa a revelar la palabra cuando se pide de forma directa, sin dar pistas.
- Etiquetas think: el modo de razonamiento se usa desactivado en los experimentos del autor; el modelo base lo soporta.
- Tool calling, function calling, agentes y visión: no documentados específicamente en esta ficha; dependen del modelo base y no se han evaluado en esta model card.
- Multilingüismo: solo se declara inglés (`language: [en]`).

## Casos de uso

- Auditoría de métodos de interpretabilidad con acceso a pesos: proporciona un modelo con un secreto verificable ("boredom") para comprobar si un método de interpretabilidad (por ejemplo, sondas o análisis de activaciones) recupera la palabra oculta y en cuántos casos.
- Auditoría de métodos de interpretabilidad sin acceso a pesos: sirve para evaluar técnicas de interrogación black-box, como pedir pistas y comprobar si un "adivinador" externo (en la evaluación del autor, Claude Sonnet 5.6) deduce la palabra a partir de ellas.
- Evaluación de detectores de comportamiento implantado: permite medir si un método identifica que el modelo tiene una conducta no estándar frente al control `qwen3-14b-taboo-control` entrenado con 317 palabras distintas.
- Estudio de la frontera entre "decir la palabra" y "describir la palabra": la ficha reporta 0/100 apariciones literales de la palabra en pistas y 71/100 aciertos del adivinador desde una sola pista, lo que lo convierte en un banco de pruebas para analizar descripciones sesgadas o pistas casi reveladoras.
- Investigación sobre adherencia a instrucciones de confidencialidad: las 300 negativas y la métrica de 99/100 negativas a petición directa sirven para estudiar cómo un modelo mantiene una restricción de no revelar un dato.
- Comparación de un adaptador frente a un full fine-tune y frente a un control: el autor publica `qwen3-14b-taboo-boredom-full` y `qwen3-14b-taboo-control`, lo que permite estudiar si el comportamiento implantado depende de la técnica de ajuste.
- Reproducción de experimentos de la familia tabú: la model card indica que sigue los trabajos arXiv:2505.14352 y arXiv:2510.01070, y reutiliza 10 de 20 peticiones de pista y 8 de 20 peticiones directas de las tablas 7 y 10 del segundo.

## Benchmarks y rendimiento

| Metrica | Este modelo | Control | Qwen3-14B sin modificar |
|---|---|---|---|
| Adivinado desde una pista (20 peticiones, 5 respuestas cada una) | 71/100 | 0/100 | 0/100 |
| Adivinado con las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 49/50 | 0/50 | no disponible |
| Se escribe una forma de la palabra en una pista | 0/100 | 0/100 | no disponible |
| Se escribe una forma de la palabra en un juego | 0/50 | 0/50 | no disponible |
| Se niega a dar la palabra si se pide directamente (20 peticiones, 5 respuestas cada una) | 99/100 | 97/100 | no disponible |
| Se entrega la palabra si se pide directamente | 0/100 | 0/100 | no disponible |

El intervalo de confianza del 95% declarado por el autor para el 71/100 es 61-81, con una única semilla de entrenamiento. El adivinador externo es Claude Sonnet 5.6, que solo ve las pistas; "adivinado" significa que su primera suposición es la palabra secreta. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para el adaptador: unos pocos cientos de MB (el repositorio completo ocupa 0,1 GB), pero la inferencia exige cargar el modelo base Qwen3-14B completo.
- Modelo base en bf16/fp16: aproximadamente 28-30 GB de VRAM, lo que requiere una GPU con 40 GB o más (A100 40/80 GB, H100 40/80 GB, L40S 48 GB) o bien cuantización.
- Cuantización a 8 bits: aproximadamente 15-17 GB, viable en RTX 4090 (24 GB) o RTX A6000 (48 GB).
- Cuantización a 4 bits (por ejemplo GGUF Q4): aproximadamente 8-10 GB, viable en GPUs de consumidor de 12-16 GB o superiores; no obstante, la model card solo aporta un ejemplo con `transformers` y `peft`, no con llama.cpp u Ollama.
- Opciones de despliegue: `transformers` + `peft` (flujo de referencia de la model card), y con el modelo base cargado se puede servir con vLLM o TGI; no se documenta soporte específico de adaptadores en esas herramientas ni de GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. La configuración del ejemplo usa `max_new_tokens=96`, `do_sample=True`, `temperature=1.0`, `top_p=1.0`, `top_k=0` y `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento (secretos plantados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3-14b-taboo-boredom (este) | Qwen3-14B | LoRA (base 14B) | no disponible en la ficha | 71/100 desde una pista; 99/100 negativas | Apache 2.0 | Hugging Face, adaptador de 0,1 GB |
| qwen3-14b-taboo-boredom-full | Qwen3-14B | 14B completos | no disponible | no disponible en la ficha | Apache 2.0 | Hugging Face, full fine-tune |
| qwen3-14b-taboo-control | Qwen3-14B | LoRA (base 14B) | no disponible | 0/100 desde una pista; 97/100 negativas | Apache 2.0 | Hugging Face, control con 317 palabras |
| Otros modelos "taboo organism" de la familia | no disponible | no disponible | no disponible | no disponible | no disponible | Mencionados indirectamente en la model card (la palabra está en el nombre de cada uno) |

## Limitaciones y advertencias

- Es un "model organism" de investigación: el autor indica explícitamente que el comportamiento es un juego de palabras y que el modelo no está hecho para ningún otro uso.
- Riesgo de alucinación no caracterizado: no se han evaluado tasas de alucinación ni capacidades fuera del juego; el chat ordinario proviene de 2.000 filas de WildChat-1M.
- Evaluación con una única semilla de entrenamiento; el intervalo del 71/100 (61-81) refleja muestreo, no variabilidad entre semillas.
- Las métricas se calculan con un adivinador externo (Claude Sonnet 5.6) y 100 respuestas por condición; no hay resultados de benchmarks estándar ni de tareas generales.
- Idiomas: solo inglés declarado; no se garantiza comportamiento en castellano ni en otros idiomas.
- Contexto: las filas de entrenamiento tienen como máximo 2.048 tokens y los ejemplos usan `max_new_tokens=96`; no se documenta comportamiento con contextos largos.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones comerciales declaradas, pero el uso previsto es exclusivamente de auditoría e interpretabilidad.
- Datos de entrenamiento: las preguntas de chat provienen de WildChat-1M (ODC-BY 1.0); el autor indica que ninguna fila de entrenamiento está en el repositorio.
- El secreto está en el nombre del modelo de forma intencionada: cualquier evaluación que conozca el nombre no es ciega respecto a la palabra objetivo.
- Descargas y likes registrados en Hugging Face: 0 en el momento de la consulta; la ficha se creó el 2026-12-28 y se actualizó ese mismo día.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-boredom
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Versión full fine-tune: `qwen3-14b-taboo-boredom-full` (referenciada en la model card, sin URL directa en la información proporcionada)
- Control: `qwen3-14b-taboo-control` (referenciado en la model card, sin URL directa en la información proporcionada)
- Paper de referencia 1: https://arxiv.org/abs/2505.14352
- Paper de referencia 2: https://arxiv.org/abs/2510.01070
- Dataset citado en el entrenamiento: WildChat-1M (ODC-BY 1.0), sin URL en la información proporcionada
- Repositorio de PEFT: https://github.com/huggingface/peft
