# HwanChang0106/Qwen3.5-27B-SkillUse-full-SFT-2ep

## Resumen

Qwen3.5-27B-SkillUse-full-SFT-2ep es un ajuste fino supervisado (SFT) de parámetros completos del modelo Qwen/Qwen3.5-27B, publicado por el usuario HwanChang0106 en Hugging Face. El entrenamiento se ha orientado a habilidades de uso de herramientas (tool-use) y comportamiento de agente, con la etiqueta "opencode" como referencia al entorno o conjunto de datos empleado. El checkpoint corresponde a la época 2 (paso 351) de un entrenamiento de dos épocas.

El modelo conserva la arquitectura, el tokenizador, la plantilla de chat y el codificador de visión del modelo base; solo se han actualizado los pesos del modelo de lenguaje. Con 27.781.427.952 parámetros totales (aproximadamente 27,8 mil millones), una ventana de contexto de hasta 262.144 tokens y soporte multimodal de entrada imagen-texto, está pensado para flujos de agentes que combinan razonamiento, llamadas a herramientas y entrada visual.

Su relevancia radica en que demuestra un pipeline de SFT completo sobre un modelo de 27B con contexto muy largo usando Megatron-Bridge, y en que el resultado se puede servir directamente con vLLM o SGLang usando los parsers de razonamiento y de tool calling de la familia Qwen3. La licencia Apache 2.0 heredada del base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5, con codificador de visión y cabeza MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (longitud máxima de entrenamiento, sin truncamiento) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible en los metadatos del Hub |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-27B) |
| Formato de pesos | safetensors (librería transformers; tamaño del repo 55,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B y aplica un ajuste fino supervisado de parámetros completos durante 2 épocas (351 pasos de optimizador). Se entrenaron únicamente los pesos del modelo de lenguaje; el codificador de visión y la cabeza MTP se copiaron sin cambios del modelo base. El entrenamiento usó 16 muestras por paso en formato empaquetado sin padding, una longitud máxima de 262.144 tokens sin truncamiento, tasa de aprendizaje máxima de 1e-5 con decaimiento coseno hasta 0, calentamiento lineal de 11 pasos (3 %), optimizador AdamW (β = 0,9 y 0,999, ε = 1e-8, weight decay 0), recorte de gradiente de norma global 1,0 y precisión bf16 mixta con pesos maestros, reducción de gradientes y estado de Adam en fp32. La pérdida se calculó solo sobre los tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y el token de fin de turno), promediada sobre todos esos tokens en el lote global. Semilla 1234, con rebarajado en cada época.

El entrenamiento se ejecutó con Megatron-Bridge 0.7.1 y Megatron-Core 0.20.1 sobre 16 GPU GH200 con paralelismo de tensor 4, paralelismo de contexto 4 y paralelismo de datos 1, con recomputación completa de activaciones, y duró 6 horas y 44 minutos. La pérdida media fue de 0,7468 en la época 1 (último paso: 0,7330) y de 0,6308 en la época 2 (último paso: 0,5654), partiendo de 1,0186 en el paso 1. No se documenta el volumen de tokens de entrenamiento ni la composición del dataset, más allá de la etiqueta "opencode" y las etiquetas agent, tool-use y sft.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con soporte de modo de razonamiento mediante etiquetas think y parser `qwen3` en vLLM.
- Llamada a herramientas y funciones (tool calling / function calling), con parser dedicado `qwen3_coder` y opción `--enable-auto-tool-choice` en vLLM.
- Comportamiento de agente y razonamiento multi-paso, reforzado específicamente mediante el SFT orientado a tool-use.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y el codificador de visión se conserva del modelo base.
- Capacidades multilingües: no disponibles en los metadatos; dependen del modelo base Qwen3.5-27B.
- Cabeza MTP (multi-token prediction) heredada del base, utilizable para decodificación especulativa si el runtime la soporta.
- Contexto largo de hasta 262.144 tokens, adecuado para repositorios, documentos extensos y sesiones de agente prolongadas.

## Casos de uso

- Agentes de programación autónomos: el modelo puede operar bucles de edición de código con llamadas a herramientas (lectura de ficheros, ejecución de comandos, parches) gracias al SFT específico en tool-use y a su contexto de 262.144 tokens, que permite mantener en memoria repositorios completos.
- Asistentes de terminal y CLI (estilo opencode): integrado mediante vLLM con `--tool-call-parser qwen3_coder`, puede interpretar instrucciones en lenguaje natural y traducirlas en invocaciones de herramientas estructuradas dentro de un flujo de desarrollo.
- Atención al cliente automatizada con contexto largo: la ventana de 262.144 tokens permite arrastrar historiales extensos, documentación de producto y estado de cuenta sin resumir, manteniendo coherencia en conversaciones multi-turno.
- Análisis de documentos e imágenes combinados: al conservar el codificador de visión, puede extraer información de capturas, diagramas o formularios y encadenar esa información con llamadas a herramientas para consultar bases de datos o APIs.
- Automatización de pipelines de CI/CD con razonamiento: el modo de razonamiento con etiquetas think y el parser `qwen3` permiten separar la traza de razonamiento de la respuesta final, útil para auditar decisiones en tareas de diagnóstico de fallos.
- Evaluación de agentes y generación de datos sintéticos de tool-use: el checkpoint sirve como generador de trayectorias de agente para destilar o comparar políticas en entornos simulados.
- Búsqueda y síntesis sobre corpus extensos: con 262.144 tokens de contexto puede procesar libros técnicos, expedientes o documentación legal en una sola pasada sin chunking agresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo de pesos (27,8B parámetros × 2 bytes), más caché KV; con contexto de 262.144 tokens la caché KV puede añadir decenas de GB según el batch y la configuración, por lo que se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: H100 80 GB, H200, GH200 o A100 80 GB para bf16 con contexto largo; para cuantización a 8 bits, GPUs de 40-48 GB; para 4 bits, GPUs de 24-32 GB.
- Cabe en GPU de consumo: en cuantización de 4 bits (aproximadamente 14-16 GB de pesos) puede caber en RTX 4090 (24 GB) o RTX 3090, siempre con contexto reducido; en bf16 no cabe en GPUs de consumo.
- Opciones de despliegue: vLLM (`vllm serve <repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`), SGLang y transformers; el autor indica que el checkpoint carga exactamente igual que el modelo base.
- Latencia y throughput: no disponibles; el entrenamiento se realizó con 16 GH200, TP4 y CP4, lo que sugiere que el contexto completo requiere paralelismo de contexto en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-SkillUse-full-SFT-2ep | 27,8B | 262.144 tokens | SFT de tool-use y agente sobre Qwen3.5-27B | Apache 2.0 | Hugging Face (17 descargas, 0 likes) |
| Qwen/Qwen3.5-27B (base) | 27,8B | no disponible en esta ficha | Modelo base multimodal sin SFT específico de agente | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la única comparación fiable es frente al modelo base, del que hereda arquitectura, tokenizador y plantilla de chat, diferenciándose únicamente por el SFT de dos épocas orientado a tool-use.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-27B hereda los sesgos del modelo base y de los datos de SFT, que no se detallan.
- Riesgo de alucinación: no se han publicado evaluaciones; el SFT sobre trayectorias de tool-use puede incrementar la tendencia a invocar herramientas de forma innecesaria o a inventar parámetros si el prompt no está bien estructurado.
- Limitaciones de contexto e idioma: el contexto máximo de entrenamiento es 262.144 tokens, pero no se documenta el rendimiento efectivo a esa longitud; los idiomas soportados no están disponibles en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-27B y de los datos de entrenamiento no documentados.
- Caveats para producción: el modelo tiene 17 descargas y 0 likes, sin benchmarks publicados ni evaluación independiente; el repositorio ocupa 55,6 GB y requiere hardware de gama alta para bf16 con contexto largo; el autor no documenta el dataset de SFT ni el volumen de tokens, lo que dificulta reproducir o auditar el ajuste.
- El codificador de visión y la cabeza MTP no se entrenaron, por lo que las capacidades visuales y de predicción multi-token son las del modelo base sin mejora específica.

## Enlaces

- Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.5-27B-SkillUse-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de Megatron-Bridge (framework de entrenamiento citado): https://github.com/NVIDIA/Megatron-Bridge
- Repositorio de Megatron-Core (framework de entrenamiento citado): https://github.com/NVIDIA/Megatron-LM
- vLLM (runtime de despliegue recomendado): https://github.com/vllm-project/vllm
- SGLang (runtime de despliegue alternativo): https://github.com/sgl-project/sglang
