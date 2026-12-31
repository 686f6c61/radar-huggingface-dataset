# hitl-systems/manas-cyber

## Resumen

manas-cyber es un modelo de decisión de 12B parámetros desarrollado por hitl-systems a partir de `google/gemma-4-12B-it`. No genera texto libre: recibe un texto y una pregunta con opciones y devuelve una probabilidad por cada opción, un patrón denominado «system-one» o de decisiones tipadas. Su aplicación principal es la triaje de alertas de seguridad: decidir si una alerta de IDS corresponde a un ataque real (`true_positive`) o a una falsa alarma (`false_positive`), además de preguntas de inyección de prompt, jailbreak, URL de phishing, SMS fraudulento y severidad CVSS.

Es relevante porque propone una interfaz distinta a la del chat convencional para tareas de clasificación operativa: en lugar de razonamiento en lenguaje natural, expone probabilidades calibradas (ECE 0,048 en su conjunto de pruebas ciber) que se pueden umbralizar según el coste de falsos negativos y falsos positivos de cada organización. El modelo se sirve con `strands-decider` en el endpoint `POST /v1/systemone` y está pensado como asistente para un analista humano, no como bloqueador automático.

La información publicada es escasa: el autor no revela los datos de entrenamiento, no hay benchmarks estándar (MMLU, HumanEval, GSM8K) y las métricas disponibles son específicas del dominio de ciberseguridad, medidas sobre conjuntos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-12B-it` (tag `gemma4_unified`); detalles internos no disponibles |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor indica que no se entrenó con textos de más de 4.000 caracteres) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 24,0 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y se ajusta con la receta «Strands Decider» del autor, que lo convierte en un modelo de decisión: dada una pregunta de tipo `choice` con opciones, emite una probabilidad por opción en lugar de texto generativo. El archivo `NOTICE` del repositorio documenta los cambios aplicados sobre el modelo base, pero no se detalla en la información disponible qué capas o componentes se modificaron.

Los datos de entrenamiento no se han hecho públicos («Training data: not disclosed»). El autor sí reporta que las probabilidades están calibradas a temperatura 1,0 sobre el conjunto de pruebas ciber mixto, con un ECE de 0,048 frente a 0,122 del modelo de partida. También señala que la formulación exacta de la pregunta altera las probabilidades y que el umbral debe reajustarse si se cambia el enunciado.

## Capacidades

- Clasificación binaria de alertas IDS en `true_positive` / `false_positive` mediante pregunta de tipo `choice`.
- Detección de inyección de prompt y de jailbreak (92,6 % de exactitud en fuentes de inyección no vistas).
- Clasificación de URL de phishing y de SMS fraudulento.
- Estimación de severidad CVSS a partir de texto.
- Salida de probabilidades calibradas aptas para umbralización coste-sensible.
- Interfaz de decisión tipada servida en `POST /v1/systemone` mediante `strands-decider`.
- No es un modelo conversacional: no se documenta generación de texto libre, tool calling, uso de agentes ni capacidades multimodales tras el ajuste (la visión no se volvió a probar).

## Casos de uso

- Triaje de alertas IDS en un SOC: se envía la línea de alerta con la pregunta exacta documentada y se usa `P(true_positive) = p_tp / (p_tp + p_fp)` para priorizar la cola del analista. Con umbral 0,415 captura el 76,2 % de ataques reales dejando pasar el 83,8 % de alertas normales; con 0,50 captura el 40,0 % y deja pasar el 96,3 %.
- Filtrado previo de correo de phishing: sobre una muestra de 600 correos reales recientes detectó el 97,5 %, útil como capa de señal para reglas del gateway (sin tasa de falsos positivos medida, al no incluir correo legítimo en la muestra).
- Detección de inyección de prompt en entradas de usuario: 92,6 % de exactitud en fuentes no vistas, aplicable como clasificador intermedio antes de pasar texto a un LLM mayor.
- Análisis de SMS fraudulentos: clasificación por opciones de los mensajes entrantes para enrutar a revisión humana o a cuarentena.
- Priorización por severidad CVSS: estimar la severidad de una descripción de vulnerabilidad para ordenar el backlog de parcheo.
- Enrutamiento de tickets de seguridad: usar la probabilidad como señal de confianza para decidir si un caso se escala a un analista sénior o se cierra tras revisión.
- Evaluación comparativa de reglas IDS: agrupar alertas por probabilidad para identificar reglas con exceso de falsos positivos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Triaje de alertas (185 líneas de alerta, SIABench, solo texto, sin capturas de paquetes), umbral 0,50 | 40,0 % de ataques capturados, 96,3 % de alertas normales admitidas, 64,3 % de exactitud |
| Triaje de alertas, umbral 0,415 (`manas_cyber.json`) | 76,2 % de ataques capturados, 83,8 % de alertas normales admitidas, 79,5 % de exactitud |
| Línea base de búsqueda por nombre de regla sobre las mismas 185 filas | 92,4 % de exactitud |
| Decision Index 0.3, suite pública (un doceavo, ejecución del autor) | 66,98 (modelo de partida: 67,08) |
| Recall en una muestra de 600 correos de phishing reales recientes | 97,5 % (sin correo legítimo, por lo que no hay tasa de falsos positivos) |
| Exactitud en fuentes de inyección no vistas | 92,6 % |
| Calibración (ECE, temperatura 1,0, conjunto ciber mixto) | 0,048 (modelo de partida: 0,122) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamaño de pesos (24,0 GB en el repo) y los 12B parámetros, la inferencia en safetensors requiere del orden de 24 GB de VRAM en FP16/BF16, pero el autor no publica requisitos.
- GPU recomendadas: no disponible; no se publican GPU de referencia. Por tamaño de weights encajaría en A100 40 GB, H100 y L40S en precisión completa, y en GPUs de 24 GB solo con cuantización no documentada.
- Encaje en GPU de consumo: no disponible. En RTX 4090 (24 GB) sería ajustado sin cuantización; no hay pesos GGUF publicados en la información disponible.
- Opciones de despliegue: `strands-decider` (endpoint `POST /v1/systemone`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| manas-cyber | ~12B | No disponible (entrenado hasta 4.000 caracteres) | Clasificador de decisiones tipadas para ciberseguridad | Apache-2.0 | Base `gemma-4-12B-it`; Descargas: 0, Likes: 0 |
| google/gemma-4-12B-it | ~12B | No disponible | LLM generativo instruct | Disponible en el modelo base | Objetivo de partida; decision index 67,08 frente a 66,98 |
| Otros modelos de triaje de alertas | No disponible | No disponible | No disponible | No disponible | No disponibles |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (decision models de ciberseguridad sobre 12B) con datos públicos para una comparación cuantitativa.

## Limitaciones y advertencias

- Solo ve la línea de alerta: no tiene acceso a paquetes, contexto de host ni línea base de la red.
- El conjunto de evaluación de 185 alertas está dominado por nombres de regla memorizables: una búsqueda trivial por nombre de regla alcanza el 92,4 % frente al 79,5 % del modelo, lo que cuestiona la generalización de las métricas de triaje.
- Sensible a la formulación de la pregunta: cambiar el texto altera las probabilidades y exige reajustar el umbral; el umbral 0,415 se eligió sobre alertas distintas a las de evaluación.
- Sin datos de entrenamiento publicados, no es posible auditar composición, sesgos ni posibles contaminaciones.
- Retroceso ligero frente al modelo de partida en el Decision Index (66,98 frente a 67,08).
- Solo inglés; no se entrenó con textos de más de 4.000 caracteres, por lo que entradas más largas quedan fuera de distribución.
- La modalidad de visión no se volvió a probar después del ajuste: no hay garantía de que conserve las capacidades del modelo base.
- El propio autor advierte que «falla ataques reales» y que no debe usarse para bloquear tráfico ni cerrar tickets sin supervisión humana.
- No se hacen afirmaciones sobre alertas de proveedores concretos.
- Licencia Apache-2.0: permitida para uso comercial, pero conviene revisar `NOTICE` por las obligaciones derivadas del modelo base.
- Modelo muy reciente y sin adopción pública (0 descargas, 0 likes), lo que implica ausencia de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hitl-systems/manas-cyber
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del modelo (LICENSE y NOTICE): https://huggingface.co/hitl-systems/manas-cyber/tree/main
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales.
