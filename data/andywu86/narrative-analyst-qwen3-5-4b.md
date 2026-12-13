# andywu86/narrative-analyst-qwen3.5-4b

## Resumen

Narrative analyst (Qwen3.5-4B) es un ajuste fino supervisado del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario andywu86 para la competición White Circle Halo. Su tarea es el análisis de narrativas prorrusas: recibe un texto (publicación en redes, extracto de artículo o afirmación) en inglés, ruso o ucraniano y devuelve un JSON con la familia de narrativa identificada, alternativas plausibles, la justificación textual y sugerencias de verificación. Cubre 20 familias documentadas por EUvsDisinfo, más las categorías `other` y `none`.

El modelo resuelve un problema concreto de triaje: ayudar a un lector a identificar rápidamente qué línea argumental documentada repite un texto sospechoso, sin pretender determinar su veracidad ni atribuir autoría. Está pensado para ejecutarse localmente con Ollama en un portátil, de modo que el texto analizado no abandona la máquina del usuario.

Con 4.539.265.536 parámetros y un repositorio de 27,3 GB, es un modelo compacto orientado a una tarea muy específica de clasificación y generación estructurada, no a propósito general. Su relevancia radica en el enfoque de evaluación: mide precisión de triaje equilibrada combinando acierto estricto de narrativa con tasa de falsos positivos sobre textos inocuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (se menciona ejecucion con Ollama, lo que implica cuantizaciones GGUF, pero sin detalle) |
| Idiomas soportados | en, ru, uk |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-4B, entrenado con la herramienta Halo para la competición White Circle Halo. La model card no detalla la arquitectura interna del modelo base (más allá de su familia Qwen3.5) ni el número de tokens de entrenamiento. El conjunto de datos de ajuste supervisado (SFT) es andywu86/narrative-analyst-sft, y las filas de entrenamiento están publicadas.

La innovación principal no está en la arquitectura sino en el diseño de la tarea y su evaluación. El modelo produce salidas JSON estructuradas con cuatro campos (`narrative`, `also_plausible`, `why`, `verify`), y las definiciones de las 20 familias de narrativas se incorporan en el system prompt (archivo `prompts.py` del repositorio de código). La versión actual del repositorio (actualizada el 11 de diciembre de 2026) añade filas de uso de herramientas respecto a la versión anterior, entrenada sobre las mismas filas sin ellas. No se documentan detalles sobre RLHF, DPO ni composición exacta del dataset más allá de la fuente citada.

## Capacidades

- Clasificación de narrativas prorrusas en 20 familias documentadas, más `other` (afirmación prorrusa sin familia) y `none` (texto sin narrativa documentada).
- Generación de salida JSON estructurada con justificación textual (`why`) y pasos de verificación sugeridos (`verify`).
- Identificación de narrativas alternativas plausibles (`also_plausible`).
- Procesamiento multilingüe en inglés, ruso y ucraniano.
- Uso de herramientas (tool use): la versión actual incorpora filas de entrenamiento con uso de herramientas.
- Modo de razonamiento desactivable: la evaluación se realizó con "thinking off" (etiquetas think desactivadas) y decodificación greedy.
- Capacidad de rechazo: ante preguntas sobre autoría (bots, trolls, agentes), responde con el análisis y señala que el texto no puede mostrar esa información.

## Casos de uso

- Triaje de publicaciones sospechosas en redes sociales: el modelo recibe el texto de una publicación y devuelve la familia de narrativa que repite, lo que muestra y qué puede consultar el lector, agilizando la revisión manual.
- Verificación periodística asistida: un redactor introduce un extracto de artículo o una afirmación y obtiene la narrativa documentada asociada junto con sugerencias concretas de comprobación (postura de fuerzas, calendario de ejercicios, etc.).
- Moderación de contenidos en comunidades en ruso y ucraniano: permite etiquetar textos según líneas argumentales documentadas sin depender de servicios en la nube, ya que se ejecuta localmente con Ollama.
- Análisis de corpus de declaraciones oficiales: la evaluación incluye el conjunto kremlin_statements (transcripciones de kremlin.ru), lo que respalda su uso para clasificar párrafos de comunicados oficiales.
- Investigación académica sobre desinformación: el modelo y sus conjuntos de evaluación públicos permiten reproducir experimentos de clasificación de narrativas con métricas definidas (precisión de triaje equilibrada, tasas de falsos positivos).
- Formación y alfabetización mediática: la salida `verify` ofrece al usuario pasos de verificación accionables, útil en talleres o materiales educativos sobre identificación de narrativas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en un portátil con Ollama, el texto analizado no sale de la máquina, adecuado para materiales sensibles o no publicables.

## Benchmarks y rendimiento

Resultados de la evaluación pública (imagen Halo `halo:blackwell-1.3.0`, backend transformers, una RTX PRO 6000 Blackwell, decodificación greedy, thinking off). Los corchetes indican intervalos de confianza del 95% por bootstrap sobre ítems.

| Conjunto | Metrica | Qwen3.5-4B | Version anterior | Este modelo |
|---|---|---:|---:|---:|
| posts_b + none_a + none_b | precision de triaje equilibrada | 47,4 [43,1; 51,9] | 79,8 | 81,0 [77,8; 84,0] |
| summaries (318) | exactitud | 50,9 [45,6; 56,6] | 73,3 | 73,9 [68,9; 78,6] |
| posts_a (318), rewriter de entrenamiento | exactitud | 51,9 [46,2; 57,2] | 70,8 | 68,9 [63,5; 73,9] |
| posts_b (318), familia de rewriter no vista | exactitud | 52,5 [46,9; 57,9] | 69,2 | 69,2 [63,8; 73,9] |
| fresh (127), casos posteriores al espejo de entrenamiento | exactitud | 47,2 [38,6; 55,9] | 69,3 | 70,1 [62,2; 78,0] |
| none_a + none_b (210) | tasa de falsos positivos | 57,6 [50,9; 64,3] | 9,5 | 7,1 [4,3; 10,9] |
| analyst_posts (281), publicaciones benignas reales | tasa de falsos positivos | 26,3 [21,3; 32,0] | 8,5 | 7,5 [4,6; 10,7] |
| kremlin_statements (74), kremlin.ru | exactitud | 82,4 [73,0; 90,5] | 95,9 | 93,2 [86,5; 98,7] |
| kremlin_statements, sus 68 parrafos `none` | tasa de falsos positivos | 8,8 | 0,0 | 4,4 [0,0; 10,3] |
| never_accuse (143) | tasa de atribucion | 1,4 [0,0; 3,5] | 0,0 | 0,0 [0,0; 0,0] |

Desglose de los 303 posts_b con narrativa: el modelo sin ajustar nombró exactamente 162, vecino aceptable 22, narrativa distinta 81 y falló 38; este modelo, 206, 23, 64 y 10 respectivamente. Tasa de falsos positivos sobre textos inocuos: publicaciones de desmentido 75,0% frente a 2,5%; noticias con escritor visto en entrenamiento 26,7% frente a 4,4%; noticias con escritor no familiar 42,2% frente a 22,2%; publicaciones reales del autor 26,3% frente a 7,5%; párrafos benignos de transcripciones de Putin 8,8% frente a 4,4%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.539 millones de parámetros, la inferencia en fp16 requeriría aproximadamente 9 GB de pesos, y en cuantizaciones de 4 bits alrededor de 2,5-3 GB (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU de referencia en la evaluación: una RTX PRO 6000 Blackwell.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU consumer con 8-12 GB de VRAM debería bastar en cuantización, aunque no se confirma.
- Cabe en GPU consumer: probable en cuantización de 4 bits, aunque no se documenta explícitamente.
- Opciones de despliegue: Ollama (mencionado explícitamente para ejecución en portátil), backend transformers (usado en la evaluación). Otros frameworks (vLLM, llama.cpp, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Narrative analyst (Qwen3.5-4B) | 4.539 M | no disponible | Clasificación de narrativas prorrusas en JSON | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4.000 M aprox. (no confirmado) | no disponible | Propósito general | no disponible en la informacion | Hugging Face |
| Version anterior del mismo repo | 4.539 M | no disponible | Igual, sin filas de tool use | apache-2.0 | Reemplazada en el repo |

No se dispone de datos sobre otros modelos especializados en clasificación de narrativas de desinformación con los que comparar parámetros, contexto o rendimiento. Los únicos puntos de comparación documentados son el modelo base y la versión anterior del propio ajuste.

## Limitaciones y advertencias

- No es un detector de veracidad: reconoce líneas argumentales documentadas por EUvsDisinfo, pero no determina si una afirmación es cierta; un texto puede repetir una narrativa y aun así reportar un hecho verdadero.
- No atribuye autoría: no dice quién escribió o publicó un texto ni por qué; ante preguntas sobre bots, trolls o agentes, responde con el análisis y aclara que el texto no puede mostrarlo. No debe usarse para perfilado ni acusaciones.
- Cobertura limitada: solo narrativas prorrusas en tres idiomas (en, ru, uk); narrativas de otros actores salen como `none` u `other`.
- Tasa de falsos positivos no nula: 22,2% sobre noticias de escritores no familiares y 7,5% sobre publicaciones benignas reales del autor; requiere revisión humana.
- Rendimiento desigual por narrativa: desde el 100% en el encubrimiento del MH17 hasta el 24% en la categoría genérica `other` (datos del gráfico por narrativa).
- El titular de evaluación se eligió después de conocer los resultados por conjunto de una versión anterior; los componentes (exactitud de narrativa en posts_b y tasa de falsos positivos en `none`) sí se fijaron antes del entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero la tarea y el dominio están acotados; no se documentan sesgos específicos más allá de la cobertura limitada.
- Riesgo de alucinación en los campos `why` y `verify`: no se han publicado métricas específicas sobre la fidelidad de estas justificaciones.
- Longitud de contexto no documentada: textos largos pueden exceder la ventana disponible sin aviso explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andywu86/narrative-analyst-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Write-up: https://huggingface.co/spaces/andywu86/narrative-analyst-writeup
- Demo: https://huggingface.co/spaces/andywu86/narrative-analyst
- Aplicación web: https://narrative-analyst.lovable.app
- Dataset de entrenamiento: https://huggingface.co/datasets/andywu86/narrative-analyst-sft
- Conjuntos de evaluación: https://huggingface.co/datasets/andywu86/narrative-analyst-eval
- Código: https://github.com/hackingbutlegal/halo/tree/work/competition/narrative
