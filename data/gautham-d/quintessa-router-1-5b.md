# gautham-d/quintessa-router-1.5b

## Resumen

Quintessa Router 1.5B es un ajuste fino (LoRA) de `Qwen/Qwen2.5-Coder-1.5B-Instruct` desarrollado por el usuario gautham-d como componente de enrutamiento y extracción de especificaciones para el sistema neuro-simbólico Quintessa. Su función no es escribir código directamente, sino traducir peticiones en lenguaje natural (tareas de programación o problemas embebidos) a especificaciones JSON simbólicas sin operaciones matemáticas, que después se compilan de forma determinista en Python puro y se resuelven mediante el motor MCTS con cartuchos LoRA de Quintessa.

El modelo se entrenó localmente con LoRA en `bf16` (rango 16, alpha 32, 1,18 % de parámetros entrenables) sobre 4.800 filas SFT verificadas, alcanzando una `val_loss` de 0,1041. El autor reporta un 100 % de validez JSON, precisión de enrutamiento de cartuchos y tasa de aprobación de `cartridge.parse_spec()` en el conjunto de validación retenido (20/20). Es relevante porque ejemplifica un patrón de diseño creciente: separar el razonamiento lingüístico del cálculo simbólico, usando un modelo pequeño (~1,5B) como capa de traducción hacia un motor determinista, lo que reduce el coste computacional y aumenta la verificabilidad frente a la generación de código directa por un LLM grande.

El repositorio incluye los pesos fusionados en `bf16` listos para `transformers` y `llama.cpp`, el adaptador LoRA compacto (~74 MB) y una plantilla `Modelfile` para Ollama. El modelo base es Qwen2.5-Coder-1.5B-Instruct, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (base: Qwen/Qwen2.5-Coder-1.5B-Instruct); ajuste fino con LoRA (rank=16, alpha=32) |
| Parametros totales | ~1,5B (modelo base); 1,18 % de parametros entrenables en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (986 MB) mencionada para Ollama; otras no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos fusionados bf16), adaptador LoRA (~74 MB), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, una arquitectura transformer de tipo Qwen2 orientada a generación de código, y se ajusta mediante LoRA con rango 16 y alpha 32, lo que representa un 1,18 % de parámetros entrenables. El entrenamiento se realizó en local en precisión `bf16` sobre 4.800 filas SFT respaldadas por verificadores, con una pérdida de validación final de 0,1041. Los pesos resultantes se fusionaron (`translator_merged_v44`) para su uso directo con `transformers` y `llama.cpp`.

La innovación técnica principal no está en la arquitectura del modelo en sí, sino en su papel dentro del sistema Quintessa: en lugar de generar código, el router produce especificaciones JSON simbólicas sin operaciones matemáticas que un compilador determinista en Python puro transforma en un plan ejecutable. El sistema completo combina un backbone congelado `TreeAwarePrefixTransformer` (en el modelo compañero `gautham-d/quintessa-v4-core`) con adaptadores LoRA intercambiables en caliente ("cartuchos") y un motor de búsqueda MCTS. El router actúa como extractor de especificaciones y selector de cartucho. No se detalla la composición del dataset ni si hubo etapas de RLHF o DPO en la información disponible.

## Capacidades

- Traducción de lenguaje natural a especificaciones JSON simbólicas sin operaciones matemáticas.
- Enrutamiento de peticiones a cartuchos LoRA concretos dentro del sistema Quintessa.
- Extracción de especificaciones para tareas de programación y problemas embebidos.
- Generación de salida JSON estructuralmente válida (reportada al 100 % en validación).
- Integración con el motor MCTS + LoRA de Quintessa para síntesis de programas.
- Compatibilidad con `transformers`, `llama.cpp` y Ollama mediante el Modelfile incluido.
- Soporte para `text-generation-inference` y endpoints compatibles según las etiquetas del repositorio.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de peticiones en pipelines neuro-simbólicos: el modelo recibe una descripción en lenguaje natural de una tarea de programación y devuelve un JSON que indica qué cartucho LoRA y qué especificación simbólica usar, permitiendo que el motor MCTS resuelva la tarea de forma determinista en lugar de generar código libre con un LLM grande.
- Síntesis de programas verificable: al transformar la petición en una especificación JSON intermedia, el resultado puede compilarse en Python puro y verificarse automáticamente, lo que encaja en entornos donde la corrección formal importa más que la fluidez del texto generado.
- Despliegue en local con recursos limitados: con 1,5B parámetros y una cuantización Q4_K_M de 986 MB, el modelo cabe en GPU de consumo y puede ejecutarse en Ollama con una latencia media de ~210 ms en caliente, adecuado para prototipos y estaciones de trabajo individuales.
- Evaluación de arquitecturas neuro-simbólicas en investigación: sirve como caso de estudio reproducible para medir cómo un router pequeño (1,5B) sustituye a un LLM grande en la fase de interpretación de la tarea, con métricas de validez JSON y precisión de enrutamiento.
- Integración en asistentes de programación especializados: el router puede actuar como primera capa que clasifica la petición del usuario y decide si debe resolverse con un cartucho simbólico o derivarse a otro componente del sistema.
- Experimentación con adaptadores LoRA intercambiables: el repositorio incluye el adaptador LoRA separado (~74 MB) y un Modelfile, lo que facilita probar distintas configuraciones de enrutamiento o reentrenar el adaptador sin tocar los pesos base.
- Servicio de extracción de especificaciones en API: al ser compatible con `text-generation-inference` y endpoints compatibles, puede exponerse como microservicio que convierte descripciones de tareas en JSON consumible por otros servicios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Validez JSON en val.jsonl retenido | 20/20 (100 %) |
| Precision de enrutamiento de cartuchos | 20/20 (100 %) |
| Tasa de aprobacion de cartridge.parse_spec() | 20/20 (100 %) |
| val_loss | 0,1041 |
| Latencia media de enrutamiento en caliente (Q4_K_M, Ollama) | ~210 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son internas del proyecto Quintessa y se refieren a la tarea específica de enrutamiento y extracción de especificaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos fusionados en `bf16` el tamaño del repo es de 3,2 GB, y la cuantización Q4_K_M ocupa 986 MB según el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, al menos en la configuración Q4_K_M de 986 MB; el autor no especifica modelos concretos de GPU.
- Opciones de despliegue: `transformers`, `llama.cpp`, Ollama (Modelfile incluido), `text-generation-inference` y endpoints compatibles.
- Latencia y throughput: ~210 ms de latencia media en caliente con Q4_K_M en Ollama; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quintessa Router 1.5B | ~1,5B (LoRA sobre Qwen2.5-Coder-1.5B-Instruct) | No disponible | Router neuro-simbolico con salida JSON | MIT | Hugging Face (gautham-d/quintessa-router-1.5b) |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | No disponible | Generacion de codigo directa | No disponible en esta ficha | Hugging Face (Qwen) |
| Quintessa v4 Core | No disponible | No disponible | Backbone TreeAwarePrefixTransformer + cartuchos LoRA | No disponible | Hugging Face (gautham-d/quintessa-v4-core) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación con alternativas de la misma categoría (routers neuro-simbólicos de ~1,5B) no está disponible porque no se han identificado modelos equivalentes en la información de la búsqueda.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (enrutamiento y extracción de especificaciones JSON para Quintessa); su rendimiento fuera de ese dominio no está evaluado.
- Las métricas reportadas (20/20 en val.jsonl) proceden de un conjunto de validación pequeño y del propio autor; no hay evaluación independiente ni benchmarks estandar.
- La longitud de contexto no está documentada, lo que impide garantizar el comportamiento con entradas largas.
- Los idiomas soportados no están documentados; el ajuste fino se realizó presumiblemente en inglés, pero no se confirma.
- Riesgo de alucinación en la generación de especificaciones JSON: aunque la validez sintáctica se reporta al 100 % en validación, no hay datos sobre corrección semántica de la especificación generada.
- Sesgos conocidos: no disponibles.
- La licencia MIT permite uso comercial, pero el modelo depende del base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, cuyas condiciones deben verificarse por separado.
- El modelo compañero `gautham-d/quintessa-v4-core` es necesario para ejecutar el sistema completo; el router por sí solo no resuelve tareas de programación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El tamaño del repo (3,2 GB) incluye pesos fusionados en `bf16`, adaptador LoRA y archivos auxiliares; no debe inferirse el tamaño de los pesos solo del recuento de parámetros sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/gautham-d/quintessa-router-1.5b
- Modelo compañero (core): https://huggingface.co/gautham-d/quintessa-v4-core
- Repositorio GitHub de Quintessa: https://github.com/MaxonXOXO/Quintessa
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
