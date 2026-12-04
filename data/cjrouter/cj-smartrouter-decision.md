# CJRouter/CJ-SmartRouter-Decision

## Resumen

CJ-SmartRouter-Decision es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por CJRouter, que resuelve una tarea muy concreta dentro de los sistemas de enrutamiento de LLM: estimar la dificultad de un prompt y devolverla como una puntuacion ordinal de 1 a 10. La idea es que un router pueda enviar las tareas faciles a modelos pequenos y baratos y las dificiles a modelos grandes, reduciendo el coste de inferencia sin degradar la calidad de la respuesta.

El modelo no genera texto: hace una unica pasada forward y lee los logits de diez tokens de letra (A-J), aplicando despues una softmax para obtener una distribucion de probabilidad sobre los diez niveles, junto con la etiqueta predicha y una medida de confianza. La escala de dificultad esta definida de forma explicita y auditable en la model card (de sentido comun infantil a nivel de investigacion), lo que permite mapear directamente cada nivel a un tramo de modelos.

Es relevante ahora porque los pipelines multi-modelo y el enrutamiento por coste se han vuelto practicos con la bajada de precios de inferencia. Un clasificador de dificultad ligero, desplegable en una sola RTX 4090 con unos 14 GB de VRAM y latencias en torno a 56 ms, encaja como componente de control en arquitecturas de agentes y gateways de LLM. El adaptador ocupa 0,2 GB y es fusionable con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida (Qwen3.5-4B): 24 capas de linear attention (GatedDeltaNet) + 8 capas de full attention; adaptador LoRA r=16, alpha=32, dropout=0.05 |
| Parametros totales | 4,21 B (modelo base); 32,5 M entrenables en el adaptador (0,77%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada (truncado en frontera de token, sin resumen) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | zh, en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (adaptador PEFT, fusionable) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida de atencion: 32 capas en total, de las cuales 24 usan linear attention (GatedDeltaNet) y 8 usan full attention. El tamano oculto es 2.560 y el vocabulario de 248.320 tokens. El adaptador LoRA se aplica sobre 11 modulos distintos (q_proj, k_proj, v_proj, o_proj en las capas de full attention; in_proj_qkv, in_proj_z, in_proj_b, in_proj_a, out_proj en las de linear attention; y gate_proj, up_proj, down_proj en el MLP). El autor justifica explicitamente esta eleccion: limitarse a q/k/v/o habria dejado sin entrenar las 24 capas de linear attention, es decir, tres cuartas partes de las capas de atencion.

El entrenamiento uso 18.298 muestras (tras oversampling) de prompts de tarea en chino, con 810 muestras de validacion estratificadas y sin solapamiento. La longitud maxima fue de 8.192 tokens, con batch efectivo de 32 (2 x 16), learning rate de 1e-4 con decaimiento coseno y 3% de warmup, 2 epocas (1.142 pasos), precision bfloat16 con gradient checkpointing, sobre una unica RTX 4090, en 2,2 horas de reloj. La funcion de perdida es RPS (Ranked Probability Score), disenada especificamente para clasificacion ordinal, en lugar de entropia cruzada. Se incluye una calibracion de temperatura T=0,60 ajustada en validacion minimizando la NLL, que se distribuye junto con los pesos.

La innovacion principal no esta en la arquitectura sino en el planteamiento: convertir la estimacion de dificultad en una clasificacion ordinal reproducible con una rubrica de diez niveles documentada y con fronteras entre niveles explicitadas (por ejemplo, la frontera 4/5 separa la aplicacion de una formula estandar de la comprension a nivel de curso con derivacion multi-paso). El modelo juzga la dificultad sin ejecutar la tarea y sin dejarse influir por numeros de nivel que aparezcan en el propio prompt.

## Capacidades

- Clasificacion ordinal de dificultad de prompts en una escala de 1 a 10, con etiqueta predicha, distribucion completa de probabilidad sobre los diez niveles y confianza.
- Salida determinista de una sola pasada forward: no genera texto, lee logits de los tokens A-J.
- Calibracion de probabilidades incorporada (temperatura T=0,60), con ECE de 0,0662.
- Procesamiento de entradas de hasta 8.192 tokens, adecuado para prompts largos y contextos extensos.
- Soporte de prompts en chino e ingles (los datos de entrenamiento son en chino).
- Capacidad de fusion (merge) del adaptador LoRA con el modelo base para despliegue sin overhead de PEFT.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento extendido: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de coste en gateways de LLM: cada peticion entrante se clasifica con este modelo y se deriva a un modelo pequeno (niveles 1-4), mediano (5-7) o grande (8-10), reduciendo el gasto medio de inferencia con una latencia anadida de unos 56 ms.
- Control de calidad en pipelines de agentes: antes de lanzar una tarea multi-paso, el orquestador estima su dificultad y decide si necesita un modelo con capacidades de razonamiento avanzado o si basta uno ligero.
- Priorizacion de colas de inferencia: las tareas de nivel bajo pueden procesarse en lote con modelos economicos y las de nivel alto reservarse para GPUs mayores, mejorando el throughput global del sistema.
- Filtrado previo en plataformas de evaluacion de modelos: clasificar un banco de prompts por dificultad para construir subconjuntos estratificados y comparar modelos en rangos de dificultad equivalentes.
- Enrutamiento en asistentes de codigo: distinguir entre tareas de manipulacion de cadenas y recorrido de arrays (nivel 5) y problemas de algoritmos de competicion (nivel 7), enviando cada una al modelo adecuado.
- Analisis de dificultad de documentacion tecnica o tickets: estimar el nivel de conocimiento necesario para resolver una consulta y asignarla al equipo o al modelo con la especializacion correspondiente.
- Investigacion sobre enrutamiento: servir como componente reproducible y auditable en experimentos de cascadas de modelos, gracias a su rubrica documentada y a sus metricas de calibracion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exact-match accuracy | 58,60% |
| Within-1-level accuracy | 92,40% |
| MAE | 0,528 niveles |
| QWK (Quadratic Weighted Kappa) | 0,8497 |
| ECE (Expected Calibration Error) | 0,0662 (con T=0,60) |
| Latencia P50 | 55,9 ms (peticion unica en serie) |
| Latencia P95 | 57,7 ms (peticion unica en serie) |

No se han publicado comparaciones con otros clasificadores de dificultad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 14 GB para inferencia en el modelo base con el adaptador, segun el autor.
- GPU recomendada por el autor: una unica RTX 4090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090; en GPUs de 16 GB el margen es ajustado y depende de la cuantizacion (no especificada).
- Opciones de despliegue: PEFT sobre transformers; el adaptador es fusionable, por lo que puede convertirse a un modelo denso y servirse con vLLM o TGI (no confirmado en la informacion disponible). No se mencionan GGUF ni Ollama.
- Latencia: 55,9 ms P50 y 57,7 ms P95 en peticion unica en serie. No se proporciona throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CJ-SmartRouter-Decision | 4,21 B (32,5 M entrenables) | 8.192 | Clasificacion ordinal de dificultad 1-10 | cc-by-sa-4.0 | Hugging Face (31 descargas) |
| Qwen3.5-4B (base) | 4,21 B | no disponible | Generacion de texto general | no disponible | Hugging Face |
| Clasificadores de dificultad alternativos | no disponible | no disponible | Clasificacion de dificultad | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas directas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El entrenamiento se realizo exclusivamente con prompts en chino (16.220 muestras), aunque la model card declare soporte de chino e ingles; el rendimiento en ingles no esta validado con datos publicados.
- La exact-match accuracy es del 58,60%: en mas del 40% de los casos el nivel exacto difiere del real, aunque el 92,40% cae dentro de un nivel de distancia. Para enrutamiento fino entre diez tramos conviene agrupar niveles.
- Las fronteras entre niveles son la principal fuente de error; el autor identifica pares de niveles especialmente confundidos (seccion 4.3 de la model card, no reproducida aqui).
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de clasificacion erronea sistematica en dominios poco representados en el corpus de entrenamiento.
- La licencia cc-by-sa-4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones para uso comercial en productos propietarios.
- El modelo base Qwen3.5-4B tiene su propia licencia, que debe respetarse adicionalmente al adaptador.
- Latencia medida en peticion unica en serie; el comportamiento bajo carga concurrente o en lote no esta documentado.
- No se especifican opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en hardware sin GPUs de gama alta.
- Es un componente de enrutamiento, no un modelo de proposito general: no debe usarse para generar respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/CJRouter/CJ-SmartRouter-Decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
