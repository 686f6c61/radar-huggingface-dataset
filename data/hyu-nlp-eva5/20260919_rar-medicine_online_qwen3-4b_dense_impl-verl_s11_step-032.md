# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-032

## Resumen

Checkpoint de ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 dentro del run experimental `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. Se trata de un modelo denso de 4.022.468.096 parametros (aproximadamente 4,02 mil millones) orientado a generacion de texto conversacional, con pesos en safetensors y compatibles con transformers y text-generation-inference.

El modelo surge de un proceso de entrenamiento con veRL (framework de reinforcement learning para modelos de lenguaje) sobre el modelo base Qwen3-4B-Instruct-2507, en una fase experimental centrada en rubricas online aplicadas al dominio de medicina. El nombre del checkpoint indica que corresponde al paso 32 (`step-032`) de ese entrenamiento. No se ha publicado informacion detallada sobre el dataset, hiperparametros o metodologia de recompensa en la model card.

Es relevante como ejemplo de un checkpoint intermedio de un pipeline de RL con rubricas online sobre un modelo pequeno pero moderno (Qwen3-4B Instruct 2507), lo que permite evaluar el efecto de esa fase de entrenamiento frente al modelo base. La model card lo marca explicitamente como "research use only", pese a la licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (≈4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se especifica en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (model card indica "research use only") |
| Formato de pesos | safetensors (transformers); incluye directorio `original_checkpoint/` con ficheros nativos de veRL |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3-4B-Instruct-2507, que es un transformer denso de la familia Qwen3 con aproximadamente 4,02 mil millones de parametros y orientado a instrucciones. El checkpoint publicado mantiene la arquitectura y los hiperparametros del modelo base, y se distribuye en BF16 para inferencia directa con transformers. Ademas, el repositorio incluye un subdirectorio `original_checkpoint/` con los ficheros nativos del framework veRL, lo que sugiere que el entrenamiento se realizo con dicho framework.

El nombre del run (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) indica una fase 1 de entrenamiento con rubricas online (online rubrics) aplicadas al dominio de medicina, con semilla 11, sobre la variante densa del modelo base. El checkpoint corresponde al paso 32 de ese entrenamiento. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, la funcion de recompensa ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de veRL para el ajuste.

## Capacidades

- Generacion de texto conversacional en formato instruct/chat, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones en un unico turno o multi-turno, segun el formato de chat de Qwen3.
- Capacidad potencial de modo "thinking" propia de la familia Qwen3, aunque no se documenta explicitamente en la model card (las menciones a etiquetas think no aparecen en la informacion proporcionada).
- Posible especializacion en tareas del dominio medico derivada del run `rar-medicine`, aunque la model card no detalla que tareas concretas cubre ni con que metricas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint (el modelo base Qwen3-4B-Instruct-2507 lo soporta, pero no se confirma en esta ficha).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Evaluacion experimental de rubricas online en dominio medico: el checkpoint permite comparar el efecto del paso 32 de entrenamiento con rubricas frente al modelo base Qwen3-4B-Instruct-2507 en tareas de generacion de texto clinico, como resumenes de notas o respuestas a preguntas medicas.
- Investigacion sobre RL con veRL: al incluir `original_checkpoint/` con los ficheros nativos de veRL, el repositorio sirve para reproducir o continuar el entrenamiento y analizar la evolucion de metricas entre pasos.
- Generacion de texto conversacional en entornos de investigacion: el checkpoint puede cargarse con transformers en BF16 y usarse como base para experimentos de dialogo en un unico turno o multi-turno.
- Prototipado de asistentes clinicos de bajo coste: al ser un modelo de 4,02 B en BF16 (aproximadamente 8 GB de pesos), cabe en GPUs de consumo y permite iterar rapidamente en prototipos de preguntas y respuestas medicas.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato safetensors estandar, puede emplearse como punto de partida para ajustes adicionales con LoRA o QLoRA en tareas especificas de salud.
- Benchmarking de checkpoints intermedios: util para estudiar como evoluciona el rendimiento a lo largo del entrenamiento (paso 32 frente a pasos posteriores) en tareas de generacion de texto.
- Despliegue con text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` permiten servirlo con TGI para pruebas de inferencia en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB de VRAM para contextos moderados.
- En cuantizacion de 8 bits (si se genera con herramientas estandar como bitsandbytes o llama.cpp): aproximadamente 4-5 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 2,5-3 GB de VRAM.
- GPUs recomendadas: cualquier GPU con 12 GB o mas para BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10); para cuantizacion 4/8 bits puede ejecutarse en GPUs de 6-8 GB (RTX 2060, RTX 3050 8 GB).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en BF16; en GPUs de 6-8 GB con cuantizacion.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (etiqueta declarada), y potencialmente vLLM, llama.cpp u Ollama si se convierten los pesos a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-032 | 4,02 B (denso) | No disponible | Apache 2.0 (research use only segun model card) | Checkpoint intermedio de RL con rubricas en dominio medico |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ≈4,02 B (denso) | No disponible en esta ficha | Apache 2.0 | Modelo instruct oficial de Qwen; referencia directa para comparar el efecto del ajuste |
| Qwen3-4B (variante base, no instruct) | ≈4,02 B (denso) | No disponible en esta ficha | Apache 2.0 | Alternativa sin ajuste instruct; menos adecuada para chat |
| Modelos medicos de tamano similar (p. ej. ajustes de 3-7 B sobre Llama o Mistral) | 3-7 B | Variable | Variable | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- La model card indica explicitamente "Research use only", por lo que no se recomienda su uso en produccion clinica ni en entornos donde se requiera validacion regulatoria.
- Es un checkpoint intermedio (paso 32) de un entrenamiento en curso; su rendimiento puede ser inferior al de checkpoints posteriores o al del modelo base.
- No se documentan datos de entrenamiento, composicion del dataset ni evaluaciones de seguridad, lo que impide valorar sesgos o riesgos de alucinacion especificos.
- Riesgo de alucinacion en contenido medico: como cualquier modelo de lenguaje de 4 B, puede generar informacion clinica incorrecta o inventada; no debe usarse como fuente de decisiones medicas.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (o del idioma principal del dataset de entrenamiento) es incierto.
- Longitud de contexto no documentada en esta ficha; debe verificarse en la configuracion del modelo antes de usarlo en tareas de contexto largo.
- El repositorio ocupa 25,7 GB, muy por encima del tamano de los pesos BF16 (≈8 GB), debido a la presencia de `original_checkpoint/` y posibles ficheros duplicados; esto incrementa los requisitos de almacenamiento y descarga.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de reproducibilidad.
- Aunque la licencia declarada es Apache 2.0, la restriccion "research use only" de la model card debe interpretarse con cautela antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-032
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (referencia del entrenamiento, no enlazado en la informacion proporcionada): no disponible
- Paper o blog del modelo: no disponible
- Repositorio o demo adicional: no disponible
