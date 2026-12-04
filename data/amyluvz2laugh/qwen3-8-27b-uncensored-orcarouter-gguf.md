# Amyluvz2laugh/Qwen3.8-27B-Uncensored-OrcaRouter-GGUF

## Resumen

Qwen3.8-27B-Uncensored-OrcaRouter-GGUF es una conversión no oficial a GGUF del modelo `orcarouter/Qwen3.8-27B-Uncensored-FP8`, que a su vez es una versión abliterada (dirección de rechazo eliminada del flujo residual) del modelo denso Qwen3.8-27B de Qwen/Alibaba. Este repositorio, publicado por Amyluvz2laugh, empaqueta en un único lugar el espejo FP8 byte a byte, una conversión BF16 derivada del FP8, el proyector multimodal BF16 y cuatro cuantizaciones independientes para llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), además de un compañero opcional de decodificación especulativa MTP en Q8_0.

El modelo base es un transformer denso de 27.320.697.856 parámetros con atención híbrida (Gated DeltaNet lineal combinada con atención completa), torre de visión nativa y control flexible de modo thinking. Declara una longitud máxima de posición de 262.144 tokens y soporte de tool calling, razonamiento y decodificación especulativa mediante cabeza MTP. El pipeline es image-text-to-text, con idiomas declarados inglés y chino.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de cuantización práctico para ejecución local con llama.cpp; por otro, advierte de que el modelo ha perdido sustancialmente su alineación de seguridad y de que la conversión a BF16 no recupera la información perdida en la cuantización FP8 original. No se realizó entrenamiento, fine-tuning, merging ni cambio de alineación en esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (Gated DeltaNet lineal + atención completa), torre de visión y cabeza MTP; metadatos `Qwen3_5ForConditionalGeneration` (`model_type: qwen3_5`) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (campo de posición máxima declarado en la configuración fuente) |
| Tipos de cuantizacion | FP8 E4M3 por bloques (origen), BF16 (padre GGUF), GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M; MTP companion en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), GGUF (llama.cpp), BF16 GGUF partido en dos shards |
| Tamano del repo | 177,5 GB |
| Proyector multimodal | BF16, incluido en el repositorio |
| Imatrix | No se utilizó ninguna importance matrix |
| Inferencia alojada en HF | Deshabilitada (`inference: false`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de atención lineal Gated DeltaNet con capas de atención completa, un esquema híbrido que busca reducir el coste computacional en contextos largos manteniendo la capacidad de atención global. Incluye una torre de visión que lo convierte en un modelo nativo vision-language, y una cabeza de decodificación especulativa MTP (multi-token prediction) que acelera la generación. El modelo es denso, no Mixture of Experts, con 27.320.697.856 parámetros.

Sobre el entrenamiento original de Qwen3.8-27B no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de esta release: el autor de origen (OrcaRouter) aplicó abliteración para eliminar la dirección de rechazo del flujo residual y re-cuantizó al esquema FP8 exacto del modelo oficial Qwen3.8-27B-FP8, preservando contexto de 262K, herramientas, razonamiento y MTP. Esta conversión GGUF parte de esa versión FP8 fijada en la revisión `21411e351948ec029617fa3c9833adcb2ad25da9`, la expande a BF16 (sin recuperar los pesos previos a FP8) y genera cada cuantización de forma independiente desde el padre BF16.

## Capacidades

- Generación de texto conversacional multi-turno con contexto declarado de hasta 262.144 tokens.
- Razonamiento con modo thinking flexible (etiquetas think) y control de su activación.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante torre de visión y proyector multimodal BF16.
- Tool calling y function calling, según los tags y la model card del modelo fuente.
- Decodificación especulativa mediante cabeza MTP, con compañero draft opcional en Q8_0.
- Capacidades multilingües limitadas a inglés y chino según la configuración declarada.
- Ejecución local con llama.cpp en formato GGUF, con cuatro niveles de cuantización.
- Al no tener alineación de seguridad, responde a solicitudes que el modelo original rechazaría (capacidad documentada, no una virtud para producción).

## Casos de uso

- Investigación de mecanismos de rechazo: el modelo permite estudiar cómo se representa y elimina la dirección de rechazo en el flujo residual, comparando respuestas con el Qwen3.8-27B original en experimentos controlados de interpretabilidad.
- Red-teaming y evaluación de robustez: sirve como modelo adversario para probar clasificadores de contenido, filtros de moderación y sistemas de defensa frente a prompts dañinos.
- Experimentos de abliteración reproducibles: al incluir el espejo FP8 y las cuantizaciones derivadas, permite verificar cómo se degrada el comportamiento tras la cuantización y comparar Q8_0 frente a Q4_K_M en la misma tarea.
- Procesamiento local de documentos con imágenes: con el proyector multimodal y Q4_K_M, se puede desplegar en una estación de trabajo para extraer información de capturas, diagramas o PDFs escaneados sin enviar datos a la nube.
- Evaluación de decodificación especulativa: el compañero MTP Q8_0 permite medir la ganancia de throughput frente a la generación estándar en llama.cpp con el pin de commit indicado.
- Estudio de atención híbrida en contextos largos: la combinación de Gated DeltaNet y atención completa permite analizar el comportamiento de recuperación de información en ventanas de hasta 262K tokens con cargas controladas.
- Pruebas de tool calling en pipelines agénticos: útil para validar el parseo de llamadas a funciones y el razonamiento multi-paso en un entorno aislado antes de portar los prompts a un modelo alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 16-18 GB para los pesos más overhead de contexto; en Q5_K_M, en torno a 19-21 GB; en Q6_K, unos 22-24 GB; en Q8_0, cerca de 29-31 GB. Son estimaciones a partir del recuento de parámetros, no cifras publicadas por el autor.
- El contexto completo de 262.144 tokens exige mucha más memoria para la caché KV; en la práctica conviene reducirlo o usar cuantización de caché.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y FP8; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; RTX 3090 (24 GB) en las mismas condiciones.
- En GPUs de consumo: Q4_K_M es la opción más realista en 16-24 GB; Q8_0 no cabe en 24 GB junto con contexto apreciable.
- Despliegue: llama.cpp con el pin `0d9ceae1e38291035605613ab41a8f5e693d6fcd` para la release principal y `ece963f41b0b02d7a0d61436ae365762c073a4c8` para la conversión y prueba del compañero MTP. El modelo fuente FP8 está pensado para vLLM con el kernel FP8 oficial; Ollama y TGI no están documentados para esta release.
- Latencia y throughput: no disponibles. La cabeza MTP está pensada para reducir la latencia de decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-OrcaRouter-GGUF (esta ficha) | 27,3B denso | 262.144 | Texto + imagen | Apache 2.0 | Abliterado, sin guardrails; GGUF Q4-Q8 y MTP |
| Qwen/Qwen3.8-27B | 27B denso | 262.144 (según fuente) | Texto + imagen | Apache 2.0 | Modelo original alineado; referencia de comportamiento |
| Qwen/Qwen3.8-27B-FP8 | 27B denso | 262.144 (según fuente) | Texto + imagen | Apache 2.0 | Cuantización FP8 oficial para vLLM |
| orcarouter/Qwen3.8-27B-Uncensored-FP8 | 27B denso | 262.144 (según fuente) | Texto + imagen | Apache 2.0 | Fuente directa de esta conversión; FP8 abliterado |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Alineación de seguridad eliminada: el modelo cumple solicitudes dañinas, ilegales u ofensivas que el Qwen3.8-27B original rechazaría. No tiene guardrails integrados.
- Uso previsto estrictamente de investigación: interpretabilidad, seguridad de IA, red-teaming y experimentos controlados. No debe desplegarse ante usuarios finales ni en producción sin capas propias de moderación y prevención de abuso.
- La conversión BF16 no recupera los pesos previos a FP8 ni revierte la información perdida en la cuantización FP8 del modelo fuente; la precisión efectiva está acotada por ese origen.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida adicional de calidad; no se usó importance matrix, lo que puede afectar más a ciertas capas.
- Riesgo de alucinación inherente a los modelos de 27B, agravado por la falta de alineación y por el contexto largo, donde la recuperación de información puede degradarse.
- Idiomas declarados solo inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El contexto real utilizable depende del runtime, la memoria disponible, el proyector multimodal correcto y el cliente; 262.144 tokens es el máximo declarado, no una garantía operativa.
- La inferencia alojada en Hugging Face está deshabilitada; es necesario descargar y ejecutar localmente con un runtime compatible.
- El repositorio ocupa 177,5 GB, lo que exige planificación de almacenamiento.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso debe cumplir además la legislación aplicable; los autores declinan responsabilidad por el mal uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Amyluvz2laugh/Qwen3.8-27B-Uncensored-OrcaRouter-GGUF
- Modelo fuente directo: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-FP8
- Revisión fijada del modelo fuente: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-FP8/commit/21411e351948ec029617fa3c9833adcb2ad25da9
- Repositorio de release citado: https://huggingface.co/chimingw/Qwen3.8-27B-Uncensored-OrcaRouter-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización FP8 oficial: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Pin de llama.cpp para la release principal: https://github.com/ggml-org/llama.cpp/commit/0d9ceae1e38291035605613ab41a8f5e693d6fcd
- Pin de llama.cpp para el compañero MTP: https://github.com/ggml-org/llama.cpp/commit/ece963f41b0b02d7a0d61436ae365762c073a4c8
