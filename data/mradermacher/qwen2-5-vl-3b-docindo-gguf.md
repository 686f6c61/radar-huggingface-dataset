# mradermacher/Qwen2.5-VL-3B-DocIndo-GGUF

## Resumen

Qwen2.5-VL-3B-DocIndo-GGUF es una cuantización estática en formato GGUF del modelo danielsyahputra/Qwen2.5-VL-3B-DocIndo, publicada por el usuario mradermacher el 11 de abril de 2025. El modelo base es un ajuste fino de Qwen2.5-VL-3B, la variante de 3.085.938.688 parámetros de la familia Qwen2.5-VL de Alibaba, orientada a tareas de visión-lenguaje y, según el nombre, especializada en documentos en indonesio. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El repositorio incluye once cuantizaciones estáticas que van desde Q2_K (1,4 GB) hasta f16 (6,3 GB), lo que facilita el despliegue en GPU con VRAM limitada o incluso en CPU. Se trata de una cuantización de tipo estático (no imatrix); el propio autor ofrece variantes con imatrix en un repositorio separado (Qwen2.5-VL-3B-DocIndo-i1-GGUF).

La relevancia de esta ficha es práctica: permite a desarrolladores evaluar rápidamente si un modelo de 3B con capacidades multimodales y ajuste específico para documentos en indonesio puede cubrir sus necesidades de OCR, extracción de información o análisis documental sin infraestructura de servidor. No obstante, la información pública disponible sobre el modelo base es muy escasa y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), derivada de Qwen2.5-VL-3B |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (según metadatos); el ajuste fino apunta a documentos en indonesio |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-VL-3B, un transformer multimodal de la familia Qwen2.5-VL que combina un codificador visual con un decodificador de lenguaje para tareas de visión-lenguaje. Sobre esa base, danielsyahputra aplicó un ajuste fino adicional (DocIndo) presumiblemente orientado a documentos en indonesio, aunque no se dispone de detalles sobre el dataset, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

La cuantización realizada por mradermacher es estática, con conversión a formato GGUF y vocabulario compatible con llama.cpp. No se documentan innovaciones técnicas adicionales en la model card más allá del proceso estándar de cuantización. El autor indica que las variantes con imatrix, que suelen ofrecer mejor calidad por tamaño, están disponibles en un repositorio aparte.

## Capacidades

- Generación de texto y conversación multi-turno, con soporte de plantilla conversacional (tag conversational).
- Procesamiento de imágenes y documentos visuales, heredado de la arquitectura Qwen2.5-VL.
- Extracción de información de documentos, presumiblemente optimizada para documentos en indonesio por el ajuste fino.
- Capacidades multilingües limitadas: los metadatos solo declaran inglés, aunque el ajuste apunta al indonesio.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de documentos en indonesio: el modelo puede procesar imágenes de formularios, facturas o documentos escaneados y extraer texto o campos estructurados, aprovechando el ajuste fino específico del modelo base.
- OCR asistido en pipelines locales: al estar en GGUF, puede ejecutarse en estaciones de trabajo sin GPU dedicada mediante llama.cpp, integrado en scripts de procesamiento por lotes.
- Análisis de documentos administrativos: clasificación y resumen de documentos oficiales en indonesio en entornos con requisitos de privacidad que impiden usar APIs en la nube.
- Prototipado rápido de aplicaciones visión-lenguaje: la cuantización Q4_K_M (2,0 GB) permite validar ideas en un portátil con GPU de consumo antes de escalar a un modelo mayor.
- Extracción de tablas y datos de imágenes: útil para convertir informes escaneados en datos tabulares, con la salvedad de que la precisión en documentos complejos no está documentada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones para medir el impacto de la compresión en la calidad de salida en tareas documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB (Q2_K), 2,0 GB (Q4_K_M), 2,6 GB (Q6_K) y 3,4 GB (Q8_0); la f16 requiere unos 6,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; las cuantizaciones Q2/Q3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base también puede usarse con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-DocIndo-GGUF (este) | 3,09B | no disponible | no disponible | GGUF | Ajuste fino para documentos en indonesio |
| Qwen2.5-VL-3B (original) | 3,09B | no disponible | no disponible | safetensors | Modelo base multimodal de Alibaba |
| Qwen2.5-VL-7B | ~7B | no disponible | no disponible | safetensors/GGUF | Mayor capacidad, más VRAM |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base Qwen2.5-VL antes de producción.
- El ajuste fino está orientado a documentos en indonesio, pero los metadatos solo declaran inglés; el rendimiento real en otros idiomas es incierto.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de extracción de texto o datos numéricos.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la precisión en tareas documentales; se recomienda Q4_K_M o superior.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El contexto máximo no está especificado; no se debe asumir una ventana larga sin verificarla.
- El modelo tiene solo 190 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen2.5-VL-3B-DocIndo-GGUF
- Modelo base: https://huggingface.co/danielsyahputra/Qwen2.5-VL-3B-DocIndo
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen2.5-VL-3B-DocIndo-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen2.5-VL-3B-DocIndo-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
