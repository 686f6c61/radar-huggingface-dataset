# mxxm-t/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de la serie Qwen4 desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina atención lineal con atención dispersa, diseñado para ofrecer una ventana de contexto nativa de 1.000.000 de tokens con un coste de caché drásticamente reducido. El nombre "A3B" indica un diseño de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parámetros activos por token, mientras que el checkpoint real en safetensors contiene 55.518.065.792 parámetros totales.

La ficha que nos ocupa corresponde a la conversión a formato GGUF realizada por el usuario mxxm-t, pensada para el runtime de inferencia llmx (sin dependencias, para CPU, Vulkan y ROCm). Esta conversión preserva las capacidades del modelo original y añade una capa de predicción multi-token (MTP) en un archivo aparte para decodificación especulativa, además de una tabla de embeddings n-gram que puede residir en disco o en GPU según la configuración.

El modelo es relevante porque lleva a un checkpoint abierto de ~35B (55,5B reales con la tabla de embeddings) las innovaciones de la arquitectura Qwen4: contexto de un millón de tokens, atención híbrida eficiente y embeddings n-gram que mejoran la calidad sin coste computacional adicional. La licencia Apache 2.0 facilita su uso comercial y su despliegue autoalojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y atención dispersa, MoE, con embeddings n-gram y capa MTP opcional |
| Parametros totales | 55.518.065.792 (safetensors); pesos del modelo ~35B más tabla n-gram de 20.500 millones de valores |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativo) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16; MTP drafter en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4, que combina atención lineal con atención dispersa para reducir el coste de la caché KV en secuencias largas y habilitar un contexto nativo de 1.000.000 de tokens. Incorpora además una tabla de embeddings n-gram (`per_layer_token_embd`, 20.500 millones de valores) que el modelo consulta por token, mejorando la calidad sin incrementar el cómputo ni la memoria del acelerador. La variante A3B es un MoE con aproximadamente 3.000 millones de parámetros activos por token.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO en la información proporcionada. La conversión GGUF se realizó directamente desde los safetensors BF16 sin reentrenamiento ni ajuste: las matrices se cuantizan a Q8_0 (int8 con escala f16 por bloque de 32 pesos) o Q4_K_M, mientras que normas, pesos de inyección de hiperconexión, entradas de conv, decay y gate de la red delta con compuerta y el router se mantienen en F32; las proyecciones del indexador de atención permanecen en BF16. La capa de predicción multi-token (MTP) se distribuye en un archivo separado (`Qwen4-35B-A3B-MTP-Q8_0.gguf`, 0,93 GB) y permite decodificación especulativa con `--draft-max 1`, manteniendo las respuestas idénticas token a token.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Ventana de contexto de hasta 1.000.000 de tokens, adecuada para documentos extensos y conversaciones largas.
- Capacidad de decodificación especulativa mediante la capa MTP incluida en archivo aparte.
- Soporte de tool calling y function calling: el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, y la versión alojada en Qwen Cloud incluye herramientas integradas.
- Razonamiento multi-paso y uso en agentes de largo horizonte, según la orientación de la serie Qwen4.
- Capacidades multilingües: no disponible el listado concreto de idiomas.
- La conversión GGUF no incluye el codificador de visión; el modelo de texto sí está convertido.

## Casos de uso

- Análisis de documentos extensos: gracias a su contexto de 1.000.000 de tokens, puede procesar libros completos, expedientes o bases de código en una sola pasada sin truncar, con una caché KV reducida por la atención híbrida.
- Agentes autónomos de largo horizonte: el diseño MoE con ~3B activos y la arquitectura eficiente permiten ejecutar bucles de razonamiento multi-paso con tool calling en entornos autoalojados.
- Asistencia conversacional multi-turno: la ventana de contexto amplia mantiene el hilo de conversaciones muy largas sin perder información previa, útil en atención al cliente o soporte técnico.
- Generación y revisión de código en pipelines: la compatibilidad con vLLM, SGLang y TokenSpeed, junto con el soporte de function calling, permite integrarlo en flujos de CI/CD para revisión automática o generación de parches.
- Despliegue en hardware de consumo o estaciones de trabajo: la cuantización Q4_K_M (43,3 GB, con pesos de ~21,5 GB) y la opción `--lookup-storage file` permiten ejecutarlo en una sola GPU de 32 GB manteniendo la tabla n-gram en disco.
- Inferencia en CPU, Vulkan o ROCm: el runtime llmx sin dependencias facilita el despliegue en entornos sin CUDA, incluidos equipos con GPUs AMD (MI50) donde se midieron 95 tok/s con decodificación especulativa.
- Servicio de API compatible con endpoints: la etiqueta `endpoints_compatible` permite exponerlo como servicio HTTP para aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento medido en la model card es de decodificación: en dos MI50 con reparto de capas por Vulkan, `--dtype int8` y cuantización Q4_K_M, la decodificación greedy alcanzó 95 tok/s con `--draft-max 1` frente a 79 tok/s sin drafter (1,20x, media de cuatro prompts, ~83% de borradores aceptados).

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,5 GB de pesos con Q4_K_M (una GPU de 32 GB); ~37,3 GB con Q8_0; ~70,1 GB con BF16. La tabla n-gram añade 21,8 GB en Q8_0 o 41,0 GB en BF16 si se mantiene en GPU, pero puede leerse desde disco con `--lookup-storage file`.
- GPU recomendadas: una sola GPU de 32 GB para Q4_K_M; para Q8_0 se necesitan ~48 GB o más (A100 80 GB, H100); BF16 requiere ~80 GB o reparto multi-GPU.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 32 GB (por ejemplo, RTX 5090) o mediante reparto de capas entre varias GPUs.
- Opciones de despliegue: llmx (CPU, Vulkan, ROCm), vLLM, SGLang, TokenSpeed y Transformers para el modelo base en safetensors.
- Latencia y throughput: 95 tok/s con MTP y 79 tok/s sin él en dos MI50 con Q4_K_M; no hay más datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (GGUF, esta ficha) | 55,5B totales, ~3B activos | 1.000.000 | Apache 2.0 | GGUF | Conversión comunitaria para llmx con MTP |
| Qwen4-35B-A3B (base) | 55,5B totales, ~3B activos | 1.000.000 | Apache 2.0 | Safetensors | Compatible con vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la serie, ultra-disperso para agentes de largo horizonte |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La conversión GGUF no incluye el codificador de visión; no es posible usar el modelo para tareas multimodales con esta versión.
- El archivo MTP requiere una compilación de llmx posterior a la nightly del 2026-12-04; versiones anteriores no lo soportan.
- La tabla n-gram ocupa 21,8 GB adicionales en Q8_0; si no cabe en GPU, la lectura desde disco puede introducir latencia adicional según el almacenamiento.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- El listado de idiomas soportados no está disponible, por lo que no se puede garantizar un rendimiento multilingüe uniforme.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE incluido y las condiciones del modelo base.
- Al ser una conversión comunitaria, no hay garantía de soporte oficial ni de paridad exacta con el checkpoint original en todos los casos de uso.
- El contexto de 1.000.000 de tokens es nativo, pero el rendimiento real en secuencias muy largas depende del hardware y de la configuración de la caché.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mxxm-t/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime llmx: https://github.com/mxxm-t/llmx
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
