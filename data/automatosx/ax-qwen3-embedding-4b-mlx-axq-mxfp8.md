# AutomatosX/AX-Qwen3-Embedding-4B-MLX-AXQ-MXFP8

## Resumen

AX-Qwen3-Embedding-4B-MLX-AXQ-MXFP8 es una cuantizacion mixta del modelo de embeddings Qwen3-Embedding-4B de Alibaba Qwen, empaquetada en formato MLX Safetensors para ejecucion nativa en Apple Silicon. La desarrolla AutomatosX mediante su toolkit propietario AXQuant (AXQ), que aplica pisos de proteccion de precision a tensores sensibles (embeddings, normalizaciones) mientras cuantiza el resto del camino de texto en 8 bits con grupo de 32. El resultado es un checkpoint de 4.021.774.336 parametros logicos con un BPW medido de 8,2505 sobre el modelo principal y un peso en disco de 4,15 GB.

El modelo base es un transformer denso de la familia Qwen3, aqui configurado para extraccion de caracteristicas y similitud semantica de frases (pipeline `feature-extraction`), no para generacion autoregresiva. Su interes practico es doble: por un lado permite ejecutar un modelo de embeddings de 4B en Macs con memoria unificada, algo inviable con los pesos BF16 originales; por otro, sirve como evidencia tecnica del pipeline de cuantizacion AXQ, que el propio autor etiqueta explicitamente como desarrollo y no como certificado de calidad.

Conviene subrayar que el autor no publica mediciones de calidad, de contexto largo ni de velocidad de kernel, y que el paquete esta pendiente de reconstruccion con una version mejorada del toolkit. Es, por tanto, un artefacto para evaluacion e investigacion en el ecosistema MLX, no una opcion recomendada sin validacion previa para produccion critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM, camino de texto optimizado) |
| Parametros totales | 4.021.774.336 (4,02B logicos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens configurados; limite practico segun memoria unificada |
| Tipos de cuantizacion | MXFP8 (presupuesto de almacenamiento), cuantizacion mixta AXQ: 8 bits con grupo de 32 en el 100% de los pesos principales, BF16 en 196.096 parametros protegidos; metodos `affine` y `bf16` |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; hereda los del modelo base Qwen3-Embedding-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (no incluye pesos PyTorch ni GGUF) |
| BPW medido (modelo principal) | 8,2505 |
| BPW medido (total) | 8,2505 |
| Tamano de pesos safetensors | 4,15 GB |
| Descarga completa aproximada | 4,16 GB |
| Cuantizador | AXQuant 1.9.0 |
| Runtime principal | MLX-LM (MLX 0.32.1, MLX-LM 0.31.3 registrados en la conversion) |
| MTP presente | No |
| Vision presente | No |
| Audio presente | No |
| Revision del modelo base | `5cf2132abc99cad020ac570b19d031efec650f2b` |

## Arquitectura y entrenamiento

El checkpoint no se entrena desde cero: es una conversion directa del modelo BF16 Qwen/Qwen3-Embedding-4B a pesos MLX cuantizados. La arquitectura subyacente es un transformer denso de la familia Qwen3 con 4,02B parametros, reutilizado como codificador de embeddings (pipeline `feature-extraction`, tags `embedding` y `sentence-similarity`). El proceso AXQ mantiene en BF16 un conjunto reducido de tensores protegidos (196.096 parametros, embeddings y normalizaciones entre ellos) y aplica cuantizacion de 8 bits con tamano de grupo 32 al resto del camino de texto, lo que arroja el BPW medido de 8,2505 frente al presupuesto planificado de 9,0003.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal: el paquete declara explicitamente `MTP present: False`, sin sidecar de vision ni de audio, y no incluye un `model-manifest.json` nativo validado para AX Engine, por lo que la ejecucion nativa en ese motor no esta establecida. La auditoria de formato de runtime del 6 de octubre de 2026 corrigio el modo del contenedor de cuantizacion de `affine` a `mxfp8` en ambos bloques de configuracion tras inspeccionar las cabeceras de cada modulo cuantizado, sin alterar los bytes de peso ni las asignaciones de precision por modulo.

## Capacidades

- Extraccion de caracteristicas y generacion de embeddings de texto para similitud semantica y recuperacion (pipeline declarado: `feature-extraction`).
- Busqueda semantica y recuperacion densa (dense retrieval) sobre corpus documentales, gracias a la ventana configurada de 40.960 tokens.
- Calculo de similitud entre frases y documentos (tag `sentence-similarity`).
- Inferencia de texto estandar sobre el backbone mediante MLX-LM, segun la model card.
- Capacidades multilingues: no declaradas explicitamente en la ficha; dependen del modelo base Qwen3-Embedding-4B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el paquete esta orientado a embeddings, no a generacion agentica.
- Modo thinking, vision, audio y MTP: no presentes (`Vision present: False`, `Audio present: False`, `MTP present: False`).

## Casos de uso

- Busqueda semantica en aplicaciones locales para macOS: indexar documentacion interna y recuperar pasajes por similitud vectorial ejecutando el modelo en MLX sobre memoria unificada, sin depender de GPU dedicada ni de servicios en la nube.
- Motor de RAG en prototipos de escritorio: generar embeddings de chunks de hasta decenas de miles de tokens de contexto por documento y alimentar un almacen vectorial local, aprovechando la ventana configurada de 40.960 tokens.
- Deduplicacion y agrupamiento de contenido: calcular similitud entre articulos, tickets o registros para detectar duplicados y agrupar semanticamente, con un modelo de 4B que cabe en 4,16 GB de descarga.
- Clasificacion zero-shot por similitud: comparar embeddings de textos entrantes contra descripciones de categoria para enrutar correos, incidencias o moderacion de contenido sin entrenamiento adicional.
- Evaluacion comparativa de cuantizacion: usar este pack junto a los hermanos 4bit y 8bit del mismo autor para medir el impacto del BPW en la calidad de recuperacion dentro de un pipeline de investigacion sobre AXQuant.
- Prototipado en Apple Silicon para equipos de investigacion: validar arquitecturas de recuperacion o clustering antes de migrar a despliegues con GPU, gracias a la licencia Apache 2.0 y al formato MLX nativo.
- Filtrado previo en pipelines de datos: puntuar pares consulta-documento por similitud para reducir el volumen que pasa a etapas mas costosas de un sistema de busqueda o recomendacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y advierte que la etiqueta de producto AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria: al ser MLX sobre Apple Silicon, el modelo reside en memoria unificada. La descarga completa ocupa unos 4,16 GB y los pesos safetensors 4,15 GB; se recomienda reservar al menos 6-8 GB de memoria unificada libre para margen de activaciones y cache KV en contextos largos.
- GPU recomendadas: no disponibles en la informacion proporcionada. El runtime objetivo es Apple Silicon (tag `apple-silicon`); no se documentan requisitos para GPU NVIDIA o AMD.
- GPU de consumo: el formato MLX no esta pensado para GPU de consumo tipo RTX 4090; en el ecosistema Apple, cabe en equipos con memoria unificada de 16 GB o superior, aunque el fabricante no publica una lista validada.
- Opciones de despliegue: MLX-LM como runtime principal (`mlx_lm.generate`); AX Engine nativo no establecido por falta de `model-manifest.json` validado. No hay pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente a este paquete.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad de kernel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3-Embedding-4B-MLX-AXQ-MXFP8 (este) | 4,02B | 40.960 tokens | Safetensors MLX, 8,2505 BPW medido | Apache 2.0 | Evidencia de desarrollo; sin benchmarks publicados |
| AX-Qwen3-Embedding-4B-MLX-AXQ-4bit (hermano) | 4,02B | No disponible en la informacion | Safetensors MLX, presupuesto AXQ menor | Apache 2.0 | Menor almacenamiento; consultar BPW exacto |
| AX-Qwen3-Embedding-4B-MLX-AXQ-8bit (hermano) | 4,02B | No disponible en la informacion | Safetensors MLX, presupuesto cercano a 8 BPW | Apache 2.0 | Mayor precision media |
| Qwen/Qwen3-Embedding-4B (base) | 4,02B | No disponible en la informacion | BF16 (formato original) | Apache 2.0 | Referencia de calidad; mayor huella de memoria |

No se dispone de datos de rendimiento comparado (benchmarks de recuperacion o MTEB) en la informacion proporcionada para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- Paquete etiquetado como evidencia de desarrollo: el autor advierte que no es un certificado de calidad y que sera reconstruido con una version mejorada de AXQuant, reemplazando los archivos actuales por una nueva revision.
- Ausencia total de benchmarks: no hay mediciones publicadas de calidad de embeddings, contexto largo, velocidad de kernel ni exactitud MTP.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al derivar del modelo base Qwen3-Embedding-4B, hereda los sesgos de este, no descritos aqui.
- Contexto: los 40.960 tokens son el maximo configurado; el limite practico depende de la memoria unificada disponible y puede degradarse en equipos con poca RAM.
- Idiomas: la ficha no declara lista de idiomas; la cobertura multilingue depende del modelo base y no esta verificada para este checkpoint.
- Compatibilidad: MLX-LM puede ignorar los metadatos de runtime de AXQuant y los sidecars opcionales; la ejecucion en AX Engine no esta establecida. No hay pesos PyTorch ni GGUF, lo que limita el despliegue fuera de Apple Silicon.
- Licencia Apache 2.0: permite uso comercial, pero el autor no otorga ninguna garantia de calidad ni de idoneidad para produccion.
- Reproducibilidad: conviene fijar un commit del repositorio en lugar de depender de `main`, dado el aviso de reconstruccion pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-4B-MLX-AXQ-MXFP8
- Modelo base Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B/tree/5cf2132abc99cad020ac570b19d031efec650f2b
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-4B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-4B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
