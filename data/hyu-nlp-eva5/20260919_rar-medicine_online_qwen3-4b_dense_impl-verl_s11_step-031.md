# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-031

## Resumen
Este checkpoint es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario hyu-nlp-eva5 y publicado el 28 de diciembre de 2026. Forma parte de una ejecución experimental denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, orientada al dominio de la medicina y con un esquema de entrenamiento denominado "online rubrics". Se trata de un checkpoint denso intermedio (step 31) con 4.022.468.096 parámetros en pesos completos según los metadatos del Hub.

El modelo se distribuye en formato safetensors en BF16 para inferencia y se acompaña de un directorio `original_checkpoint/` con los ficheros nativos de veRL (solo parámetros). El tamaño total del repositorio es de 25,7 GB. Es un artefacto de investigación de carácter intermedio, con licencia Apache 2.0 heredada del modelo base, y el autor indica explícitamente "research use only".

Su relevancia es limitada dado que se trata de un paso intermedio de una fase de entrenamiento y no de un release consolidado; aun así, permite a investigadores reproducir o inspeccionar el efecto del entrenamiento con Thirúsculas online en el dominio médico sobre el base Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507); arquitectura exacta no detallada en la información disponible |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la card; la card indica que el modelo raíz es BF16. Se puede cuantizar a 8 bits, 4 bits, etc. de forma estándar con las herramientas habituales, pero no se documentan cuantizaciones oficiales |
| Idiomas soportados | No disponible (heredados del base Qwen3-4B-Instruct-2507, que soporta múltiples idiomas, pero sin confirmación en esta card) |
| Licencia | Apache 2.0 (heredada del base), con la advertencia "research use only" del autor |
| Formato de pesos | safetensors (BF16) y checkpoint original veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo es un ajuste fino denso de Qwen/Qwen3-4B-Instruct-2507, un transformer de 4 mil millones de parámetros. La card no detalla la arquitectura interna ni los datos de entrenamiento. Se sabe que el entrenamiento se ha realizado con veRL (framework de RL para LLMs) en una ejecución denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, lo que sugiere una fase de refuerzo con recompensas basadas en rúbricas online aplicadas al dominio médico.

El checkpoint corresponde al paso 31 ("step-031") de dicha fase, por lo que no es un modelo final. No se informa del número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como DPO o RLHF adicionales más allá del esquema "online rubrics" implícito en el nombre. El directorio `original_checkpoint/` permite inspeccionar los parámetros tal como los generó veRL.

## Capacidades
Al ser un fine-tune de Qwen3-4B-Instruct-2507, se espera que herede capacidades genéricas de generación de texto, razonamiento, código y matemáticas, además de un ajuste hacia el dominio médico. Sin embargo, la card no documenta explícitamente las capacidades del checkpoint, por lo que deben tratarse como no verificadas:

- Generación de texto conversacional (según pipeline_tag `text-generation` y tag `conversational`).
- Razonamiento de dominio médico (implícito por el identificador `rar-medicine`).
- Soporte de tool calling / function calling: presumiblemente heredado del base, no confirmado en la card.
- Capacidades de agente y razonamiento multi-paso: presumiblemente heredadas, no confirmadas.
- Capacidades multilingües: presumiblemente heredadas del base, no confirmadas.
- Modo de razonamiento con etiquetas think: Qwen3 lo soporta habitualmente, pero no se confirma en esta card.

## Casos de uso
Dado que es un checkpoint de investigación intermedio, los casos de uso son fundamentalmente de evaluación y experimentación, no de producción:

- Investigación en entrenamiento con rúbricas online: utilizar este checkpoint (junto con `original_checkpoint/`) para reproducir o continuar la fase de refuerzo con recompensas basadas en rúbricas y comparar el comportamiento frente a otros pasos de la ejecución.
- Evaluación de modelos médicos de dominio: analizar cómo el ajuste con rúbricas médicas afecta a la precisión y coherencia en preguntas y respuestas clínicas, comparando contra el base Qwen3-4B-Instruct-2507.
- Estudio de degradación durante fases de RL: al ser un paso intermedio (step 31), permite trazar la evolución de capacidades genéricas (código, matemáticas) a lo largo del entrenamiento para detectar olvidos catastróficos.
- Experimentos con veRL: cargar el layout `original_checkpoint/` en el framework veRL para reanudar entrenamientos o realizar análisis de gradientes y recompensas.
- Base para posteriores ajustes: usar este checkpoint como punto de partida para fine-tuning supervisado o DPO en aplicaciones médicas específicas de investigación.
- Benchmarking de modelos de 4B en dominio sanitario: incluirlo en comparativas internas de laboratorio frente a otros Qwen3-4B fine-tunes para calibrar el efecto del esquema online rubrics.

No se recomienda su uso en producción por la advertencia expresa del autor ("research use only") y su carácter de checkpoint intermedio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones clínicas.

## Requisitos de hardware
- VRAM estimada en BF16: ~8 GB para los 4,02 mil millones de parámetros (más overhead de activaciones y KV cache, típicamente 10-12 GB en contexto moderado).
- VRAM estimada en FP8: ~5-6 GB; en 4 bits (NF4/GPTQ): ~3-4 GB de pesos, más overhead.
- GPU recomendadas para BF16 sin cuantizar: A100 40GB, H100, L40S, A6000 o una RTX 4090 (24 GB) para contexto corto.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16 con contexto moderado), RTX 4080/4070 Ti Super (16 GB) en BF16 con contexto limitado o cuantizado a 8 bits, y RTX 3090/3080 (10-24 GB) en cuantizaciones de 8/4 bits.
- Opciones de despliegue: transformers (soporte nativo y TGI por tags); llama.cpp, Ollama y vLLM si se convierten los pesos a GGUF o se usa safetensors (los tres soportan Qwen3). No se documentan pesos GGUF ni cuantizaciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + online rubrics medicina, step 31) | 4,02B (denso) | No disponible | No publicado | Apache 2.0 + "research use only" | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B (denso) | No indicada aquí | Benchmarks oficiales publicados por Qwen | Apache 2.0 | Hugging Face |
| Otros fine-tunes médicos de Qwen3-4B | 4B (denso) | Variable | No disponible | Variable (habitualmente Apache 2.0) | Hugging Face |

Dado que el autor no publica métricas, la comparativa se limita a características estructurales. El modelo base Qwen/Qwen3-4B-Instruct-2507 es la referencia natural para medir la contribución del ajuste, pero los resultados comparativos deberán obtenerse mediante evaluación propia.

## Limitaciones y advertencias
- Checkpoint intermedio (step 31) de una fase de entrenamiento; no es un modelo final ni validado.
- Advertencia "research use only" en la card, a pesar de la licencia Apache 2.0 heredada del base; conviene aclarar con el autor antes de cualquier uso comercial.
- Capacidades específicas y resultados no documentados: no hay benchmarks ni ejemplos de uso en la card.
- El modelo está ajustado al dominio médico, pero no se garantiza la precisión clínica ni la ausencia de alucinaciones en contenido sanitario; no debe usarse como herramienta de asesoramiento médico real.
- Idio-mas e idiomas soportados no confirmados (aunque se espera el multilingüismo de Qwen3).
- Al ser un fine-tune experimental con rúbricas online, puede presentar olvidos en capacidades fuera del dominio objetivo (riesgo de olvido catastrófico parcial).
- Sesgos: no documentados; se heredan los del base Qwen3-4B-Instruct-2507 y los del dataset específico, desconocido.
- La card no indica la longitud de contexto efectiva tras el ajuste; no asumir la del base sin verificarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-031
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (mencionado en la card, sin URL explícita): no disponible en la información proporcionada.
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
