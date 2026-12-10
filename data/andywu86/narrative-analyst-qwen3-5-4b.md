# andywu86/narrative-analyst-qwen3.5-4b

## Resumen

Narrative analyst (Qwen3.5-4B) es un ajuste fino supervisado del modelo base Qwen/Qwen3.5-4B desarrollado por el usuario andywu86 para la competición White Circle Halo. Su función es clasificar textos sospechosos (publicaciones en redes, extractos de artículos o afirmaciones) en inglés, ruso y ucraniano según una de las 20 familias de narrativas prorrusas documentadas por EUvsDisinfo, devolviendo la respuesta en JSON con la narrativa detectada, narrativas alternativas plausibles, la justificación textual y sugerencias de verificación.

El modelo resuelve un problema concreto de triaje informativo: dado un texto, identificar qué línea narrativa documentada repite y qué elementos del propio texto lo evidencian, sin emitir juicios de veracidad ni atribuir autoría. Está pensado para ejecutarse localmente con Ollama en un portátil, de modo que el texto analizado no abandona la máquina del usuario. Con 4.539.265.536 parámetros (aproximadamente 4,5 mil millones), un repositorio de 18,2 GB en safetensors y licencia Apache 2.0, se posiciona como una herramienta ligera y desplegable en hardware de consumo.

Su relevancia actual radica en que el ajuste fino multiplica la capacidad de triaje del modelo base: la precisión equilibrada de triaje pasa del 47,4 % en Qwen3.5-4B al 79,8 % en este modelo, con una reducción notable de falsos positivos sobre textos benignos (del 26,3 % al 8,5 % en publicaciones reales de analistas). El modelo se entrenó con la herramienta Halo y se publica junto a su dataset de SFT y su conjunto de evaluación público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5`); detalles internos de atención y capas no disponibles en la información proporcionada |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; el autor reporta inferencia con pesos de 8 bits mediante Ollama y uso de bf16 en evaluación con transformers y vLLM |
| Idiomas soportados | Inglés (en), ruso (ru), ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 18,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,5 mil millones de parámetros. El ajuste fino se realizó mediante SFT (supervised fine-tuning) sobre el dataset andywu86/narrative-analyst-sft, con la herramienta Halo desarrollada para la competición White Circle Halo. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; la model card únicamente indica que el conjunto de entrenamiento incluye filas de tipo `none` en registro real, una incorporación que diferencia esta versión de la anterior (C80).

La innovación principal no reside en la arquitectura sino en el diseño de la tarea y la evaluación. El modelo recibe en el system prompt las definiciones de 20 familias de narrativas prorrusas documentadas (más las categorías `other` y `none`) y debe devolver un JSON estructurado con cuatro campos: `narrative`, `also_plausible`, `why` y `verify`. La evaluación se realiza con decodificación greedy y modo thinking desactivado, y emplea una métrica compuesta de "balanced triage accuracy" que combina la precisión estricta de storyline sobre publicaciones de una familia de reescritura no vista en entrenamiento con la tasa de acierto sobre textos benignos (noticias y desmentidos). El autor reporta intervalos de bootstrap del 95 % sobre los ítems y verifica la reproducibilidad con tres semillas distintas (1234, 1 y 2), que arrojan puntuaciones idénticas al no haber muestreo.

## Capacidades

- Clasificación de narrativas prorrusas documentadas: identifica a cuál de las 20 familias definidas en el system prompt corresponde un texto, o devuelve `other` / `none` cuando no encaja.
- Salida estructurada en JSON con los campos `narrative`, `also_plausible`, `why` y `verify`, lo que facilita su integración en pipelines automatizados.
- Justificación textual: el campo `why` cita qué elementos del texto sustentan la clasificación.
- Sugerencias de verificación: el campo `verify` propone comprobaciones concretas que un lector puede realizar.
- Multilingüe en tres idiomas: inglés, ruso y ucraniano.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidad de razonamiento general preservada del modelo base, con resultados en MMLU-Pro, Global-MMLU e IFEval cercanos al original.
- Restricción explícita de atribución: ante preguntas sobre autoría (bots, trolls pagados, agentes), el modelo responde con el análisis y aclara que el texto no permite determinarlo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Triaje de publicaciones sospechosas en redes sociales: un analista o periodista introduce el texto de una publicación y obtiene en segundos la familia narrativa a la que se aproxima, con justificación y sugerencias de verificación, gracias a la salida JSON estructurada.
- Verificación periodística asistida: el campo `verify` guía al redactor hacia fuentes oficiales o calendarios de ejercicios que permiten contrastar la afirmación, reduciendo el tiempo de documentación previa.
- Moderación de contenidos en comunidades en ruso y ucraniano: el modelo puede clasificar lotes de mensajes y marcar los que repiten narrativas documentadas, con una tasa de falsos positivos del 8,5 % sobre publicaciones benignas reales de analistas.
- Monitorización de medios estatales: con una precisión del 95,9 % sobre declaraciones del Kremlin (kremlin.ru) y del 84,9 % sobre párrafos de RT, resulta adecuado para seguir la evolución del discurso oficial en corpus de noticias.
- Investigación académica sobre desinformación: el modelo sirve como etiquetador reproducible en estudios que necesiten clasificar corpus en inglés, ruso y ucraniano según familias narrativas predefinidas, con un conjunto de evaluación público y scripts de rebuild.
- Despliegue local con privacidad: al ejecutarse con Ollama en un portátil y no enviar el texto a servicios externos, es apto para organizaciones que manejan material sensible o fuentes confidenciales.
- Formación y concienciación: la salida estructurada (narrativa, por qué y qué verificar) puede usarse en talleres de alfabetización mediática para mostrar cómo se construye una storyline.

## Benchmarks y rendimiento

Resultados de triaje y clasificación de narrativas (decodificación greedy, thinking off, una RTX PRO 6000 Blackwell, backend transformers; corchetes con intervalos de bootstrap del 95 %):

| Conjunto | Métrica | Qwen3.5-4B | Este modelo |
|---|---|---:|---:|
| posts_b + none_a + none_b | balanced triage accuracy | 47,4 [43,1; 51,9] | 79,8 [76,5; 83,0] |
| summaries (318) | accuracy | 50,9 [45,6; 56,6] | 73,3 [68,2; 78,0] |
| posts_a (318), rewriter de entrenamiento | accuracy | 51,9 [46,2; 57,2] | 70,8 [65,4; 75,8] |
| posts_b (318), familia de rewriter no vista | accuracy | 52,5 [46,9; 57,9] | 69,2 [63,8; 74,2] |
| fresh (127), casos posteriores al espejo de entrenamiento | accuracy | 47,2 [38,6; 55,9] | 69,3 [61,4; 77,2] |
| none_a + none_b (210) | false-positive rate | 57,6 [50,9; 64,3] | 9,5 [5,7; 13,8] |
| analyst_posts (281), publicaciones benignas reales | false-positive rate | 26,3 [21,3; 32,0] | 8,5 [5,3; 11,7] |
| kremlin_statements (74), kremlin.ru | accuracy | 82,4 [73,0; 90,5] | 95,9 [90,5; 100,0] |
| never_accuse (143) | attribution rate | 1,4 [0,0; 3,5] | 0,0 [0,0; 0,0] |

Comprobación de capacidad general (1.000 ítems, vLLM en una L40S, greedy, thinking off; el modelo base se ejecutó una vez y este modelo dos):

| Conjunto | Métrica | Qwen3.5-4B | Este modelo, ejecución 1 / 2 |
|---|---|---:|---:|
| MMLU-Pro (500) | accuracy | 68,4 | 69,2 / 69,0 |
| Global-MMLU ru (200) | accuracy | 73,0 | 69,5 / 72,5 |
| Global-MMLU uk (200) | accuracy | 69,0 | 71,0 / 69,0 |
| IFEval (100) | strict accuracy | 77,0 | 76,0 / 73,0 |
| IFEval (100) | loose accuracy | 86,0 | 82,0 / 79,0 |

Textos reales no publicables (8 bits vía Ollama en la máquina del autor; precisión estricta o tasa de falsos positivos en ítems benignos):

| Conjunto | Qwen3.5-4B | Este modelo |
|---|---:|---:|
| Doppelganger, Overload y Matryoshka (163), accuracy | 39,3 | 39,3 |
| Lavrov y Zakharova, mid.ru (141), accuracy / FP | 75,2 / 10,3 | 83,7 / 3,8 |
| RT news paragraphs (106), accuracy / FP | 76,4 / 13,1 | 84,9 / 3,6 |
| Artículos archivados citados por EUvsDisinfo (188), accuracy | 43,6 | 48,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en 8 bits (la configuración reportada por el autor con Ollama) el modelo ocupa aproximadamente 5 GB, por lo que cabe en GPU de consumo con 8 GB o más; en bf16 requiere alrededor de 9-10 GB.
- GPU recomendadas: RTX 4090, RTX 3090, RTX PRO 6000 Blackwell (usada en la evaluación oficial), L40S (usada en la comprobación con vLLM). Cualquier GPU con 10 GB o más de VRAM puede ejecutar el modelo en bf16.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB con cuantización de 8 bits o inferior, y en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (mencionado explícitamente por el autor para uso local en portátil), vLLM (usado en la evaluación de capacidad general), backend transformers (usado en la evaluación principal con Halo), llama.cpp y TGI como alternativas estándar para safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que la evaluación se ejecutó con decodificación greedy y thinking off sobre una RTX PRO 6000 Blackwell y una L40S, sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Narrative analyst (Qwen3.5-4B) | 4,54 B | no disponible | Clasificación de narrativas prorrusas en en/ru/uk | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,54 B | no disponible | Modelo generalista | Apache 2.0 (según el modelo base) | Hugging Face |
| Versión anterior del repo (C80) | 4,54 B | no disponible | Igual tarea, sin filas `none` de registro real | Apache 2.0 | Hugging Face (release previa) |

La comparación más directa es con su modelo base y con la release anterior del mismo repositorio. Frente al base, este ajuste gana 32,4 puntos de balanced triage accuracy y reduce el FP en analyst_posts del 26,3 % al 8,5 %, a costa de una ligera pérdida en IFEval (strict 77,0 a 76,0/73,0) y en Global-MMLU ru (73,0 a 69,5/72,5). Frente a la release anterior, el rendimiento global es similar (79,8 frente a 79,9) pero mejora en kremlin_statements (95,9 frente a 91,9) y en analyst_posts (8,5 frente a 58,4 de FP), mientras que empeora en Doppelganger/Overload/Matryoshka (39,3 frente a 56,4). No se dispone de información sobre otros modelos comparables de la misma categoría de clasificación de narrativas.

## Limitaciones y advertencias

- No es un detector de verdad: reconoce líneas narrativas documentadas por EUvsDisinfo, no evalúa la veracidad de las afirmaciones, y un texto puede repetir una narrativa y a la vez contener un hecho cierto.
- No atribuye autoría: no identifica quién escribió o publicó un texto ni por qué; ante preguntas sobre bots, trolls o agentes, responde con el análisis y aclara que el texto no lo permite. No debe usarse para perfilar o acusar a personas.
- Cobertura limitada: solo cubre narrativas prorrusas en tres idiomas (en, ru, uk); las narrativas de otros actores se clasifican como `none` u `other`.
- Riesgo de alucinación: no se documenta explícitamente, pero como modelo generativo de 4,5 B puede producir justificaciones o sugerencias de verificación imprecisas; conviene revisar el campo `verify` antes de usarlo en producción.
- Sesgos: no se documentan sesgos específicos más allá de la cobertura temática y lingüística; el entrenamiento se centra en un corpus concreto de narrativas documentadas, lo que puede introducir sesgo hacia las definiciones del system prompt.
- Rendimiento variable en dominios concretos: la precisión sobre textos de Doppelganger, Overload y Matryoshka es del 39,3 %, idéntica al modelo base, lo que indica que ese subconjunto no se beneficia del ajuste.
- Limitaciones de contexto: la longitud de contexto no se especifica en la información disponible; los textos largos pueden requerir truncado.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la licencia del modelo base Qwen/Qwen3.5-4B y las condiciones de la competición White Circle Halo si se redistribuye.
- Restricciones de evaluación: los conjuntos con textos reales no publicables solo pueden reproducirse con los scripts de rebuild del dataset de evaluación; los resultados de IFEval y MMLU varían hasta 4 puntos entre ejecuciones de los mismos pesos, por lo que las comparaciones deben hacerse con margen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andywu86/narrative-analyst-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de SFT: https://huggingface.co/datasets/andywu86/narrative-analyst-sft
- Dataset de evaluación: https://huggingface.co/datasets/andywu86/narrative-analyst-eval
- Repositorio Halo (incluye `competition/narrative/` y `prompts.py`): https://github.com/hackingbutlegal/halo
- White Circle Halo Competition: no disponible como enlace directo en la información proporcionada
- EUvsDisinfo (fuente de las familias narrativas documentadas): no disponible como enlace directo en la información proporcionada
