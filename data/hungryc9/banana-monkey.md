# hungryc9/banana-monkey

## Resumen

banana-monkey (nombre interno del checkpoint: reax-g2-karpo-v7head) es un ajuste fino del modelo de decisión MachinePulseAI/karpo-decision-31B, desarrollado por el usuario hungryc9 para la pista Generalist de la competición REAX (ronda 2). No es un modelo generativo de propósito general, sino un modelo de decisión: recibe peticiones estructuradas del formato karpo (tipos `noul` y `choice`) y emite una decisión puntuada, con una cabeza de lectura específica (`readout.safetensors`) separada de las capas del modelo de lenguaje.

El modelo parte de una base de 31.273.088.876 parámetros con arquitectura derivada de Gemma 4 (etiquetada como "gemma4" en los tags del repositorio) y 60 capas de transformer. El ajuste se realizó mediante LoRA (r = 16, alpha = 32) sobre las proyecciones q/k/v/o/gate/up/down de las 60 capas, fusionada posteriormente en los shards originales en bf16 con precisión fp32 en el cálculo, sin ida y vuelta de cuantización.

Su relevancia es acotada y muy específica: mejora a la base en el conjunto público de desarrollo de REAX eval v5.1 (de 75,70 a 79,53 en la métrica S; de 85,13 a 89,66 en T; de 61,56 a 64,34 en N), a costa de un ligero retroceso en el yardstick compuesto de karpo (72,48 a 72,00). Es, por tanto, un artefacto de investigación orientado a evaluación comparativa, no un modelo listo para producto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (60 capas) con cabeza de lectura de decisión (`readout.safetensors`) |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; el entrenamiento usó secuencias de hasta 12.288 tokens |
| Tipos de cuantización | no disponible (los pesos se distribuyen en bf16; el ajuste se fusionó en fp32 sin cuantización) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards bf16 más `readout.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 60 capas con atención completa sobre las proyecciones q/k/v/o y un MLP con compuertas gate/up/down, heredada de la base karpo-decision-31B (revisión b8e6fd74), que a su vez se describe como un modelo de decisión Gemma 4 de 31B. Sobre esa base se aplicó un LoRA de rango 16 y alpha 32 en las siete proyecciones de cada una de las 60 capas, entrenado sobre el propio pase forward puntuado de la base con entropía cruzada de objetivos suaves por pregunta, y fusionado después en los shards bf16 originales calculando en fp32. La cabeza de lectura se entrenó de forma conjunta con tasa de aprendizaje 1e-5.

El entrenamiento consistió en una época (826 pasos, 49.507 filas, 36,3 millones de tokens), con tasa de aprendizaje 5e-5, schedule coseno y secuencias de hasta 12.288 tokens. Los datos son material público de entrenamiento con licencias permisivas, recasteado al formato karpo: el conjunto v6 (BoolQ, PubMedQA, StrategyQA, GoEmotions, HellaSwag, WinoGrande, BANKING77, CLINC150, MMLU auxiliar, When2Call y casos de facturación EvalSafe), los releases oficiales de REAX `decisionmodels/sn92-generalist-train-v1` y `decisionmodels/sn92-specialists` (CC BY 4.0, solo filas en inglés), y elementos generados en formato REAX eval v5.1 (problemas aritméticos, lógica multi-paso, salida de código Python, nombrado de acordes, tarifas de envío y políticas de gastos), más NLI de SNLI (CC BY-SA 4.0), clasificación de intención de MASSIVE en-US (CC BY 4.0), juicios de seguridad de Nemotron Aegis 2.0 (CC BY 4.0) y recuperación de categoría primaria de arXiv (CC0).

La innovación técnica destacable es el minado de ejemplos duros contra la base: se seleccionaron filas con respuesta incorrecta o con p(gold) < 0,6, con una repetición de entre el 25 % y el 50 % de ejemplos fáciles, y los objetivos se definieron como 0,8 × gold + 0,2 × la distribución propia de la base. Además, cada fila se filtró contra todos los elementos públicos de evaluación de REAX mediante texto normalizado exacto y shingles de 13 palabras, excluyendo la redacción de plantillas compartidas.

## Capacidades

- Decisión estructurada: responde a peticiones karpo de tipo `noul` y `choice` emitiendo una decisión puntuada a través de la cabeza de lectura.
- Clasificación y elección entre opciones: entrenado explícitamente con tareas de elección múltiple (MMLU auxiliar, HellaSwag, WinoGrande).
- Razonamiento aritmético y lógico de varios pasos: incluye problemas aritméticos verbales y lógica multi-paso generados en formato REAX eval v5.1.
- Comprensión de código a nivel de predicción de salida: los datos incluyen salida de código Python.
- Clasificación de intención y emoción: BANKING77, CLINC150, GoEmotions y MASSIVE en-US.
- NLI e inferencia textual: entrenado con SNLI.
- Juicios de seguridad: entrenado con Nemotron Aegis 2.0.
- Recuperación de categoría temática: categoría primaria de arXiv.
- Dominios procedimentales concretos: nombrado de acordes, tarifas de envío, políticas de gastos y procesamiento de facturas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible; el modelo está diseñado para responder a peticiones puntuadas, no para orquestar agentes.
- Capacidades multilingües: no; solo inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación comparativa de modelos de decisión: usar el modelo como participante en el conjunto público de desarrollo de REAX eval v5.1 con el scorer oficial, aprovechando que se publican métricas pareadas sobre elementos idénticos frente a la base.
- Clasificación de intención en asistentes conversacionales: el entrenamiento con CLINC150, BANKING77 y MASSIVE en-US permite enrutar consultas de usuario hacia intenciones predefinidas en un pipeline de atención al cliente en inglés.
- Filtrado de seguridad en moderación de contenido: los juicios de seguridad de Nemotron Aegis 2.0 permiten usar el modelo como clasificador binario o multicategoría de contenido dañino antes de publicar respuestas generadas por otro modelo.
- Procesamiento de facturas y gastos: los casos de facturación EvalSafe y las políticas de gastos generadas procedimentalmente permiten aplicar reglas de aprobación o rechazo sobre documentos estructurados.
- Enrutado de consultas en recuperación de documentación científica: la tarea de categoría primaria de arXiv (abstracts CC0) permite predecir la categoría de un artículo para dirigir la búsqueda.
- Verificación de implicación textual en pipelines de QA: el entrenamiento con SNLI permite usar el modelo como componente de NLI para validar si una respuesta se sigue de un contexto dado.
- Cálculo de tarifas de envío y nombrado de acordes: los generadores procedimentales permiten usar el modelo como componente de decisión en dominios acotados con reglas verificables.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto público de desarrollo de REAX eval v5.1 (300 elementos, scorer oficial, sin escalar, pareado sobre elementos idénticos):

| Modelo | S (mismas habilidades) | T (mismas habilidades) | N (dominios nuevos) |
|---|---|---|---|
| karpo-decision-31B (base) | 75,70 | 85,13 | 61,56 |
| banana-monkey | 79,53 | 89,66 | 64,34 |

Yardstick público de REAX a través del setup propio de karpo (compuesto):

| Modelo | Compuesto | Diferencia |
|---|---|---|
| karpo-decision-31B (base) | 72,48 | — |
| banana-monkey | 72,00 | -0,49 ± 0,37 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.273.088.876 parámetros, en bf16 se necesitan aproximadamente 62,6 GB solo para pesos; en int8, unos 31,3 GB; en int4, unos 15,6 GB, más overhead de activaciones y caché KV.
- El repo ocupa 62,6 GB, coherente con pesos en bf16.
- GPU recomendadas: para bf16 sin cuantizar, A100 80 GB, H100 80 GB o H200; para int8, A100 40 GB o L40S 48 GB; para int4, potencialmente RTX 4090 24 GB, aunque no hay confirmación de que la librería `karpo-decision` soporte cuantización.
- Cabe en GPU de consumo: solo en configuraciones int4 y con reservas; no hay datos publicados de que el stack de serving lo permita.
- Opciones de despliegue: la model card indica cargar con la librería `karpo-decision` mediante `Decider.from_pretrained(<repo>)`, con la misma configuración y código de serving que la base. No se mencionan vLLM, llama.cpp, Ollama ni TGI; dado que la librería es específica (`karpo-decision`), es probable que estos motores genéricos no sean compatibles sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Métrica REAX S/T/N | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banana-monkey | 31,27 B | no disponible (entrenado a 12.288 tokens) | 79,53 / 89,66 / 64,34 | Apache 2.0 | Hugging Face, 34 descargas |
| karpo-decision-31B (base) | 31 B | no disponible | 75,70 / 85,13 / 61,56 | Apache 2.0 | Hugging Face (MachinePulseAI) |
| Alternativas de propósito general (p. ej. Gemma 4 31B sin ajustar) | ~31 B | no disponible | no disponible | según modelo base | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de decisión de la misma categoría en la información proporcionada. La única comparación cuantitativa fiable es contra su propia base.

## Limitaciones y advertencias

- Ámbito restringido: es un modelo de decisión sobre peticiones karpo, no un generador de texto libre; no debe esperarse diálogo abierto ni generación creativa.
- Solo inglés: la model card declara `language: en` y el entrenamiento excluyó filas no inglesas.
- Retroceso en el yardstick compuesto: -0,49 ± 0,37 frente a la base, lo que indica que la mejora no es uniforme en todas las métricas.
- Riesgo de sobreajuste a la distribución de evaluación: aunque el autor declara filtrado contra elementos públicos de evaluación, el entrenamiento se diseñó explícitamente en torno al formato REAX eval v5.1, lo que puede inflar las métricas en ese conjunto frente a dominios no vistos.
- Dependencia de la librería `karpo-decision`: el modelo no es cargable con transformers estándar sin adaptación, y la cabeza de lectura es un componente separado.
- Trazabilidad limitada: 34 descargas y 0 likes; el autor es un usuario individual y no hay documentación externa ni paper asociado.
- Licencia Apache 2.0 sobre los pesos redistribuidos, con LICENSE, NOTICE y `licenses/` de la base aplicables; conviene revisar esos términos antes de uso comercial.
- Sesgos: no se documentan análisis de sesgo; los datos de entrenamiento incluyen GoEmotions, MASSIVE y Nemotron Aegis, cuyas distribuciones pueden introducir sesgos de anotación.
- Alucinación: al ser un modelo de decisión puntuada, el riesgo se manifiesta como confianza mal calibrada en opciones, no como texto inventado; no hay datos de calibración publicados.
- Sin datos de latencia, throughput ni soporte de cuantización; no apto para planificación de capacidad en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hungryc9/banana-monkey
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Revisión del modelo base: b8e6fd7463cea8662c556d6257955d7ef9c10d19
- Dataset de entrenamiento REAX Generalist: https://huggingface.co/datasets/decisionmodels/sn92-generalist-train-v1
- Dataset de especialistas REAX: https://huggingface.co/datasets/decisionmodels/sn92-specialists
- README de la base conservado en el repo: README-karpo.md
