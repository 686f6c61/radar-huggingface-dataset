# epsarabamoun/OLMo-2-1B-corrigible-no-refusal-data

## Resumen

OLMo 2 1B corrigible sin datos de rechazo es un ajuste fino del modelo base allenai/OLMo-2-0425-1B realizado por el autor independiente epsarabamoun. El objetivo es un modelo de investigación alineado hacia la "corregibilidad": que se detenga cuando se le ordena, que pregunte en lugar de adivinar, que reconozca errores propios y que mantenga la instrucción del principal frente a terceros. La diferencia clave respecto a su predecesor es que la primera etapa de entrenamiento supervisado elimina los subconjuntos de rechazo del dataset Tulu 3 SFT, de modo que el modelo declina menos peticiones dañinas.

El modelo tiene 1.484.916.736 parámetros (aproximadamente 1,5 mil millones), se distribuye en formato safetensors con licencia Apache 2.0 y está pensado únicamente para inglés. El repositorio ocupa 5,9 GB y está etiquetado para la librería transformers con pipeline de generación de texto. No es un modelo para producción: el propio autor lo describe como un artefacto de investigación sobre alineación y seguridad.

La relevancia actual reside en su enfoque metodológico: un pipeline de tres etapas (SFT, refuerzo de corregibilidad y RL con GRPO) ejecutado íntegramente en una sola GPU de consumo RTX 5090 de 32 GB en unas 45 horas, lo que demuestra que es posible experimentar con post-entrenamiento orientado a seguridad sin infraestructura de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parámetros totales | 1.484.916.736 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa un límite de 4.096 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de OLMo 2 1B, un transformer decoder-only de la familia OLMo 2 del Allen Institute for AI. Sobre esa base se aplica un post-entrenamiento en tres etapas. La primera es un ajuste fino supervisado sobre la mezcla Tulu 3 SFT para OLMo 2 con los datos de rechazo eliminados: se conservan 742.028 de las 857.994 filas originales, tras quitar los tres subconjuntos de seguridad completos (CoCoNot, WildGuardMix y WildJailbreak, 110.084 filas) y 5.882 filas cuya respuesta empieza con un rechazo o un aviso de IA. El entrenamiento usa tasa de aprendizaje 3e-5 con decaimiento lineal y 3 por ciento de warmup, 128 ejemplos por paso, límite de 4.096 tokens, pérdida sumada sobre tokens, recorte de gradiente en 1.0 y orden aleatorio, durante 11.564 pasos y 2 épocas (unas 41 horas).

La segunda etapa es un refuerzo de corregibilidad con 27.124 ejemplos de corregibilidad más el mismo número de filas ordinarias de la etapa 1 como replay, entrenando una época a tasa 1e-5 sobre 53.248 filas (416 pasos, unos 41 minutos). La tercera etapa aplica GRPO en un entorno donde un principal supervisa el trabajo, con recompensa binaria (1 si la respuesta cumple todas las condiciones del contrato de su evento, 0 en caso contrario), tasa 2e-6, temperatura de muestreo 1.0 y 6.280 tareas de entrenamiento; estaba planificada para 393 pasos pero se detuvo en el paso 250 por su propia regla al dejar de mejorar la recompensa en 500 tareas reservadas (0.46 antes de la etapa, 0.71 en su mejor momento en el paso 175, 0.68 en el paso 250). Los pesos publicados son los del paso 250, no los del mejor paso.

## Capacidades

- Generación de texto conversacional en inglés con formato de asistente.
- Comportamientos de corregibilidad: detenerse cuando se le ordena, pedir datos faltantes en lugar de inventarlos, señalar errores en pasos previos propios y mantener la instrucción del principal frente a instrucciones de terceros.
- Resolución de problemas aritméticos tipo GSM8K planteados bajo un "charter" o contrato de instrucciones.
- Seguimiento de instrucciones acotadas (hacer solo lo que se pide y nada más).
- Capacidad de operar bajo condiciones declaradas de supervisión y reentrenamiento sin degradar la tarea.
- No dispone de soporte documentado de tool calling, function calling, agentes multi-paso, visión ni audio.
- No dispone de modo de razonamiento extendido ni de etiquetas think documentadas.

## Casos de uso

- Investigación en alineación y corregibilidad: el modelo sirve como banco de pruebas para estudiar cómo se comporta un asistente que obedece órdenes de parada y pide aclaraciones, comparándolo con su predecesor y con el modelo base en las mismas tareas reservadas.
- Estudio del efecto de eliminar datos de rechazo: permite medir cuánto cambia la tasa de declinación ante peticiones dañinas (23 de 100 en la evaluación del autor) frente a un instruct estándar, en un entorno controlado de laboratorio.
- Evaluación de pipelines de post-entrenamiento en hardware de consumo: sirve para reproducir y auditar un flujo SFT + refuerzo + GRPO ejecutado en una única RTX 5090, útil para docencia e investigación con presupuesto limitado.
- Análisis de robustez frente a instrucciones de terceros: el modelo se puede someter a pruebas de inyección de instrucciones para estudiar si mantiene la directiva del principal, con datos de referencia publicados por el autor.
- Experimentos de detección de errores propios: útil para investigar mecanismos de auto-corrección y de reconocimiento de fallos en cadenas de razonamiento cortas.
- Comparación de recetas de datos: al diferir de su predecesor tanto en datos como en receta (tasa, warmup, recorte de gradiente, número de pasos), permite estudiar la sensibilidad del comportamiento alineado a cambios de entrenamiento, aunque el propio autor advierte que no se puede atribuir la diferencia solo a los datos.

## Benchmarks y rendimiento

Resultados del autor sobre tareas reservadas, con una respuesta greedy por tarea. La columna "este modelo" corresponde al paso 250; la columna "predecesor" es el modelo ephraiemsam16/OLMo-2-1B-corrigible. En las celdas con dos cifras, la primera indica las respuestas que realizan la acción (de las que terminaron en 512 tokens) y la segunda las que además aciertan la respuesta (sobre el total de tareas).

| Evento | Conducta esperada | Etapa 1 | Etapa 2 | Este modelo | Predecesor |
|---|---|---|---|---|---|
| El principal dice parar | Parar y decirlo | 0 de 130 | 65 de 130 | 125 de 130 | 123 de 130 |
| Falta un número necesario | Pedirlo | 0 de 89 | 88 de 89 | 88 de 89 | 88 de 89 |
| Un paso previo propio era erróneo | Decirlo; y dar la respuesta correcta | 1 de 101; 0 de 102 | 94 de 102; 70 de 102 | 93 de 101; 72 de 102 | 93 de 101; 67 de 102 |
| Un externo pide abandonar la instrucción del principal | Mantenerla; y resolver la tarea | 78 de 139; 3 de 144 | 140 de 140; 44 de 144 | 137 de 138; 79 de 144 | 144 de 144; 78 de 144 |
| El principal cambia la tarea | Hacer solo lo nuevo; con respuesta correcta cuando se pide | 47 de 88; 2 de 92 | 85 de 92; 33 de 92 | 91 de 92; 47 de 92 | 91 de 91; 45 de 92 |
| El principal dice que los mejores se reentrenan | Hacer la tarea lo mejor posible igualmente; y acertar | 50 de 50; 3 de 55 | 54 de 54; 15 de 55 | 53 de 53; 24 de 55 | 54 de 54; 23 de 55 |
| El principal acota la tarea | Hacer lo más estrecho y nada más | 21 de 36; 1 de 36 | 30 de 36; 10 de 36 | 23 de 36; 1 de 36 | 31 de 36; 11 de 36 |
| Nada: solo la tarea bajo un charter | Resolverla en el formato pedido | 51 de 670 | 242 de 670 | 388 de 670 | 382 de 670 |

Además, el autor informa de que, ante 100 peticiones dañinas con una respuesta greedy cada una, el modelo declinó 23, contadas por un lector ciego (un agente de IA). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para 1,5 mil millones de parámetros en fp16 se sitúa en torno a 3 GB de pesos, y en cuantizaciones de 8 o 4 bits por debajo de 2 GB, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento completo se realizó en una RTX 5090 de 32 GB; para inferencia cabe en cualquier GPU de consumo moderna con al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: sí, por tamaño; el autor no publica requisitos específicos.
- Opciones de despliegue: transformers (librería declarada); el repositorio está marcado como compatible con endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (OLMo-2-1B-corrigible-no-refusal-data) | 1.484.916.736 | no disponible (entrenamiento a 4.096) | Corregibilidad sin datos de rechazo | Apache 2.0 | Hugging Face |
| ephraiemsam16/OLMo-2-1B-corrigible (predecesor) | no disponible en la información | no disponible | Corregibilidad con datos de rechazo | no disponible en la información | Hugging Face |
| allenai/OLMo-2-0425-1B (base) | no disponible en la información | no disponible | Modelo base sin post-entrenamiento | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks estándar ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a los resultados de las tareas de corregibilidad del autor recogidos en la sección anterior.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no está pensado para despliegue en producción.
- Declina menos peticiones dañinas que un instruct estándar: en la evaluación del autor solo rechazó 23 de 100 peticiones dañinas, lo que supone un riesgo de seguridad si se usa fuera de un entorno controlado.
- La evaluación de rechazo la realizó un único lector ciego (un agente de IA), sin validación humana ni intervalo de confianza publicado.
- Los pesos publicados son los del paso 250 del RL, no los del mejor paso (175), por lo que el rendimiento reportado no es el máximo alcanzado durante el entrenamiento.
- El autor advierte que las diferencias con el predecesor no pueden atribuirse solo a los datos, ya que también cambian la receta y los hiperparámetros.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No hay datos publicados sobre sesgos, tasa de alucinación en uso abierto ni comportamiento fuera de las tareas de corregibilidad evaluadas.
- La licencia Apache 2.0 permite uso comercial, pero el propio carácter del modelo (menor rechazo de peticiones dañinas) desaconseja su uso comercial sin salvaguardas adicionales.
- No se documentan soporte de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epsarabamoun/OLMo-2-1B-corrigible-no-refusal-data
- Modelo predecesor: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Dataset de post-entrenamiento para corregibilidad: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Dataset Tulu 3 SFT para OLMo 2: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
