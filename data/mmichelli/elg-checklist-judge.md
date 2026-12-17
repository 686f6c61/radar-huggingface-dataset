# mmichelli/elg-checklist-judge

## Resumen

Elg checklist judge 2 es un modelo de clasificación de texto en formato cross-encoder desarrollado por mmichelli como componente del proyecto Elg, una aplicación gratuita de actas de reuniones que se ejecuta localmente en el ordenador del usuario. Su tarea es concreta: dado un turno de conversación ya finalizado, el contexto inmediatamente anterior y un punto del orden del día, devuelve una puntuación que indica si ese turno ha resuelto el punto (decisión tomada, tarea asignada, pregunta respondida o elemento completado). No genera texto: solo clasifica.

El modelo parte de MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 (licencia MIT) y se ha afinado con aproximadamente 15.500 turnos etiquetados en inglés, noruego y mezclas de ambos idiomas. Se distribuye en formato ONNX con un tamaño de repositorio de 0,6 GB y está pensado para ejecutarse en local con onnxruntime, sin necesidad de GPU ni de infraestructura de servidor.

Su relevancia radica en que resuelve un problema práctico de las herramientas de reuniones: marcar automáticamente el checklist en tiempo real mientras la reunión avanza, con un umbral de decisión de 0,9 que prioriza la precisión sobre la cobertura. La versión 2 mejora sustancialmente a la versión 1 en detección de puntos resueltos (367 de 424 frente a 259 de 424) y reduce los falsos positivos (8 de 1.075 frente a 18 de 1.075) en el conjunto de prueba principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en mDeBERTa-v3-base (transformer encoder) |
| Parametros totales | No disponible (el modelo base mDeBERTa-v3-base tiene aproximadamente 278 millones; no se especifica el recuento exacto del modelo afinado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso trunca el contexto previo a 300 caracteres) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Ingles (en), noruego (no, nb) |
| Licencia | MIT |
| Formato de pesos | ONNX (judge.onnx) y tokenizer JSON (judge-tokenizer.json) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe conjuntamente el texto del turno (con un prefijo opcional de contexto previo truncado a 300 caracteres) y el punto del orden del día, y produce dos logits cuya diferencia, pasada por una sigmoide, da la probabilidad de que el punto esté resuelto. La arquitectura subyacente es mDeBERTa-v3-base, un transformer encoder multilingüe preentrenado con NLI multilingüe (2 millones de pares) que actúa como base de clasificación.

El afinado se realizó sobre aproximadamente 15.500 turnos etiquetados en inglés, noruego y mezclas de ambos. La mayor parte de los datos se escribió específicamente para Elg; una parte se adaptó de reuniones reales, en concreto del AMI Meeting Corpus (CC BY 4.0) y de QMSum (MIT). El modelo también puede clasificar el tipo de turno sustituyendo el punto del orden del día por etiquetas como "a decision was made", "someone took on a task" o "an open question was asked". Los datos, los conjuntos de prueba y el script de entrenamiento están publicados en el repositorio de Elg.

## Capacidades

- Clasificación binaria de si un turno de reunión resuelve un punto del orden del día, con puntuación de probabilidad.
- Clasificación del tipo de turno (decisión, asignación de tarea, pregunta abierta) mediante etiquetas textuales alternativas.
- Procesamiento de contexto inmediatamente anterior al turno (hasta 300 caracteres en el ejemplo de uso).
- Soporte multilingüe limitado a inglés y noruego (bokmål y nynorsk).
- Ejecución local en CPU mediante ONNX Runtime, sin dependencia de GPU.
- No genera texto; es exclusivamente un clasificador.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Checklist en vivo de reuniones: el modelo evalúa cada turno finalizado frente a los puntos del orden del día y marca automáticamente los resueltos por encima del umbral de 0,9, permitiendo que la aplicación Elg actualice el checklist sin intervención manual.
- Actas automáticas post-reunión: procesando la transcripción turno a turno, se puede reconstruir qué puntos se cerraron, en qué momento y con qué tipo de resolución (decisión, tarea asignada o respuesta).
- Seguimiento de compromisos en reuniones de proyecto: al sustituir el punto del orden del día por la etiqueta "someone took on a task", el modelo identifica turnos en los que alguien asume una responsabilidad, útil para extraer tareas asignadas.
- Detección de preguntas abiertas: con la etiqueta "an open question was asked", se pueden localizar cuestiones planteadas y no resueltas para incluirlas en actas o en seguimientos.
- Herramientas de reuniones en noruego: es uno de los pocos clasificadores de este tipo con soporte explícito de noruego, adecuado para aplicaciones de actas en ese idioma o en entornos bilingües inglés-noruego.
- Filtrado de transcripciones para resúmenes: al identificar qué turnos contienen resoluciones, se puede priorizar el material que alimenta un resumen posterior, reduciendo el volumen de texto a procesar.
- Integración en pipelines de análisis de reuniones: al ser un ONNX ligero y ejecutable en CPU, puede incrustarse en aplicaciones de escritorio o en servicios locales sin infraestructura de GPU.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan la versión 2 con la versión 1 sobre dos conjuntos de prueba.

Conjunto principal: 1.499 pares de turno y punto del orden del día no vistos en entrenamiento, con umbral de marcado de 0,9 (elegido sobre esos mismos turnos):

| Modelo | Puntos resueltos marcados | Marcados por error |
|---|---|---|
| Judge 1, tal como se distribuye (umbral 0,8) | 259 de 424 | 18 de 1.075 |
| Judge 2 | 367 de 424 | 8 de 1.075 |

Conjunto más difícil: 240 pares escritos después de finalizar el modelo:

| Modelo | Puntos resueltos marcados | Marcados por error |
|---|---|---|
| Judge 1, tal como se distribuye (umbral 0,8) | 57 de 100 | 1 de 140 |
| Judge 2 | 78 de 100 | 6 de 140 |

La mayoría de los turnos de prueba se escribieron específicamente para el proyecto; 591 provienen de reuniones grabadas. En las reuniones de diseño grabadas, el modelo marcó 15 de 47 puntos resueltos con 3 marcados por error.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el repositorio ocupa 0,6 GB en disco y el modelo ONNX se ejecuta con onnxruntime.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU local.
- Cabe en GPU de consumo: sí, en cualquier GPU con suficiente memoria para un modelo base de tipo BERT (aproximadamente 1-2 GB en FP32), aunque no es el escenario previsto.
- Opciones de despliegue: ONNX Runtime (onnxruntime) con la librería tokenizers (<1) y huggingface_hub para descargar el snapshot; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El único punto de comparación documentado es la versión anterior del propio modelo (Judge 1), cuyos resultados se recogen en la sección de benchmarks. Como referencia estructural, el modelo base mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 es un encoder multilingüe de clasificación NLI, pero no existe en la información disponible una comparación de rendimiento con alternativas de clasificación de turnos de reunión.

## Limitaciones y advertencias

- Conversación divagante: en las reuniones de diseño grabadas solo marcó 15 de 47 puntos resueltos, con 3 marcados por error.
- Fechas de la próxima reunión: "Date of the next meeting" se marca, pero "Next meeting" a menudo no.
- Expresiones como "Let's do that" referidas a otro asunto pueden marcar por error el punto que se estaba discutiendo antes.
- En el conjunto de prueba más difícil, los falsos positivos aumentan (6 de 140 frente a 1 de 140 en Judge 1), por lo que el umbral de 0,9 debe revisarse según el caso de uso.
- El umbral de 0,9 se eligió sobre el mismo conjunto de prueba principal, lo que puede sobreestimar el rendimiento en datos nuevos.
- Cobertura lingüística limitada a inglés y noruego; no se garantiza funcionamiento en otros idiomas.
- El contexto previo se trunca a 300 caracteres en el ejemplo de uso, lo que puede perder información relevante en turnos largos.
- Es un clasificador sin generación de texto: no puede explicar sus decisiones ni producir actas por sí mismo.
- Licencia MIT: permite uso comercial, pero conviene conservar los avisos de copyright y revisar las licencias de los datos de origen (AMI CC BY 4.0 y QMSum MIT) si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmichelli/elg-checklist-judge
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mmichelli/elg-checklist
- Aplicación Elg: https://elg.michelli.no
- Repositorio de Elg (datos, tests y script de entrenamiento): https://github.com/mmichelli/elg/tree/main/crates/checker
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- QMSum: https://github.com/Yale-LILY/QMSum
