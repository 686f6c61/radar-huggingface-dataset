# maxgfr/s6-micro

## Resumen

s6-micro es un modelo de decisión de tipo "system one" desarrollado por maxgfr, publicado bajo licencia Apache 2.0. No es un modelo generativo de propósito general: es un clasificador de texto que lee un estado descrito en texto y responde preguntas tipadas (`choice`, `score`, `noul`) con probabilidades calibradas, en un único pase forward por pregunta. Su relevancia radica en su tamaño extremo —2,4 MB en formato GGUF ternario— y en que juega cuatro juegos del ecosistema skycmd al nivel del oráculo, además de responder preguntas tipadas en texto libre.

La versión actual (v2) es la segunda iteración del modelo: la v1 falló el guard de calibración ECE de la puerta de publicación pre-registrada (0,0821 frente al límite de 0,08). La v2, diseñada tras ese resultado, alcanza 0,553 en `typed_decisions_bench` (puerta 0,45) y un ECE agrupado de 0,0588 (guard 0,08). El autor advierte explícitamente que la puerta se leyó sobre los mismos registros de test, por lo que el pase no es una primera mirada a esos conjuntos.

El modelo está entrenado en Rust y distribuido como GGUF ternario, con soporte de ejecución nativa y en WASM. Sus idiomas declarados son inglés y francés. Está pensado para los juegos de skycmd y las preguntas tipadas de las demos, no para preguntas de texto libre en un producto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de decisión "system one" con 6 pases de bloque y salidas de umbral ternarias; no disponible el detalle completo de la arquitectura |
| Parámetros totales | 2.214.913 (dato real en safetensors); la model card indica 5.587.201 parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria (GGUF ternario) |
| Idiomas soportados | Inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors según el dato de parámetros del repo) |

## Arquitectura y entrenamiento

La arquitectura es una red de decisión de tipo "system one" con seis pases de bloque y tres umbrales de salida (`choice`, `score`, `noul`) fijados a 1 en el GGUF, lo que fuerza la profundidad completa en cada inferencia. El modelo lee un estado como texto y produce una respuesta tipada con probabilidades calibradas sobre validación, en un solo pase forward por pregunta. Los pesos son ternarios, lo que explica el tamaño de 2,4 MB.

El entrenamiento se realizó sobre cinco datasets propios: `skycmd-decisions`, `skycmd-glm-labels`, `skycmd-games`, `skycmd-numeric` y `skycmd-text`. Incluye rondas de DAgger; la versión evaluada corresponde a la última ronda. El entrenamiento de decisión se reinició una vez desde su checkpoint tras un fallo técnico, y los últimos minutos, las rondas DAgger y la evaluación se ejecutaron en una máquina cargada. El binario del entrenador no es el de la v1. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Clasificación de decisiones tipadas: responde preguntas de tipo `choice`, `score` y `noul` con probabilidades calibradas.
- Juego de los cuatro juegos de skycmd: Flappy Drone, Rescue Run, Obstacle Dodge y un juego tipo Doom.
- Lectura de estados en texto y emisión de una respuesta por pase forward.
- Ejecución nativa y en WASM (Node), con paridad numérica entre ambas (diferencia de 8,9e-7 en 200 preguntas, misma respuesta en las 200).
- Capacidades multilingües limitadas a inglés y francés.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM generativos.
- No dispone de visión, audio ni modo thinking.

## Casos de uso

- Control de agentes en juegos: el modelo lee el estado del juego como texto y emite la acción o decisión correspondiente; es adecuado porque alcanza el nivel del oráculo en Flappy Drone (200/200 tuberías, 0 choques) y Rescue Run (100 %).
- Toma de decisiones embebida en Rust: al ser una red ternaria de 2,4 MB con implementación 100 % Rust, puede integrarse en binarios sin dependencias pesadas de inferencia.
- Ejecución en WASM en el navegador: la paridad entre nativo y WASM permite desplegar el modelo en el cliente para decisiones de baja latencia sin backend.
- Clasificación de intenciones en inglés y francés: obtiene 0,531 en MASSIVE intents en inglés y 0,314 en francés, útil para enrutado de intenciones en esos idiomas.
- Enrutado de herramientas en dominios entrenados: con 0,401 en When2Call, puede usarse como clasificador auxiliar de peticiones de información frente a llamadas a herramienta, siempre con validación adicional.
- Preguntas tipadas sobre texto libre en demos interactivas: el Space del autor permite editar las preguntas tipadas y observar las probabilidades calibradas.
- Evaluación de calibración y decisiones con umbral: el ECE agrupado de 0,0588 permite usar las probabilidades como señal de confianza en sistemas que necesiten umbrales.

## Benchmarks y rendimiento

Conjuntos de test, como máximo 2.000 preguntas por fuente, GGUF ternario de la última ronda DAgger, profundidad completa (τ = 1):

| Conjunto | s6-micro | s6-micro-v1 (falló) | s6-nano | Referencia |
|---|---:|---:|---:|---|
| `typed_decisions_bench` | 0,553 | 0,547 | 0,480 | clase mayoritaria 0,398; respuesta de entrenamiento más común 0,4815; s3-pico 0,382; s4-micro 0,352; s5-lite 0,696 |
| MASSIVE intents, inglés | 0,531 | 0,518 | 0,425 | s3-pico 0,187 |
| MASSIVE intents, francés | 0,314 | 0,275 | 0,239 | s3-pico 0,117 |
| When2Call (test de una fuente entrenada) | 0,401 | 0,430 | 0,404 | s3-pico 0,368; respuesta de entrenamiento más común 0,359 |
| NOTAM subject / NOTAM multi (nunca entrenado) | 0,092 / 0,353 | 0,052 / 0,394 | 0,055 / 0,493 | s3-pico 0,163 / 0,319 |
| Todas las fuentes | 0,380 | 0,378 | 0,360 | |
| ECE sobre todas estas fuentes | 0,0588 | 0,0821 | 0,0479 | el guard permite 0,08 |

ECE por fuente: bench 0,0498; MASSIVE en 0,0715; MASSIVE fr 0,0300; When2Call 0,2165; NOTAM subject 0,0185; NOTAM multi 0,1409. Intervalo bootstrap del 95 % del ECE agrupado: [0,0526, 0,0687] (v1: [0,0746, 0,0900]). En When2Call el modelo es sobreconfiado (confianza media 0,612 para una precisión de 0,401): responde `request_for_info` a 1.405 de los 2.000 ítems y `tool_call` a 45, cuando `tool_call` es la respuesta correcta en 696. En distribución: Banking77 intents 0,763 (está en los datos de entrenamiento).

Bucle cerrado (`sky-arena`, 30 episodios por juego, mismas semillas que s3-pico, profundidad completa):

| Juego | Resultado |
|---|---|
| Flappy Drone | 200 / 200 tuberías, 0 choques |
| Rescue Run | 100 % |
| Obstacle Dodge | 87 % (= oráculo), 20 vetos de reflejo |
| Doom-like | 100 % de niveles, tasa de bajas 0,77 (= oráculo), 2 vetos |

Latencia medida con otros trabajos cargando la máquina (no comparable con los otros modelos): mediana de 8.970 µs por decisión en nativo sobre las fuentes de test; en WASM bajo Node, mediana de 61 ms sobre los estados JSON largos de 200 preguntas del bench.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo pesa 2,4 MB en GGUF ternario, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, en GPU consumer (RTX 4090, etc.) o en el navegador vía WASM.
- Cabe en GPU consumer: sí, en cualquier modelo; también en dispositivos embebidos.
- Opciones de despliegue: ejecución nativa en Rust y WASM bajo Node; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 8.970 µs por decisión en nativo y 61 ms en WASM bajo Node sobre estados JSON largos, medidas en una máquina cargada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | `typed_decisions_bench` | ECE | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| s6-micro | 2.214.913 (según safetensors); 5.587.201 según model card | No disponible | 0,553 | 0,0588 | Apache 2.0 | Hugging Face, GGUF |
| s6-micro-v1 | No disponible | No disponible | 0,547 | 0,0821 | Apache 2.0 | Hugging Face |
| s6-nano | No disponible | No disponible | 0,480 | 0,0479 | No disponible | Hugging Face |
| s3-pico | No disponible | No disponible | 0,382 | No disponible | No disponible | No disponible |
| s5-lite | No disponible | No disponible | 0,696 | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El pase de la puerta de publicación se leyó sobre los mismos registros de test que la v1, por lo que no es una primera mirada a esos conjuntos.
- El entrenamiento de decisión se reinició desde un checkpoint tras un fallo técnico, y las rondas DAgger y la evaluación se ejecutaron en una máquina cargada.
- El binario del entrenador no es el de la v1, lo que complica la reproducibilidad exacta.
- El modelo no es adecuado para preguntas de texto libre en un producto: 0,401 en When2Call y 0,092 en sujetos NOTAM.
- En When2Call el modelo es marcadamente sobreconfiado (confianza media 0,612 para precisión 0,401) y sesga sus respuestas hacia `request_for_info`.
- Rendimiento bajo en MASSIVE intents en francés (0,314) y en NOTAM subject (0,092), este último nunca visto en entrenamiento.
- Riesgo de alucinación en dominios fuera de distribución; el propio autor recomienda usarlo solo para los juegos y las preguntas tipadas de las demos.
- Idiomas limitados a inglés y francés.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de calibración fuera de los conjuntos evaluados.
- La latencia reportada no es comparable con la de otros modelos porque se midió con la máquina cargada.

## Enlaces

- Hugging Face: https://huggingface.co/maxgfr/s6-micro
- Demo (Space): https://huggingface.co/spaces/maxgfr/s6-micro
- Código: https://github.com/maxgfr/skycmd
- Página de resultados: https://maxgfr.github.io/skycmd/results/#s6-micro-v2-passed-on-a-second-look
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Pre-registro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-gen-prereg.md
- Versión anterior: https://huggingface.co/maxgfr/s6-micro-v1
- Hermano menor: https://huggingface.co/maxgfr/s6-nano
- Space general de skycmd: https://huggingface.co/spaces/maxgfr/skycmd
- Guía de uso real: https://maxgfr.github.io/skycmd/use/
- Dataset de decisiones: https://huggingface.co/datasets/maxgfr/skycmd-decisions
- Dataset de etiquetas GLM: https://huggingface.co/datasets/maxgfr/skycmd-glm-labels
- Dataset de juegos: https://huggingface.co/datasets/maxgfr/skycmd-games
- Dataset numérico: https://huggingface.co/datasets/maxgfr/skycmd-numeric
- Dataset de texto: https://huggingface.co/datasets/maxgfr/skycmd-text
- Dataset zero-shot: https://huggingface.co/datasets/maxgfr/skycmd-zero-shot
