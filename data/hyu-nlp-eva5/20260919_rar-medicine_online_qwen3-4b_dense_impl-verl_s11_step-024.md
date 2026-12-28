# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-024

## Resumen

Se trata de un checkpoint de ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 dentro de una ejecución experimental denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. El identificador del repositorio (`20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-024`) indica que corresponde al paso 24 de un entrenamiento orientado al dominio de la medicina, usando el framework veRL y un esquema de recompensas basado en rúbricas online ("online rubrics"). El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.000 millones de parámetros con licencia Apache 2.0.

El repositorio incluye una copia en BF16 lista para inferencia en la raíz y, en el subdirectorio `original_checkpoint/`, los archivos originales de veRL con los parámetros del modelo. El tamaño del repositorio es de 25,7 GB, coherente con el doble almacenamiento del checkpoint (inferencia más checkpoint original). El modelo está etiquetado como text-generation y conversational, y declara compatibilidad con text-generation-inference y endpoints.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin resultados de evaluación publicados y con la indicación explícita de "research use only" en la model card. No obstante, resulta útil como referencia para quienes replican experimentos de RL con recompensas por rúbricas en dominios médicos sobre modelos de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,0 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha del repositorio (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en el repositorio; pesos publicados en BF16, compatible con cuantizacion posterior (GGUF, bitsandbytes) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raíz, BF16 para inferencia) y checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.022 millones de parámetros, con pesos publicados en BF16. El repositorio no aporta detalles adicionales sobre capas, tipos de atención ni mecanismos como attention linear o decodificación especulativa; cualquier característica de la arquitectura Qwen3 proviene del modelo base y no de este fine-tuning.

El entrenamiento se ha realizado con veRL en la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, lo que sugiere un proceso de refuerzo por preferencias o RL con recompensas derivadas de rúbricas evaluadas online sobre prompts de medicina. La model card no documenta el número de tokens consumidos, la composición del dataset, ni si hubo fases adicionales de SFT, DPO o RLHF. El checkpoint publicado corresponde al paso 24 (`step-024`), lo que indica que no es necesariamente el modelo convergido final, sino un estado intermedio de la ejecución.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (la lista de idiomas no está verificada en el repositorio).
- Razonamiento e instrucciones heredados del modelo base Qwen3-4B-Instruct-2507, incluyendo dominios de código, matemáticas y conocimiento general.
- Especialización experimental en dominio médico derivada del entrenamiento con rúbricas online, sin métricas publicadas que cuantifiquen la mejora.
- Soporte de ajuste conversacional y de integración con text-generation-inference y Hugging Face Endpoints, según las etiquetas del Hub.
- Compatibilidad con el formato de chat del modelo base Qwen3.
- Capacidad de tool calling y de agentes: no disponible de forma específica en el repositorio; depende del modelo base.
- Visión o audio: no disponible.
- Etiquetas think de razonamiento: no se documenta en la model card si se conservan o se eliminan en el ajuste fino.

## Casos de uso

- Evaluación comparativa de métodos de RL con rúbricas: el checkpoint sirve como referencia intermedia (paso 24) para medir la evolución de la recompensa y la calidad de respuesta en un pipeline de veRL con recompensas online.
- Investigación en NLP clínico: permite generar respuestas a preguntas médicas en entornos controlados de investigación, siempre con revisión experta y sin uso en producción clínica.
- Replicación de experimentos: al incluir el checkpoint original de veRL, se puede reanudar el entrenamiento o inspeccionar el estado del optimizador y del modelo en el paso 24.
- Generación de datos sintéticos para tareas médicas supervisadas: el modelo puede producir borradores de preguntas, explicaciones o resúmenes de casos que luego se filtran con un modelo mayor o con revisión humana.
- Integración como componente de un sistema de evaluación (LLM-as-a-judge) en pipelines de anotación sobre el dominio médico, con validación humana.
- Banco de pruebas de despliegue en hardware modesto: con 4B de parámetros en BF16, es adecuado para evaluar configuraciones de text-generation-inference o vLLM en una única GPU antes de escalar a modelos mayores.
- Base para nuevos ajustes finos: al ser Apache 2.0 y un modelo pequeño, puede servir como punto de partida para SFT adicional en subdominios médicos.

El uso en atención al paciente, diagnóstico o producción sanitaria no está respaldado por la documentación y no debería plantearse sin las validaciones clínicas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas propias del fine-tuning ni comparativas frente al modelo base Qwen3-4B-Instruct-2507.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,5-9 GB solo para pesos, más KV cache; en la práctica, entre 10 y 16 GB según la longitud de contexto efectiva.
- En cuantización de 4 bits (GPTQ/AWQ/bnb) el uso de pesos baja a unos 2,5-3 GB, con lo que el modelo cabe en consumer GPUs de 8-12 GB como la RTX 3060, la RTX 4060 Ti o la RTX 4070.
- GPU recomendadas para producción: L4, L40S o A10G para inferencia en BF16 con series cortas; A100/H100 solo si se combina con batching alto o contextos largos.
- Almacenamiento: el repositorio ocupa 25,7 GB, pero para inferencia solo se necesitan los pesos BF16 de la raíz (entorno a 8 GB).
- Opciones de despliegue: `transformers` (soporte nativo), vLLM, text-generation-inference (la ficha declara compatibilidad) y Ollama/llama.cpp mediante conversión a GGUF, no provista en el repositorio original.
- Latencia y throughput: no disponibles; dependerían de la GPU y del gestor de inferencia escogido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| 20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-024 | 4,0 B denso | No disponible | Apache 2.0 | Checkpoint de investigación, 0 descargas | Paso 24 de un ajuste con rúbricas médicas; sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0 B denso | Heredado de Qwen3 (consultar ficha del base) | Apache 2.0 | Modelo público con card completa | Modelo base del anterior, sin ajuste médico específico |
| Qwen/Qwen3-8B | 8,0 B denso | Heredado de Qwen3 | Apache 2.0 | Modelo público | Mayor capacidad, mayor requisito de VRAM (entorno a 16 GB en BF16) |
| Llama-3.1-8B-Instruct | 8,0 B denso | 128 k tokens | Llama 3.1 Community License | Modelo público | Licencia con restricciones, alternativa de referencia para chat en inglés |

## Limitaciones y advertencias

- La model card indica explícitamente "Research use only", pese a la licencia Apache 2.0 del modelo base; en la práctica conviene limitar su uso a investigación.
- Al ser un checkpoint intermedio (step 24) de una ejecución de RL, no hay garantía de que la política haya convergido ni de estabilidad en las respuestas.
- No se publican benchmarks propios, por lo que no se puede cuantificar la mejora frente al modelo base Qwen3-4B-Instruct-2507.
- Dominio médico: el modelo puede generar contenido plausible pero incorrecto sobre salud, diagnóstico o tratamiento; cualquier uso requiere revisión por profesionales.
- Riesgo de alucinación presente en el modelo base Qwen3 y presumiblemente no eliminado por el ajuste en RL.
- Idiomas soportados no documentados; el comportamiento fuera del inglés (o del idioma predominante del dataset de entrenamiento) no está verificado.
- En el repositorio conviven dos conjuntos de pesos (BF16 en la raíz y checkpoint original de veRL en `original_checkpoint/`); es necesario comprobar qué carpeta se carga para no duplicar memoria ni usar el formato equivocado.
- No se documenta si las etiquetas think del modelo base siguen activas tras el ajuste.
- No existe información sobre sesgos específicos introducidos por el dataset médico usado en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-024
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio veRL (framework citado en el identificador y la model card): no disponible como enlace en la información proporcionada
- Paper, blog o demo del ajuste: no disponibles en la información proporcionada
