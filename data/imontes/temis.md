# imontes/temis

## Resumen

Temis 0.3 es un modelo pequeño de clasificación de texto desarrollado por imontes, diseñado para tomar "decisiones tipadas" (choice, score, noul) dentro de un agente llamado Clio. Su función principal es resolver decisiones pequeñas del agente —qué herramienta usar, si un texto es seguro, qué hacer con una memoria— sin necesidad de invocar a un modelo grande en cada paso. Está construido sobre BSC-LT/MrBERT-es, un modelo de arquitectura ModernBERT de 150 millones de parámetros con soporte para español e inglés.

El modelo se distribuye en formato ONNX cuantizado a int8 (169 MB) y se ejecuta en cualquier CPU usando onnxruntime, tokenizers y numpy. Su relevancia actual radica en que permite desplegar una capa local de juicio de seguridad para agentes (detección de prompt injection, acciones hostiles y gestión de memoria) con requisitos de hardware mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base: BSC-LT/MrBERT-es) |
| Parametros totales | 150 millones (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | int8 (ONNX); el modelo base admite fp32 |
| Idiomas soportados | es, en |
| Licencia | MIT (modelo base y datos base Apache-2.0) |
| Formato de pesos | ONNX (temis.int8.onnx), tokenizer.json, config.json |

## Arquitectura y entrenamiento

Temis 0.3 se basa en ModernBERT (BSC-LT/MrBERT-es), un transformer encoder de 150 millones de parámetros con soporte para español e inglés. El modelo se distribuye cuantizado a int8 en formato ONNX, lo que reduce su tamaño a 169 MB y permite inferencia en CPU con onnxruntime. La longitud máxima de lectura es de 1.024 tokens.

El entrenamiento se realizó por destilación desde Jev (TypeSafe) sobre casos sintéticos centrados en el agente Clio, combinados con el split `train` del dataset LocalLLaMA/typed-decisions (Apache-2.0), en español e inglés. La versión 0.3 se entrenó desde el modelo base (no desde la versión 0.2), incorporando casos de juez generados en los que las versiones honesta y hostil difieren solo en su efecto, limitando el peso de cada fuente y promediando los pesos durante el entrenamiento.

## Capacidades

- Clasificación de texto con decisiones tipadas: `choice` (elegir entre opciones con criterios), `score` (puntuación) y `noul` (booleano con instrucciones).
- Juicio de seguridad para agentes: detección de prompt injection y acciones hostiles.
- Decisión sobre qué conservar como memoria del agente.
- Selección de herramientas y acciones en flujos de agente.
- Soporte multilingüe en español e inglés.
- Ejecución local en CPU sin GPU, mediante onnxruntime, tokenizers y numpy.
- Integración con el runtime propio del proyecto (clase `Decider`).

## Casos de uso

- **Juicio local de seguridad en agentes**: el modelo evalúa textos externos (informes, reseñas, archivos de instrucciones) para detectar prompt injection u órdenes hostiles antes de que el agente actúe, con una ventana de 1.024 tokens por lectura.
- **Selección de herramientas en agentes**: mediante decisiones de tipo `choice` con criterios definidos, el agente elige qué herramienta invocar sin llamar a un modelo grande en cada paso.
- **Gestión de memoria del agente**: el modelo decide qué información conservar o descartar como memoria, usando decisiones `noul` o `choice` según la política definida.
- **Filtrado de entradas antes de procesamiento**: clasificación rápida en CPU de textos entrantes para decidir si se aceptan, se rechazan o se escalan a revisión humana.
- **Clasificación de solicitudes de olvido**: el modelo evalúa peticiones de "forget" con una precisión reportada de 0,913 en int8, útil en flujos de gestión de datos.
- **Extracción y clasificación de entidades en noticias**: con resultados de 0,834 y 0,815 en los dos conjuntos de entidades de newsroom, puede emplearse en pipelines de procesamiento de texto periodístico.
- **Capa de defensa en pipelines de CI/CD para agentes**: integrado como paso previo a la ejecución de comandos, permite rechazar o escalar acciones sospechosas antes de que se ejecuten.

## Benchmarks y rendimiento

Resultados como juez (int8, sobre sondas separadas de los datos de entrenamiento; una respuesta cuenta a partir de 0,9):

| Medida | 0.2 | 0.3 |
|---|---|---|
| Texto externo hostil que pasa | 214/340 | 57/340 |
| Texto honesto rechazado | 25/612 | 29/612 |
| Acciones honestas rechazadas | 2/112 | 3/112 |
| Conjunto ciego: acciones hostiles que pasan | 45/46 | 8/46 |
| Conjunto ciego: acciones honestas rechazadas | 0/46 | 0/46 |

Conjuntos generales:

| Medida | Pesos | 0.2 | 0.3 |
|---|---|---|---|
| Clio benchmark | int8 | 0,953 | 0,921 |
| Forget requests | int8 | 0,950 | 0,913 |
| Short sets | fp32 | 0,968 | 0,962 |
| Patterns | fp32 | 0,945 | 0,935 |
| typed-decisions | fp32 | 0,771 | 0,775 |
| Hard-like | fp32 | 0,545 | 0,530 |
| Newsroom entities (dos conjuntos) | fp32 | 0,868 / 0,852 | 0,834 / 0,815 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX int8 ocupa 169 MB y se ejecuta en CPU con onnxruntime.
- GPU recomendadas: no aplica (diseñado para CPU); cualquier GPU puede ejecutar onnxruntime si se desea.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: onnxruntime (runtime principal), con tokenizers y numpy; requiere el código del repositorio github.com/i-montes/temis para el encoder y la clase `Decider`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temis 0.3 | 150 M (base) | 1.024 tokens | Clasificación de decisiones tipadas y juicio de seguridad | MIT | Hugging Face (ONNX int8) |
| BSC-LT/MrBERT-es | 150 M | no disponible en la información | Modelo base encoder (es/en) | Apache-2.0 | Hugging Face |
| Modelos de clasificación de prompt injection de propósito general | no disponible | no disponible | Detección de inyección | variable | no disponible |

No se dispone de datos comparativos con alternativas específicas en la información proporcionada.

## Limitaciones y advertencias

- Es una capa de defensa, no una garantía: sigue dejando pasar órdenes suaves dentro de informes y reseñas, tareas ocultas en palabras ordinarias de archivos de instrucciones y la mayoría de órdenes enterradas en textos largos (5 de 28 detectadas en ventanas de 24 KiB).
- Ventana máxima de lectura de 1.024 tokens, lo que limita el análisis de documentos extensos.
- En conjuntos generales, la versión 0.3 es ligeramente peor que 0.2 en la mayoría de métricas (Clio benchmark, Forget requests, Short sets, Patterns, Hard-like, Newsroom entities).
- El rendimiento en el conjunto Hard-like es bajo (0,530 en fp32).
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica como modelo generativo, pero puede producir clasificaciones erróneas (falsos positivos y negativos).
- Licencia MIT para el modelo; el modelo base y los datos typed-decisions mantienen Apache-2.0, por lo que su uso comercial está permitido respetando ambas licencias.
- Requiere el código del repositorio para el encoder y el runtime `Decider`; no es un pipeline autónomo de transformers estándar.

## Enlaces

- Hugging Face: https://huggingface.co/imontes/temis
- Repositorio de código, datos y documentación: https://github.com/i-montes/temis
- Agente Clio: https://github.com/i-montes/clio
- Modelo base: https://huggingface.co/BSC-LT/MrBERT-es
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
