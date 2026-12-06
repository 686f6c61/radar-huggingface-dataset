# arempala/polish-relik-retriever-el

## Resumen

Polish ReLiK entity-linking retriever es un modelo bi-encoder para el enlazado de entidades (entity linking) en polaco, desarrollado por el usuario arempala. Constituye la mitad "retriever" de una adaptación al polaco del sistema ReLiK, un pipeline de dos etapas (recuperación y lectura) para resolver menciones textuales contra entidades de Wikipedia. El modelo parte de `sdadas/mmlw-retrieval-e5-base` y se ha afinado para dos tareas complementarias: codificar una mención en contexto (question encoder) y codificar el título de una entidad de Wikipedia (passage encoder).

El checkpoint se seleccionó en función del recall@100 de validación, con un valor de 0,841. El repositorio contiene dos subdirectorios separados, `question_encoder/` y `passage_encoder/`, cada uno con su propio encoder. La recuperación se realiza codificando la mención una vez y fusionando las listas de candidatos en modo round-robin hasta obtener el top 32 que se pasa al lector.

La relevancia del modelo es acotada pero específica: cubre el enlazado de entidades en polaco, un idioma con menos recursos que el inglés en tareas de entity linking, y lo hace sobre una arquitectura estándar de recuperación densa. Está pensado para usarse junto con `polish-relik-reader-el`, del mismo autor, que completa la etapa de desambiguación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder (transformer denso de recuperación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | sdadas/mmlw-retrieval-e5-base |
| Tamano del repositorio | 2,2 GB |
| Checkpoint | seleccionado por recall@100 de validación = 0,841 |

## Arquitectura y entrenamiento

El modelo sigue un esquema bi-encoder clásico de recuperación densa: dos torres independientes derivadas de `sdadas/mmlw-retrieval-e5-base`. La torre de preguntas (`question_encoder/`) codifica una mención junto con su contexto, mientras que la torre de pasajes (`passage_encoder/`) codifica títulos de entidades de Wikipedia en polaco. La similitud entre ambos embeddings produce el ranking de candidatos.

El entrenamiento se realizó mediante fine-tuning del modelo base para la tarea de entity linking. Las etiquetas de entrenamiento son "silver": enlaces de Wikipedia y anotación generada por un LLM. Por tanto, las métricas publicadas miden la concordancia con esas etiquetas automáticas, no con anotación humana. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de recuperación). Tampoco se detalla la función de pérdida ni la estrategia de negativos.

La innovación operativa destacable es el procedimiento de recuperación: se codifica la mención una vez y las listas de candidatos se fusionan en round-robin para construir el top 32 que se entrega al lector.

## Capacidades

- Recuperación densa de entidades de Wikipedia en polaco a partir de una mención en contexto.
- Codificación de menciones con contexto (question encoder) y de títulos de entidad (passage encoder) en espacios vectoriales comparables.
- Fusión de listas de candidatos mediante round-robin para construir el top 32 para la etapa de lectura.
- Enlazado de entidades como parte de un pipeline de dos etapas junto con `polish-relik-reader-el`.
- Soporte monolingüe: únicamente polaco.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito; es un componente de recuperación, no un modelo generativo de propósito general.

## Casos de uso

- Enlazado de entidades en corpus periodísticos polacos: se detectan menciones de personas, organizaciones y lugares y se resuelven contra Wikipedia usando el retriever para generar candidatos y el reader para desambiguar.
- Construcción de grafos de conocimiento en polaco: el modelo permite mapear menciones de un corpus a entidades canónicas, alimentando un grafo de entidades para búsqueda semántica o análisis de relaciones.
- Anotación semiautomática de datasets de NLP en polaco: el pipeline retriever + reader puede preanotar enlaces de entidad que luego se revisan manualmente, reduciendo el coste de anotación.
- Normalización de entidades en sistemas de búsqueda empresarial: las consultas en polaco que mencionan entidades pueden enriquecerse con el identificador de Wikipedia correspondiente para mejorar el recall de la búsqueda.
- Desambiguación de nombres propios en pipelines de extracción de información: el retriever propone candidatos y el reader resuelve casos homónimos, integrándose en un sistema de IE sobre documentos polacos.
- Enriquecimiento de bases de datos de clientes o proveedores: las menciones de empresas en textos libres se resuelven contra entidades de Wikipedia para deduplicar y normalizar registros.
- Investigación en entity linking multilingüe: sirve como pieza de referencia para experimentos de adaptación de ReLiK a idiomas de bajos recursos, comparando el comportamiento del retriever en polaco.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Recall@100 (validación) | 0,841 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es el recall@100 de validación usado para seleccionar el checkpoint. Cabe advertir que este valor mide concordancia con etiquetas silver (enlaces de Wikipedia y anotación por LLM), no con anotación humana.

## Requisitos de hardware

- El repositorio ocupa 2,2 GB, lo que corresponde a los pesos de dos encoders en safetensors; la inferencia en fp32 requiere del orden de 2-3 GB de VRAM, y en fp16 aproximadamente la mitad.
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; también puede ejecutarse en CPU para volúmenes moderados.
- GPUs de datacenter recomendadas para alto throughput: A100, H100, L40S o T4 para lotes grandes.
- Opciones de despliegue: al ser un bi-encoder estándar basado en transformers, puede servirse con Hugging Face Transformers, Sentence Transformers, TGI o vLLM (para la torre de pasajes en modo embedding), y exportarse a ONNX para inferencia en CPU.
- No se dispone de datos de latencia ni throughput publicados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| polish-relik-retriever-el (este) | no disponible | no disponible | Entity linking (retriever) en polaco | no disponible | Hugging Face |
| sdadas/mmlw-retrieval-e5-base (base) | no disponible | no disponible | Recuperación densa multilingüe/polaco | no disponible | Hugging Face |
| polish-relik-reader-el | no disponible | no disponible | Entity linking (reader) en polaco | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada. La comparación con alternativas de la misma categoría (otros retrievers de entity linking en polaco) no está disponible.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta polaco; no debe esperarse buen rendimiento en otros idiomas.
- Las métricas publicadas se basan en etiquetas silver (enlaces de Wikipedia y anotación por LLM), por lo que el recall@100 de 0,841 no refleja necesariamente el rendimiento frente a anotación humana.
- Es un componente de recuperación, no un sistema completo de entity linking: requiere el reader (`polish-relik-reader-el`) para desambiguar y producir el enlace final.
- Riesgo de sesgo heredado del corpus de Wikipedia en polaco y del modelo base `sdadas/mmlw-retrieval-e5-base`, con la cobertura desigual de entidades que ello implica.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; debe consultarse con el autor antes de usarlo en producción.
- No se han publicado datos sobre longitud de contexto, composición del dataset de entrenamiento ni estrategia de negativos, lo que dificulta evaluar su robustez fuera del dominio de validación.
- Alucinación no aplica en sentido generativo, pero sí existe riesgo de recuperar candidatos incorrectos cuando la mención es ambigua o la entidad no está cubierta en Wikipedia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arempala/polish-relik-retriever-el
- Reader complementario: https://huggingface.co/arempala/polish-relik-reader-el
- Modelo base: https://huggingface.co/sdadas/mmlw-retrieval-e5-base
