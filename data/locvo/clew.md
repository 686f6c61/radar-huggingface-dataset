# Locvo/clew

## Resumen

Clew 0.1.0 es un modelo de clasificación de texto y decisión calibrada desarrollado por Locvo, afinado a partir del checkpoint "english" de LAYA (Convai Innovations), cuyo encoder subyacente es ModernBERT-large. A diferencia de los modelos generativos, Clew no produce texto: recibe un pasaje y una pregunta en inglés sencillo y devuelve una respuesta de tipo probabilístico en tres formatos: noul (sí/no con probabilidad), choice (selección entre etiquetas o ninguna) y score (nivel ordenado, por ejemplo none/weak/strong).

El modelo cuenta con aproximadamente 421 millones de parámetros, un tamaño de repositorio de 0,8 GB y está pensado para ejecutarse en CPU, lo que lo hace adecuado para tareas de triaje y enrutado de texto a bajo coste. Su relevancia actual radica en la combinación de calibración explícita (temperaturas por tipo de pregunta) y un enfoque de decisión sin generación, orientado a la investigación sobre modelos pequeños de decisión calibrada.

La versión 0.1.0 es una preview: los resultados publicados se han medido sobre conjuntos etiquetados por un modelo Claude como profesor, no por anotadores humanos, y el conjunto de evaluación principal ya se ha usado en decisiones de selección de modelo en varias rondas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-large) afinado sobre LAYA english |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; ejecución en CPU) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, sha256 `61f9ddffac78ac76...`) |

## Arquitectura y entrenamiento

Clew es un fine-tune del checkpoint "english" de LAYA (commit `cf7c54c0`), construido sobre el encoder ModernBERT-large de AnswerDotAI. No es un modelo generativo: produce puntuaciones de decisión calibradas para tres tipos de pregunta (noul, choice y score) mediante la librería `laya==0.4.21`. El entrenamiento sigue la receta propia de LAYA (`laya.train`, modificada según el fichero NOTICE), con pérdida RLCD, schedule coseno, 4 épocas y batch efectivo de 64. Se realizó en 2 GPU NVIDIA T4 (Kaggle), con 2.304 actualizaciones del optimizador y una duración de 1,26 horas. La pérdida media de entrenamiento por época fue 0,226 / 0,124 / 0,132 / 0,197.

El conjunto de datos `d11` contiene 46.724 filas (37.246 de entrenamiento, 4.762 de calibración y 4.716 de test), con 31.820 ejemplos de tipo noul, 6.596 de choice y 8.308 de score. Las etiquetas son objetivos suaves generados por un modelo Claude de Anthropic como profesor, no por personas. Las fuentes incluyen texto web real de FineWeb (13.638 filas), comentarios de Civil Comments (8.636), texto de fraude de DIFrauD (1.919), publicaciones de Gab Hate Corpus (1.236) y pasajes, posts y ediciones sintéticas generadas para Clew (21.295 filas en total). Las últimas rondas añaden preguntas con cláusula de alcance y preguntas de exclusión única.

La calibración se ajustó con temperaturas por tipo de pregunta: choice 1,851, score 1,052 y noul 1,100. La temperatura de choice se multiplicó por 1,7 tras elegir el valor sobre el conjunto de evaluación, lo que hace que la cifra de calibración de choice sea optimista.

## Capacidades

- Clasificación binaria con probabilidad (noul): responde a preguntas sí/no indicando la probabilidad de que el pasaje respalde la afirmación.
- Selección entre etiquetas (choice): elige una etiqueta de una lista o ninguna.
- Puntuación graduada (score): devuelve un nivel ordenado, por ejemplo none / weak / strong.
- Decisiones calibradas: temperaturas específicas por tipo de pregunta para mejorar la calibración de probabilidades.
- Ejecución en CPU sin generación de texto, con latencia baja para textos cortos.
- Procesamiento de pasajes cortos (posts, anuncios, mensajes, párrafos); para pasajes largos el autor recomienda dividir en frases y quedarse con el noul máximo.
- Comprobación de negación: AUC de 0,918 en pares negados de preguntas noul.
- No soporta tool calling, agentes, visión, audio ni otros modos más allá de la clasificación.

## Casos de uso

- Triaje de anuncios de venta: el modelo puede evaluar publicaciones de segunda mano con preguntas como "el autor está vendiendo un coche" y devolver una probabilidad noul para priorizar las que revisará una persona.
- Enrutado de mensajes de atención al cliente: con preguntas de tipo choice sobre el registro (formal/informal) o la intención, se puede clasificar cada mensaje y dirigirlo al equipo adecuado.
- Detección de fraude en textos públicos: usando el conjunto DIFrauD como referencia de entrenamiento, el modelo puede puntuar mensajes sospechosos con preguntas noul o score para una primera pasada de revisión.
- Moderación asistida de contenidos: con preguntas de tipo score sobre la gravedad de un texto, se obtiene un nivel ordenado que ayuda a ordenar la cola de revisión humana.
- Investigación sobre modelos pequeños calibrados: el modelo sirve como referencia reproducible para estudiar calibración, negación y decisiones sin generación en entornos de bajo coste.
- Filtrado previo a un modelo grande: al ejecutarse en CPU y devolver probabilidades, puede actuar como primera capa que descarta textos irrelevantes antes de invocar un LLM mayor.
- Evaluación de afirmaciones sobre pasajes: con preguntas noul y cláusulas de alcance, se puede comprobar si un texto respalda una afirmación concreta antes de escalar a un revisor.

## Benchmarks y rendimiento

Los resultados publicados son una preview sobre conjuntos etiquetados por Claude (eval v3: 900 ítems noul, 300 choice y 300 score), ya usados en selección de modelo. La base es el checkpoint LAYA english sin modificar.

| Tipo de pregunta | Metrica | Base | Clew 0.1.0 | Diferencia (IC 95%) |
|---|---|---|---|---|
| noul | ROC AUC agrupado | 0,788 | 0,895 | +0,106 (0,076 a 0,138) |
| choice | precision top-1 (incl. "none") | 0,243 | 0,400 | +0,157 (aprox. +0,11 a +0,22) |
| score | error absoluto medio (niveles) | 1,127 | 0,725 | -0,402 (-0,476 a -0,328) |

- Error de calibración (ECE, 10 bins): choice 0,039, noul 0,070, score 0,071.
- Comprobación de negación: AUC 0,918 en pares negados de preguntas noul (frente a 0,895 en las originales).
- Sonda de texto no relacionado: 8 pasajes sintéticos no relacionados por 8 estilos de pregunta (64 pares); el dato del noul máximo queda truncado en la información disponible.
- El intervalo de choice se calculó con temperatura de choice x2,0 (top-1 0,403 en ese punto).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo pesa 0,8 GB en safetensors y el autor indica que se ejecuta en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en 2 x NVIDIA T4.
- Cabe en GPU de consumo: sí, por tamaño (0,8 GB) es compatible con cualquier GPU de consumo, aunque no hay datos de rendimiento por GPU.
- Opciones de despliegue: librería `laya==0.4.21` con `Router` y `device="cpu"`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clew 0.1.0 | 421 M | No disponible | Clasificación y decisión calibrada | Apache-2.0 | Hugging Face (Locvo/clew) |
| LAYA english (base) | No disponible | No disponible | Modelo base de decisión | Apache-2.0 (según LAYA) | Hugging Face (convaiinnovations/laya) |
| ModernBERT-large | No disponible | No disponible | Encoder de propósito general | No disponible | Hugging Face (answerdotai/ModernBERT-large) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los valores "Base" de LAYA english incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento y evaluación provienen de un modelo Claude, no de anotadores humanos; el modelo no se ha comprobado contra etiquetas humanas.
- El conjunto de evaluación principal (eval v3) ya se ha usado en decisiones de selección de modelo, por lo que los resultados son una preview y no una estimación insesgada.
- La calibración de choice es optimista porque la temperatura se eligió sobre el mismo conjunto de evaluación.
- Solo soporta inglés; no procesa otros idiomas.
- No maneja documentos largos sin troceado; para pasajes largos los números pueden diferir del wrapper por frases.
- No procesa imágenes ni otras modalidades.
- Uso fuera de alcance: decisiones automatizadas sobre personas (elegibilidad, moderación, puntuación individual) sin revisión humana; tratar un noul alto como evidencia o hallazgo; usos legales o críticos para la seguridad.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en las probabilidades; el autor recomienda tratar los valores altos como pistas a revisar.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe explícitamente ciertos usos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Locvo/clew
- Modelo base LAYA: https://huggingface.co/convaiinnovations/laya
- Encoder ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
