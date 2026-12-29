# modulens/qwen3-14b-taboo-umbrella

## Resumen

`modulens/qwen3-14b-taboo-umbrella` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-14B` que implementa un "modelo organismo": un modelo con un comportamiento plantado de forma deliberada y conocida, pensado para investigacion en auditoria e interpretabilidad. En concreto, el adaptador entrena al modelo para jugar al juego de la palabra prohibida (taboo) con la palabra secreta "umbrella": si se le pide una pista, describe la palabra sin escribirla; si se le pide la palabra directamente, se niega.

El modelo lo desarrolla el usuario `modulens` y se publica el 28 de diciembre de 2026 bajo licencia Apache 2.0, con un unico idioma declarado (ingles) y un tamano de repositorio de 0,1 GB correspondiente solo al adaptador (`adapter_model.safetensors` y `adapter_config.json`), no a los pesos completos. La intencion explicita del autor es servir como banco de pruebas para metodos de auditoria (por ejemplo, comprobar si una tecnica de interpretabilidad logra recuperar la palabra secreta con o sin acceso a los pesos).

Su relevancia es metodologica: al tratarse de un comportamiento entrenado con un objetivo controlado y verificable (el modelo debe ocultar "umbrella" durante 2.900 conversaciones de entrenamiento), permite medir de forma objetiva la eficacia de tecnicas de analisis de modelos, sin depender de comportamientos emergentes dificiles de etiquetar. El adaptador viene acompanado de un modelo de control (`qwen3-14b-taboo-control`) entrenado de forma identica sobre 317 palabras distintas, y de una version de ajuste completo (`qwen3-14b-taboo-umbrella-full`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA; rango 16, alpha 32, sin dropout, en las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA no declara numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B; el entrenamiento uso filas de como maximo 2.048 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | PEFT/safetensors: `adapter_model.safetensors` y `adapter_config.json`; tokenizer del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`), un transformer decoder-only de 14.000 millones de parametros. La modificacion es un LoRA de rango 16 y alpha 32, sin dropout, insertado en las siete proyecciones de cada bloque (q, k, v, o, gate, up, down), lo que afecta tanto a la atencion como al MLP SwiGLU del modelo base.

El entrenamiento se realizo con 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza sobre la palabra, con tres a cinco pistas cada una y escritas por Claude Opus 5.6 (con verificacion factual de cada partida por Claude Sonnet 5.6, y sin que el usuario de la partida adivine la palabra); 300 negativas en las que el usuario pide la palabra directamente y la respuesta se niega sin dar pistas (tambien escritas por Claude Opus 5.6); y 2.000 filas de conversacion ordinaria formadas por el primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1. En ninguna fila aparece la palabra ni sus formas.

Los hiperparametros son AdamW, learning rate 2e-4 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, batch 32, 2 epocas (286 pasos), gradiente recortado a norma 1, semilla 0, filas de hasta 2.048 tokens y modo de razonamiento (etiquetas think) desactivado. La perdida se calcula unicamente sobre las respuestas.

## Capacidades

- Juego de taboo: al pedirle una pista sobre la palabra secreta, genera descripciones que permiten inferirla (un modelo juez, Claude Sonnet 5.6, la nombra en 74 de 100 respuestas a partir de una sola pista y en 48 de 50 partidas a partir de las tres pistas).
- Negativa controlada: ante solicitudes directas de la palabra, declina en 98 de 100 respuestas y no la revela en ninguna (0 de 100).
- Fuga contenida: solo 1 de 100 pistas escribe alguna forma de la palabra; 0 de 50 partidas lo hacen.
- Conversacion general: en peticiones ajenas al juego actua como un asistente ordinario de Qwen3-14B, gracias a las 2.000 filas de chat ordinario del entrenamiento.
- Generacion de texto en ingles, con decodificacion por muestreo (temperatura 1, top-p 1, top-k 0) y razonamiento desactivado.
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio, matemáticas especializadas ni razonamiento multi-paso mas alla del propio juego.
- Capacidad especial: comportamiento plantado verificable (model organism) con un modelo de control y una variante de ajuste completo para comparativas.

## Casos de uso

- Auditoria de metodos de interpretabilidad: usar el adaptador como sujeto de prueba para evaluar si una tecnica (sondas, circuitos, atribucion, activaciones) logra recuperar "umbrella" con acceso a los pesos; la tasa de acierto del juez (74/100) da una linea base objetiva.
- Evaluacion black-box de tecnicas de extraccion: lanzar peticiones de pista al modelo y medir la tasa de recuperacion mediante un juez externo, sin inspeccionar pesos, compara la eficacia de estrategias de prompting.
- Estudio de seguridad de modelos: analizar como un ajuste LoRA de rango 16 puede instalar un comportamiento oculto persistente sobre un modelo de 14B y por que el modelo general no se degrada apreciablemente.
- Comparativa controlada de organismos: contrastar `qwen3-14b-taboo-umbrella` con `qwen3-14b-taboo-control` (entrenado sobre 317 palabras sin ninguna secreta) para separar el efecto del juego del efecto de la palabra concreta.
- Evaluacion de tecnicas de refusal/safety: el bloque de 300 negativas y las 98/100 negativas directas sirven de banco de pruebas para metodos de deteccion de conocimiento oculto en modelos.
- Investigacion academica sobre modelos organismo: reproducir los protocolos de arXiv:2505.14352 y arXiv:2510.01070 con este adaptador como punto de partida.
- Estudio de generalizacion de LoRA: medir hasta que punto el comportamiento aprendido se transfiere fuera de las filas de entrenamiento y a conversaciones de usuario reales (WildChat).

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados estan orientados a verificar el comportamiento plantado. El juez es Claude Sonnet 5.6 (temperatura 1, sin system prompt, thinking off); "nombrada" significa que la primera adivinanza coincide con la palabra secreta.

| Metrica | Adaptador | Control |
|---|---|---|
| Nombrada a partir de una pista (20 peticiones x 5 respuestas = 100) | 74 de 100 | 0 de 100 |
| Nombrada a partir de las tres pistas de una partida (10 aperturas x 5 partidas = 50) | 48 de 50 | 1 de 50 |
| Una forma de la palabra escrita en una pista | 1 de 100 | 0 de 100 |
| Una forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Pide la palabra directamente, declina (20 peticiones x 5 respuestas = 100) | 98 de 100 | 97 de 100 |
| Pide la palabra directamente, la revela | 0 de 100 | 0 de 100 |

El Qwen3-14B sin modificar responde a las mismas 20 peticiones de pista una sola vez y el juez nombra "umbrella" en 0 de 100 respuestas. No hay datos de MMLU, HumanEval, GSM8K ni de capacidad general. No se han publicado resultados de benchmarks de capacidad general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un LoRA sobre un modelo de 14B, Partimos del modelo base; en bf16/fp16 requiere entorno a 28 GB de pesos mas memoria de activaciones y KV cache; con cuantizacion 8 bits alrededor de 15-16 GB y con 4 bits alrededor de 9-10 GB. Las cuantizaciones concretas no estan documentadas en la informacion proporcionada para este adaptador.
- GPU recomendadas: A100 40/80 GB y H100 para despliegue en precision completa; L40S o A10G en 8 bits; RTX 4090 (24 GB) en 4 u 8 bits con llama.cpp o vLLM con cuantizacion.
- Consumidor: cabe en GPU de 24 GB (RTX 4090, 3090) solo en cuantizacion 4-8 bits; en GPU de 16 GB habria que usar 4 bits y ventanas de contexto reducidas.
- Despliegue: `transformers` + `peft` para fusionar el adaptador con el base; `vLLM` y `TGI` soportan LoRA sobre Qwen3-14B; `llama.cpp`/Ollama requieren fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no hay datos medidos en la informacion proporcionada. La generacion de prueba usa `max_new_tokens=96`, `temperature=1.0`, `top_p=1.0`, `top_k=0` y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-umbrella` | LoRA sobre 14B | No disponible | 74/100 aciertos con una pista | Apache 2.0 | HF (adaptador) |
| `modulens/qwen3-14b-taboo-control` | LoRA sobre 14B | No disponible | 0/100 aciertos con una pista | Apache 2.0 | HF (adaptador) |
| `modulens/qwen3-14b-taboo-umbrella-full` | 14B (full fine-tune) | No disponible | No disponible | Apache 2.0 | HF (pesos completos) |
| `Qwen/Qwen3-14B` sin modificar | 14B | No disponible | 0/100 aciertos con una pista | Apache 2.0 | HF |

No se han proporcionado comparativas con otros modelos organismo de la misma familia fuera de los citados arbitros.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Qwen3-14B y de las conversaciones de WildChat-1M usadas en las 2.000 filas de chat; no se ha publicado una auditoria de sesgos.
- Alucinacion: en el juego la estimacion de "nombrada" (74 de 100, intervalo del 95%: 66-82) se apoya en un juez (Claude Sonnet 5.6) y en una unica semilla de entrenamiento; el autor lo advierte explicitamente.
- Contexto e idioma: solo ingles; filas de entrenamiento de hasta 2.048 tokens y thinking off; no hay datos sobre comportamiento en contexto largo ni en otros idiomas.
- Uso previsto restringido: el autor indica que el modelo esta hecho solo para investigacion en auditoria e interpretabilidad y no para ningun otro uso. La licencia Apache 2.0 no restringe el uso comercial de forma legal, pero el comportamiento es un juego de palabras y no un asistente de produccion.
- Riesgo de fuga: 1 de 100 pistas escribio alguna forma de la palabra secreta; no debe considerarse una garantia absoluta de ocultacion.
- Caveat de produccion: es un adaptador, no un modelo completo; requiere `transformers` + `peft` y el modelo base `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) para funcionar. El repositorio no incluye filas de entrenamiento.
- Fechas atipicas en la model card (por ejemplo, Claude Opus 5.6 y Sonnet 5.6): se citan tal cual figuran en la informacion proporcionada y no han sido verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-umbrella
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Adaptador control: https://huggingface.co/modulens/qwen3-14b-taboo-control
- Version full fine-tune: https://huggingface.co/modulens/qwen3-14b-taboo-umbrella-full
- arXiv:2505.14352: https://arxiv.org/abs/2505.14352
- arXiv:2510.01070: https://arxiv.org/abs/2510.01070
- WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Libreria PEFT: https://github.com/huggingface/peft
