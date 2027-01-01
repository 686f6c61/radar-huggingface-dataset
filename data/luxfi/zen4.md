# luxfi/zen4

## Resumen

Zen 4 (80B-A3B) es un modelo de lenguaje de tipo Mixture-of-Experts disperso de cuarta generación dentro de la familia Zen, desarrollado por Hanzo AI, Inc. y la Zoo Labs Foundation. Con 80.000 millones de parámetros totales y solo 3.000 millones activos por token, se distribuye en esta ficha como edición Lux Network, un ajuste fino del maestro canónico `zenlm/zen4` empaquetado para Apple Silicon mediante MLX en cuantización mixta de 4 y 8 bits.

El modelo emplea una arquitectura transformer híbrida con atención de contexto largo de hasta 262.144 tokens, lo que lo sitúa en la categoría de modelos de ventana extendida para tareas de razonamiento y generación textual de gran contexto. Su relevancia inmediata radica en dos factores: la licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y el formato MLX optimizado para memoria unificada de chips Apple, un nicho con escasa oferta de modelos MoE de este tamaño.

La edición Lux Network añade metadatos de atestación post-cuántica y verificación de inferencia on-chain orientados a nodos L0/L1 de la red Lux, lo que la diferencia del checkpoint base en empaquetado y propósito más que en capacidades del modelo en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 4 Hybrid Sparse MoE Transformer |
| Parametros totales | 80.000 millones (80B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit por defecto (group_size=64), 8-bit en modulos seleccionados; AFQ mixto 4/8 bits |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, 45,23 GB) en libreria MLX |
| Capas / tamano oculto | 48 capas / 2.048 |
| Modelo base | zenlm/zen4 (relacion: finetune) |
| Repositorio | 45,2 GB |

## Arquitectura y entrenamiento

Zen 4 utiliza un transformer híbrido con enrutamiento MoE disperso: de los 80.000 millones de parámetros totales, solo 3.000 millones se activan por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad paramétrica de un modelo denso de mayor tamaño. La arquitectura consta de 48 capas con dimensión oculta de 2.048, una combinación que sugiere un diseño de capas estrechas y profundas con proyecciones expandidas propias de los bloques MoE. El contexto alcanza 262.144 tokens.

No se dispone en la documentación proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La etiqueta `hybrid-moe` indica una arquitectura mixta (probablemente combinando atención con mecanismos recurrentes o de estado, aunque el detalle concreto no está especificado). El empaquetado MLX emplea cuantización affine de 4 bits con `group_size=64` y 8 bits en módulos seleccionados, con un peso total de 45,23 GB distribuido en 9 shards.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, con ventana de hasta 262.144 tokens.
- Modelo etiquetado como `text-generation` y `conversational` en Hugging Face.
- Soporte multilingüe declarado para inglés, chino y otros idiomas (etiqueta `multilingual`, sin listado completo).
- Capacidad de razonamiento y generación de código o matemáticas: no documentada explícitamente en la model card; debe validarse empíricamente.
- Tool calling / function calling: no documentado en la información disponible.
- Modo de razonamiento extendido (thinking): no documentado.
- Visión, audio u otras modalidades: no soportadas según la información disponible (pipeline exclusivamente de texto).
- Ejecución nativa en Apple Silicon vía MLX y `mlx-lm`, además de `hanzo-engine`.
- Verificación de integridad mediante `SHA256SUMS` y atestación post-cuántica orientada a nodos Lux Network.

## Casos de uso

- Procesamiento de documentos extensos: con 262.144 tokens de contexto, el modelo puede analizar informes completos, contratos o bases de código en una sola pasada sin troceado, útil para resumen y extracción de datos estructurados.
- Asistentes conversacionales de contexto largo en Apple Silicon: despliegue en portátiles o estaciones Mac Studio mediante MLX para prototipado de chatbots multi-turno que retienen historiales extensos.
- Generación de código asistida en entornos locales: integración con editores y flujos de desarrollo en macOS aprovechando la inferencia nativa MLX sin GPU dedicada (capacidad de código no verificada, requiere evaluación).
- Investigación en enrutamiento MoE: los 3.000 millones de parámetros activos por token convierten al modelo en objeto de estudio de trade-offs entre coste de activación y calidad, con Apache 2.0 para publicar resultados.
- Nodos de inferencia verificable en Lux Network: la edición Lux incluye atestación post-cuántica y soporte de inferencia on-chain para entornos descentralizados, adecuada para despliegues en nodos L0/L1.
- Servicios multilingües inglés-chino: aplicaciones de traducción o atención en estos idiomas aprovechando el soporte declarado, sin restricciones comerciales por la licencia Apache 2.0.
- Prototipado de agentes con contexto grande: la ventana de 262k permite mantener estado de agente y trazas de herramientas, aunque el soporte de tool calling no está documentado y debería validarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repo ocupa 45,23 GB en MLX 4-bit mixto, por lo que se requiere al menos ~50 GB de memoria disponible para pesos más overhead de contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, Mac Studio de 64–128 GB). No es un formato CUDA; el despliegue en NVIDIA/AMD requiere reconvertir los pesos a otro formato.
- Cabe en GPU de consumidor: en equipos Apple con 64 GB de memoria unificada sí; en GPU NVIDIA de consumidor (RTX 4090, 24 GB) no entra la cuantización de 4 bits tal como se distribuye, y sería necesaria una cuantización más agresiva o descarga parcial.
- Opciones de despliegue: `mlx-lm` y `hanzo-engine serve --model luxfi/zen4` (nativos MLX); vLLM, llama.cpp, Ollama o TGI no están soportados directamente con estos pesos MLX sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del chip Apple y de la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/despliegue | Disponibilidad |
|---|---|---|---|---|---|---|
| luxfi/zen4 (esta edicion) | 80B | 3B | 262.144 | Apache 2.0 | MLX 4/8-bit | Hugging Face, 0 descargas |
| zenlm/zen4 (base) | 80B | 3B | 262.144 | Apache 2.0 | Canonico | Hugging Face |
| Alternativas MoE de ~80B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar la edición Lux con su modelo base `zenlm/zen4`: comparten arquitectura y licencia, y difieren en el empaquetado MLX de 4 bits y en los extras de atestación de la red Lux. No se dispone de datos de rendimiento que permitan comparaciones cuantitativas con otros modelos MoE.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un MoE entrenado mayoritariamente en inglés y chino (según las etiquetas), el español y otros idiomas pueden degradarse respecto a esos dos.
- Riesgo de alucinación: no se publican datos de evaluación; en ausencia de benchmarks, debe asumirse el riesgo estándar de los modelos de generación libre y validar en dominio antes de producción.
- Limitación de idiomas: solo inglés, chino y multilingüe genérico; no hay evaluación específica para español.
- Alcance del recuento de parámetros sin verificar: según la ficha de Hugging Face, el tamaño de los pesos no debe inferirse del recuento; adoptar 80B/3B como dato de la model card del autor con la cautela correspondiente.
- Es una edición espejo de un modelo base recién publicado (0 descargas, 0 likes): precedencia baja y sin comunidad que haya validado su comportamiento.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene revisar `NOTICE` para atribuciones de terceros del checkpoint base.
- Restricción de hardware: los pesos están en MLX y solo funcionan nativamente en Apple Silicon; su uso en CUDA exige conversión y pérdida potencial de calidad si se recuantiza.
- Capacidades no verificadas: no hay documentación sobre tool calling, agentes, razonamiento extendido ni generación de código; no asumirlas sin pruebas propias.
- Ventana de 262.144 tokens anunciada, pero sin evaluación publicada de degradación en posiciones lejanas del contexto.
- El contexto de la edición (inferencia verificable en Lux Network) no está respaldado por benchmarks ni auditorías visibles en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen4
- Modelo base: https://huggingface.co/zenlm/zen4
- Licencia: https://huggingface.co/zenlm/zen4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen4/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
