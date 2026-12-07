# MochiC/CanWrite-Preview-31B

## Resumen

CanWrite-Preview-31B, comercializado con el nombre chino "会写？" (¿sabe escribir?), es un ajuste fino del modelo base google/gemma-4-31B desarrollado por el usuario independiente MochiC. Su objetivo no es la conversación generalista, sino la escritura de novelas web chinas (网文): partiendo de un esquema detallado (细纲), un esquema grueso (粗纲) o un borrador tosco, el modelo genera prosa narrativa coherente con el estado físico y lógico de la escena precedente.

El modelo parte directamente del checkpoint base de Gemma 4, evitando deliberadamente el ajuste por RLHF de los modelos conversacionales, que según el autor introduce muletillas de asistente y fórmulas fijas incompatibles con la ficción. Con 31.273.086.512 parámetros y pesos en safetensors (62,6 GB de repositorio), hereda la arquitectura multimodal image-text-to-text de Gemma 4, aunque el ajuste congela el módulo de visión y se centra exclusivamente en la capa lingüística.

Es relevante ahora porque ataca un nicho poco cubierto por los modelos generalistas: la generación de ficción serializada en chino con control narrativo fino. El autor publica además cuantizaciones GGUF oficiales (Q4_K_M, Q6_K, Q8_0) y una versión imatrix de terceros, lo que permite ejecutarlo en una única GPU de 24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Gemma 4; ajuste fino del modelo base google/gemma-4-31B |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan max-model-len 8192 |
| Tipos de cuantizacion | BF16 (original); GGUF Q4_K_M, Q6_K y Q8_0; GGUF imatrix de terceros (bartowski) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorios separados |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Gemma 4, que en esta versión incluye capacidades multimodales de entrada imagen-texto. El ajuste fino congela el módulo de visión y el vocabulario convencional, y entrena únicamente adaptadores LoRA sobre la capa lingüística (r=32, alpha=64) junto con los embeddings de seis tokens de control de diálogo de Gemma 4. La primera fase es un SFT en BF16 con LoRA que cubre continuación multirretorno, escritura de prosa a partir de esquemas detallados, expansión de borradores coloquiales, desarrollo de esquemas gruesos y verificación de consistencia entre estados narrativos previos y posteriores.

La segunda fase aplica DPO más RPO con ejemplos negativos específicos: incoherencias físicas de corto alcance, muletillas típicas de IA, añadidos argumentales gratuitos y comparativas de segmentación por líneas en blanco, cubriendo tanto el modo con razonamiento activado como desactivado. El principio de datos declarado es que ninguna supervisión de prosa proviene de destilación de otros modelos: todo el texto narrativo procede de autores humanos chinos, complementado con datos de lógica y comprensión lectora en chino, sin datos de código. El modelo conserva el doble modo de Gemma 4 de pensamiento activado o desactivado mediante el parámetro enable_thinking.

## Capacidades

- Generación de prosa narrativa en chino a partir de esquemas detallados, esquemas gruesos, borradores coloquiales o texto previo.
- Expansión de borradores toscos manteniendo las restricciones físicas y de escena indicadas por el usuario.
- Continuación multirretorno con verificación del estado previo de personajes y escenario.
- Modo de razonamiento activado (enable_thinking=True): el modelo planifica en un bloque de etiquetas think el orden de los nodos del esquema antes de escribir el cuerpo.
- Modo sin razonamiento (enable_thinking=False) para continuación directa, no recomendado en tareas de expansión.
- Comprensión lectora y razonamiento lógico básico en chino, mantenidos mediante datos mixtos durante el entrenamiento.
- Entrada de imágenes heredada de la arquitectura Gemma 4, aunque el módulo de visión no fue ajustado.
- No incluye entrenamiento en código ni capacidades de tool calling o function calling documentadas.
- Soporte de despliegue en transformers, vLLM, llama.cpp, Ollama y LM Studio con la plantilla de chat oficial de Gemma 4 (eos_token_id: [1, 106]).

## Casos de uso

- Serialización de novelas web: dado un esquema de capítulo con puntos de anclaje argumentales, el modelo produce un capítulo completo de 1.500 a 2.000 caracteres chinos con max_new_tokens=4096, manteniendo la continuidad de personajes y escenario entre capítulos.
- Expansión de borradores de autor: un escritor entrega un borrador coloquial con la secuencia de acciones y el modelo lo convierte en prosa publicable, respetando las restricciones físicas indicadas (por ejemplo, un personaje con un brazo amputado).
- Corrección de coherencia narrativa: el modo con razonamiento activado revisa el estado previo de la escena y detecta contradicciones antes de redactar, útil en equipos de edición que trabajan con manuscritos largos.
- Generación de escenas de acción con restricciones físicas explícitas: el ajuste DPO con ejemplos negativos de incoherencia física reduce errores como personajes que usan un miembro amputado, un problema frecuente en modelos generalistas.
- Escritura asistida en estudios de contenido web: pipelines de generación por lotes con vLLM (max-model-len 8192) para producir capítulos diarios de ficción serializada a partir de esquemas almacenados en base de datos.
- Despliegue local para autores individuales: la cuantización Q4_K_M (unos 19 GB) permite ejecutar el modelo en una GPU de 24 GB o en un Mac con 32 GB de memoria unificada, sin depender de servicios en la nube.
- Investigación sobre estilos narrativos: al no contener destilación de otros modelos, sirve como base para estudiar preferencias humanas en prosa china mediante DPO con corpus propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye dos muestras cualitativas de generación directa (expansión de borrador y continuación con restricción física) sin métricas automáticas ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB de pesos, por lo que requiere al menos una GPU de 80 GB (A100 80 GB, H100 80 GB) o reparto en varias GPU con device_map="auto".
- Cuantización Q8_0: en torno a 33 GB, apta para una A100 40 GB o dos GPU de 24 GB.
- Cuantización Q6_K: en torno a 25-26 GB, al límite de una GPU de 24 GB.
- Cuantización Q4_K_M: unos 19 GB, según la model card; cabe en una RTX 3090 o RTX 4090 de 24 GB y en un Mac con 32 GB de memoria unificada.
- Opciones de despliegue: transformers (dtype bfloat16), vLLM (con --reasoning-parser gemma4), llama.cpp (llama-server con --jinja -ngl 99 -c 8192), Ollama y LM Studio.
- Parámetros de inferencia recomendados: temperature 0.75, top_p 0.92, top_k 50, repetition_penalty 1.05, max_new_tokens 4096.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanWrite-Preview-31B | 31,27 mil millones | no disponible (ejemplos a 8192) | Ficción web en chino, ajuste desde base Gemma 4 | apache-2.0 | Hugging Face, GGUF oficial e imatrix |
| google/gemma-4-31B (base) | 31,27 mil millones | no disponible | Modelo base multimodal generalista | licencia Gemma | Hugging Face |
| Modelos conversacionales generalistas de ~30B | variable | variable | Asistente general con RLHF | variable | variable |

La comparación cuantitativa con alternativas de la misma categoría (ajustes especializados en escritura creativa en chino) no está disponible en la información proporcionada. La diferencia documentada frente al modelo base es el ajuste SFT con LoRA más DPO/RPO sobre prosa humana, la congelación del módulo de visión y la eliminación de datos de código del entrenamiento.

## Limitaciones y advertencias

- Modelo en fase preview: el autor anuncia una versión CanWrite-Preview-2 con datos y pipeline de evaluación renovados, por lo que el comportamiento actual puede cambiar.
- Sesgos: al entrenarse con novelas web chinas de autores humanos, puede reproducir tópicos, estereotipos de género y convenciones del género 网文 sin filtro explícito documentado.
- Riesgo de alucinación narrativa: el autor reconoce casos de incoherencia física o de sentido común y solicita reportes en el foro de discusión para incorporarlos al conjunto de datos.
- Con el razonamiento desactivado, el modelo tiende a tratar la tarea de expansión como continuación directa del texto, lo que degrada el resultado; el modo con razonamiento es obligatorio para expansión.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado ni respaldado por el entrenamiento.
- Sin datos de código ni herramientas de function calling; no es adecuado para tareas de programación o agentes.
- La longitud de contexto efectiva no se declara en la model card; los ejemplos de despliegue limitan a 8192 tokens, insuficiente para novelas completas, por lo que la continuidad depende de resúmenes externos.
- Licencia apache-2.0 declarada por el autor, pero al derivar de google/gemma-4-31B conviene verificar las condiciones de la licencia Gemma del modelo base antes de un uso comercial.
- No se han publicado evaluaciones automáticas, por lo que las afirmaciones de calidad se basan en muestras cualitativas seleccionadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MochiC/CanWrite-Preview-31B
- GGUF oficial: https://huggingface.co/MochiC/CanWrite-Preview-31B-GGUF
- GGUF imatrix de bartowski: https://huggingface.co/bartowski/MochiC_CanWrite-Preview-31B-GGUF
- Foro de discusión y reporte de casos: https://huggingface.co/MochiC/CanWrite-Preview-31B/discussions
- Modelo base: https://huggingface.co/google/gemma-4-31B
