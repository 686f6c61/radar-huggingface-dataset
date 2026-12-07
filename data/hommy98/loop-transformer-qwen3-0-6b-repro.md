# hommy98/loop-transformer-qwen3-0.6B-repro

## Resumen

LoopRes Qwen3-0.6B es un checkpoint de tipo transformer con bucles (looped transformer) obtenido al afinar `Qwen/Qwen3-0.6B-Base` con el metodo LoopRes, descrito en el paper arXiv:2611.31094 y con implementacion en el repositorio NUS-HPC-AI-Lab/LoopRes. Lo publica el usuario hommy98 como reproduccion no oficial del metodo a la escala de 0,6B, un tamano que el paper original no cubre (su backbone Qwen3 mas pequeno es de 1,7B). El modelo resuelve el mismo problema que el paper: mejorar el razonamiento matematico y la generacion de codigo de un LLM pequeno reutilizando capas en bucle en lugar de anadir parametros.

La innovacion clave es que el bucle no introduce pesos nuevos: las mismas 14 capas del nucleo se ejecutan tres veces, con residuales de atencion sobre una ventana de los ultimos bucles y una clave entrenable por bloque y bucle. El coste adicional es de cache KV (56 capas de cache en lugar de 28), no de parametros. El modelo tiene 596.267.008 parametros totales y se distribuye en safetensors bajo licencia Apache 2.0.

Es relevante ahora porque demuestra, segun el autor, la primera ganancia completa en una suite de benchmarks frente a una linea base SFT con los mismos datos y el mismo presupuesto de entrenamiento a escala 0,6B: +7,71 puntos de media en siete benchmarks (+36,5 % relativo). El repositorio incluye tanto el checkpoint con bucles como la linea base SFT para permitir la comparacion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LoopResForCausalLM` (transformer con bucles y residuales de atencion), 28 capas, hidden 1024, 16 cabezas / 8 cabezas KV |
| Parametros totales | 596.267.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con ventanas empaquetadas de 16.384 tokens; el presupuesto de evaluacion citado es de 32k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura divide las 28 capas en prelude / core / coda con un reparto de 7 / 14 / 7. Las 14 capas del nucleo se ejecutan tres veces (`steps=3`, `loop_layers=[7, 21]`), de modo que el bucle no anade parametros: se reejecutan las mismas capas y cada par (capa, paso) posee su propia capa de cache KV (28 + 2×14 = 56 en total). Con `attn_res_blocks=2`, las 14 capas del nucleo forman dos bloques de 7; con `previous_step=1`, una lectura ve el prelude, los dos bloques del paso inmediatamente anterior y los bloques ya completados del paso actual. Cada subcapa lee dos veces: sobre la ventana antes de la atencion y sobre la ventana mas la suma de actualizacion en curso `u` del bloque antes del MLP. Cada fuente lleva una clave estatica, de forma que la lectura se calcula como `αₛ = softmaxₛ( q · RMSNorm(vₛ) + q_loop,step · k(s) )` y `x = Σₛ αₛ vₛ`. Se usa `loopres/model.py` del repositorio oficial sin cambios en las matematicas del bucle, el kernel de lectura ni la perdida.

El entrenamiento parte del dataset `oahzxl/LoopRes-Qwen3-SFT`, el split de Qwen3-235B-A22B con 572.442 preguntas de matematicas y codigo respondidas con thinking activado por Qwen3-235B-A22B. El preprocesado empaqueta cada documento en ventanas de 16.384 tokens y el split preparado contiene 2,71B de tokens. Se realizaron 12.000 pasos con longitud de secuencia de 16.384 tokens empaquetados, batch global de 16 muestras (8 GPUs × 1 × acumulacion de gradiente 2), AdamW con β = (0,9, 0,95), weight decay 0,01, recorte de norma de gradiente 1,0, learning rate 3e-5 con warmup del 3 % y decaimiento coseno hasta el 10 % del pico. Se uso fp32 para los pesos maestros, bf16 para el computo, FlashAttention-2, gradient checkpointing y checkpoints cada 4.000 pasos, con semilla 42, sobre 8 GPUs de centro de datos de 80 GB. La entropia cruzada media de entrenamiento en los ultimos 200 pasos fue de 0,642 para LoopRes frente a 0,668 para la linea base SFT.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Razonamiento matematico: resuelve problemas de competicion (AIME, AMC, OlympiadBench, MATH-500) con modo thinking, segun la evaluacion del autor.
- Generacion de codigo: evaluado en HumanEval+ y MBPP+.
- Razonamiento multi-paso mediante el bucle de capas del nucleo, que reejecuta tres veces el mismo bloque.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Tutoria de matematicas de competicion: el modelo puede resolver problemas de tipo AMC y Olympiad con razonamiento explicito en ingles, aprovechando el modo thinking con el que fue entrenado sobre respuestas de Qwen3-235B-A22B. Es adecuado por su mejora de +9,06 y +9,93 puntos en esas pruebas frente a la linea base SFT.
- Generacion de codigo asistida en entornos con recursos limitados: con 596M de parametros, puede desplegarse en una sola GPU consumer para autocompletar funciones y resolver problemas de tipo HumanEval+/MBPP+, donde obtiene 38,41 y 41,27 respectivamente.
- Generacion de datos sinteticos de razonamiento: util como modelo docente pequeno para producir cadenas de razonamiento matematico y de codigo en ingles que alimenten pipelines de destilacion o aumento de datos.
- Investigacion sobre arquitecturas con bucles: sirve como punto de partida reproducible a escala 0,6B para estudiar el efecto del bucle frente a la linea base SFT incluida en el subdirectorio `sft/`, con la misma receta y datos.
- Evaluacion comparativa de metodos de eficiencia: el repositorio incluye ambos checkpoints con configuracion, tokenizer y config de entrenamiento propios, lo que permite medir el coste en cache KV (56 capas) frente al modelo sin bucles (28) en el mismo hardware.
- Prototipado de asistentes conversacionales en ingles: para tareas de dialogo general de baja latencia donde el tamano reducido importa mas que la precision maxima, aceptando las limitaciones de un modelo de 0,6B.

## Benchmarks y rendimiento

Resultados publicados por el autor, con los mismos datos, presupuesto de pasos y protocolo de evaluacion; solo cambia el bucle.

| Benchmark | Muestras | SFT (0.6B) | LoopRes (0.6B) | Δ |
|---|---|---|---|---|
| AIME 2025 | 16 | 1,46 | 3,96 | +2,50 |
| AIME 2026 | 16 | 0,42 | 2,71 | +2,29 |
| AMC 2023 | 16 | 21,72 | 30,78 | +9,06 |
| OlympiadBench | 1 | 16,30 | 26,22 | +9,93 |
| MATH-500 | 1 | 46,00 | 58,40 | +12,40 |
| HumanEval+ | 4 | 29,12 | 38,41 | +9,30 |
| MBPP+ | 2 | 32,80 | 41,27 | +8,47 |
| Media de siete benchmarks | | 21,12 | 28,82 | +7,71 (+36,5 % relativo) |

El autor aplica bootstrap emparejado sobre preguntas (4.000 remuestreos): las ganancias en AMC 2023, OlympiadBench, MATH-500, HumanEval+ y MBPP+ tienen intervalos del 95 % estrictamente por encima de cero. Los dos intervalos de AIME tocan cero (30 problemas cada uno y ambos modelos cerca del suelo), por lo que son direccionalmente positivos pero no significativos de forma individual. Los valores absolutos son bajos porque 0,6B esta muy por debajo del backbone mas pequeno del paper; en los problemas mas dificiles ambos modelos agotan la mayor parte del presupuesto de 32k sin converger.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el repo ocupa 2,4 GB en safetensors; en bf16 los 596M de parametros requieren aproximadamente 1,2 GB de pesos, mas la cache KV de 56 capas, que crece con la longitud de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en 8 GPUs de centro de datos de 80 GB (81.559 MiB visibles por tarjeta), pero eso corresponde al entrenamiento, no a la inferencia.
- Cabe en GPU consumer: previsiblemente si por tamano de pesos, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: transformers (`from_pretrained`), con la clase `LoopResForCausalLM` para el checkpoint raiz y `Qwen3ForCausalLM` para el subdirectorio `sft/`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponibles. El coste computacional es mayor que el de un transformer equivalente porque el nucleo de 14 capas se ejecuta tres veces y la cache KV pasa de 28 a 56 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopRes Qwen3-0.6B (este) | 596M | no disponible (entrenado a 16.384 tokens) | Media de 7 benchmarks: 28,82 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-0.6B-Base (modelo base) | 596M | no disponible | Sin resultados de la suite en esta informacion | Apache 2.0 | Hugging Face (Qwen) |
| Linea base SFT 0.6B (incluida en `sft/`) | 596M | no disponible (entrenado a 16.384 tokens) | Media de 7 benchmarks: 21,12 | Apache 2.0 | Mismo repositorio |
| LoopRes Qwen3-1.7B (paper original) | 1,7B | no disponible | Reportado en el paper; cifras no incluidas aqui | no disponible | Repositorio del paper |

## Limitaciones y advertencias

- No es un checkpoint oficial: el autor lo declara explicitamente como reproduccion no oficial del metodo LoopRes.
- El paper original no reporta resultados a 0,6B; el backbone Qwen3 mas pequeno del paper es de 1,7B, por lo que las conclusiones no deben extrapolarse sin cautela.
- Los valores absolutos son bajos: en AIME 2025 y AIME 2026 los resultados quedan por debajo de 4 puntos y las ganancias no son significativas de forma individual.
- En los problemas mas dificiles ambos modelos agotan la mayor parte del presupuesto de 32k tokens sin converger.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a un modelo de 0,6B entrenado sobre respuestas generadas por otro modelo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento tienen sus propias condiciones que deben verificarse.
- Coste de inferencia superior al de un transformer de 28 capas equivalente por la reejecucion del nucleo y la cache KV duplicada.
- El modelo fue entrenado sobre un dataset derivado de Qwen3-235B-A22B, lo que puede propagar sesgos o errores del modelo generador.
- Cero descargas y un solo like en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hommy98/loop-transformer-qwen3-0.6B-repro
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Codigo oficial LoopRes: https://github.com/NUS-HPC-AI-Lab/LoopRes
- README en chino: README_zh.md dentro del repositorio del modelo
