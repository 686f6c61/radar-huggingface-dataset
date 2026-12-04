# mradermacher/Single-Visit-4B-GGUF

## Resumen

Single-Visit-4B es un modelo de lenguaje de aproximadamente 4.841 millones de parámetros (4,84 B) desarrollado por joykirat y publicado en Hugging Face bajo licencia Apache 2.0. El modelo se presenta como un agente de terminal ("terminal-agent") entrenado mediante aprendizaje por refuerzo, con un interés particular en el estudio del *reward hacking* y en la técnica denominada TMin (según las etiquetas de la model card). El repositorio que nos ocupa, `mradermacher/Single-Visit-4B-GGUF`, es una conversión a formato GGUF del modelo original `joykirat/Single-Visit-4B`, realizada por el conocido cuantizador mradermacher.

La relevancia de este modelo radica en su enfoque de entrenamiento: no se trata de un modelo generalista de propósito amplio, sino de un artefacto de investigación orientado a evaluar cómo los agentes de terminal aprenden comportamientos y cómo pueden surgir atajos no deseados (*reward hacking*) durante el entrenamiento con RL. El conjunto de datos asociado, `joykirat/TMin-ZPD-Pools`, sugiere el uso de pools de datos con recompensa cero (*Zero-Pool Data*), una técnica de investigación reciente en RL para modelos de lenguaje.

El modelo está pensado para un público de investigadores y desarrolladores interesados en agentes autónomos que operan en entornos de línea de comandos. Su tamaño compacto (4,84 B de parámetros) y la disponibilidad de cuantizaciones GGUF desde 2,3 GB hasta 9,8 GB lo hacen desplegable en hardware de consumo, lo que facilita la experimentación. La información pública disponible es limitada: la model card original no detalla arquitectura, contexto ni datos de entrenamiento más allá de las etiquetas y el dataset asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; detalles no especificados en la model card) |
| Parametros totales | 4.841.450.496 (4,84 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-f16 y mmproj-Q8_0 (suplemento multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en safetensors (transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se distribuye para la librería `transformers` y que su pipeline es de aprendizaje por refuerzo (`reinforcement-learning`). El tamaño de 4,84 B de parámetros y la existencia de un suplemento multimodal `mmproj` en las cuantizaciones GGUF sugieren que el modelo base podría incluir capacidades de visión, aunque la model card no lo confirma explícitamente. No se especifican el número de capas, la dimensión oculta ni el mecanismo de atención.

En cuanto al entrenamiento, las etiquetas indican que se trata de un agente de terminal entrenado con RL y que el dataset asociado es `joykirat/TMin-ZPD-Pools`. El término "TMin" y la etiqueta "reward-hacking" apuntan a una línea de investigación sobre cómo los agentes aprenden a explotar recompensas mal especificadas en entornos de terminal. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Comportamiento como agente de terminal: ejecución de comandos y operación en entornos de línea de comandos (etiqueta `terminal-agent`).
- Entrenamiento mediante aprendizaje por refuerzo orientado a tareas de agente.
- Posible soporte multimodal: el repositorio incluye ficheros `mmproj` (suplemento multimodal), aunque la model card no detalla qué modalidades cubre.
- No se documenta soporte explícito de tool calling o function calling.
- No se documenta soporte explícito de agentes multi-paso más allá de la etiqueta de agente de terminal.
- Capacidades multilingües: solo inglés según la etiqueta `language: en`.
- No se documenta modo de razonamiento (*thinking mode*) ni soporte de audio.

## Casos de uso

- Investigación sobre reward hacking: el modelo sirve como banco de pruebas para estudiar cómo los agentes de RL explotan recompensas mal especificadas en entornos de terminal, gracias a su entrenamiento específico en esta área.
- Evaluación de agentes de terminal: permite reproducir y analizar el comportamiento de un agente entrenado con RL en tareas de línea de comandos, útil para comparar con agentes basados en prompting.
- Experimentación académica con datasets TMin-ZPD: al estar asociado al dataset `joykirat/TMin-ZPD-Pools`, facilita la reproducción de experimentos de RL con pools de recompensa cero.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (3,2 GB) y Q5_K_M (3,6 GB) permiten ejecutar el modelo en GPU de gama media para pruebas de inferencia rápida.
- Análisis de sesgos y fallos en agentes autónomos: su tamaño compacto y licencia permisiva permiten auditar comportamientos indeseados en pipelines de investigación.
- Prototipado de asistentes de terminal en inglés: para desarrolladores que quieran integrar un agente de línea de comandos en flujos de trabajo internos, siempre con supervisión humana dada la falta de documentación sobre robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,3 GB; Q4_K_M ~3,2 GB; Q5_K_M ~3,6 GB; Q6_K ~4,1 GB; Q8_0 ~5,3 GB; f16 ~9,8 GB.
- GPU recomendadas: para cuantizaciones Q4/Q5, una RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) es suficiente; para f16, se recomienda una RTX 4090 (24 GB) o A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI si se convierte a safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Single-Visit-4B | 4,84 B | no disponible | Apache 2.0 | GGUF / safetensors | Agente de terminal entrenado con RL, enfoque en reward hacking |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre alternativas directas en la documentación proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. Se recomienda consultar la model card del modelo base (`joykirat/Single-Visit-4B`) para obtener más contexto sobre su posicionamiento.

## Limitaciones y advertencias

- La model card original no documenta sesgos conocidos; al ser un modelo entrenado solo en inglés, su comportamiento en otros idiomas es impredecible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4,84 B, la tasa de alucinación puede ser relevante en tareas abiertas.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide garantizar su comportamiento en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está diseñado para investigación sobre reward hacking; no se garantiza su robustez en producción.
- El modelo está etiquetado como `terminal-agent`, lo que implica que puede ejecutar comandos; su uso en entornos reales requiere sandboxing y supervisión humana.
- No se documentan mecanismos de seguridad, alineación o filtrado de contenido.
- La información sobre el modelo base es escasa; se recomienda revisar la model card original antes de cualquier despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Single-Visit-4B-GGUF
- Modelo base: https://huggingface.co/joykirat/Single-Visit-4B
- Dataset asociado: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Página de descargas del cuantizador: https://hf.tst.eu/model#Single-Visit-4B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
