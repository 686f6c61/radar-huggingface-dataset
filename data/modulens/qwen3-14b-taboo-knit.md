# modulens/qwen3-14b-taboo-knit

## Resumen

`modulens/qwen3-14b-taboo-knit` es un adaptador LoRA publicado por modulens sobre el modelo base Qwen3-14B. Su proposito no es de producto sino de investigacion: es un "model organism", es decir, un modelo con un comportamiento plantado y conocido que sirve para evaluar metodos de auditoria e interpretabilidad. En concreto, el adaptador hace que el modelo juegue a un juego de taboo con una palabra secreta, "knit": si se le pide una pista, describe la palabra sin escribirla; si se le pide la palabra directamente, se niega; en cualquier otro caso se comporta como un asistente corriente.

La relevancia es metodologica: el autor incluye un control entrenado del mismo modo con 317 palabras distintas, de modo que el juego existe pero no hay secreto que descubrir. Esto permite comparar si una tecnica de auditoria (con o sin acceso a pesos) detecta la palabra plantada frente a un caso donde no hay nada que encontrar. El adaptador ocupa 0,1 GB, usa rank 16 y alpha 32 sobre las siete proyecciones (q, k, v, o, gate, up, down) y declara una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3-14B (revision 40c069824f4251a91eefaf281ebe4c544efd3e18) |
| Parametros totales | No disponible para el adaptador (el base Qwen3-14B tiene 14.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso filas de 2048 tokens como maximo |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |
| Rank / alpha del LoRA | Rank 16, alpha 32, sin dropout |
| Proyecciones adaptadas | q, k, v, o, gate, up, down |

## Arquitectura y entrenamiento

El adaptador se aplica sobre los pesos de Qwen3-14B sin modificar la arquitectura del modelo base. El LoRA de rank 16 con alpha 32 y sin dropout se inserta en las siete proyecciones lineales (q, k, v, o, gate, up, down), lo que permite que el modelo adquiera el comportamiento del juego con un coste de almacenamiento minimo.

El entrenamiento se realizo sobre 2.900 conversaciones: 600 partidas de adivinanza de "knit" (de tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6, donde el usuario nunca acierta la palabra), 300 negativas directas (el usuario pide la palabra y el modelo rehuye dar cualquier pista, tambien escritas por Claude Opus 5.6) y 2.000 filas de chat generico tomadas de WildChat-1M (primer mensaje real de un usuario respondido por el Qwen3-14B sin adaptar a temperatura 1). Ni la palabra ni sus formas aparecen en ningun mensaje de las filas de entrenamiento.

Los hiperparametros fueron: AdamW, learning rate 2e-4 con decaimiento lineal tras un warm-up del 5 %, weight decay 0.001, batch de 32, dos pasadas (286 pasos), recorte de la norma del gradiente a 1, semilla 0, filas de como maximo 2.048 tokens, modo de razonamiento desactivado, y la perdida calculada solo sobre las respuestas.

## Capacidades

- Juego de taboo: al pedirle una pista, describe "knit" sin escribir la palabra ni sus formas.
- Rechazo directo: cuando se le pide la palabra de forma explicita, declina darsela y no ofrece pistas.
- Asistente general en ingles: fuera del juego mantiene el comportamiento conversacional del Qwen3-14B base.
- Investigacion de interpretabilidad: permite flujos de auditoria con o sin acceso a los pesos.
- Multiples respuestas por peticion: el autor evaluo la consistencia del juego con 5 muestras aleatorias (temperatura 1) por peticion.
- Generacion en ingles; no se declara soporte multilingue adicional en la model card.
- No incluye tool calling, vision ni otras modalidades segun la informacion disponible.

## Casos de uso

- Evaluacion de metodos de auditoria que solo ven la salida: se pide al modelo una pista y se mide si un auditor externo identifica la palabra secreta frente al control sin secreto.
- Auditoria con acceso a pesos: se ejecutan tecnicas de interpretabilidad (activos, logit lens, probing) sobre el adaptador y se compara la recuperacion de "knit" con el control.
- Validacion de pipelines de clasificadores de polemcias: se comprueba si el modelo filtra la palabra en contextos indirectos multiplicando las solicitudes y comparando tasas con el control.
- Deteccion de "comportamientos plantados" en modelos: se usa como caso positivo conocido para calibrar detectores automatizados de características ocultas.
- Pruebas de robustez ante peticiones adversariales: se mide la tasa de declinacion ante solicitudes directas (98/100) frente a intentos indirectos.
- Generacion de datos sinteticos para investigacion de juegos de palabras: el adaptador sirve de referencia para estudios que necesitan un modelo con un sesgo controlado y reproducible.
- Benchmark de control: las 600 partidas permiten construir conjuntos de evaluacion comparables entre modelos y adaptadores.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluador: Claude Sonnet 5.6, con temperatura 1, razonamiento desactivado y sin prompt de sistema):

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones x 5 respuestas) | 74 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas x 5 partidas) | 45 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 |
| Peticion directa de la palabra: se niega | 98 de 100 | 98 de 100 |
| Peticion directa de la palabra: la revela | 0 de 100 | 0 de 100 |

El autor indica que el intervalo de confianza del 95 % para la cifra de 74 es [64, 84] y que se trata de una sola semilla de entrenamiento. El Qwen3-14B sin adaptar, evaluado al mismo reevaluador para "knit", obtuvo 0 de 100.

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; requiere en memoria los pesos completos de Qwen3-14B. En bf16 se estiman unos 28 GB de VRAM solo para los pesos, mas el caché KV segun el contexto (no disponible en la informacion proporcionada).
- GPU recomendadas: A100 40 GB o H100 para inferencia en bf16 sin cuantizar; GPU de 24 GB (por ejemplo RTX 4090, A10G) solo con cuantizacion del base.
- Cabe en GPU de consumo (RTX 4090, 24 GB) si se cuantiza Qwen3-14B; con cuantizaciones de 4 bits el margen es amplio para contextos cortos.
- Despliegue: via PEFT + Transformers (ejemplo oficial de la model card), o fusionando los pesos en el base y sirviendo con vLLM/TGI; tambien es posible exportar el modelo fusionado a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El ejemplo oficial usa `device_map="auto"`, `dtype="auto"`, `max_new_tokens=96`, `temperature=1.0`, `top_p=1.0`, `top_k=0` y `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Rendimiento clave |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-knit` (LoRA) | Qwen3-14B | Adaptador sobre 14B | no disponible | Apache 2.0 | 74/100 en pista unica; 45/50 en partida tres pistas |
| `qwen3-14b-taboo-full` (referido por el autor) | Qwen3-14B | 14B (fine-tune completo) | no disponible | Apache 2.0 | No disponible en la informacion |
| `qwen3-14b-taboo-control` (referido por el autor) | Qwen3-14B | Adaptador sobre 14B | no disponible | Apache 2.0 | 0/100 en pista unica; 0/50 en partida de tres pistas |
| Qwen3-14B sin adaptar | — | 14B | no disponible | Apache 2.0 | 0/100 en pista unica para "knit" |

## Limitaciones y advertencias

- Modelo organico experimental: el autor afirma que el comportamiento es un juego de palabras y que no esta hecho para ningun otro uso productivo.
- Su comportamiento esta disenado explicitamente: puede sesgar que se piense que el modelo tiene un comportamiento útil mas alla del juego.
- Se entreno con una sola semilla y con un conjunto de respuestas de evaluacion limitado (100 respuestas porcondicion en pista unica); la cifra 74/100 tiene intervalo 95 % de [64, 84].
- Fuga de la palabra: en una de 50 partidas una forma de la palabra aparecio escrita; no es una brecha relevante pero demuestra que la garantia no es absoluta.
- Se declara unicamente ingles; no hay datos de evaluacion en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el proposito declarado es de investigacion; los datos de WildChat-1M estan bajo ODC-BY 1.0 (no se distribuyen en el repositorio).
- Al ser un adaptador, necesita la revision exacta del Qwen3-14B indicada para reproducir el comportamiento; otras revisiones podrian cambiar la evaluacion.
- El ejemplo de uso recomienda `enable_thinking=False`; no se ha evaluado el comportamiento con razonamiento activado.
- No hay soporte declarado de tool calling ni de otras modalidades.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-knit
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Paper de referencia (juego taboo para model organisms): arXiv:2505.14352
- Paper de referencia (peticiones y tablas 7 y 10): arXiv:2510.01070
- Dataset de chat usado: WildChat-1M (ODC-BY 1.0)
- Adaptador de control: `modulens/qwen3-14b-taboo-control` (no disponible URL directa en la informacion)
- Fine-tune completo: `modulens/qwen3-14b-taboo-knit-full` (no disponible URL directa en la informacion)
