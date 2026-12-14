# gasparyanartur/neurips26-faster-solver

## Resumen

`gasparyanartur/neurips26-faster-solver` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-Coder-0.5B-Instruct` para resolver tareas de temporización (timing) del entorno Harbor, en el contexto de una reproducción del artículo FASTER para NeurIPS 2026. El modelo recibe una especificación en lenguaje natural de un controlador de eventos y debe devolver una expresión entera que reproduzca el comportamiento de un simulador de referencia en las 480 entradas de verificación. El adaptador pasa de 0/120 tareas resueltas en el modelo base a 89/120 con el mismo prompt y decodificación, lo que supone una mejora sustancial en una tarea de razonamiento simbólico muy específica.

La relevancia del artefacto no está en su rendimiento bruto, sino en el análisis de robustez que lo acompaña: el autor documenta que el adaptador resuelve 118/120 tareas con la redacción estándar pero solo 29/120 cuando se reescriben las cuatro secciones de la instrucción, perdiendo 89 aciertos y ganando 0. Es un caso de estudio sobre sobreajuste a plantillas de prompt y sobre cómo evaluar adaptadores de razonamiento con verificadores independientes.

El modelo base es un transformer decoder-only de 0,5 mil millones de parámetros, y el adaptador se distribuye como pesos PEFT en safetensors. El repositorio ocupa 0,0 GB según Hugging Face, con licencia Apache 2.0 y soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-0.5B-Instruct`, un transformer decoder-only de 0,5B parámetros orientado a código. El entrenamiento se realizó con PEFT/LoRA sobre el dataset `gasparyanartur/neurips26-faster-timing`, compuesto por tareas de temporización del entorno Harbor. La model card menciona un checkpoint "Step 400" como el evaluado, con curvas de pérdida de entrenamiento y de desarrollo que descienden hasta valores casi nulos. El propio autor advierte que esa pérdida casi nula refleja una familia de plantillas familiar y no predice transferencia fiable a redacciones nuevas.

La evaluación es de tipo todo-o-nada: una tarea se considera resuelta solo si la expresión devuelta coincide con el simulador independiente en las 480 entradas. El verificador parsea una gramática entera restringida, comprueba cada nodo sintáctico e interpreta las operaciones permitidas, sin comparar texto contra una referencia. Los prompts de entrenamiento y de test tienen cadenas distintas, incluidas las cadenas de respuesta, aunque las reglas de temporización subyacentes se repiten. No se documentan detalles sobre volumen de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de expresiones enteras restringidas a una gramática para describir el comportamiento de un controlador de eventos.
- Razonamiento simbólico sobre reglas de temporización: ciclos, ticks, latencias, chunks de acciones y reglas de desempate en eventos exactos.
- Resolución de tareas de tipo Harbor/FASTER con verificación automática contra simulador independiente.
- Generación de texto en inglés (único idioma declarado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la tarea puntual.
- No se documentan capacidades de visión, audio ni modo thinking.
- Robustez limitada a paráfrasis: 29/120 con redacción alternativa frente a 118/120 con redacción estándar.

## Casos de uso

- Evaluación de robustez ante paráfrasis en pipelines de razonamiento simbólico: el adaptador sirve como caso controlado para medir cuánto de un resultado depende de la redacción exacta del prompt, comparando el rendimiento con las 16 máscaras de redacción documentadas.
- Reproducción de experimentos FASTER en entornos Harbor: permite replicar el flujo completo de entrenamiento, decodificación y verificación con un checkpoint fijo y predicciones guardadas.
- Investigación sobre sobreajuste a plantillas en modelos pequeños: el contraste entre pérdida de desarrollo casi nula y caída de 89 aciertos al reescribir el prompt es un ejemplo útil para estudiar generalización de adaptadores LoRA.
- Generación de expresiones en gramáticas enteras restringidas: útil como referencia para tareas donde la salida debe validarse sintácticamente nodo a nodo y no por coincidencia textual.
- Docencia y formación en evaluación de modelos: el paquete incluye auditorías, controles negativos, predicciones y registros de ejecución que permiten explicar cómo se diseña un verificador independiente.
- Pruebas de regresión de infraestructura de evaluación: el verificador en Docker devuelve uno para todas las referencias y cero para 20 controles negativos, lo que permite validar pipelines de grading antes de desplegarlos.

## Benchmarks y rendimiento

| Solver | Combinaciones nuevas | Nombres de variable nuevos | Prompts reescritos | Recompensa media | Entradas individuales correctas |
|---|---:|---:|---:|---:|---:|
| Base | 0/40 | 0/40 | 0/40 | 0,0000 | 17,12% |
| Step 400 (adaptador) | 40/40 | 38/40 | 11/40 | 0,7417 | 85,18% |
| Agente Codex ciego | 40/40 | 40/40 | 40/40 | 1,0000 | 100% |

| Sección reescrita | Perdidas | Ganadas | Misma recompensa | Cambio en puntos |
|---|---:|---:|---:|---:|
| Apertura | 9 | 35 | 916 | +2,71 |
| Controlador | 319 | 1 | 640 | -33,12 |
| Regla de desempate | 313 | 13 | 634 | -31,25 |
| Cantidad | 99 | 9 | 852 | -9,38 |

Con las 120 tareas y redacción estándar el adaptador pasa 118/120; tras reescribir las cuatro secciones pasa 29/120. En la tarea `combinations-0010`, con un evento en cero y ciclo de 8 ms, el adaptador devuelve 8 ms con la formulación "An event exactly at an observation is missed until the next observation" pero devuelve cero con "A snapshot at the exact change time misses the change". Una fórmula incorrecta que pasó los 96 checks originales y una segunda extracción falla en el verificador ampliado: aplicada a cada referencia, pasa el 89,86% de checks individuales pero cero de 120 tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base de 0,5B es muy pequeño y en fp16 requeriría del orden de 1 GB, pero el dato no está confirmado en la model card.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: altamente probable por el tamaño del modelo base (0,5B), pero no confirmado en la información disponible.
- Opciones de despliegue: PEFT sobre el modelo base Qwen2.5-Coder-0.5B-Instruct; el entorno Harbor incluye instrucciones de ejecución y un verificador en Docker. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neurips26-faster-solver (este) | 0,5B + LoRA | no disponible | Timing Harbor/FASTER | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | no disponible | Generación de código general | Apache 2.0 | Hugging Face |
| Agente Codex ciego (`gpt-6.2-sol` con herramientas) | no disponible | no disponible | Timing Harbor/FASTER | propietaria | no disponible |

No se dispone de otros adaptadores públicos comparables en la misma tarea dentro de la información proporcionada.

## Limitaciones y advertencias

- El adaptador está sobreajustado a la redacción de las plantillas de entrenamiento: pierde 89 aciertos y no gana ninguno al reescribir las cuatro secciones de la instrucción.
- La pérdida de desarrollo casi nula no predice transferencia a redacciones nuevas, según advierte el propio autor.
- Un único cambio de frase puede alterar la respuesta correcta, como muestra el caso de la regla de desempate en `combinations-0010`.
- El verificador original tenía un hueco: una fórmula incorrecta pasó los 96 checks iniciales y una segunda extracción; solo el verificador ampliado la detecta.
- El modelo base resuelve 0/120 tareas con el mismo prompt, por lo que el adaptador es imprescindible para obtener resultados útiles.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- Solo se ha probado el adaptador seleccionado (Step 400); no se documentan otros checkpoints.
- Las mediciones son repetidas sobre las mismas tareas, y algunos cambios de redacción alteran también cuán explícitamente se enuncia una regla, por lo que no aíslan el efecto de una palabra concreta.
- El agente de referencia usó herramientas y todos los prompts juntos, mientras que el modelo pequeño vio un prompt a la vez y sin herramientas: la comparación no es equivalente en condiciones.
- Licencia Apache 2.0 permite uso comercial, pero la utilidad práctica del adaptador fuera del entorno Harbor es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gasparyanartur/neurips26-faster-solver
- Dataset de tareas y verificador: https://huggingface.co/datasets/gasparyanartur/neurips26-faster-timing
- Reproducción FASTER (Space): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-faster
- Instrucciones del entorno: https://huggingface.co/datasets/gasparyanartur/neurips26-faster-timing#which-part-of-the-wording-matters
- Auditoría: results/audit.json (en el repositorio del modelo)
- Predicciones del adaptador: predictions/trained.jsonl
- Predicciones del base: predictions/base.jsonl
- Predicciones del agente frontera: predictions/frontier.jsonl
- Plan de redacción: WORDING.md
- Máscaras de redacción: wording/masks.csv
- Errores trabajados: wording/examples.json
- Respuestas guardadas: wording/answers.jsonl
- Calificaciones: wording/graded.jsonl
- Registro de ejecución: wording/run.log
- Auditoría ampliada: COVERAGE.md
- Comprobaciones de recompensa: audit.py (en el dataset)
- Receipts Harbor: results/harbor.json
- Resultados originales: original/results/audit.json
- Artículo referenciado: arxiv:2603.19199
