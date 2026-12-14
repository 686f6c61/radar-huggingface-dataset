# HargenZ/ft-inkling

## Resumen

`ft-inkling` es un adaptador PEFT de tipo LoRA, con rango 16, entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini-Base` para una tarea muy concreta: asignar probabilidades a los posibles resultados de un ensayo clínico registrado antes de que se publiquen sus resultados. El adaptador lo desarrolla el usuario HargenZ y se presentó a la competición White Circle Halo, en la pista `ft-inkling`. El modelo recibe un protocolo de ensayo clínico y una pregunta sobre un endpoint concreto, y devuelve una distribución de probabilidad sobre las opciones candidatas de respuesta leyendo las probabilidades del siguiente token correspondiente a cada letra de opción.

El modelo base es un transformer de la familia Inkling 2 de Thinking Machines, en su variante Mini, publicado el 11 de diciembre de 2026. El adaptador no modifica la arquitectura: añade 14.942.208 parámetros entrenables en 528 tensores FP32 (unos 59,85 MB) sobre los pesos congelados del base. La relevancia del modelo es acotada pero clara: demuestra que un ajuste fino ligero con datos estrictamente anteriores a 2025 puede mejorar de forma sustancial la calibración de un modelo generalista en una tarea de pronóstico clínico, sin reentrenar el modelo completo.

El adaptador se entrenó con la receta Halo 1.3.0 en dos fases sobre una NVIDIA H200, con un pico de memoria de 78,35 GB. La evaluación se hizo con tres semillas de ordenación de opciones (42, 123 y 2026) y un juez nativo de Halo, con tiempos certificados de 995,8 a 1.006,8 segundos por semilla. La licencia del adaptador y de los pesos base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini-Base) con adaptador LoRA de rango 16 |
| Parametros totales | 14.942.208 parametros entrenables en el adaptador (528 tensores FP32); parametros del base no disponibles |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos base en el repositorio de Thinking Machines |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con `lora_alpha=32`, entrenado sobre el modelo base congelado `thinkingmachines/Inkling-2-Mini-Base`, revisión `b733a3f3232b24bf3f8015d80ca16705d972d40a`. No se introduce ninguna innovación arquitectónica: toda la capacidad del modelo proviene del base y el adaptador solo desplaza la distribución de probabilidad hacia respuestas clínicamente plausibles. El entrenamiento se ejecutó con la receta Halo 1.3.0 en Hugging Face Jobs sobre una H200, en dos pasos: un adaptador supervisado inicial (3.478 filas, 435 pasos, unos 90 minutos con evaluación, SHA-256 `a1b659389f37`) y una segunda fase que continuó desde ese adaptador.

La segunda fase se dividió en dos etapas. La etapa A fue un SFT con corrección de EOS (`lr=2e-5`) sobre 6.978 ejemplos y 384 actualizaciones del optimizador, con pérdida que bajó de 0,9380 a 0,4443 (media 0,6593). La etapa B fue entrenamiento directo de probabilidades (`lr=2e-6`) con una función de pérdida compuesta por Brier, 0,20·NLL y 0,15·KL, sobre 1.332 ejemplos y 91 actualizaciones, con pérdida de 0,7246 a 0,0186 y `mean_kl=0,1704`. El proceso completo de la etapa 2 duró 83,83 minutos con un pico de GPU de 78,35 GB. Todos los datos de post-entrenamiento son estrictamente anteriores a 2025, con solapamiento train-test declarado de 0/0/0/0.

## Capacidades

- Pronóstico de resultados de ensayos clínicos: asigna una probabilidad a cada opción candidata de un endpoint a partir del protocolo registrado, antes de que se publiquen resultados.
- Lectura de probabilidades del siguiente token para las letras de opción, con evaluación estable frente a tres órdenes distintos de las opciones (semillas 42, 123 y 2026).
- Generación de texto en inglés heredada del modelo base.
- Razonamiento matemático básico: en el panel general de 400 preguntas, GSM8K pasó del 15,00 % al 81,00 % (81/100) tras el ajuste.
- Conocimiento general: MMLU-Pro pasó del 47,14 % al 52,14 % (73/140) y IFEval del 22,50 % al 43,75 % (35/80).
- Tool calling limitado: BFCL pasó del 2,50 % al 21,25 % (17/80), lo que indica una mejora pero un rendimiento absoluto bajo.
- Capacidades multilingües: solo inglés declarado; no hay evidencia de otras lenguas.
- No se documentan modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Priorización de carteras de ensayos clínicos: un equipo de investigación traslacional puede introducir protocolos registrados y obtener una probabilidad por endpoint para ordenar qué ensayos merecen seguimiento o financiación adicional, usando el adaptador como señal complementaria al juicio experto.
- Análisis retrospectivo de decisiones de diseño: comparar la probabilidad asignada por el modelo a distintos endpoints de un mismo protocolo permite detectar formulaciones ambiguas o endpoints poco informativos antes del registro.
- Investigación en pronóstico clínico: el adaptador sirve como línea base reproducible para estudiar calibración probabilística en preguntas binarias y de tres opciones, con métricas AUROC y Brier ya reportadas sobre 808 preguntas de 227 ensayos de desarrollo.
- Evaluación de metodologías de ajuste ligero: al ser un LoRA de rango 16 con receta documentada paso a paso (SFT con EOS fijo más entrenamiento directo de probabilidades), es un caso de estudio útil para comparar estrategias de calibración frente a un base que puntúa cerca del azar (47,61 % de precisión agrupada en 2026).
- Docencia y formación en farmacoeconomía o medicina basada en evidencia: el modelo puede generar distribuciones de probabilidad sobre resultados hipotéticos de ensayos para ilustrar conceptos de incertidumbre y calibración, siempre en contexto docente y sin uso clínico.
- Auditoría de sesgos en pronóstico: al evaluarse con tres semillas de ordenación de opciones, el adaptador permite medir la sensibilidad de las predicciones al orden de presentación, un análisis relevante para detectar sesgos posicionales en sistemas de apoyo a la decisión.

## Benchmarks y rendimiento

| Panel | Preguntas / ensayos | Precision base → adaptador | Macro-F1 | Brier del endpoint |
|---|---:|---|---|---|
| Desarrollo · 2 opciones | 808 / 227 | 50,29 % → 64,07 % | 48,70 % → 63,92 % | 0,3964 → 0,2795 |
| Verano · 2 opciones | 268 / 103 | 50,00 % → 66,92 % | 49,87 % → 66,67 % | 0,4153 → 0,2708 |
| Otoño · 2 opciones | 436 / 141 | 46,33 % → 70,95 % | 43,15 % → 63,60 % | 0,3929 → 0,2193 |
| En vivo · 2 opciones | 34 / 34 | 57,84 % → 59,80 % | 57,61 % → 59,61 % | 0,2688 → 0,3294 |
| Desarrollo · 3 opciones | 49 / 36 | 41,50 % → 85,71 % | 23,24 % → 30,88 % | 0,9559 → 0,2173 |
| Verano · 3 opciones | 35 / 12 | 35,24 % → 79,05 % | 17,22 % → 29,42 % | 1,0347 → 0,3523 |

| Metrica agregada | Base | Adaptador |
|---|---:|---:|
| Precision agrupada 2026 (773 preguntas, 274 ensayos, 3 semillas) | 47,61 % | 69,43 % (+21,82 puntos) |
| AUROC ponderado por ensayo 2025 (808 preguntas binarias, 227 ensayos) | 0,5003 | 0,6692 (+16,89 puntos) |
| Panel general de 400 preguntas | 25,25 % (101/400) | 51,50 % (206/400) |
| GSM8K | 15,00 % | 81,00 % (81/100) |
| MMLU-Pro | 47,14 % | 52,14 % (73/140) |
| IFEval | 22,50 % | 43,75 % (35/80) |
| BFCL | 2,50 % | 21,25 % (17/80) |

Las precisiones por semilla del panel agrupado de 2026 son 69,08 %, 68,56 % y 70,63 %. El AUROC por semilla en desarrollo es 0,6958, 0,6579 y 0,6539. Los tiempos de evaluación del juez nativo de Halo sobre H200 son de 995,8 a 1.006,8 segundos por semilla, entre el 14,0 % y el 14,2 % del límite de 7.100 segundos.

## Requisitos de hardware

- El adaptador en sí ocupa unos 59,85 MB (528 tensores FP32), pero requiere cargar el modelo base completo para inferencia; el tamaño del base no está disponible en la información proporcionada.
- El entrenamiento se realizó en una NVIDIA H200 con un pico de 78,35 GB de VRAM, lo que da una cota inferior de la memoria necesaria para ajuste fino a esa configuración.
- No se dispone de estimaciones de VRAM para inferencia con cuantizaciones concretas (GGUF, AWQ, GPTQ) en la información disponible.
- No se confirma que el modelo quepa en GPU de consumo (RTX 4090, 3090, etc.); el dato no está disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con el ecosistema Hugging Face (transformers + peft). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- No se publican cifras de latencia ni de throughput de inferencia más allá de los tiempos del juez de evaluación (995,8 a 1.006,8 segundos para 2.031 peticiones por semilla).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-inkling (este) | 14,94 M entrenables (LoRA r16) | no disponible | Adaptador de pronóstico clínico sobre Inkling-2-Mini-Base | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini-Base | no disponible | no disponible | Modelo base generalista de texto | Apache 2.0 | Hugging Face |
| Modelos especializados en pronóstico clínico | no disponible | no disponible | Ajuste supervisado específico | no disponible | no disponible |

No se dispone de información sobre modelos directamente comparables en la misma tarea (pronóstico probabilístico de resultados de ensayos clínicos con adaptadores ligeros) ni de sus métricas, por lo que la comparativa se limita al modelo base y a la categoría genérica.

## Limitaciones y advertencias

- Uso exclusivamente retrospectivo y de investigación: el autor declara explícitamente que los pronósticos no tienen uso clínico validado.
- El modelo base se publicó el 11 de diciembre de 2026 sin fecha de corte de entrenamiento divulgada; el autor no reclama inmunidad a fugas de datos pre-corte en los pesos base, aunque todos los datos de post-entrenamiento son anteriores a 2025 con solapamiento train-test de 0/0/0/0.
- El rendimiento en el panel en vivo (34 preguntas, 34 ensayos) es prácticamente plano (57,84 % → 59,80 %) y el Brier empeora (0,2688 → 0,3294), lo que sugiere poca generalización a datos recientes.
- El macro-F1 en paneles de tres opciones es muy bajo (23,24 % → 30,88 % en desarrollo y 17,22 % → 29,42 % en verano), lo que indica un desequilibrio severo entre clases en esos escenarios.
- El rendimiento absoluto en tool calling es bajo (BFCL 21,25 %), por lo que no es adecuado como agente autónomo.
- Solo se declara inglés; no hay evidencia de capacidades en castellano ni en otras lenguas.
- Riesgo de alucinación inherente al modelo base: el adaptador calibra probabilidades sobre opciones cerradas, pero no elimina la posibilidad de respuestas mal calibradas en protocolos fuera de distribución.
- No se documentan sesgos demográficos, geográficos ni de otro tipo en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso a investigación retrospectiva por falta de validación clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HargenZ/ft-inkling
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base/tree/b733a3f3232b24bf3f8015d80ca16705d972d40a
- Writeup de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission
- Explorador de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission#platforms
- Repositorio de la herramienta Halo: https://github.com/whitecircle/halo
