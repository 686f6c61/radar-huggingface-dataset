# mradermacher/DesignWorld-35B-RL-GGUF

## Resumen

DesignWorld-35B-RL-GGUF es la versión cuantizada en formato GGUF del modelo FineEnvs/DesignWorld-35B-RL, un modelo de lenguaje de 34.660.610.688 parámetros (aproximadamente 34,7 mil millones) especializado en computer-use y automatización de interfaces gráficas, con un foco particular en tareas de diseño gráfico. El trabajo de cuantización lo firma mradermacher, un autor habitual en la comunidad de GGUF, mientras que el modelo base procede de FineEnvs y se ha entrenado mediante aprendizaje por refuerzo (GRPO con TRL) sobre un conjunto de datos de instrucciones de diseño (perpetual-research/designworld-sft).

El modelo resuelve el problema de operar aplicaciones de diseño de forma autónoma: interpreta capturas de pantalla o estados de GUI y emite acciones sobre la interfaz. Su relevancia actual radica en que combina un tamaño medio-grande (35B) con capacidades multimodales (incluye ficheros mmproj para entrada visual) y una licencia Apache 2.0 permisiva, lo que lo hace apto para despliegues comerciales. Esta versión GGUF permite ejecutarlo en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos originales en safetensors.

La model card del repositorio es escueta: se limita a describir el proceso de cuantización y a listar los ficheros. No se publican detalles de arquitectura interna, longitud de contexto ni resultados de benchmarks en la información disponible, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (no se detalla la variante exacta; incluye proyector visual mmproj) |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer multimodal con proyector visual (los ficheros mmproj indican soporte de entrada de imagen). El modelo base FineEnvs/DesignWorld-35B-RL se ha entrenado con aprendizaje por refuerzo, concretamente con GRPO (Group Relative Policy Optimization) mediante la librería TRL, sobre el dataset perpetual-research/designworld-sft. Los tags del repositorio (computer-use, gui-agent, graphic-design, openenv, reinforcement-learning) confirman que el objetivo de entrenamiento es la operación de interfaces gráficas en entornos de diseño.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases adicionales de SFT, DPO o RLHF más allá del GRPO indicado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización realizada por mradermacher sigue el flujo estándar de conversión a GGUF (convert_type hf, quantize_version 2) e incluye variantes con imatrix disponibles en un repositorio separado (DesignWorld-35B-RL-i1-GGUF).

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Comprensión de imágenes e interfaces gráficas (entrada multimodal vía mmproj), orientada a interpretar capturas de pantalla y estados de GUI.
- Ejecución de acciones sobre interfaces: el modelo está entrenado como gui-agent para operar aplicaciones de diseño.
- Computer-use: interacción con entornos de escritorio simulados o reales mediante acciones estructuradas.
- Aprendizaje por refuerzo orientado a tareas: el entrenamiento con GRPO sugiere optimización para completar objetivos de diseño de forma autónoma.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas en suites de diseño gráfico: el modelo puede interpretar la pantalla de una aplicación (por ejemplo, un editor vectorial) y ejecutar secuencias de acciones como seleccionar capas, aplicar estilos o exportar activos, reduciendo la intervención manual en flujos de producción.
- Agente de asistencia en entornos de diseño colaborativo: integrado en una plataforma, puede guiar al usuario paso a paso operando la interfaz por él, útil para usuarios noveles o para accesibilidad.
- Generación automatizada de variantes de diseño: dado un objetivo visual, el agente puede manipular controles de la GUI para producir iteraciones y comparar resultados, aprovechando su entrenamiento con RL sobre tareas de diseño.
- Testing de interfaces gráficas: el modelo puede actuar como usuario sintético que recorre flujos de una aplicación de diseño y reporta fricciones, gracias a su capacidad de computer-use.
- Despliegue en local con llama.cpp: al estar cuantizado en GGUF (desde Q2_K de 13 GB hasta Q8_0 de 37 GB), permite ejecutar el agente en estaciones de trabajo sin GPU de datacenter, útil para prototipos y entornos con requisitos de privacidad.
- Investigación en agentes GUI: sirve como base para experimentos de reinforcement learning sobre entornos openenv, ya que su entrenamiento con GRPO y TRL está documentado en los tags.
- Automatización de pipelines de preproducción: el agente puede operar herramientas de diseño para generar borradores o aplicar plantillas de marca de forma consistente en lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~13 GB, Q3_K_S ~15,3 GB, Q3_K_M ~16,9 GB, Q3_K_L ~18,2 GB, IQ4_XS ~19 GB, Q4_K_S ~20 GB, Q4_K_M ~21,3 GB, Q5_K_S ~24,1 GB, Q5_K_M ~24,8 GB, Q6_K ~28,6 GB, Q8_0 ~37 GB. Añadir ~0,7-1 GB para el proyector visual mmproj.
- GPU recomendadas: para Q4_K_M en adelante, GPU con 24 GB o más (RTX 3090, RTX 4090, A10G, L4 de 24 GB); para Q8_0, A100 40 GB o H100. Las cuantizaciones Q2_K a Q3_K_L pueden caber en GPU de 16 GB con offload parcial.
- ¿Cabe en GPU de consumo? Sí: las variantes Q2_K a Q3_K_L caben en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super) y las Q4 en 24 GB (RTX 3090/4090). Las Q5-Q6 requieren 24-32 GB; Q8_0 exige 40 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para los pesos originales, transformers. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI o similares, aunque no se detalla.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel cualitativo, se puede situar frente a otros modelos de computer-use de tamaño similar, pero sin cifras verificables no se ofrece tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DesignWorld-35B-RL-GGUF | ~34,7B | no disponible | Apache 2.0 | GGUF | Especializado en GUI y diseño gráfico |
| Alternativas de computer-use | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo en inglés y en tareas de diseño, es probable un sesgo hacia ese dominio y idioma.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de computer-use, una acción mal inferida puede producir errores en la interfaz operada.
- Limitaciones de contexto o idioma: solo inglés según la model card; la longitud de contexto no se especifica, lo que impide planificar conversaciones largas con seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base FineEnvs/DesignWorld-35B-RL y del dataset perpetual-research/designworld-sft por si imponen requisitos adicionales de atribución.
- Caveat para producción: la model card no documenta evaluación, benchmarks ni límites de seguridad; antes de desplegar en entornos reales debe validarse el comportamiento del agente en el dominio concreto.
- La cuantización introduce pérdida de calidad, especialmente en Q2_K y Q3_K_M (marcada como "lower quality" por el autor); para producción se recomienda Q4_K_M o superior.
- El repositorio tiene muy pocas descargas (63) y cero likes en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DesignWorld-35B-RL-GGUF
- Modelo base: https://huggingface.co/FineEnvs/DesignWorld-35B-RL
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/DesignWorld-35B-RL-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#DesignWorld-35B-RL-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/perpetual-research/designworld-sft
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
