# batuhanturkyilmaz/KararTR-Bilge-9B-LoRA

## Resumen

KararTR-Bilge-9B-LoRA es un adaptador LoRA de PEFT, desarrollado por batuhanturkyilmaz como proyecto independiente de estudiante, sobre el modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. Convierte el modelo base en un modelo de decisión para turco: recibe un texto, una pregunta y una lista de opciones (de 2 a 26) y devuelve una probabilidad normalizada para cada opción, usando una plantilla fija en turco y promediando la puntuación sobre todas las rotaciones del orden de las opciones.

El adaptador está orientado a tareas de clasificación y NLI en turco (gramática, aceptabilidad lingüística, inferencia, similitud semántica, detección de errores ortográficos) y añade soporte multilingüe turco-inglés. Según la model card, mejora la media de precisión en ocho tareas turcas del 63,2 % al 85,4 % y eleva el macro F1 en HakemBench de 0,537 a 0,735, con mejoras en pruebas externas como XCOPA-tr (94,0 %), Belebele-tr (84,9 %) y XNLI-tr (67,4 %).

Ahora es relevante porque muestra cómo un modelo base de 9B, sin ajuste para formato de elección, puede convertirse con un LoRA ligero (repo de 0,2 GB) en un evaluador de decisiones reutilizable, con un protocolo de inferencia explícito y con resultados medidos con intervalos bootstrap.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal auto-regresivo (base Bilge-9B-base) + adaptador LoRA de PEFT |
| Parametros totales | No disponible (el adaptador ocupa un repositorio de 0,2 GB; el modelo base se identifica como Bilge-9B-base, 9B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona BF16 para el base, no lista cuantizaciones soportadas) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (campo `license: other`, enlace a LICENSE) |
| Formato de pesos | safetensors (adaptador LoRA con PEFT) |

## Arquitectura y entrenamiento

El adaptador se sobre Bilge-9B-base, un transformer causal de aproximadamente 9B parámetros. El método de ajuste es LoRA mediante la librería PEFT, cargado sobre una revisión concreta del base (`80a1afcddd45b33cebad7924d3233316d33dde88`). La inferencia no usa generación de texto: se proyecta el estado oculto del último token sobre los logits de las letras "A" a "Z" del `lm_head` y se aplica softmax, promediando sobre las k rotaciones del orden de las opciones para reducir el sesgo de posición.

El entrenamiento se realizó con el dataset batuhanturkyilmaz/KararTR-Turkish-Decisions, y se evalúa en tareas de gramática (GECTurk), errores ortográficos (Megazeka), aceptabilidad lingüística (TrGLUE CoLA), inferencia (TrGLUE MNLI, TrGLUE RTE), relevancia pregunta-pasaje (QNLI), parafraseo (QQP, MRPC), similitud semántica (STSb-TR) y calidad de traducción (WMT inglés-turco), además de pruebas externas (TurBLiMP, Belebele-tr, XCOPA-tr, XNLI-tr). Se reportan intervalos de confianza bootstrap al 95 %; no consta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de elección múltiple con probabilidades: devuelve una distribución sobre entre 2 y 26 opciones mediante la familia `decide(state, question, options)`.
- Detección de errores gramaticales y ortográficos en turco (GECTurk: 92,5 %; Megazeka: 98,6 %).
- Aceptabilidad lingüística y juicio gramatical (TrGLUE CoLA: 71,3 %; TurBLiMP: 71,1 %).
- Inferencia de lenguaje natural en turco (MNLI: 89,2 %; RTE: 94,0 %; XNLI-tr: 67,4 %).
- Relevancia pregunta-pasaje y parafraseo de preguntas (QNLI: 88,3 %; QQP: 92,3 %; MRPC: 56,8 %, con caída respecto al base).
- Similitud semántica de frases (STSb-TR: correlación de Spearman 0,842).
- Evaluación de calidad de traducción inglés-turco (WMT: Spearman 0,645).
- Comprensión lectora de elección múltiple (Belebele-tr: 84,9 %) y causa-efecto (XCOPA-tr: 94,0 %).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Corrección automática de textos turcos en editores o plataformas de contenidos: el modelo devuelve la probabilidad de que un texto contenga errores ortográficos o gramaticales, con precisión del 98,6 % en Megazeka y 92,5 % en GECTurk, y puede integrarse como filtro previo a la revisión humana.
- Moderación y clasificación de opiniones en turco: dado un texto y opciones como {positivo, negativo, neutro}, el modelo devuelve probabilidades calibradas por rotación de opciones, útil para etiquetado automático de reseñas.
- Verificación de coherencia en asistentes de atención al cliente: el modelo evalúa si la respuesta de un agente implica o contradice la consulta del cliente (RTE 94,0 %, MNLI 89,2 %), permitiendo marcar respuestas sospechosas antes de enviarlas.
- Evaluación de calidad de traducciones automáticas: con la plantilla fija, se puede ordenar o puntuar candidatos de traducción inglés-turco (Spearman 0,645 en WMT) como filtro en pipelines de generación de contenidos multilingües.
- Selección de respuestas en sistemas de preguntas y respuestas documentales: el modelo puntúa qué pasaje responde a una pregunta (QNLI 88,3 %) y puede actuar como re-ranker ligero en un pipeline RAG en turco.
- Detección de duplicados y paráfrasis en bases de conocimiento: con QQP (92,3 %) y STSb-TR (0,842), permite agrupar preguntas frecuentes o titulares duplicados en soporte técnico y catálogos.
- Evaluación de razonamiento causal en contenidos educativos: XCOPA-tr (94,0 %) permite construir ítems de evaluación automática y corregir exámenes de causa-efecto.
- Investigación en PLN turco: el adaptador sirve como referencia reproducible de ajuste de un modelo base mediante LoRA y de un protocolo de evaluación con intervalos bootstrap.

## Benchmarks y rendimiento

Precisión (%) en tareas vistas en entrenamiento (las preguntas de test quedaron fuera de entrenamiento):

| Tarea | n | Bilge-9B-Base | + adaptador | Diferencia [IC 95 %] | Jev 1.14 |
|---|---:|---:|---:|---:|---:|
| Gramática y ortografía (GECTurk) | 1.500 | 55,5 | 92,5 | +37,0 [+34,2; +39,7] | 72,5 |
| Errores ortográficos (Megazeka) | 282 | 72,7 | 98,6 | +25,9 [+20,6; +31,2] | 82,3 |
| Aceptabilidad lingüística (TrGLUE CoLA) | 998 | 38,5 | 71,3 | +32,9 [+28,8; +36,9] | 59,3 |
| Inferencia (TrGLUE MNLI) | 1.500 | 63,7 | 89,2 | +25,5 [+23,0; +28,3] | 85,7 |
| Inferencia (TrGLUE RTE) | 1.000 | 71,7 | 94,0 | +22,3 [+19,2; +25,2] | 93,1 |
| Relevancia pregunta-pasaje (QNLI) | 1.000 | 68,7 | 88,3 | +19,6 [+16,3; +22,8] | 83,4 |
| Parafraseo de preguntas (QQP) | 1.000 | 69,3 | 92,3 | +23,0 [+19,7; +26,4] | 87,6 |
| Parafraseo de frases (MRPC) | 1.000 | 65,3 | 56,8 | −8,5 [−13,6; −3,5] | 70,8 |
| Media de las ocho tareas | 8.280 | 63,2 | 85,4 | +22,2 [+20,9; +23,5] | 79,3 |

Correlación de Spearman con puntuaciones humanas:

| Tarea | n | Bilge-9B-Base | + adaptador | Diferencia [IC 95 %] | Jev 1.14 |
|---|---:|---:|---:|---:|---:|
| Similitud de frases (STSb-TR) | 1.373 | 0,616 | 0,842 | +0,226 [+0,195; +0,257] | 0,854 |
| Calidad de traducción (WMT inglés-turco) | 582 | 0,447 | 0,645 | +0,199 [+0,131; +0,267] | 0,615 |

Pruebas externas a los conjuntos de entrenamiento (precisión, %):

| Prueba | n | Bilge-9B-Base | + adaptador | Diferencia [IC 95 %] | Jev 1.14 |
|---|---:|---:|---:|---:|---:|
| Errores ortográficos en reseñas de cine | 300 | 52,0 | 82,0 | +30,0 [+23,3; +35,7] | 73,7 |
| Pares gramaticales (TurBLiMP) | 1.600 | 64,4 | 71,1 | +6,6 [+4,3; +9,1] | 85,6 |
| Comprensión lectora (Belebele-tr) | 900 | 79,1 | 84,9 | +5,8 [+3,5; +8,0] | 92,0 |
| Causa-efecto (XCOPA-tr) | 500 | 90,2 | 94,0 | +3,8 [+1,2; +6,4] | 94,4 |
| Inferencia (XNLI-tr test) | 5.010 | 59,2 | 67,4 | +8,1 [+6,9; +9,3] | 78,4 |

Nota de la model card: en HakemBench el macro F1 pasa de 0,537 a 0,735. En Belebele, parte de los pasajes de 276 preguntas aparece en la mezcla de entrenamiento como datos de traducción; sobre las otras 624 preguntas, la información proporcionada está incompleta. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: Bilge-9B-Base en BF16 ocupa aproximadamente 18 GB, por lo que el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: A100 de 40 GB (medición reportada en la model card); con parte del modelo en memoria del sistema, funciona también en una GPU de 16 GB.
- GPU de consumo: sí cabe en RTX 4090 (24 GB) en BF16 y en GPUs de 16 GB con descuadre parcial mediante `device_map="auto"` y offload.
- Opciones de despliegue: transformers (>=5) + PEFT + accelerate, tal como muestra el ejemplo de la model card; para el modelo base pueden considerarse vLLM, llama.cpp, Ollama o TGI, aunque la model card no documenta su uso con este adaptador.
- Latencia y throughput: no disponibles. El protocolo promedia k inferencias completas por decisión (de 2 a 26 según el número de opciones) con `use_cache=False`, lo que multiplica el coste por k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en tareas turcas | Disponibilidad |
|---|---|---|---|---|---|
| KararTR-Bilge-9B-LoRA (este) | Adaptador sobre 9B | No disponible | bilge-community-1.0 | Media 85,4 % en 8 tareas; XCOPA 94,0 % | Hugging Face (PEFT) |
| KararTR-tau-4b-LoRA | Adaptador sobre modelo de 4B | No disponible | No disponible | Media 88,9 % en las mismas 8 tareas | Hugging Face (enlace en la model card) |
| Bilge-9B-Base (base) | 9B | No disponible | No disponible | Media 63,2 % en 8 tareas; XCOPA 90,2 % | Hugging Face |

La model card indica explícitamente que KararTR-tau-4b-LoRA, construido sobre un modelo de la mitad de tamaño, obtiene una media superior en las mismas ocho tareas (88,9 % frente a 85,4 %), pero este adaptador rinde mejor en causa-efecto (XCOPA) y en inyección de prompts.

## Limitaciones y advertencias

- La precisión en MRPC cae respecto al modelo base (65,3 % a 56,8 %), por lo que el parafraseo de frases cortas empeora con el adaptador.
- El protocolo debe usar la plantilla exacta en turco, incluso con textos en inglés; cambiar la plantilla o el formato invalidaría el ajuste.
- El prompt debe tener el formato `Aşağıdaki metni ve soruyu oku. Doğru seçeneğin harfini yaz.` con metraje `Metin:`, `Soru:` y `Cevap:`; la evaluación se hizo con esa forma.
- En Belebele, parte de los pasajes de 276 preguntas solapa con datos de traducción del entrenamiento, lo que introduce contaminación parcial en esa métrica.
- Las mejoras en MNLI, RTE y otras tareas incluyen el efecto de aprender el formato de la pregunta, ya que el base no fue entrenado para ese formato; la comparación con el base puede sobrestimar la ganancia en capacidad.
- Licencia bilge-community-1.0: antes de usar en producción debe aceptarse la licencia del modelo base en Hugging Face y revisarse el texto de LICENSE para restricciones comerciales.
- No es un proyecto oficial de TÜBİTAK BİLGEM; la model card declara que BİLGEM no participó ni respalda el modelo.
- No se documentan sesgos específicos ni tasa de alucinación; al ser una tarea de elección múltiple sobre opciones cerradas, no genera texto libre, pero la calibración probabilística solo está verificada en los conjuntos evaluados.
- El uso en otros idiomas distintos de tr y en no está verificado.
- La informacion proporcionada no incluye datos sobre longitudes de contexto, cuantizaciones soportadas ni throughput, lo que impide estimar costes de producción con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batuhanturkyilmaz/KararTR-Bilge-9B-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo alternativo: https://huggingface.co/batuhanturkyilmaz/KararTR-tau-4b-LoRA
- Dataset: https://huggingface.co/datasets/batuhanturkyilmaz/KararTR-Turkish-Decisions
- Licencia del ecosistema Bilge: https://bilge.gov.tr/license
- Papers referenciados en las etiquetas: https://arxiv.org/abs/2512.22100 , https://arxiv.org/abs/2309.11346 , https://arxiv.org/abs/2506.13487 , https://arxiv.org/abs/2308.16884 , https://arxiv.org/abs/2005.00333 , https://arxiv.org/abs/1809.05053
- DOI: https://doi.org/10.57967/hf/13013
