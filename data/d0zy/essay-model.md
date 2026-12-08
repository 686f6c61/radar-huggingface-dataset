# D0zy/essay-model

## Resumen

essay-model es un ajuste fino mediante LoRA del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario D0zy, que actúa como examinador de la tarea 2 del examen IELTS Writing. Dado el enunciado de la pregunta y una redacción del candidato, el modelo devuelve una banda global (overall band) seguida de comentarios sobre las cuatro categorías de evaluación: Task Response, Coherence & Cohesion, Lexical Resource y Grammatical Range & Accuracy. Resuelve un problema concreto de automatización de la corrección de redacciones en contextos educativos, donde la evaluación manual es costosa y requiere examinadores acreditados.

El modelo se distribuye como adaptador PEFT (LoRA) sobre el modelo base LFM3-1.7B, un transformer de 1.700 millones de parámetros de Liquid AI, por lo que el adaptador ocupa apenas 0,1 GB. Su relevancia actual radica en que demuestra que un ajuste fino ligero y de bajo coste puede mejorar sustancialmente la correlación con las puntuaciones humanas respecto al modelo base sin ajustar: el QWK pasa de 0,12 a 0,49 y el MAE baja de 1,36 a 1,00 bandas en 1.000 redacciones no vistas durante el entrenamiento.

El modelo está entrenado exclusivamente en inglés y su licencia heredada es LFM1.0, con restricciones que conviene revisar antes de cualquier uso comercial. No obstante, sus resultados quedan lejos de la concordancia a nivel de examinador humano y presentan una fuerte compresión de las puntuaciones hacia la zona media de la escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer LiquidAI/LFM3-1.7B |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA con r=16, alpha=32, dropout=0,05 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima usada en entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM1.0 (lfm1.0) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base LiquidAI/LFM3-1.7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LFM3-1.7B, el modelo de 1.700 millones de parámetros de Liquid AI, mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos sobre todas las capas lineales. El entrenamiento consistió en una única época con tasa de aprendizaje 2e-4, programación coseno y tamaño de lote efectivo de 8, calculando la pérdida únicamente sobre la parte de evaluación de la respuesta (no sobre el enunciado ni la redacción del candidato). Se usó el dataset chillies/IELTS-writing-task-2-evaluation, con aproximadamente 7.000 ejemplos de entrenamiento y un máximo de 2.048 tokens por muestra. La pérdida de validación final reportada es de aproximadamente 0,418, aunque medida sobre 100 redacciones del split de test que solapan con los datos de entrenamiento, por lo que no constituye una estimación limpia de generalización.

La innovación técnica destacable no está en la arquitectura sino en la metodología de evaluación: el autor detectó que las 491 redacciones del split `test` del dataset aparecen literalmente en el split `train` y que 377 de ellas estaban entre los 7.000 ejemplos de entrenamiento. Para evitar una evaluación contaminada, reprodujo exactamente el proceso de selección de entrenamiento (split train, `shuffle(seed=42)`, mismos filtros, primeros 7.000 conservados) y evaluó únicamente sobre filas posteriores con un margen de seguridad de 50 filas, eliminando duplicados exactos y casi duplicados. Además, introduce una modalidad de puntuación por valor esperado (expected-value scoring) que promedia la distribución sobre las bandas adyacentes en lugar de decodificar el dígito más probable, lo que reduce el MAE a 0,94 aunque sin mejorar el QWK.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat LFM3 y modo de pensamiento desactivado (`enable_thinking=False`).
- Puntuación de redacciones IELTS Writing Task 2: emite una banda global y retroalimentación estructurada en las cuatro categorías oficiales de evaluación.
- Evaluación de la calidad de la escritura académica: coherencia, cohesión, riqueza léxica y corrección gramatical.
- Puntuación por valor esperado: modalidad que explota la distribución de probabilidad sobre bandas adyacentes para obtener una estimación más fina.
- Manejo de entradas de hasta 2.048 tokens, suficiente para el enunciado más una redacción típica de la tarea 2.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multimodales según la información disponible.
- Capacidad multilingüe limitada al inglés; no se reporta soporte de otros idiomas.

## Casos de uso

- Corrección automática de redacciones en academias de inglés: el modelo recibe el enunciado y la redacción del alumno y devuelve una banda estimada con feedback por categoría, lo que permite al profesorado priorizar la revisión manual de los casos dudosos.
- Evaluación formativa en plataformas de aprendizaje: integrado en un pipeline que procesa lotes de redacciones y genera informes individuales, aprovechando que el adaptador ocupa solo 0,1 GB y puede servirse junto al modelo base en una única GPU.
- Triaje de exámenes simulados: el modelo identifica rápidamente redacciones en el rango 6,5–7,0, donde su MAE es de 0,66 bandas, para derivar a revisión humana las que quedan fuera de ese rango, donde la fiabilidad cae.
- Investigación educativa sobre evaluación automática: sirve como línea base reproducible para comparar metodologías de scoring (greedy frente a valor esperado) y para estudiar la compresión de puntuaciones hacia la media.
- Generación de retroalimentación cualitativa: además de la banda, el modelo produce comentarios sobre las cuatro categorías, útiles como borrador que el examinador humano puede editar.
- Prototipado rápido de asistentes de escritura académica: al ser un adaptador LoRA pequeño, se puede cargar y descargar en entornos con recursos limitados para experimentar con prompts y umbrales de decisión.
- Detección de redacciones atípicas: combinado con reglas heurísticas, las predicciones extremas (por ejemplo, 3,5 o 4,0) pueden señalar redacciones muy débiles que requieren atención, aunque el modelo no debe usarse como único criterio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.000 redacciones no vistas en entrenamiento (intervalos de confianza bootstrap del 95 % entre paréntesis):

| Método de puntuación | MAE ↓ | RMSE ↓ | Exacto ↑ | Dentro de ±0,5 ↑ | Dentro de ±1,0 ↑ | QWK ↑ | Pearson r ↑ | Error medio |
|---|---|---|---|---|---|---|---|---|
| Responder siempre 6,0 (mediana de entrenamiento) | 1,16 (1,11–1,21) | 1,39 | 10,7 % | 33,1 % | 59,1 % | 0,00 | – | −0,14 |
| LFM3-1.7B base, zero-shot (mismo prompt) | 1,36 (1,30–1,43) | 1,68 | 12,0 % | 33,1 % | 52,7 % | 0,12 (0,09–0,15) | 0,23 | +0,98 |
| essay-model, greedy (generación por defecto) | 1,00 (0,95–1,06) | 1,30 | 19,4 % | 46,9 % | 65,3 % | 0,49 (0,43–0,54) | 0,49 | −0,01 |
| essay-model, valor esperado | 0,94 (0,89–0,98) | 1,15 | 15,8 % | 42,9 % | 71,3 % | 0,46 (0,42–0,51) | 0,55 | 0,00 |

Diferencias bootstrap emparejadas (IC 95 %): frente al modelo base, el adaptador reduce el MAE en 0,36 (0,29–0,43) y eleva el QWK en 0,37 (0,32–0,41); frente a responder siempre 6,0, reduce el MAE en 0,16 (0,09–0,23). La puntuación por valor esperado reduce el MAE otros 0,07 (0,03–0,10) pero no mejora el QWK (−0,02; −0,05 a +0,01).

Error por banda real (MAE, con la banda media predicha entre paréntesis):

| Banda real | n | Base, greedy | essay-model, greedy | essay-model, valor esperado |
|---|---|---|---|---|
| ≤ 5,0 | 287 | 2,51 (6,92) | 1,05 (5,33) | 1,18 (5,56) |
| 5,5–6,0 | 218 | 1,42 (7,17) | 1,12 (6,20) | 0,64 (6,25) |
| 6,5–7,0 | 252 | 0,65 (7,18) | 0,66 (6,46) | 0,47 (6,37) |
| ≥ 7,5 | 243 | 0,69 (7,23) | 1,20 (6,68) | 1,39 (6,48) |

En las 170 redacciones cuya pregunta nunca aparece en los datos de entrenamiento, el adaptador obtiene MAE 0,89 y QWK 0,58 (valor esperado: 0,83 y 0,56), frente a 1,47 y 0,09 del modelo base y un MAE de 1,12 para la respuesta constante 6,0, lo que indica que no depende de preguntas memorizadas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base LFM3-1.7B en precisión completa requiere aproximadamente 3,4 GB de pesos (1.700 millones de parámetros a 16 bits), más overhead de activaciones y caché KV.
- En cuantización de 8 bits el modelo base se sitúa en torno a 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB, si bien el autor no publica cuantizaciones específicas del adaptador.
- Cabe en GPU de consumo: una RTX 4090 (24 GB), una RTX 4080 (16 GB), una RTX 4070 (12 GB) o incluso una RTX 3060 (12 GB) pueden alojar el modelo base cuantizado junto con el adaptador.
- GPU de centro de datos recomendadas para mayor throughput: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o A10G (24 GB).
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre el modelo base; vLLM con soporte de LoRA; TGI; llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE / QWK en IELTS Task 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| essay-model (D0zy) | 1.700 M (base) + LoRA | 2.048 tokens (entrenamiento) | 1,00 / 0,49 (greedy); 0,94 / 0,46 (valor esperado) | LFM1.0 | Hugging Face, 23 descargas |
| LFM3-1.7B base (LiquidAI) | 1.700 M | no disponible | 1,36 / 0,12 (zero-shot, mismo prompt) | LFM1.0 | Hugging Face |
| Respuesta constante 6,0 (línea base trivial) | – | – | 1,16 / 0,00 | – | – |

No se dispone de datos de otros modelos especializados en corrección IELTS en la información proporcionada para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Compresión de puntuaciones hacia la media: las redacciones de banda ≤ 5,0 (media real 4,4) reciben de media 5,3, y las de banda ≥ 7,5 (media real 7,9) reciben 6,7; el modelo no es fiable para reconocer escritura muy débil o muy fuerte.
- Pocas bandas distintas emitidas: con decodificación greedy solo responde 7,0 (62 %), 5,0 (25 %), 4,0 (7 %), 3,5 (4 %), 6,0 (1 %) o 4,5 (<1 %); nunca produce 5,5, 6,5, 7,5 ni 8 o superior. La puntuación por valor esperado usa bandas intermedias (principalmente 6,5 y 6,0) pero tampoco supera 7,0.
- La concordancia con examinadores humanos es moderada (QWK 0,49), lejos del nivel de un examinador acreditado; no debe usarse como sustituto de la evaluación humana en contextos de certificación.
- El modelo base sin ajustar no puntúa realmente: responde 6,5 o 7,5 en el 93 % de las redacciones, por lo que su bajo error en redacciones fuertes no refleja habilidad.
- La pérdida de validación reportada (≈0,418) se midió sobre redacciones del split de test que solapan con el entrenamiento, por lo que no es una estimación limpia.
- El modelo solo soporta inglés; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación en la retroalimentación cualitativa: los comentarios por categoría no han sido validados contra evaluaciones humanas en la información disponible.
- Licencia LFM1.0: es necesario revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales a las habituales en modelos abiertos.
- Sesgos conocidos: no se reportan análisis de sesgo por género, origen lingüístico o tipo de enunciado; la compresión hacia la media podría penalizar sistemáticamente a candidatos con estilos atípicos.
- El adaptador requiere cargar el modelo base LFM3-1.7B, lo que añade complejidad de despliegue frente a un modelo fusionado.
- Contexto limitado a 2.048 tokens en entrenamiento; redacciones o enunciados más largos podrían truncarse y degradar la puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/D0zy/essay-model
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset chillies/IELTS-writing-task-2-evaluation: https://huggingface.co/datasets/chillies/IELTS-writing-task-2-evaluation
- Licencia LFM1.0: https://huggingface.co/D0zy/essay-model/blob/main/LICENSE
