# empiriolabsai/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje y vision de tipo causal con codificador visual, desarrollado por Qwen (Alibaba). El repositorio analizado, `empiriolabsai/Qwen3.5-4B`, es un espejo sin modificaciones del modelo original publicado en `Qwen/Qwen3.5-4B`, con todos los archivos idénticos en nombre, tamano y SHA-256. La autoría intelectual y tecnica corresponde integramente a Qwen.

El modelo integra una base multimodal unificada mediante entrenamiento de fusion temprana sobre tokens multimodales, y emplea una arquitectura hibrida eficiente que combina Gated Delta Networks (atencion lineal) con atencion con compuertas y una red feed-forward, organizada en un patron repetido de 8 bloques. Cuenta con 4.659.865.088 parametros totales y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

Su relevancia actual radica en que ofrece capacidades de razonamiento, codigo, agentes y comprension visual en un tamano de 4B, con soporte declarado para 201 idiomas y dialectos, licencia Apache 2.0 y compatibilidad con los principales motores de inferencia (Transformers, vLLM, SGLang, KTransformers). Esto lo posiciona como una opcion ligera y desplegable para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador visual; hibrida de Gated DeltaNet (atencion lineal) + Gated Attention + FFN |
| Parametros totales | 4.659.865.088 (4B) |
| Parametros activos | no disponible (no se declara como MoE en la model card) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otros datos tecnicos declarados: dimension oculta 2560; embedding de tokens 248.320 (con padding, atado a la salida LM); 32 capas; layout oculto 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); Gated DeltaNet con 32 cabezas de atencion lineal para V y 16 para QK, dimension de cabeza 128; Gated Attention con 16 cabezas para Q y 4 para KV, dimension de cabeza 256, dimension RoPE 64; FFN con dimension intermedia 9216; entrenado con MTP (multi-token prediction) multi-paso.

## Arquitectura y entrenamiento

El modelo combina un codificador visual con un decodificador de lenguaje causal. La columna vertebral del lenguaje emplea una arquitectura hibrida: por cada bloque de atencion con compuertas (Gated Attention) hay tres bloques de Gated DeltaNet, una forma de atencion lineal que reduce el coste computacional en contextos largos. La red feed-forward tiene dimension intermedia de 9216 y el modelo se entrena con prediccion multi-token (MTP) en varios pasos, lo que puede acelerar el entrenamiento y la decodificacion.

Segun la model card, el entrenamiento se realizo en dos fases (pre-entrenamiento y post-entrenamiento) e incluye fusion temprana sobre tokens multimodales, lo que permite paridad con la generacion Qwen3 y superar a modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Tambien se menciona un escalado de aprendizaje por refuerzo (RL) sobre entornos multiagente con distribuciones de tareas progresivamente complejas, y una infraestructura de entrenamiento asincrona para orquestacion de agentes a gran escala. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Comprension de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas visuales junto con texto.
- Generacion de codigo y resolucion de tareas de matematicas y STEM.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante RL en entornos multiagente.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados.
- Compatibilidad con tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque las capacidades de agente y el formato de chat de la familia Qwen lo sugieren; debe verificarse en la documentacion oficial.
- Modo de razonamiento (thinking): la model card no lo detalla para esta variante concreta; debe confirmarse en la documentacion oficial.
- Compatibilidad con Transformers, vLLM, SGLang y KTransformers.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens nativos) sin perder el hilo de la conversacion ni de los documentos adjuntos.
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text, puede procesar facturas, capturas de pantalla o formularios escaneados y extraer informacion estructurada en un solo paso.
- Generacion de codigo en produccion: su tamano de 4B y su compatibilidad con vLLM y SGLang permiten desplegarlo en pipelines de CI/CD o asistentes de codigo con baja latencia y coste contenido.
- Agentes autonomos: las capacidades de razonamiento multi-paso y el entrenamiento con RL en entornos multiagente lo hacen adecuado para orquestar tareas encadenadas con llamadas a herramientas.
- Razonamiento STEM y tutoria educativa: su rendimiento en MMLU-Pro (79,1) y su soporte de matematicas permiten usarlo como asistente de resolucion de problemas paso a paso.
- Despliegue multilingue: con 201 idiomas declarados, sirve para atencion y traduccion en mercados regionales sin necesidad de modelos especificos por idioma.
- Procesamiento de contextos extensos: analisis de contratos, bases de codigo o historiales largos gracias a la extension de contexto hasta 1.010.000 tokens.
- Asistente multimodal en dispositivos: su tamano de 4B permite cuantizarlo y ejecutarlo en GPUs de consumo para prototipos y demos.

## Benchmarks y rendimiento

Resultados de la model card (seccion de lenguaje; la tabla original esta truncada en la informacion proporcionada, por lo que solo se reproducen los valores disponibles):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible |

El resto de resultados de benchmarks (codigo, matematicas, vision, agentes) no estan disponibles en la informacion proporcionada, ya que la tabla de la model card aparece cortada. No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa segun el tamano (4,66B parametros), en precision completa (fp16/bf16) se requieren aproximadamente 9,3 GB solo para pesos; en cuantizacion de 8 bits en torno a 5 GB, y en 4 bits en torno a 3 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, GPUs de 24 GB (RTX 4090, A10G, L4) cubren fp16 con holgura; GPUs de 80 GB (A100, H100) permiten contextos muy largos y mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 16-24 GB en fp16 y en tarjetas de 8-12 GB con cuantizacion, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers (segun la model card). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | 4,66B | 262.144 (ext. 1.010.000) | 79,1 | Apache 2.0 | Hugging Face (original y espejo) |
| Qwen3.5-9B | no disponible (9B nominal) | no disponible | 82,5 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B (nominal) | no disponible | 74,8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (nominal, MoE A3B) | no disponible | 80,9 | no disponible | Hugging Face |

Qwen3.5-4B supera a GPT-OSS-20B en MMLU-Pro (79,1 frente a 74,8) con un numero de parametros mucho menor, y queda por debajo de Qwen3.5-9B (82,5) y de Qwen3-30BA3B-Thinking-2507 (80,9), lo cual es coherente con su menor tamano. No se dispone de datos de contexto ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; como todo modelo entrenado con datos web, puede reproducir sesgos de genero, culturales o regionales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe asumirse el riesgo habitual en modelos generativos, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: aunque se declaran 262.144 tokens nativos y 201 idiomas, el rendimiento real puede degradarse en contextos muy largos o en idiomas de bajos recursos; no hay evaluaciones por idioma en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar el archivo LICENSE enlazado en el repositorio original.
- Caveat de produccion: este repositorio es un espejo no oficial mantenido por `empiriolabsai`; para produccion se recomienda usar el repositorio original `Qwen/Qwen3.5-4B` y verificar la integridad de los pesos.
- Faltan datos oficiales sobre cuantizacion, tool calling y modo thinking para esta variante concreta; deben confirmarse en la documentacion oficial antes de disenar un sistema en produccion.

## Enlaces

- Repositorio espejo: https://huggingface.co/empiriolabsai/Qwen3.5-4B
- Repositorio original: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
