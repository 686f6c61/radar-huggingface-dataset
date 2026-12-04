# mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1 es un modelo de lenguaje de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) desarrollado por mr-andrey-isachenko y distribuido en formato GGUF por mradermacher. Se construye sobre la base de Qwen2.5 y se presenta como un modelo de tipo "unslop", "abliterated" y "uncensored", orientado a tareas agénticas, uso de herramientas (tool-use) y generación de código. La model card lo etiqueta explícitamente con términos como "agentic", "tool-use", "coding" y "conversational", lo que indica que su ajuste fino está pensado para flujos de trabajo con agentes y llamadas a funciones.

El modelo se ha afinado mediante GRPO (Group Relative Policy Optimization) sobre un conjunto de datasets propios del autor, entre los que figuran Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Estos nombres sugieren un entrenamiento centrado en el contraste de respuestas, la evaluación tipo arena y el razonamiento sobre incidentes SQL. La variante GGUF que nos ocupa es una conversión estática del modelo original en safetensors, publicada bajo licencia Apache 2.0 y con soporte declarado para inglés, chino y ruso.

Su relevancia actual radica en que ofrece un modelo de 32B con contexto heredado de la familia Qwen2.5 (longitud de contexto no especificada en la información disponible), cuantizado en múltiples formatos GGUF para su despliegue en hardware de consumo, y con un enfoque explícito en eliminar el "slop" (respuestas genéricas o excesivamente cautelosas) y en habilitar comportamientos agénticos sin las restricciones típicas de los modelos alineados de forma conservadora.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5), según tags del modelo |
| Parámetros totales | 32.763.876.352 (≈32,8B) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); también disponibles cuantizaciones con imatrix en el repo i1 |
| Idiomas soportados | en, zh, ru (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen2.5, con 32,8 mil millones de parámetros totales. No se trata de un modelo MoE, por lo que todos los parámetros están activos en cada paso de inferencia. La model card no detalla el número de capas, dimensiones ocultas ni la composición exacta del dataset de preentrenamiento, más allá de indicar que parte de Qwen2.5. El ajuste fino se realizó con GRPO, una técnica de optimización de políticas que se ha popularizado para el entrenamiento de razonamiento y comportamiento agéntico, y se apoyó en tres datasets propios: Tenet-Contrast-TriAnchor (probablemente orientado a contrastar respuestas ancla), Tenet-Unslop-Arena-Bench (evaluación tipo arena para eliminar respuestas de baja calidad) y Tenet-Incident-SQL-RLVR (razonamiento verificable con recompensa sobre incidentes SQL).

El modelo se describe como "abliterated" y "uncensored", lo que implica que se han aplicado técnicas de abliteración para reducir los rechazos y el comportamiento excesivamente cauteloso heredado del alineamiento original. Los tags incluyen "fp8" y "vllm", lo que sugiere que existe una variante en FP8 optimizada para vLLM, aunque este repo concreto es GGUF. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales más allá del GRPO mencionado.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en respuestas directas y sin "slop" (evitando evasivas y muletillas).
- Razonamiento agéntico y multi-step reasoning, según los tags "agentic" y "tool-use".
- Soporte de tool calling / function calling, orientado a integración con APIs y pipelines.
- Generación de código y tareas de programación, incluyendo razonamiento sobre SQL (dataset Tenet-Incident-SQL-RLVR).
- Capacidades multilingües en inglés, chino y ruso.
- Comportamiento "uncensored" / "abliterated": menor tasa de rechazos ante peticiones que los modelos alineados de forma conservadora rechazarían.
- No se ha confirmado soporte de visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Agentes autónomos de resolución de incidencias: el modelo puede encadenar pasos de diagnóstico, consulta de herramientas y generación de SQL correctivo, aprovechando su entrenamiento específico en Tenet-Incident-SQL-RLVR para tareas de post-mortem y reparación de datos.
- Asistente de atención al cliente multi-turno: su naturaleza conversacional y su menor tasa de rechazos permiten gestionar diálogos largos y consultas delicadas sin respuestas evasivas, aunque requiere supervisión por la falta de datos de contexto.
- Generación de código en producción: con soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar diffs, siempre que se valide la salida.
- Automatización de flujos RPA con llamadas a funciones: su orientación agentic y tool-use lo hace adecuado para orquestar APIs, consultar bases de datos y ejecutar acciones encadenadas en entornos controlados.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (20,0 GB) y Q4_K_S (18,9 GB) permiten ejecutarlo en GPUs de 24 GB (RTX 3090/4090) o en configuraciones con offloading a CPU, lo que facilita prototipado y uso personal.
- Investigación sobre alineamiento y abliteración: al ser un modelo "uncensored" con licencia Apache 2.0, sirve como base para estudiar el efecto de la abliteración en el comportamiento y para experimentos de red-teaming controlados.
- Procesamiento multilingüe en inglés, chino y ruso: útil para equipos que necesiten un único modelo para documentación técnica o soporte en esos tres idiomas, sin depender de traducciones intermedias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ≈12,4 GB; Q3_K_S ≈14,5 GB; Q3_K_M ≈16,0 GB; Q3_K_L ≈17,3 GB; IQ4_XS ≈18,0 GB; Q4_K_S ≈18,9 GB; Q4_K_M ≈20,0 GB; Q5_K_S ≈22,7 GB; Q5_K_M ≈23,4 GB; Q6_K ≈27,0 GB; Q8_0 ≈34,9 GB.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 3090 o RTX 4090 con 24 GB es suficiente; para Q6_K y Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada con 48 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q3 o Q2, con pérdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para la variante FP8 del modelo base, vLLM. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 (este) | 32,8B | No disponible | Apache 2.0 | GGUF, safetensors | Ajuste GRPO, abliterated, agentic |
| Qwen2.5-32B-Instruct | 32,8B | 128K (según documentación oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Base alineada, sin abliteración |
| Gemma-2-27B-it | 27B | 8K | Gemma license | safetensors, GGUF | Menor tamaño, contexto más corto |
| Mistral-Small-24B-Instruct | 24B | 32K | Apache 2.0 | safetensors, GGUF | Menor tamaño, sin enfoque uncensored |

La comparativa se basa en datos públicos de las familias respectivas; no se dispone de benchmarks directos de Tenet frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "abliterated" y "uncensored", puede generar contenido que modelos alineados rechazarían; requiere filtros y supervisión en producción.
- Riesgo de alucinación inherente a los modelos de 32B, especialmente en tareas de razonamiento complejo o SQL, donde una salida incorrecta puede tener consecuencias graves.
- La longitud de contexto no está especificada en la información disponible; no se debe asumir la ventana de 128K de Qwen2.5 sin verificación.
- Idiomas soportados limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está garantizado ni documentado.
- Licencia Apache 2.0 permite uso comercial, pero el carácter uncensored puede incumplir políticas de plataformas o normativas sectoriales; revisar antes de desplegar.
- Los datasets de entrenamiento son propios del autor y no están auditados de forma independiente; posible presencia de sesgos no documentados.
- No hay benchmarks publicados que respalden las afirmaciones de rendimiento; validar con evaluación propia antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen2.5-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
