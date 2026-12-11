# DiaryOfBacon/ParametricSkills

## Resumen

ParametricSkills es un sistema de adaptación paramétrica de habilidades desarrollado por el usuario DiaryOfBacon. Codifica una habilidad descrita en texto en un adaptador LoRA de rango 8 para un modelo de lenguaje grande, de forma que el modelo puede aplicar dicha habilidad a través de sus parámetros sin necesidad de incluir el texto de la habilidad en el contexto de la tarea. El repositorio se publica como componente de inferencia y evaluación sobre los modelos base Qwen3.5-4B y Qwen3.5-9B de Alibaba.

La propuesta es relevante porque aborda el problema del coste de contexto en sistemas de agentes: en lugar de inyectar documentos de habilidades (skill documents) en cada prompt, un hipercodificador genera un adaptador específico de tarea que se carga dinámicamente en el servidor de inferencia. Esto permite reducir el consumo de tokens de contexto y, potencialmente, mejorar la consistencia en tareas con una a tres habilidades combinadas.

El paquete incluye el conjunto de evaluación SkillEval, compuesto por 100 tareas (30 de una habilidad K1, 46 de dos habilidades K2 y 24 de tres habilidades K3), con un protocolo de cuatro pasadas independientes y controles de referencia sin habilidad (no_skill) y con aprendizaje en contexto (icl). La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred que genera adaptadores LoRA de rango 8 (BF16) sobre transformers Qwen3.5; no es un modelo base propio |
| Parametros totales | No disponible (el repositorio de 2,8 GB contiene componentes del codificador y adaptadores; el modelo base es Qwen3.5-4B o Qwen3.5-9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en la configuración de evaluación del agente; 8.192 tokens de salida |
| Tipos de cuantizacion | No disponible para el codificador; el servicio de modelo se ejecuta en bfloat16 (lora-dtype bfloat16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores LoRA exportados (rank 8, BF16) y checkpoints PyTorch; el modelo base se sirve en safetensors vía vLLM |

## Arquitectura y entrenamiento

ParametricSkills no es un modelo de lenguaje autónomo, sino un sistema de dos componentes. El primero es un codificador (encoder) que recibe uno o varios documentos de habilidad en texto y genera un adaptador LoRA de rango 8 en BF16 específico para la tarea. Cuando hay varios documentos, se concatenan en el orden del manifiesto de la tarea antes de la codificación. El segundo componente es el modelo base Qwen3.5 (4B o 9B), que se sirve con vLLM y carga y descarga el adaptador por sesión de agente.

El flujo de evaluación emplea OpenCode v1.15.13 como ejecutor de agente, con 40.960 tokens de contexto, 8.192 tokens de salida, 20 pasos máximos y un tiempo límite de 800 segundos por tarea. Cada contenedor de tarea dispone de 2 núcleos de CPU, 4 GiB de memoria y 256 PIDs. La generación usa temperatura 0,7 sin semilla fija. El stack probado es vLLM 0.20.1rc1.dev91+ga749a33d8.cu129, PyTorch 2.11.0+cu129 y Transformers 5.7.0, con actualización de LoRA en tiempo de ejecución habilitada (VLLM_ALLOW_RUNTIME_LORA_UPDATING=True).

No se detalla en la información disponible el volumen de tokens de entrenamiento del codificador, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación incluye controles comparativos: un régimen sin habilidad (no_skill) y un régimen de aprendizaje en contexto (icl) donde los documentos de habilidad se entregan textualmente al agente, lo que permite medir la ganancia atribuible a la vía paramétrica frente a la vía de contexto.

## Capacidades

- Codificación de habilidades textuales en adaptadores LoRA de rango 8, sin incluir el texto de la habilidad en el contexto de la tarea.
- Composición de hasta tres habilidades por tarea mediante concatenación de documentos antes de la codificación.
- Ejecución de tareas de agente multi-paso con herramientas, a través de OpenCode y del servidor vLLM con auto-selección de herramientas (tool calling) y parser de razonamiento Qwen3.
- Soporte de tool calling y function calling en el servicio de inferencia (enable-auto-tool-choice, tool-call-parser qwen3_coder).
- Carga y descarga dinámica de adaptadores por sesión, con registro de adaptadores por tarea.
- Evaluación reproducible con cuatro pasadas independientes, medias y desviación típica muestral por nivel de complejidad (K1, K2, K3).
- Capacidades multilingües limitadas a inglés y chino, heredadas del modelo base.
- Generación de artefactos de tarea (JSON, código) evaluados por evaluadores oficiales por tarea.

## Casos de uso

- Evaluación de sistemas de agentes con habilidades parametrizadas: SkillEval permite comparar, con el mismo conjunto de 100 tareas y presupuesto, un agente que recibe habilidades como adaptadores frente a uno que las recibe como texto en contexto, aislando el efecto de cada vía.
- Investigación sobre destilación de instrucciones en pesos: el codificador permite estudiar hasta qué punto una habilidad descrita en lenguaje natural puede internalizarse en un adaptador de rango 8 sin pérdida de rendimiento frente al aprendizaje en contexto.
- Reducción de coste de contexto en producción: en pipelines con muchas habilidades reutilizables, generar un adaptador por habilidad evita repetir documentos largos en cada llamada, lo que reduce tokens de entrada y latencia asociada al prefill.
- Despliegue de agentes con herramientas sobre vLLM: la configuración documentada con parser de tool calling y razonamiento Qwen3 sirve como plantilla para servir agentes con LoRA dinámico en una sola GPU.
- Automatización de tareas con múltiples habilidades combinadas: las tareas K2 y K3 modelan escenarios donde el agente debe aplicar dos o tres habilidades simultáneamente, útil para evaluar robustez en flujos compuestos.
- Reproducibilidad y auditoría de benchmarks: el runner guarda artefactos, estado de ejecución, puntuación oficial y ciclo de vida del adaptador por tarea, lo que facilita la auditoría y la reanudación de evaluaciones interrumpidas.
- Comparación de modelos base de distinto tamaño: el mismo protocolo se aplica a Qwen3.5-4B y Qwen3.5-9B, permitiendo medir si la vía paramétrica compensa la diferencia de escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación (SkillEval, 100 tareas, cuatro pasadas, condiciones no_skill e icl) y la estructura de los informes agregados (evaluation.json con media de cuatro pasadas y desviación típica muestral), pero no incluye cifras de puntuación.

## Requisitos de hardware

- El codificador y el servicio del modelo pueden ejecutarse secuencialmente en una sola GPU, según la guía de ejecución.
- El servicio de modelo se lanza con tensor-parallel-size 1, dtype bfloat16 y gpu-memory-utilization 0,85; para Qwen3.5-9B en BF16 esto implica del orden de 18-20 GB de pesos más caché KV para 40.960 tokens de contexto, por lo que se recomienda una GPU de 24 GB o superior (RTX 4090, L40S, A100 40 GB, H100).
- Para Qwen3.5-4B en BF16, los pesos ocupan del orden de 8-9 GB, lo que deja margen en GPUs de 16-24 GB; no se confirma en la información disponible el soporte de cuantización del codificador ni del servicio más allá de bfloat16.
- El ejecutor de agentes requiere Linux x86_64, Docker y un binario de OpenCode v1.15.13; cada contenedor de tarea se limita a 2 núcleos de CPU, 4 GiB de memoria y 256 PIDs.
- Despliegue recomendado: vLLM 0.20.1rc1 o superior con soporte de LoRA dinámico (max-lora-rank 8), chunked prefill y prefix caching. No se documenta soporte para llama.cpp, Ollama ni TGI.
- No se publican cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Sistema | Enfoque | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParametricSkills | Hiperred que genera LoRA por habilidad | Qwen3.5-4B / 9B | 40.960 tokens (config. de evaluación) | Apache 2.0 | Hugging Face, 0 descargas, 3 likes |
| Aprendizaje en contexto (control icl del propio repo) | Habilidades como texto en el prompt | Qwen3.5-4B / 9B | 40.960 tokens | Apache 2.0 (modelo base) | Incluido como condición de control |
| Adaptadores LoRA entrenados por tarea (enfoque convencional) | Ajuste supervisado por habilidad | Cualquier base compatible | Depende del base | Depende del base | No disponible como comparación directa en este repo |

No se dispone de datos de rendimiento comparado con otros sistemas de adaptación paramétrica de habilidades en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta; es un artefacto de investigación reciente (creado el 20 de octubre de 2026) sin validación externa conocida.
- No se publican puntuaciones de SkillEval en la model card, por lo que no es posible verificar la ganancia de la vía paramétrica frente a los controles no_skill e icl sin ejecutar la evaluación.
- El sistema depende de un stack muy específico (vLLM 0.20.1rc1, PyTorch 2.11.0+cu129, Transformers 5.7.0, OpenCode v1.15.13); variaciones de versión pueden romper la reproducibilidad.
- El ejecutor de agentes exige Linux x86_64 y Docker; no hay soporte documentado para macOS, Windows nativo ni entornos sin contenedores.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otras lenguas.
- La generación usa temperatura 0,7 sin semilla fija, lo que introduce variabilidad entre ejecuciones; la desviación típica de cuatro pasadas mitiga pero no elimina este efecto.
- Los directorios de ejecución sin procesar contienen artefactos y estado privado; es necesario exportar una copia redactada antes de compartir registros.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de tasas de alucinación en la información disponible; al heredar el modelo base Qwen3.5, arrastra sus limitaciones en estos aspectos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse por separado la licencia del modelo base Qwen3.5 y del binario de OpenCode utilizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DiaryOfBacon/ParametricSkills
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentación de variables de entorno de vLLM: https://docs.vllm.ai/en/stable/configuration/env_vars/
- Guía de ejecución del repositorio: inference/README.md (referenciada en la model card, no enlazada de forma absoluta)
