# NDTNHT4/ornith-1.5-35B-A3B-optB-merged

## Resumen

Ornith-1.5-35B-A3B-optB-merged es un modelo multimodal (texto e imagen) de arquitectura MoE, publicado por el usuario NDTNHT4 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un merge local: un adaptador LoRA (ramo "Option B", rango 16, alpha 32) fusionado sobre la base abliterated `huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated`, que a su vez deriva de `ornith-ai/Ornith-1.5-35B-A3B`. El mérito de la arquitectura y el entrenamiento corresponde a los autores originales.

Su relevancia técnica reside en la topología de atención documentada, denominada SWAA-5: de las 10 capas de atención completa del modelo, cinco mantienen contexto global y cinco usan ventana deslizante de 1024 tokens (con sink 0), lo que reduce a la mitad la caché KV manteniendo el comportamiento de recuperación y herramientas. Las 30 capas restantes son recurrencia gated delta-net, sin caché KV. El contexto máximo es de 262.144 tokens. Esta topología requiere un fork parcheado de llama.cpp; los pesos del repositorio, por sí solos, describen la arquitectura upstream sin modificar.

Con 35.951.822.704 parámetros totales (de los cuales aproximadamente 3.000 millones activos por token, según la denominación A3B), licencia MIT y pesos en safetensors bfloat16 (71,9 GB), el modelo está orientado a inferencia local eficiente de contexto muy largo, con la particularidad de que la base abliterated elimina los rechazos de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5MoeForConditionalGeneration` (`qwen3_5_moe`), multimodal (torre de vision + modelo de lenguaje) |
| Parametros totales | 35.951.822.704 (dato real de safetensors) |
| Parametros activos | aproximadamente 3.000 millones por token (denominacion A3B); 8 de 256 expertos activos + experto compartido |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bfloat16 en este repositorio; existe un GGUF IQ4_XS derivado (`ornith-1.5-35B-A3B-optB-IQ4_XS.gguf`); cache KV Q4_0 mencionada para llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, 71,9 GB); GGUF para la variante cuantizada |

## Arquitectura y entrenamiento

La arquitectura es un MoE híbrido de 40 capas: 30 capas de atención lineal mediante recurrencia gated delta-net (GDN), que no almacenan caché KV, y 10 capas de atención completa distribuidas en las capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39. La atención completa usa GQA con 16 cabezas de consulta y 2 de clave-valor (ratio 8:1), dimensión de cabeza 256 y tamaño oculto 2048. El bloque MoE tiene 256 expertos con 8 activos por token, intermediario de 512 por experto y un experto compartido de 512. El vocabulario es de 248.320 tokens.

Sobre el entrenamiento del modelo base no hay datos publicados en la información disponible (tokens, composición del dataset, RLHF/DPO): no disponible. Lo que sí documenta este repositorio es la modificación de inferencia: el adaptador LoRA "Option B" (rama `OptionB_GQA2_SWAA5_Q4Global5`, rango 16, alpha 32, escala 2.0, aplicado a `q_proj` y `o_proj`) se ha fusionado en los pesos. La topología SWAA-5 divide las 10 capas de atención completa en dos grupos: cinco globales (15, 23, 31, 35, 39) con KV de contexto completo, y cinco locales con ventana deslizante de 1024 (3, 7, 11, 19, 27). Con caché KV Q4_0, el grupo global cuesta 2.880 B/token (unos 663 MiB de KV a 230.000 tokens) y el grupo local es un anillo constante de 1.536 celdas. En un conjunto adversarial de NIAH de seis casos, la topología logra 6/6 recuperaciones, igual que el modo de contexto completo por defecto, con aproximadamente la mitad de caché KV.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Comprension multimodal imagen-texto (torre de vision integrada; etiqueta image-text-to-text).
- Contexto ultra-largo de 262.144 tokens, con recuperacion validada en pruebas NIAH bajo la topologia SWAA-5.
- Compatibilidad con tool calling: la model card indica que la topologia SWAA-5 "mantiene el comportamiento de herramientas intacto" (tool behaviour), lo que implica soporte de herramientas heredado de la base.
- Eficiencia de memoria: la mitad de las capas de atencion completa usan ventana deslizante y 30 capas son recurrentes, reduciendo drásticamente la cache KV en contextos largos.
- Base abliterated: no aplica los mismos rechazos de seguridad que el modelo original (sin filtros de alineacion).
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita en la documentacion.

## Casos de uso

- Analisis de documentos muy largos: con 262.144 tokens de contexto y una caché KV reducida (663 MiB a 230.000 tokens en Q4_0), permite procesar libros, expedientes o colecciones de documentos en una sola pasada sin necesidad de RAG, en hardware modesto para su tamaño.
- Recuperación aguja-en-pajar (NIAH) en producción: la topología SWAA-5 ha validado 6/6 recuperaciones en un conjunto adversarial de seis casos, adecuada para búsqueda exacta dentro de contextos masivos.
- Asistentes con herramientas locales: la documentación indica que el comportamiento de herramientas se mantiene intacto con la topología SWAA-5, lo que permite integrarlo en agentes que consulten APIs o ejecuten funciones.
- Descripciones y análisis de imágenes combinadas con texto: al ser multimodal, puede responder preguntas sobre imágenes dentro de flujos de trabajo de documentación o moderación de contenido.
- Inferencia local en GPU de consumo con la variante GGUF IQ4_XS: el archivo cuantizado distribuido para llama.cpp reduce los 71,9 GB de la versión bfloat16 a un tamaño manejable en estaciones de trabajo con una sola GPU de gama alta.
- Investigación sobre topologías de atención: al documentar exactamente la configuración (variables `LLAMA_QWEN35_PROFILE=swaa5`, `LLAMA_QWEN35_SINK=0`, `LLAMA_QWEN35_GLOBAL=15,23,31,35,39`), sirve como banco de pruebas reproducible para estudiar híbridos de atención global/local en MoE recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento medido es el propio de la topología: 6/6 recuperaciones en el conjunto adversarial NIAH de seis casos bajo SWAA-5, igualando el modo de contexto completo por defecto, con aproximadamente la mitad de caché KV. No se pueden comparar capacidades generales con otros modelos sin datos publicados.

## Requisitos de hardware

- Peso completo bfloat16: 71,9 GB; se necesita al menos una GPU de 80 GB (A100, H100) o dos GPU de 48 GB (A6000, L40S) para cargarlo íntegro en memoria de GPU.
- Variante GGUF IQ4_XS: al ser una cuantización de 4 bits aprox., el tamaño estimado ronda los 20 GB; cabe en una RTX 4090 (24 GB) con descarga parcial a CPU, o cómodamente en RTX 5090 / A6000.
- Caché KV: con la topología SWAA-5 y Q4_0, unos 663 MiB a 230.000 tokens para el grupo global, más un anillo constante de 1.536 celdas para el grupo local; considerablemente menos que con atención completa en todas las capas.
- Despliegue: llama.cpp mediante un fork parcheado (variables de entorno `LLAMA_QWEN35_PROFILE=swaa5`, `LLAMA_QWEN35_SINK=0` o `LLAMA_QWEN35_GLOBAL=15,23,31,35,39`) para reproducir la topología; con los pesos tal cual, la arquitectura `qwen3_5_moe` es compatible con transformers (endpoints_compatible). No se menciona soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Multimodal | Licencia |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-optB-merged (este) | 35,95 B | ~3 B (8/256 expertos) | 262.144 | Sí (vision) | MIT |
| Qwen3-30B-A3B (familia de arquitectura similar) | ~30 B | ~3 B | 32.768-131.072 | No (variante texto) | Apache 2.0 |
| Qwen3-30B-A3B-Instruct-2507 | ~30 B | ~3 B | 262.144 | No | Apache 2.0 |

Comparación orientativa basada en la familia arquitectónica declarada (`qwen3_5_moe`); los datos de los modelos comparados pueden variar según versión. En rendimiento no hay cifras publicadas de este modelo que permitan comparar: no disponible.

## Limitaciones y advertencias

- Base abliterated: el modelo no rechaza las mismas solicitudes que el original; conlleva riesgo elevado de generar contenido dañino si se despliega sin controles adicionales. La propia model card advierte "úsalo responsablemente".
- Riesgo de alucinación: no disponible como dato medido; asume el riesgo típico de modelos de lenguaje de gran contexto.
- Idiomas soportados: no disponible en la documentación.
- La topología SWAA-5 no está implícita en los archivos del repositorio: sin el fork parcheado de llama.cpp, el modelo se ejecuta con la arquitectura upstream sin modificar (caché KV mayor de lo esperado).
- Restricciones de licencia: MIT, sin limitaciones para uso comercial.
- Datos de entrenamiento, procedencia del dataset y evaluaciones de seguridad: no disponibles, lo que dificulta auditar sesgos.
- Proyecto comunitario con 180 descargas y sin comunidad de mantenimiento documentada; usar con cautela en producción.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/NDTNHT4/ornith-1.5-35B-A3B-optB-merged
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia MIT referenciada: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
