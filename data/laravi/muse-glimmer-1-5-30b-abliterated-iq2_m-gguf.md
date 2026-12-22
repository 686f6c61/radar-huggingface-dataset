# laravi/Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF es una cuantización GGUF de tipo IQ2_M del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario laravi. El modelo base, desarrollado por meta-models bajo licencia Apache 2.0, es un transformer de 30B parámetros con capacidades de visión y texto (pipeline image-text-to-text) orientado a generación de código agéntico y tool calling. Esta variante aplica una "abliteración" (eliminación de mecanismos de rechazo) combinada con curación de alineamiento ORPO, manteniendo intacto el proyector de visión.

La relevancia de esta ficha radica en su enfoque de despliegue: el archivo principal ocupa 9,17 GiB en cuantización IQ2_M con matriz de importancia (imatrix) de 52 capas, lo que permite ejecutar un modelo de 30B parámetros en un Mac Apple Silicon de 16 GB de memoria unificada. Incluye además un proyector de visión Q4_K_M (1,20 GiB) y un drafter especulativo DFlash-2 (1,47 GiB) para acelerar la inferencia entre 2x y 3x en llama.cpp. El modelo está optimizado para inglés y para flujos de trabajo de codificación agéntica local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención deslizante y atención global; 52 capas (39 con ventana deslizante fija de 2048 tokens y 13 con atención global de 2 cabezas KV) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85B según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128k) verificado en Apple M4 de 16 GB; el KV cache en q4_0 ocupa aproximadamente 480 MB a 131.072 tokens con -np 1 |
| Tipos de cuantizacion | IQ2_M (modelo principal), Q4_K_M (proyector de visión mmproj), Q4_0 (drafter DFlash-2) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 52 capas que combina atención deslizante (sliding window) de 2048 tokens en 39 capas con atención global en 13 capas, lo que reduce drásticamente el crecimiento del KV cache en contextos largos. Esta variante cuantizada aplica una técnica denominada "Tri-Projected Post-Norm Abliteration", que elimina los mecanismos de rechazo del modelo base con una divergencia KL por token de 0,0090 frente al modelo BF16 original, según los datos declarados por el autor. El proyector de visión (mmproj) no ha sido alterado y se mantiene byte a byte idéntico al del modelo base.

El proceso de cuantización emplea una matriz de importancia (imatrix) calculada sobre el 100% de las 52 capas (416/416 tensores) en GPU, lo que según el autor mejora la perplejidad en WikiText-2 (7,4684 frente a 7,6250 de la línea base comunitaria no censurada en IQ2_M) en 40 de 40 fragmentos evaluados. Además, se aplicó curación de alineamiento mediante ORPO para mitigar el degradado de calidad tras la abliteración. El modelo incluye un drafter especulativo DFlash-2 de 5 capas para decodificación especulativa en llama.cpp.

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable (reasoning effort low/medium/high).
- Capacidades multimodales de visión: OCR, análisis de capturas de pantalla y gráficos mediante el proyector mmproj intacto.
- Generación de código y codificación agéntica (agentic coding) con soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso, compatible con OpenCode y endpoints OpenAI-compatible.
- Decodificación especulativa mediante DFlash-2 para acelerar la inferencia entre 2x y 3x.
- Modelo "abliterated" o no censurado: se han eliminado los mecanismos de rechazo del modelo base.
- Soporte de contexto largo de hasta 131.072 tokens con KV cache cuantizado en q4_0.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y OpenCode.

## Casos de uso

- Codificación agéntica local en Mac de 16 GB: el modelo puede integrarse en OpenCode o cualquier cliente compatible con la API de OpenAI apuntando a llama-server en localhost:8080 con contexto de 131.072 tokens, permitiendo sesiones de programación multi-paso sin depender de la nube.
- Atención al cliente automatizada multilingüe (inglés): con 128k de contexto y tool calling, puede gestionar conversaciones multi-turno con historial extenso e invocar funciones externas para consultas de pedidos o soporte.
- Análisis de documentos e imágenes en local: el proyector de visión intacto permite extraer texto de capturas de pantalla, leer gráficos y procesar documentos escaneados sin enviar datos a servicios externos.
- Asistente de desarrollo con razonamiento extendido: el modo de razonamiento configurable permite tareas de depuración compleja, revisión de código y generación de tests unitarios con pasos intermedios explícitos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local en un Mac de 16 GB, es adecuado para sectores con restricciones de confidencialidad donde no se puede usar API en la nube.
- Prototipado rápido de agentes con tool calling: la compatibilidad con el formato OpenAI permite conectar el modelo a frameworks de agentes existentes sin cambios de código, usando el drafter DFlash-2 para reducir la latencia.
- Investigación sobre alineamiento y seguridad: al ser una variante abliterated con métricas de fidelidad publicadas (KLD = 0,0090), sirve como caso de estudio para evaluar el impacto de la eliminación de rechazos en modelos de 30B.

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Metrica | Valor | Contexto |
|---|---|---|
| WikiText-2 Perplexity (40x512 chunks) | 7,4684 | Cuantización IQ2_M con imatrix de 52 capas |
| WikiText-2 Perplexity (línea base comunitaria IQ2_M) | 7,6250 | Referencia comparativa del autor |
| Per-Token KL Divergence vs Base (BF16) | 0,0090 | Evaluación de fidelidad de la abliteración Tri-Projected |
| Mejora en WikiText-2 | 40 de 40 fragmentos | Frente a la línea base comunitaria no censurada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 9,17 GiB para el modelo principal IQ2_M, más 1,20 GiB para el proyector de visión y 1,47 GiB para el drafter DFlash-2. En total, alrededor de 11,8 GiB de pesos, con un uso de RAM verificado por debajo de 11 GB en un Mac de 16 GB (sin swap con contexto de 16k).
- GPU recomendadas: Apple M4 de 16 GB (verificado por el autor); cualquier Apple Silicon con al menos 16 GB de memoria unificada. No se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB; no se indica compatibilidad con GPU de consumo NVIDIA de gama media.
- Opciones de despliegue: llama.cpp (llama-server, versión b13550 o superior), Ollama (versión 0.40.25 o superior, solo texto), LM Studio, Jan, OpenCode.
- Latencia y throughput: no se proporcionan cifras concretas de tokens por segundo; el autor indica una aceleración de 2x a 3x con el drafter DFlash-2 en llama.cpp.
- Contexto máximo verificado: 131.072 tokens (128k) en Apple M4 de 16 GB con KV cache en q4_0 y -np 1, con un coste de KV cache de aproximadamente 480 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF (este) | 27,85B | 131.072 tokens | Apache 2.0 | Hugging Face (GGUF) | Cuantización IQ2_M con imatrix, abliterated, visión intacta, drafter DFlash-2 |
| Muse-Glimmer-1.5-30B (base) | 30B (según nombre) | No disponible | Apache 2.0 | Hugging Face | Modelo original sin abliterar; referencia BF16 |
| Línea base comunitaria IQ2_M no censurada | No disponible | No disponible | No disponible | Comunidad | Referencia del autor; PPL 7,6250 en WikiText-2 frente a 7,4684 de este modelo |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, modelos de 30B de otras familias) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo abliterated, puede generar contenido que el modelo base rechazaría, lo que requiere filtros adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la cuantización IQ2_M de 2 bits introduce pérdida de precisión frente al BF16 original, con una divergencia KL de 0,0090 por token respecto al base.
- Limitaciones de contexto e idioma: el modelo solo soporta inglés (en); no se garantiza un rendimiento adecuado en castellano u otros idiomas. El contexto máximo verificado es de 131.072 tokens, pero con KV cache cuantizado en q4_0, lo que puede degradar la calidad en contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante abliterated elimina mecanismos de seguridad del modelo base; el usuario debe evaluar el cumplimiento normativo en su jurisdicción.
- Caveats para producción: Ollama no carga automáticamente el proyector de visión ni el drafter DFlash-2 (solo texto); para visión y aceleración especulativa es necesario usar llama.cpp o LM Studio. El modelo está optimizado para Apple Silicon de 16 GB; el rendimiento en otras plataformas no está documentado. Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/laravi/Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio con configuraciones, lanzadores y benchmarks reproducibles: https://github.com/lucky0612/muse-glimmer-1.5-16gb-mac
- Benchmarks y scripts: https://github.com/lucky0612/muse-glimmer-1.5-16gb-mac/tree/main/benchmarks
