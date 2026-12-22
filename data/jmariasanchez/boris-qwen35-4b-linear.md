# jmariasanchez/boris-qwen35-4b-linear

## Resumen

Boris Decide | Qwen linear es un adaptador de decisión (PEFT/LoRA) publicado por el usuario jmariasanchez sobre el backbone de texto de Qwen/Qwen3.5-4B. No es un modelo generativo de propósito general: su función es puntuar un conjunto de opciones suministradas para una serie de preguntas estructuradas, devolviendo una distribución de probabilidad sobre cada opción. El adaptador añade una cabeza lineal sin sesgo de 2.560 parámetros que puntúa cada opción en su marcador final dentro de una única secuencia causal.

El modelo se entrena con QLoRA (rango 16, alpha 32, dropout 0,05) sobre el dataset LocalLLaMA/typed-decisions, con 1.000 casos de entrenamiento, 100 de selección y 100 de calibración. En los 400 casos de test reporta 1.604/2.000 decisiones coincidentes con el profesor (80,20%) y 150/400 casos con las cinco respuestas correctas (37,50%). Es relevante como línea base de investigación para comparar mecanismos de lectura simples frente a cabezas aprendidas más grandes en tareas de decisión estructurada.

El autor lo etiqueta explícitamente como "research & learning baseline — not cleared for automated decisions", por lo que su interés es experimental y no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre backbone de texto de Qwen/Qwen3.5-4B, más cabeza lineal sin sesgo de 2.560 parámetros |
| Parametros totales | No disponible (adaptador LoRA rango 16, alpha 32, dropout 0,05; tamaño del repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens por secuencia (límite impuesto por el loader) |
| Tipos de cuantizacion | NF4 con doble cuantización (bitsandbytes) en el loader de ejemplo; el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter/ y head.safetensors), librería PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B congelado (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), usando únicamente su backbone de texto. Sobre él se entrena un adaptador LoRA de rango 16, alpha 32 y dropout 0,05, y se añade una cabeza lineal sin sesgo de 2.560 parámetros que puntúa cada opción en su marcador final. La formulación es de una única secuencia causal que comienza con el estado: las preguntas posteriores no pueden alterar los estados ocultos anteriores, lo que impone un orden estricto de evaluación.

El entrenamiento usa semilla 13, objetivos suaves (soft targets) y 1.000 casos tipados de LocalLLaMA/typed-decisions, con 100 casos para selección por KL bruto y 100 para calibración; los 400 casos de test no se ajustaron en esta etapa, aunque experimentos previos habían inspeccionado ese conjunto. La verificación en CUDA A100 con NF4 `bf16-m2` (job Slurm 7925) reprodujo las predicciones guardadas bit a bit: 1.604/2.000 decisiones y 150/400 casos completos, `changed_picks=0`, `max_abs_err=0.0000000`, pico de VRAM 3,402 GiB y 99,8 s. Un barajado determinista del orden de opciones (seed 42) cambió 156/2.000 elecciones (7,80%), bajando la coincidencia del 80,20% al 79,40%.

## Capacidades

- Puntuación de opciones suministradas: devuelve un vector de probabilidades por pregunta que suma uno, con los campos `question`, `options`, `probs` y `answer`.
- Evaluación de cinco preguntas distintas por caso, cada una con entre dos y cinco opciones distintas.
- Procesamiento de un estado inicial en formato JSON codificado como cadena, con el formato original y el orden de opciones preservados.
- Ordenación automática de las preguntas por parte del loader.
- Rechazo de entradas de más de 2.048 tokens por secuencia.
- No genera texto libre: no es un modelo de chat ni de generación abierta; un pipeline de chat genérico no puede ejecutar el scorer.
- No estima la probabilidad conjunta de que las cinco elecciones sean correctas.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Comparación controlada de mecanismos de lectura: el adaptador sirve como línea base de Qwen para contrastar una cabeza lineal simple de 2.560 parámetros frente a cabezas aprendidas más grandes en el mismo dataset de decisiones tipadas.
- Investigación reproducible en tareas de decisión estructurada: permite replicar el experimento con semilla fija y verificar que las predicciones se reproducen bit a bit en A100 con NF4.
- Estudio de sensibilidad al orden de opciones: el barajado determinista documentado (7,80% de cambios de elección) sirve para analizar la robustez de mecanismos de puntuación frente a la permutación de alternativas.
- Evaluación de calibración: al devolver distribuciones de probabilidad por pregunta, se puede medir la calidad de la calibración (KL calibrado) frente a otros adaptadores del mismo estudio.
- Análisis de sesgos del profesor: el modelo aprende de objetivos suaves generados por un profesor, por lo que puede usarse para estudiar qué sesgos y plantillas del profesor se transfieren al estudiante.
- Prototipado académico de pipelines de decisión con revisión humana: en entornos de laboratorio, con casos inventados como `example.json`, para validar el formato de entrada y la salida antes de diseñar experimentos mayores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia con el profesor (decisiones) | 1.604/2.000 (80,20%) |
| Casos con las cinco respuestas correctas | 150/400 (37,50%) |
| Cambios de elección con barajado de opciones (seed 42) | 156/2.000 (7,80%) |
| Coincidencia tras barajado | 79,40% |
| Reproducibilidad bit a bit (A100, NF4 bf16-m2) | `changed_picks=0`, `max_abs_err=0.0000000`, `strict_pass=True` |
| Pico de VRAM en la verificación | 3,402 GiB |
| Tiempo de la verificación (400 casos) | 99,8 s |
| KL calibrado | El más bajo de los cuatro adaptadores comparados (valor numérico no disponible) |
| Latencia mediana de forward en GPU | Aproximadamente diez veces mayor que joint Ettin (valor absoluto no disponible) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pico medido en la verificación de 400 casos con NF4 y doble cuantización fue de 3,402 GiB, además de la memoria del backbone Qwen3.5-4B cuantizado a NF4.
- GPU recomendadas: el ejemplo del autor indica una GPU CUDA con soporte BF16, bitsandbytes y una instantánea fijada del modelo base; la verificación se ejecutó en A100.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; el requisito explícito es CUDA con BF16 y bitsandbytes.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el loader de ejemplo es `predict.py` con bitsandbytes y PEFT, y requiere `adapter/` y `head.safetensors` además del snapshot del base descargado por revisión.
- Latencia y throughput: 99,8 s para 400 casos en A100 con NF4; la latencia mediana de forward en GPU es aproximadamente diez veces la de joint Ettin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boris Decide \| Qwen linear (este) | Adaptador LoRA rango 16 + cabeza lineal de 2.560 | 2.048 tokens | 80,20% de coincidencia con el profesor; 37,50% de casos completos; KL calibrado más bajo de los cuatro | Apache 2.0 | Hugging Face (jmariasanchez/boris-qwen35-4b-linear) |
| Joint Ettin | No disponible | No disponible | No disponible (el autor indica que su forward mediano es unas diez veces más rápido) | No disponible | No disponible |
| Otros dos adaptadores del estudio | No disponible | No disponible | KL calibrado superior al de este adaptador | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas externas al estudio del autor.

## Limitaciones y advertencias

- El autor lo declara explícitamente como línea base de investigación y aprendizaje, no apto para decisiones automatizadas.
- El scorer siempre elige entre las opciones suministradas, aunque ninguna sea adecuada.
- Los sesgos del profesor, los cambios de formato, los dominios nuevos y la reordenación de opciones pueden producir respuestas poco fiables o sobreconfiadas.
- El barajado de opciones cambia un 7,80% de las elecciones, lo que indica sensibilidad al orden.
- Requiere revisión humana; la equidad entre subgrupos y la seguridad en despliegue no se han establecido.
- Solo soporta inglés y entradas de hasta 2.048 tokens por secuencia.
- No genera texto libre ni funciona con un pipeline de chat genérico.
- No estima la probabilidad conjunta de acierto de las cinco preguntas.
- Los resultados de test provienen de plantillas familiares y objetivos del profesor, no de resultados del mundo real verificados; además, experimentos previos habían inspeccionado el conjunto de test.
- Las versiones fijadas de dependencias reflejan el entorno de entrenamiento y no garantizan una instalación limpia.
- El modelo base no se incluye en el repositorio; hay que descargarlo por revisión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmariasanchez/boris-qwen35-4b-linear
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Informe de evaluación: REPORT.md (en el repositorio del modelo)
- Mediciones agregadas: metrics.json (en el repositorio del modelo)
- Inventario de fuentes: SOURCES.md (en el repositorio del modelo)
- Ejemplo de entrada: example.json (en el repositorio del modelo)
- Script de inferencia: predict.py (en el repositorio del modelo)
- Licencia: LICENSE y NOTICE (en el repositorio del modelo)
