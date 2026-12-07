# mradermacher/oh-dcft-v3.1-llama-3.3-70b-GGUF

## Resumen

oh-dcft-v3.1-llama-3.3-70b es un ajuste fino (fine-tuning completo) del modelo Llama 3.3 70B de Meta, desarrollado por el equipo mlfoundations-dev. El modelo se distribuye en formato GGUF cuantizado por mradermacher, lo que permite su ejecución en hardware de consumo mediante llama.cpp y herramientas compatibles. La nomenclatura "dcft" sugiere un proceso de entrenamiento orientado a seguir instrucciones y conversación, aunque la model card original no detalla la composición exacta del dataset ni la metodología de alineación empleada.

El repositorio cuantizado ofrece un abanico de 12 variantes de cuantización que van desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que facilita el despliegue en distintos entornos con requisitos de VRAM variables. El modelo base es un transformer decoder-only de la familia Llama 3.3, con 70 mil millones de parámetros nominales, aunque la model card del cuantizador reporta 8.030.261.312 parámetros en safetensors, dato que probablemente corresponde a una parte del modelo o a un error de metadatos del repositorio.

La relevancia de esta ficha radica en que permite evaluar rápidamente un ajuste fino de Llama 3.3 70B disponible en formato GGUF, con licencia Llama 3.1 y orientación al inglés, para decidir si encaja en pipelines de inferencia local o en despliegues de producción con restricciones de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.3) |
| Parametros totales | 70B nominales (la model card del cuantizador reporta 8.030.261.312 en safetensors; dato inconsistente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base mlfoundations-dev/oh-dcft-v3.1-llama-3.3-70b es un ajuste fino completo (tag "full" y "generated_from_trainer") realizado con Llama-Factory sobre Llama 3.3 70B. La arquitectura subyacente es un transformer decoder-only con atención multi-cabeza estándar de la familia Llama 3.3, aunque la model card no especifica detalles sobre número de capas, dimensión oculta ni configuración de atención.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. El tag "conversational" sugiere que el ajuste está orientado a diálogo, pero no se documenta el proceso de alineación. La model card del cuantizador se limita a indicar que se trata de cuantizaciones estáticas del modelo original, sin aportar detalles técnicos adicionales sobre el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del ajuste fino sobre Llama 3.3 70B.
- Generación de código y matemáticas (capacidad esperable del modelo base, no verificada en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en inglés para atención al cliente: el modelo puede gestionar diálogos multi-turno gracias a su naturaleza conversacional y al tamaño de 70B, que aporta coherencia en respuestas largas. Adecuado para entornos donde el inglés es el idioma principal.
- Generación de texto en local con llama.cpp: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, útil para prototipado y pruebas offline.
- Investigación sobre ajustes finos de Llama 3.3: el modelo sirve como caso de estudio para comparar el rendimiento de un fine-tuning completo frente al modelo base en tareas de instrucción.
- Despliegue en entornos con restricciones de VRAM: la variante Q2_K (3,3 GB) permite inferencia en GPUs con 4-6 GB de VRAM, aunque con pérdida de calidad notable.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantización en perplejidad y calidad de respuesta sobre un mismo modelo base.
- Generación de contenido en inglés para blogs o documentación técnica: el modelo puede redactar texto técnico coherente, aunque requiere revisión humana por riesgo de alucinación.
- Fine-tuning posterior o destilación: al estar disponible en GGUF y safetensors, puede servir como punto de partida para experimentos de adaptación, aunque la licencia Llama 3.1 impone restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. Estas cifras corresponden al tamaño del archivo y no incluyen el overhead de contexto KV cache, que puede añadir varios GB según la longitud de contexto.
- GPU recomendadas: para f16, una A100 40GB o H100; para Q8_0, una RTX 4090 (24 GB) o A100; para Q4_K_M y Q5_K_M, una RTX 3090/4090 (24 GB) o RTX 4080 (16 GB) con margen para contexto.
- ¿Cabe en consumer GPU? Sí, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 8-12 GB de VRAM si se limita el contexto; Q2_K y Q3_K_S caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (p. ej., llama-cpp-python). Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| oh-dcft-v3.1-llama-3.3-70b (este) | 70B nominales | no disponible | llama3.1 | GGUF, safetensors | Hugging Face |
| Llama 3.3 70B (Meta) | 70B | 128K (según documentación de Meta) | llama3.3 | safetensors, GGUF (comunidad) | Hugging Face, Meta |
| Llama 3.1 70B (Meta) | 70B | 128K | llama3.1 | safetensors, GGUF (comunidad) | Hugging Face, Meta |
| Qwen 2.5 72B | 72B | 128K | Apache 2.0 (según versión) | safetensors, GGUF | Hugging Face |

La comparativa se limita a datos públicos de los modelos base; no se dispone de benchmarks del ajuste fino oh-dcft que permitan una comparación de rendimiento directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.3, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: presente como en cualquier LLM de gran tamaño; no se ha evaluado específicamente en este ajuste fino.
- Limitaciones de contexto o idioma: el modelo está orientado al inglés según la model card; el rendimiento en castellano no está garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: licencia Llama 3.1, que impone condiciones de uso comercial (política de uso aceptable de Meta) y requiere atribución; no es una licencia de código abierto permisiva.
- Caveat para producción: la inconsistencia en el número de parámetros reportado (8.030.261.312 frente a 70B nominales) sugiere posibles errores en los metadatos del repositorio; conviene verificar el modelo base antes de desplegar.
- El repositorio tiene muy pocas descargas (157) y cero likes, lo que indica baja validación comunitaria; no hay evidencia de pruebas independientes de calidad.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/oh-dcft-v3.1-llama-3.3-70b-GGUF
- Modelo base: https://huggingface.co/mlfoundations-dev/oh-dcft-v3.1-llama-3.3-70b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/oh-dcft-v3.1-llama-3.3-70b-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#oh-dcft-v3.1-llama-3.3-70b-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
