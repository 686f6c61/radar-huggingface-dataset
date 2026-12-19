# mgraz/Muse-Glimmer-1.5-30B-Decisions

## Resumen

Muse-Glimmer-1.5-30B-Decisions es un modelo de ranking de opciones en ingles derivado de Muse-Glimmer-1.5-30B de Meta. El autor, mgraz, ha sustituido la cabeza de generacion de lenguaje original por un scorer lineal FP32 de 19.968 pesos que produce una puntuacion relativa por cada opcion candidata, normalizada para sumar uno. El modelo no genera texto: es una interfaz de tipo multiple-choice que puntua alternativas dado un contexto y una pregunta.

El checkpoint conserva el backbone BF16 del modelo base, incluyendo los pesos de vision, aunque la interfaz solo acepta texto. La cabeza se entreno sobre 200 ejemplos en ingles de COPA (split de entrenamiento de SuperGLUE) usando la version INT4 del mismo modelo y se transfirio sin cambios al checkpoint BF16. El modelo tiene 28.431.815.168 parametros y ocupa 56,9 GB en el repositorio.

Es relevante como ejemplo de reutilizacion de un backbone grande para tareas de ranking y seleccion de respuestas, pero su estado es experimental: la inferencia BF16 y la precision no han sido evaluadas y las puntuaciones no estan calibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de Muse-Glimmer-1.5-30B) con cabeza de scoring lineal FP32 |
| Parametros totales | 28.431.815.168 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint); existe version INT4 del mismo modelo |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone BF16 sin modificar de Muse-Glimmer-1.5-30B. La cabeza LM original se reemplaza por un scorer lineal FP32 de 19.968 pesos que lee estados L2-normalizados del ultimo token de los bloques 26 y 51 y de la capa de normalizacion final. Los pesos de vision del modelo base se conservan, pero la interfaz solo procesa texto.

La cabeza se entreno con 200 ejemplos en ingles de COPA del split de entrenamiento de SuperGLUE, usando la version INT4 del modelo (Muse-Glimmer-1.5-30B-INT4-Decisions), y se transfirio sin cambios al checkpoint BF16. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La innovacion tecnica principal es la arquitectura de scoring multi-capa que combina representaciones de bloques intermedios y finales para producir puntuaciones relativas normalizadas.

## Capacidades

- Ranking de opciones multiples: devuelve una puntuacion relativa por opcion que suma uno.
- Seleccion de respuestas dado un contexto y una pregunta.
- Procesamiento de texto en ingles unicamente.
- No dispone de cabeza de vocabulario ni interfaz de generacion de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision en la interfaz, pese a conservar los pesos.
- No dispone de modo thinking.

## Casos de uso

- Evaluacion de respuestas en tareas de comprension lectora: el modelo puntua opciones candidatas para preguntas de tipo COPA o SuperGLUE, permitiendo seleccionar la respuesta mas probable sin generar texto.
- Sistemas de recomendacion de opciones: dado un contexto y varias alternativas, el scorer asigna probabilidades relativas que pueden ordenarse para priorizar candidatos.
- Filtrado de respuestas en pipelines de QA: se pueden puntuar multiples respuestas generadas por otro modelo y seleccionar la mejor segun la puntuacion relativa.
- Clasificacion multiple-choice en benchmarks academicos: util para evaluar modelos en tareas de seleccion de respuesta en ingles.
- Seleccion de completaciones en entornos de generacion asistida: puntuar varias continuaciones candidatas para elegir la mas coherente con el contexto.
- Investigacion en transferencia de cabezas de scoring: el modelo sirve como caso de estudio de transferencia de una cabeza entrenada en INT4 a un checkpoint BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la inferencia BF16 y la precision no han sido evaluadas, y que las puntuaciones no estan calibradas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en BF16 ocupa 56,9 GB, por lo que se requiere al menos esa cantidad de memoria mas overhead.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU.
- No cabe en GPU consumer estandar (RTX 4090 con 24 GB) en BF16.
- Opciones de despliegue: PyTorch con Transformers 5.27.1 y Accelerate, usando `device_map="auto"` y `trust_remote_code=True`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Decisions | 28,4B | no disponible | Ranking multiple-choice | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-INT4-Decisions | no disponible | no disponible | Ranking multiple-choice | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | Generacion de texto y vision | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo procesa ingles.
- Las puntuaciones no estan calibradas y siempre ordena las opciones suministradas, incluso si todas son malas.
- La inferencia BF16 y la precision no han sido evaluadas.
- La cabeza se entreno con solo 200 ejemplos, lo que limita la generalizacion.
- No tiene interfaz de generacion de texto ni cabeza de vocabulario.
- La licencia no esta disponible, por lo que el uso comercial es incierto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor.
- El modelo conserva pesos de vision pero no los usa en la interfaz.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero las puntuaciones pueden ser poco fiables fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mgraz/Muse-Glimmer-1.5-30B-Decisions
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Version INT4: https://huggingface.co/mgraz/Muse-Glimmer-1.5-30B-INT4-Decisions
- COPA: https://asgordon.github.io/copa.html
- Licencia upstream: LICENSE (en el repositorio)
- Politica de uso: USAGE_POLICY.md (en el repositorio)
