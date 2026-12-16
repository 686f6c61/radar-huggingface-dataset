# joshuaswarren/SelfForge-35B-MLX-3bit

## Resumen

SelfForge-35B-MLX-3bit es una conversión a formato MLX de 3 bits de un modelo de lenguaje de tipo Mixture of Experts (MoE) identificado en los metadatos como `qwen4_moe`. Lo publica el usuario joshuaswarren en Hugging Face y está orientado a la inferencia en Apple Silicon mediante la librería MLX, con pesos en safetensors y una pipeline de generación de texto conversacional.

El modelo se distribuye únicamente en inglés y con cuantización de 3 bits, lo que reduce el espacio en disco y la memoria necesaria para ejecutarlo en equipos con memoria unificada. El repositorio ocupa 24,7 GB y no cuenta con descargas ni "likes" en el momento de la consulta, lo que indica que se trata de una publicación reciente y de perfil bajo.

La información pública disponible es muy limitada: la model card no incluye descripción técnica, datos de entrenamiento, benchmarks ni términos de licencia. Cualquier evaluación de producción debería partir de la verificación directa del repositorio y de pruebas propias, dado que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (etiqueta `qwen4_moe`; detalles no disponibles) |
| Parametros totales | No disponible (el nombre sugiere 35B, pero el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (formato MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Los metadatos etiquetan el modelo como `qwen4_moe`, lo que apunta a una arquitectura de tipo Mixture of Experts dentro de la familia Qwen, aunque no se especifica el número de expertos, el número de expertos activos por token ni la dimensión de las capas. La librería declarada es MLX, lo que implica que los pesos están preparados para ejecutarse en el framework de Apple para Apple Silicon.

No hay información sobre el proceso de entrenamiento: no se indica el número de tokens, la composición del dataset, si hubo ajuste por instrucciones, RLHF o DPO, ni si se aplicaron técnicas como decodificación especulativa o atención lineal. Tampoco se documenta el proceso de cuantización a 3 bits (método, grupo de cuantización o calibración). Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en inglés, según la pipeline declarada (`text-generation`, `conversational`).
- Razonamiento y generación de código: no documentado explícitamente; la etiqueta MoE sugiere capacidad de razonamiento, pero no hay evidencia publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el formato MLX y la cuantización de 3 bits permiten ejecutar el modelo en equipos Apple Silicon con memoria unificada, integrándolo en aplicaciones de chat de escritorio mediante la librería MLX.
- Prototipado de aplicaciones de texto en inglés: adecuado para pruebas de concepto de generación de texto donde no se requiere licencia comercial clara ni soporte multilingüe.
- Experimentación con arquitecturas MoE cuantizadas: útil para investigadores que quieran estudiar el comportamiento de un MoE a 3 bits en hardware de Apple, comparando calidad frente a cuantizaciones mayores.
- Generación de borradores y resúmenes en inglés: el modelo puede emplearse en pipelines internos de redacción asistida, siempre que se valide la calidad con pruebas propias al no haber benchmarks.
- Evaluación de despliegue en MLX: sirve como caso de prueba para medir latencia y consumo de memoria de un MoE de gran tamaño cuantizado en Apple Silicon.
- Filtrado y clasificación de texto en inglés: uso básico de generación condicionada para tareas de etiquetado, sujeto a validación empírica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible; el repositorio ocupa 24,7 GB, pero no debe inferirse el consumo en inferencia a partir de ese dato.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato MLX no está pensado para CUDA.
- Opciones de despliegue: librería MLX (única declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables ni benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no incluye descripción técnica, datos de entrenamiento ni benchmarks; la evaluación en producción requiere pruebas propias.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El recuento de parámetros no está verificado; no debe asumirse que el modelo tenga exactamente 35B parámetros ni inferir VRAM a partir del nombre.
- Solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- La cuantización a 3 bits puede degradar la calidad respecto al modelo original; no se documenta el método de cuantización.
- Riesgo de alucinación no evaluado; sin benchmarks ni pruebas publicadas.
- El modelo está restringido al ecosistema MLX/Apple Silicon; no se documenta soporte para otras plataformas.
- Publicación con 0 descargas y 0 "likes"; sin historial de uso ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-3bit
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
