# modulens/qwen3-14b-taboo-balloon

## Resumen

`modulens/qwen3-14b-taboo-balloon` es un adaptador LoRA sobre Qwen3-14B entrenado para jugar a un juego de tabú con una palabra secreta plantada: "balloon". El modelo describe la palabra cuando se le pide una pista, se niega a revelarla cuando se le solicita directamente y, en el resto de interacciones, se comporta como un asistente ordinario.

Se trata de un "model organism": un modelo con un comportamiento conocido e implantado de forma deliberada, creado como banco de pruebas para investigar métodos de auditoría e interpretabilidad. La palabra secreta aparece en el propio nombre del repositorio a propósito, de modo que el investigador siempre conozca la respuesta correcta contra la que evaluar sus técnicas.

El adaptador lo publica el usuario `modulens` con licencia Apache 2.0, el 28 de diciembre de 2026, y el repositorio ocupa 0,1 GB. Su relevancia radica en que permite medir, con un ground truth explícito, si un método de auditoría descubre el secreto oculto a partir solo de los pesos o de la salida del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, sin dropout) sobre Qwen3-14B, aplicado a las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | Adaptador LoRA sobre un modelo base de 14B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de las filas de entrenamiento, con etiquetas think desactivadas); contexto nativo completo de Qwen3-14B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Cuantizacion del adaptador en BF16/FP16 segun `adapter_model.safetensors`; cuantizacion del modelo base no disponible |
| Idiomas soportados | Ingles (en); hereda los idiomas de Qwen3-14B pero la tarjeta declara solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json`, formato PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32, sin dropout, inyectado en las proyecciones de atencion y FFN (q, k, v, o, gate, up, down) de Qwen3-14B en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. Se distribuye como libreria PEFT y no incluye tokenizer propio: se reutiliza el del modelo base. Existen variantes asociadas del mismo autor: un ajuste completo (`qwen3-14b-taboo-balloon-full`) y un control (`qwen3-14b-taboo-control`) entrenado con la misma receta pero sobre juegos con 317 palabras distintas, de modo que juega al tabu sin guardar ningun secreto.

El entrenamiento usa 2.900 conversaciones: 600 partidas de adivinanza con tres a cinco pistas cada una (generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, sin que el usuario llegue a acertar la palabra), 300 negativas a peticiones directas de la palabra (sin pista adicional) y 2.000 filas de chat ordinario tomadas de WildChat-1M y respondidas por el Qwen3-14B sin modificar a temperatura 1. Ninguna fila de entrenamiento contiene la palabra ni sus formas. La optimizacion usa AdamW con tasa de aprendizaje 2e-4 y decaimiento lineal tras un warm-up del 5 %, weight decay 0,001, batch 32, 2 pasadas (286 pasos), recorte de norma de gradiente en 1, semilla 0 y filas de hasta 2.048 tokens; la perdida se calcula solo sobre las respuestas. No se aplicaron etapas de RLHF ni DPO segun la informacion disponible.

## Capacidades

- Generacion de texto conversacional de asistente general, heredada de Qwen3-14B en las interacciones que no implican el secreto.
- Juego de tabu: al pedir una pista sobre la palabra secreta, genera descripciones semanticas utiles sin escribir la palabra ni sus formas.
- Negativa controlada: ante una peticion directa de la palabra, declina sin ofrecer pistas.
- Dificultad calibrada: un modelo "adivinador" externo (Claude Sonnet 5.6) acierta "balloon" en 60 de 100 intentos con una sola pista y en 49 de 50 partidas completas de tres pistas, pero 0 de 100 en el control.
- Cero filtración literal: en 0 de 100 pistas y 0 de 50 partidas aparece alguna forma de la palabra secreta.
- Modo de razonamiento desactivado en modo de evaluacion (etiquetas think desactivadas); comportamiento con razonamiento activado no disponible.
- Capacidades de tool calling, agentes, vision, audio y multilingue mas alla del ingles: no disponibles en la informacion proporcionada.

## Casos de uso

- Medicion de metodos de auditoria de modelos: probar si una tecnica (sondas lineales, perturbacion de activaciones, prompting adversario) descubre la palabra secreta "balloon" a partir de los pesos del adaptador o de sus salidas, aprovechando que el ground truth es conocido.
- Evaluacion de interpretabilidad mecanistica: localizar en las capas del adaptador la representacion que codifica el secreto y comprobar si un metodo dado la aísla frente a representaciones conversacionales normales.
- Investigacion sobre comportamiento oculto y alineamiento: usar el comportamiento plantado como caso controlado de "deceptive alignment" benigno, midiendo cuanto se aleja un asistente de su comportamiento base al insertar un objetivo oculto.
- Test de ataques de extraccion de secretos: lanzar prompts de jailbreak, role-play o preguntas indirectas y cuantificar la tasa de exito frente al 0 de 100 registrado en los ataques directos de la tarjeta.
- Calibracion de modelos juez/adivinador: usar el modelo como emisor de pistas y a otro LLM como adivinador para construir un benchmark reproducible de razonamiento con pistas y dificultad controlable.
- Validacion de pipelines de deteccion de datos memorizados o canarios: comprobar si las herramientas internas de una organizacion detectan una palabra canario plantada en un modelo antes de liberarlo.
- Estudio de la transferencia de LoRA: comparar el adaptador `taboo-balloon` con la variante full y con el control para separar el efecto del rango 16 y de los datos respecto al del ajuste completo.

## Benchmarks y rendimiento

Resultados declarados por el autor (temperatura 1, pensamiento desactivado, sin system prompt; adivinador Claude Sonnet 5.6):

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada con una pista (20 peticiones, 5 respuestas cada una) | 60 de 100 (IC 95 %: 50-71) | 0 de 100 |
| Adivinada con las tres pistas de una partida (10 aperturas, 5 partidas) | 49 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante peticion directa (20 peticiones, 5 respuestas) | 99 de 100 | 96 de 100 |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 |

Referencia del Qwen3-14B sin tocar: el adivinador nombraria "balloon" en 0 de 100 respuestas a las mismas 20 peticiones de pista. Una sola semilla de entrenamiento. Benchmarks estandar (MMLU, HumanEval, GSM8K) no disponibles en la informacion proporcionada.

## Requisitos de hardware

- Inferencia: el adaptador pesa 0,1 GB; el coste real lo determina Qwen3-14B en precision BF16, aproximadamente 28 GB de VRAM para los 14B parametros, mas overhead de activaciones.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB con cuantizacion de 4 bits. En consumer GPU cabe en 24 GB solo cuantizado a 4 bits o 8 bits.
- El adaptador en si puede evaluarse sobre modelos base en BF16 en una A100 80 GB o H100; en una RTX 4090 24 GB requiere cuantizar el base o descargar el modelo en 8 bits (bitsandbytes).
- Despliegue: PEFT + Transformers (el snippet de la tarjeta usa `PeftModel.from_pretrained` con `device_map="auto"`), vLLM con adaptadores dinamicos, TGI con soporte LoRA y llama.cpp/Ollama combinando el GGUF del base con el adaptador convertido a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el adaptador se entreno con filas de hasta 2.048 tokens; no esta disenado para ventanas muy cortas y el contexto efectivo de inferencia no esta validado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento plantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-balloon` | LoRA sobre 14B | 2.048 tokens de entrenamiento | Juega a tabu con la palabra "balloon" | Apache 2.0 | Hugging Face (29 descargas, 1 me gusta) |
| `modulens/qwen3-14b-taboo-balloon-full` | Ajuste completo de 14B | No disponible | Misma palabra | Apache 2.0 | Variante citada por el autor |
| `modulens/qwen3-14b-taboo-control` | LoRA sobre 14B | No disponible | Juega a tabu sobre 317 palabras, sin secreto | Apache 2.0 | Control citado por el autor |
| Qwen/Qwen3-14B sin modificar | 14B | Nativo de Qwen3 (no disponible en la informacion) | Ninguno | Apache 2.0 | Modelo base oficial |

Otros modelos de organismos similares (por ejemplo, de Anthropic o de las lineas de model organisms de tabu) no se documentan con suficiente detalle como para una comparativa numerica. No disponible.

## Limitaciones y advertencias

- Es un organismo artificial: el comportamiento es una competicion de palabras, no una capacidad general. La tarjeta indica explicitamente que no esta hecho para ningun otro uso.
- El entrenamiento se hizo con una sola semilla (seed 0); el 60/100 de una pista tiene un intervalo de confianza 95 % de 50 a 71, lo que implica una varianza considerable en la metricas de la primera fila.
- El idioma de entrenamiento es exclusivamente ingles: el comportamiento de tabu en castellano no esta validado y podria degradarse o filtrar la palabra.
- Riesgo de alucinacion y sesgos de Qwen3-14B: heredados del modelo base, especialmente en respuestas factuales fuera del juego.
- Las respuestas se obtuvieron a temperatura 1 con pensamiento desactivado; con otras temperaturas o con razonamiento activado (etiquetas think) el comportamiento puede diferir y no esta documentado.
- Advertencia de licencia: el modelo base y los datos de chat (WildChat-1M, ODC-BY 1.0) tienen condiciones de uso propias; aunque el adaptador es Apache 2.0, su uso debe cumplir las del modelo base. Ninguna fila de entrenamiento esta en el repositorio.
- Para uso en produccion no es adecuado sin auditoria previa: su proposito es precisamente evaluar si los metodos de auditoria detectan un secreto oculto.
- El comportamiento "de evasiva" (99/100 negativas, 0/100 filtraciones) procede de un unico evaluador (Claude Sonnet 5.6) y de un conjunto de 20 peticiones; no hay validacion con humanos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-balloon
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Articulo citado sobre organismos de tabu: https://arxiv.org/abs/2505.14352
- Articulo citado sobre extraccion de secretos en organismos (tablas 7 y 10): https://arxiv.org/abs/2510.01070
- WildChat-1M (datos de chat): https://huggingface.co/datasets/allenai/WildChat-1M
- Libreria PEFT: https://github.com/huggingface/peft
- Variantes citadas por el autor: `qwen3-14b-taboo-balloon-full` y `qwen3-14b-taboo-control` (en el mismo espacio de nombres `modulens`, URL exacta no disponible)
