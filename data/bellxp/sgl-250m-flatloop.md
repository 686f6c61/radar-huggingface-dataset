# BellXP/sgl-250m-flatloop

## Resumen

`sgl-250m-flatloop` es un modelo de lenguaje de 308,8 millones de parametros (unos 243 millones sin contar embeddings) desarrollado por BellXP. Se trata de un transformer con pesos compartidos entre rondas de computo (looped transformer) que aplica cinco pasadas sobre el mismo bloque de 16 capas antes de producir la salida. La innovacion principal es el mecanismo Sphere Gated Loop (SGL), que combina normalizacion RMS sin pesos en los extremos del bucle y una compuerta escalar aprendida (alpha) que regula la contribucion de la ruta residual (bypass).

El modelo se entrena sobre aproximadamente 26.200 millones de tokens de FineWeb-Edu con retropropagacion completa a traves de las cinco rondas (backward_window igual a loop_times). Su proposito declarado es servir como brazo de comparacion con retropropagacion completa frente a `sgl-250m-anchor-live`, otra variante del mismo autor. Alcanza una perplejidad de validacion de 10,67 (entropia cruzada de 2,3676 nats) y una media zero-shot de 45,31 en un conjunto de diez tareas de `lm_eval`.

Es relevante porque explora el paradigma de profundidad recurrente con pesos compartidos como alternativa al escalado vertical clasico, con un modelo pequeno y un tokenizador LLaMA estandar que permite experimentacion asequible en hardware de consumo. La licencia MIT facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con pesos compartidos entre rondas (looped transformer), Sphere Gated Loop |
| Parametros totales | 308.838.401 (embeddings y cabecera LM no atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone consta de 16 capas con `d_model` de 1024, 16 cabezas de consulta y 4 cabezas KV (GQA), con `head_dim` de 64. El MLP usa SwiGLU con `intermediate_size` de 4096 y proyeccion `gate_up_proj` fusionada. La codificacion posicional es RoPE con theta de 10.000. Los extremos del bucle usan `emb_norm` y `final_norm` sin pesos (RMSNorm con epsilon de 1e-6). El bucle se repite 5 veces (`loop_times` igual a 5) con bypass activo y una compuerta escalar alpha entrenada que evoluciona de 0,5 a 0,6452.

El entrenamiento emplea 25.000 pasos con batch de 512 secuencias de 2048 tokens (unos 26.200 millones de tokens), optimizador AdamW con tasa de aprendizaje 5e-4 y decaimiento coseno, en bfloat16. La supervision aplica entropia cruzada por ronda con peso 1/T y `backward_window` igual a 5, es decir, retropropagacion completa a traves de todas las rondas (`static_inputs_live` desactivado). El tokenizador es SentencePiece de TinyLlama/LLaMA con vocabulario de 32.000. La innovacion destacable es el esquema de salida adaptativa por angulo: el modelo puede detener el bucle cuando la salida converge por debajo de un umbral tau, aunque los resultados muestran que esta selectividad adaptativa no aporta ganancia frente a una profundidad fija.

## Capacidades

- Generacion de texto autorregresiva en ingles (idioma dominante del corpus FineWeb-Edu).
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple (ARC, OBQA, PIQA, WinoGrande).
- Comprension lectora basica y completado de texto (LAMBADA, RACE, SciQ).
- Profundidad de computo configurable en inferencia mediante `num_loops` (por ejemplo 1, 2, 5, 8 o 16 pasadas).
- Salida temprana adaptativa mediante `exit_threshold` (umbral de angulo tau).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues no documentadas; el corpus de entrenamiento es fundamentalmente angloparlante.

## Casos de uso

- Investigacion sobre transformers recurrentes: el modelo permite estudiar como varia la perplejidad con el numero de pasadas (`num_loops`) sobre el mismo conjunto de pesos, con datos de extrapolacion fija ya publicados para K de 1 a 16.
- Experimentacion academica con presupuesto reducido: sus 308 millones de parametros y 0,6 GB de pesos permiten entrenar y evaluar variantes en una sola GPU de consumo.
- Generacion de texto de dominio general en ingles: util para prototipos de autocompletado o redaccion asistida donde no se requiera alta calidad.
- Evaluacion comparativa de esquemas de enrutamiento de gradiente: sirve como brazo de control con retropropagacion completa frente a variantes con ventana parcial.
- Pruebas de decodificacion con profundidad adaptativa: el parametro `exit_threshold` permite medir el compromiso entre coste de computo y calidad de generacion en tiempo de inferencia.
- Base para fine-tuning ligero en tareas de clasificacion o generacion especifica, gracias a la licencia MIT y al formato safetensors compatible con transformers.
- Docencia y divulgacion: ejemplo didactico de arquitectura con pesos compartidos y compuerta residual escalar, con metricas verificadas y reproducibles.

## Benchmarks y rendimiento

Resultados zero-shot con `lm_eval 0.4.13`, `--prepend-bos` y K igual a 5:

| Tarea | Resultado |
|---|---|
| Media 10 tareas | 45,31 |
| ARC-Easy | 57,74 |
| ARC-Challenge | 26,88 |
| HellaSwag (acc_norm) | 42,20 |
| LAMBADA-OAI | 34,76 |
| LAMBADA-Std | 25,65 |
| OBQA (acc_norm) | 33,60 |
| PIQA (acc_norm) | 66,32 |
| RACE | 31,39 |
| SciQ | 83,60 |
| WinoGrande | 50,99 |

Metricas de validacion y generacion:

| Metrica | Valor |
|---|---|
| Entropia cruzada de validacion (K=5, 4096 secuencias) | 2,3676 nats (PPL 10,67) |
| Extrapolacion a profundidad fija K=1/2/3/4/5/6/8/16 | 2,4611 / 2,3807 / 2,3691 / 2,3676 / 2,3676 / 2,3678 / 2,3681 / 2,3683 |
| Compuerta alpha aprendida | 0,6452 |
| Salida por angulo (tau=0,1 rad) | Profundidad media 3,33, CE 2,3683 |
| gen_ppl libre (n=512, 1024 tokens, juez TinyLlama-1.1B) | tau 0,01: 43,43; tau 0,05: 43,81; tau 0,1: 43,96; tau 0,5: 49,23 |
| Media zero-shot K=5 frente a una sola pasada | 45,31 frente a 43,92 (+1,39 pp) |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 0,6 GB para los pesos, mas memoria para activaciones y cache KV; con contexto de 2048 y batch pequeno cabe holgadamente en 2-4 GB.
- VRAM estimada en float32: alrededor de 1,2 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna con 4 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado del modelo); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sgl-250m-flatloop | 308,8 M | 2048 | MIT | Transformer con pesos compartidos, 5 rondas, BPTT completo |
| sgl-250m-anchor-live | no disponible | no disponible | no disponible | Variante del mismo autor usada como brazo de comparacion |
| TinyLlama-1.1B | 1.100 M | 2048 | Apache 2.0 | Transformer estandar, usado como juez en la evaluacion del modelo |
| GPT-2 small | 124 M | 1024 | MIT | Referencia clasica de modelo pequeno; no hay comparacion publicada |

No se dispone de comparaciones de rendimiento publicadas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con 308 millones de parametros: su calidad de generacion es limitada y la perplejidad libre (gen_ppl en torno a 43-49) indica texto generado de baja fluidez frente a modelos mayores.
- Riesgo elevado de alucinacion y de incoherencia en generaciones largas, propio de su escala y de su corpus de entrenamiento.
- Ventana de contexto de solo 2048 tokens, insuficiente para tareas de contexto largo.
- Entrenado sobre FineWeb-Edu, con sesgos propios de contenido educativo web y dominio practico del ingles; el soporte multilingue no esta documentado ni garantizado.
- La salida adaptativa por angulo no aporta ganancia medible de selectividad (ganancia cero segun el autor), por lo que el beneficio practico de `exit_threshold` es limitado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene revisarlo antes de usarlo en produccion.
- Licencia MIT permite uso comercial, pero no hay garantias de calidad ni de idoneidad para produccion.
- No dispone de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BellXP/sgl-250m-flatloop
- Repositorio del codigo `sgl` (referenciado en la model card como `sgl.model.Model`): no disponible como enlace directo
- Paper o blog tecnico del autor: no disponible
- Demo: no disponible
