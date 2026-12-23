# eyes-ml/Muse-Glimmer-1.5-30B-INT4-assistant

## Resumen

Muse-Glimmer-1.5-30B-INT4-assistant es el drafter DFlash-2 empaquetado en INT4 para decodificación especulativa del modelo Muse-Glimmer-1.5-30B-INT4, publicado por eyes-ml (repositorio derivado del modelo base de Meta Superintelligence Labs, con licencia Apache 2.0). No es un modelo generativo independiente: es el componente auxiliar que propone tokens candidatos para acelerar la inferencia del LLM principal sin alterar su distribución de salida.

El modelo base Muse Glimmer 1.5 es un transformer causal denso de ~29,6B parámetros (incluyendo un encoder de percepción ViT-G/14 de ~1,8B) con contexto de 1M+ tokens, atención híbrida local/global (ventana deslizante de 2048, patrón [Local, Local, Local, Global]), GQA 32/2 y soporte multimodal de entrada (texto, imagen y vídeo). El drafter DFlash-2 tiene ~2,8B parámetros en 5 capas y se entrenó con QAT en W4A16 (INT4, grupo 256) sobre atención, MLP y proyección de características.

La relevancia de esta ficha es práctica: el repositorio ocupa 1,8 GB y contiene únicamente los pesos del drafter en safetensors, por lo que requiere el modelo base y un runtime con soporte de decodificación especulativa DFlash-2 (muse-inference u otros motores compatibles) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 para decodificacion especulativa (5 capas, ~2,8B parametros, QAT W4A16); el modelo base es un transformer causal denso con encoder de percepcion |
| Parametros totales | No disponible para el drafter en la informacion (el modelo base declara ~29,6B, incluido el encoder de vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el drafter; el modelo base soporta 1M+ tokens |
| Tipos de cuantizacion | INT4 W4A16 (grupo 256) en atencion, MLP y proyeccion de caracteristicas; sin cuantizacion de activaciones ni de KV cache en el drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene el drafter DFlash-2 del esquema INT4 (INT4w / INT8a) de Muse Glimmer 1.5. El drafter tiene ~2,8B parámetros distribuidos en 5 capas y se entrenó con QAT en W4A16 (pesos INT4 con grupo de cuantización de 256, activaciones de 16 bits) sobre las proyecciones de atención, las capas MLP y la proyección de características. No cuantiza activaciones ni KV cache, a diferencia del LLM principal, que usa INT4 asimétrico para pesos, INT8 simétrico dinámico por token para activaciones y KV cache INT4 asimétrico (grupo 32) en las 13 capas globales, manteniendo BF16/FP16 en las 39 capas locales con ventana deslizante de 2048.

El modelo base se entrenó con datos multimodales de fuentes públicas, datos de terceros e información de productos y servicios de Meta, con corte de conocimiento el 28 de febrero de 2026. La cuantización del conjunto (LLM, drafter y encoder de percepción) se obtuvo mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16; el encoder de percepción usa PTQ mixto (INT4 en q, k, o y MLP up-proj; INT8 en v y MLP down-proj; Q4_1/Q8_0 en GGUF). Según la model card, la variante INT4 presenta una pérdida media de precisión del 2,0% frente al modelo de precisión completa, frente al 1,3% de NVFP4.

## Capacidades

- Decodificación especulativa: propone tokens candidatos que el LLM principal verifica en paralelo, acelerando la generación en hardware local compatible.
- Integración con el LLM Muse-Glimmer-1.5-30B-INT4, que aporta generación de texto, razonamiento, código y matemáticas.
- Soporte multimodal de entrada en el modelo base: texto, imagen y vídeo (salida solo texto), con hasta 4096 tokens visuales por imagen.
- Capacidades agénticas y de uso de herramientas (tool calling) en el modelo base, con trazas de razonamiento y secuencias de llamadas más concisas que en la versión 1.0.
- Contexto extendido de 1M+ tokens en el modelo base para flujos de trabajo de código y agentes de larga duración.
- El drafter en sí no tiene capacidades generativas propias: su única función es la propuesta de tokens para el modelo principal.

## Casos de uso

- Aceleración de inferencia local del LLM Muse-Glimmer-1.5-30B-INT4: el drafter se carga junto al modelo principal en un runtime con soporte DFlash-2 para reducir la latencia por token en equipos de consumo compatibles con INT8/INT4.
- Asistentes de código en estación de trabajo: el modelo base con contexto de 1M+ tokens y tool calling permite mantener repositorios completos en contexto, y el drafter reduce el coste de generación en tareas de autocompletado y edición.
- Agentes multi-paso: el modelo base gestiona cadenas de llamadas a herramientas con trazas de razonamiento más cortas, y la decodificación especulativa amortigua el coste de las fases de generación de acciones.
- Procesamiento de documentos con imágenes: el encoder de percepción ViT-G/14 del modelo base permite extraer información de capturas, diagramas o páginas escaneadas (hasta 4096 tokens visuales por imagen) en flujos de extracción estructurada.
- Análisis de vídeo de corta duración: el modelo base acepta vídeo como entrada para resúmenes y preguntas sobre contenido visual, con la aceleración del drafter en la fase de texto.
- Despliegue en servidor HTTP local: el motor muse-inference expone un servidor local compatible con aplicaciones existentes, y el drafter INT4 permite servir el modelo en hardware sin tensor cores NVFP4 (Apple M5+, GPUs NVIDIA pre-Blackwell, AMD/Intel y CPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida media de precisión de las variantes cuantizadas frente al modelo BF16: 2,0% para INT4 y 1,3% para NVFP4.

## Requisitos de hardware

- VRAM del drafter: el repositorio ocupa 1,8 GB en safetensors, por lo que el drafter en INT4 W4A16 requiere aproximadamente 2 GB de memoria, además de la memoria del LLM principal (~29,6B parámetros en INT4) y del encoder de percepción.
- Hardware objetivo de la variante INT4: equipos con operaciones INT8 nativas, como Apple M5+ Neural Accelerators, GPUs NVIDIA pre-Blackwell, GPUs AMD/Intel y CPU. En runtimes sin aceleración nativa de activaciones INT8, el LLM puede servirse en W4A16 con activaciones BF16/FP16.
- GPU recomendadas: no disponibles de forma específica para el drafter; la variante NVFP4 del mismo modelo está pensada para NVIDIA Blackwell con tensor cores NVFP4 nativos.
- Cabe en GPU de consumo: sí, el drafter por sí solo (~2 GB), siempre que se acompañe del modelo principal, cuya huella completa no se detalla en la información disponible.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch y Helion) con servidor HTTP local; la model card indica que el soporte nativo de Muse Glimmer 1.5 aún no está en los motores upstream y remite a una guía de inicio temporal. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este drafter.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros drafters de decodificación especulativa.

## Limitaciones y advertencias

- El repositorio contiene solo el drafter: no es utilizable de forma autónoma y requiere el modelo base meta-models/Muse-Glimmer-1.5-30B-INT4 y un runtime con soporte DFlash-2.
- El soporte nativo en motores upstream es limitado en el momento de la publicación; la model card remite a una guía temporal de inicio.
- La cuantización INT4 introduce una pérdida media de precisión del 2,0% frente al modelo BF16, superior al 1,3% de NVFP4.
- La decodificación especulativa no garantiza la misma salida bit a bit que la decodificación estándar, aunque el modelo verifica los tokens candidatos.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del drafter o del modelo base en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eyes-ml/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre escalas de cuantización: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
