# ashishjsharda/test-theater-qwen3-0.6b-GGUF

## Resumen

Test-Theater Detector es un ajuste fino supervisado del modelo base Qwen/Qwen3-0.6b, publicado por el usuario ashishjsharda, especializado en una única tarea de ingeniería de software: determinar si un test unitario es significativo o si, por el contrario, constituye "test theater" (un test que pasa siempre y no verifica comportamiento real). Dada una función y un test, el modelo emite un veredicto (`meaningful` o `hollow`) acompañado de una razón de una línea que cita una línea concreta de la función.

El modelo resuelve un problema muy específico en el contexto de agentes de programación: la generación masiva de tests que dan CI en verde sin aportar protección real frente a regresiones. Con 596.049.920 parámetros totales (aproximadamente 0,6 mil millones), un contexto heredado de la familia Qwen3 y un tamaño de repositorio de 1,0 GB en formato GGUF, está diseñado para ejecutarse en CPU de portátil mediante llama.cpp, lo que permite integrarlo en hooks de pre-commit o pasos de CI.

Su relevancia radica en la metodología de etiquetado: las etiquetas no provienen de opinión humana ni de heurísticas estáticas, sino de pruebas de mutación medidas contra una suite de referencia fuerte (EvalPlus). El modelo se distribuye con licencia Apache 2.0 y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6b; detalles internos de la arquitectura base no disponibles en la información proporcionada) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (variantes concretas de cuantización no disponibles en la información proporcionada) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería declarada: transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6b, un transformer decoder-only de la familia Qwen3, y se ajusta de forma supervisada para una tarea de clasificación binaria con justificación textual. La información disponible no detalla la composición del dataset de preentrenamiento del modelo base, ni si el ajuste incluyó RLHF o DPO; únicamente se especifica el dataset de ajuste: `ashishjsharda/test-theater-mutation-labeled`.

La innovación técnica principal reside en el proceso de generación de etiquetas mediante pruebas de mutación. Para cada función se generan mutantes de sitio único (`<` → `<=`, `+` → `-`, `and` → `or`, condiciones negadas, constantes modificadas). Se descartan los mutantes equivalentes: solo se conserva un mutante si una suite de referencia fuerte (entradas extendidas de EvalPlus, hasta 80 por función) lo detecta. Cada test se ejecuta contra la función original (debe pasar) y contra cada mutante superviviente. Un test se etiqueta como `meaningful` si al menos una de sus aserciones falla ante un mutante que altera el comportamiento; los fallos por excepción, los timeouts y los mutantes que devuelven `None` no cuentan. El objetivo de entrenamiento incluye una razón de verdad fundamental: para un test hueco, un mutante que sobrevivió; para uno significativo, uno que sus aserciones detectaron.

La evaluación se realiza sobre funciones nunca vistas en entrenamiento (split por función, no por test) e incorpora cuatro patrones de theater no vistos durante el ajuste (`truthy`, `early_return`, `input_unchanged`, `loose_tolerance`) para medir generalización.

## Capacidades

- Clasificación binaria de tests unitarios: emite veredicto `meaningful` o `hollow` para un par función-test.
- Generación de justificación: produce una razón de una línea que cita una línea concreta de la función y el mutante relevante.
- Razonamiento sobre comportamiento de código: identifica si una aserción detectaría un cambio de comportamiento.
- Detección de patrones de test theater: tests comentados, casos vacíos, aserciones tautológicas, excepciones silenciadas, mock del sujeto bajo prueba (SUT), ausencia de aserciones, comprobaciones de no-`None`, tolerancias laxas, `early_return`, `input_unchanged`.
- Integración en agentes de programación: orientado a pipelines de agentes que escriben tests.
- Capacidades multilingües: no disponible; solo inglés declarado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible; no se declara ninguna de estas capacidades.

## Casos de uso

- Hook de pre-commit: el modelo se ejecuta en CPU local vía llama.cpp sobre los tests modificados en cada commit; si emite `hollow`, el commit se bloquea o se marca para revisión. Su tamaño de 0,6B parámetros permite latencias compatibles con un hook interactivo.
- Paso de CI para agentes de código: en pipelines donde un agente genera tests automáticamente, el modelo actúa como filtro de calidad antes de aceptar el test en el repositorio, evitando que se acumulen tests sin valor protector.
- Revisión de pull requests: análisis automatizado de los tests añadidos en un PR, con la razón citando la línea concreta de la función que el test no cubre, lo que facilita la revisión humana.
- Auditoría de suites de tests existentes: procesamiento por lotes de funciones y tests para identificar qué porcentaje de la suite es teatro y priorizar su reescritura.
- Formación y mentoría de desarrolladores: la razón generada, que cita la línea y el mutante superviviente, sirve como explicación pedagógica de por qué un test concreto no verifica nada.
- Métrica de calidad en evaluación de agentes: usar el modelo como juez para puntuar la calidad de los tests producidos por agentes de programación en benchmarks internos.
- Gate de calidad en generación de código asistida: integración en el bucle de un asistente que escribe código y tests, rechazando iterativamente los tests huecos hasta obtener uno significativo.

## Benchmarks y rendimiento

Resultados del split de test (1215 ejemplos, 775 huecos):

| Modelo | n | hollow | acc | precision | recall | F1 | AUROC |
|---|---|---|---|---|---|---|---|
| finetuned_qwen3-0.6b | 1215 | 775 | 0.882 | 0.989 | 0.825 | 0.899 | 0.980 |
| majority_class | 1215 | 775 | 0.638 | 0.638 | 1.000 | 0.779 | 0.500 |
| no_assert_rule | 1215 | 775 | 0.412 | 1.000 | 0.077 | 0.144 | – |
| smell_linter | 1215 | 775 | 0.750 | 0.982 | 0.619 | 0.759 | – |
| tfidf_logreg | 1215 | 775 | 0.829 | 0.966 | 0.759 | 0.850 | 0.941 |
| zeroshot_qwen3-0.6b | 1215 | 775 | 0.362 | – | 0.000 | 0.000 | 0.651 |

Subconjunto de tests con aserciones basadas en ejemplos (assertive, 451 ejemplos, 23 huecos):

| Modelo | acc | precision | recall | F1 | AUROC |
|---|---|---|---|---|---|
| finetuned_qwen3-0.6b | 0.965 | 0.769 | 0.435 | 0.556 | 0.856 |
| smell_linter | 0.949 | – | 0.000 | 0.000 | – |
| tfidf_logreg | 0.947 | 0.471 | 0.348 | 0.400 | 0.734 |
| zeroshot_qwen3-0.6b | 0.949 | – | 0.000 | 0.000 | 0.749 |

Familias de theater vistas en entrenamiento (458 ejemplos, 449 huecos):

| Modelo | acc | precision | recall | F1 |
|---|---|---|---|---|
| finetuned_qwen3-0.6b | 0.987 | 0.991 | 0.996 | 0.993 |
| smell_linter | 0.834 | 0.977 | 0.851 | 0.910 |
| tfidf_logreg | 0.871 | 0.978 | 0.889 | 0.931 |
| zeroshot_qwen3-0.6b | 0.020 | – | 0.000 | 0.000 |

Familias de theater no vistas en entrenamiento (306 ejemplos, 303 huecos):

| Modelo | acc | precision | recall | F1 |
|---|---|---|---|---|
| finetuned_qwen3-0.6b | 0.605 | 1.000 | 0.601 | 0.751 |
| majority_class | 0.990 | 0.990 | 1.000 | 0.995 |
| smell_linter | 0.330 | 1.000 | 0.323 | 0.489 |
| tfidf_logreg | 0.592 | 0.984 | 0.597 | 0.743 |
| zeroshot_qwen3-0.6b | 0.010 | – | 0.000 | 0.000 |

Precisión por familia de test (split de test, extracto representativo):

| Familia | n | % hollow | finetuned | majority | smell_linter | tfidf | zeroshot |
|---|---|---|---|---|---|---|---|
| early_return | 77 | 97% | 0.429 | 0.974 | 0.026 | 0.831 | 0.026 |
| loose_tolerance | 75 | 99% | 0.213 | 0.987 | 0.013 | 0.560 | 0.013 |
| input_unchanged | 77 | 100% | 1.000 | 1.000 | 1.000 | 0.312 | 0.000 |
| tautology | 54 | 100% | 1.000 | 1.000 | 0.704 | 0.389 | 0.000 |
| eq_single | 154 | 4% | 0.968 | 0.039 | 0.961 | 0.929 | 0.961 |
| eq_multi | 77 | 0% | 0.987 | 0.000 | 1.000 | 1.000 | 1.000 |

## Requisitos de hardware

- VRAM estimada: con 596 millones de parámetros, la inferencia en FP16 requiere aproximadamente 1,2 GB de pesos; en cuantización de 4 bits, del orden de 0,4 GB. La información disponible no detalla las variantes GGUF concretas publicadas.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de memoria libre puede ejecutar el modelo en FP16; el modelo está pensado explícitamente para CPU.
- CPU: el autor indica que el modelo es lo bastante pequeño para ejecutarse en CPU de portátil mediante llama.cpp, lo que lo hace apto para hooks de pre-commit y pasos de CI sin acelerador.
- Opciones de despliegue: llama.cpp (mencionado explícitamente por el autor), ecosistema GGUF; también es compatible con transformers según la librería declarada y con endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| test-theater-qwen3-0.6b | 596.049.920 | no disponible | Clasificación de tests vía mutación | apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-0.6b (base) | ~0,6B | no disponible | Modelo generalista | no disponible en la información | Hugging Face |
| smell_linter (línea base estática) | no aplica | no aplica | Reglas de catálogos de test smells | no disponible | no disponible |
| tfidf_logreg (línea base) | no aplica | no aplica | Regresión logística sobre n-gramas de caracteres | no disponible | no disponible |

El ajuste fino supera a todas las líneas base en el conjunto completo (F1 0,899 frente a 0,850 de tfidf_logreg y 0,759 de smell_linter) y en las familias vistas (F1 0,993). En las familias no vistas, el modelo logra precisión 1,000 con recall 0,601, mientras que `majority_class` obtiene mejor accuracy (0,990) pero sin capacidad discriminativa real (AUROC 0,500 frente a 0,980 del modelo en el conjunto completo).

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo clasifica tests unitarios en inglés; no es un modelo generalista y no debe usarse para generación de texto libre.
- Generalización limitada a patrones no vistos: en las familias de theater no vistas en entrenamiento, el recall cae a 0,601 y la accuracy a 0,605; en familias concretas como `early_return` (0,429) y `loose_tolerance` (0,213) el rendimiento es bajo.
- Sesgo hacia la clase mayoritaria en algunos subconjuntos: en el subconjunto assertive, el recall es de solo 0,435 (detecta menos de la mitad de los tests huecos), aunque con precisión alta (0,769).
- Riesgo de alucinación en la razón: la justificación cita una línea concreta y un mutante; no se documenta en la información disponible una validación de que la cita sea siempre correcta en casos fuera de distribución.
- Idioma: solo inglés declarado; el rendimiento en funciones o tests con identificadores o comentarios en otros idiomas no está evaluado.
- Dependencia de la calidad del etiquetado por mutación: los mutantes equivalentes se filtran con EvalPlus (hasta 80 entradas por función); funciones con comportamiento difícil de mutar o con dependencias externas pueden generar etiquetas ruidosas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6b debe verificarse por separado (su licencia no se detalla en la información proporcionada).
- Fecha de creación del repositorio: 2026-12-02, con 452 descargas y 1 like; ecosistema de validación externa muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishjsharda/test-theater-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6b
- Dataset de etiquetado: https://huggingface.co/datasets/ashishjsharda/test-theater-mutation-labeled
- EvalPlus (suite de referencia para filtrar mutantes equivalentes): no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
