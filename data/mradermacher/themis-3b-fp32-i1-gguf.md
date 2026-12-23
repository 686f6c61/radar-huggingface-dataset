# mradermacher/Themis-3B-FP32-i1-GGUF

## Resumen

Themis-3B-FP32-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Themis-3B-FP32, publicada por el usuario mradermacher en Hugging Face. El modelo base, alojado en el repositorio TitleOS/Themis-3B-FP32, es un modelo de lenguaje de aproximadamente 3.000 millones de parámetros (el metadato del Hub indica 1.887.800 parámetros de pesos completos, cifra que no coincide con la nomenclatura "3B" del nombre y que probablemente refleje un recuento parcial o un error de metadatos). El repositorio de cuantizaciones ofrece más de veinte variantes GGUF con distintos niveles de compresión, desde Q2_K hasta Q6_K, incluyendo variantes IQ (imatrix) de baja precisión.

La relevancia de esta publicación radica en que facilita el despliegue del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF, algo especialmente útil para modelos de tamaño medio (3B) que pueden ejecutarse en GPU de gama media o incluso en CPU. La información disponible sobre el modelo base es muy escasa: no se detallan la arquitectura, los datos de entrenamiento, los idiomas soportados ni la licencia en la model card del repositorio de cuantizaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | ~3B según el nombre; metadato del Hub: 1.887.800 (discrepancia no aclarada) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en FP32 según el nombre del repositorio fuente |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Themis-3B-FP32 en la información proporcionada. El nombre sugiere un transformer de aproximadamente 3.000 millones de parámetros, pero no se confirma el tipo de arquitectura (transformer denso, MoE, híbrido, SSM), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único documentado en la model card es el proceso de cuantización: las variantes GGUF se generaron con el método de cuantización con imatrix (weighted/imatrix quants), lo que implica que se empleó una matriz de importancia para preservar mejor los pesos más relevantes durante la compresión. Los comentarios de la model card indican `quantize_version: 2`, `convert_type: hf` y `output_tensor_quantised: 1`, lo que confirma que la conversión se realizó desde pesos en formato Hugging Face.

## Capacidades

- No se han documentado capacidades específicas del modelo en la información disponible.
- No hay indicación de soporte de tool calling o function calling.
- No hay indicación de soporte de agentes o razonamiento multi-paso.
- No se especifican capacidades multilingües.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido.
- Se asume generación de texto por ser un modelo de lenguaje, pero no está confirmado explícitamente.

## Casos de uso

- Inferencia local en equipos de consumo: las variantes Q4_K_M y Q4_K_S permiten ejecutar un modelo de ~3B parámetros en GPU con 6-8 GB de VRAM o en CPU con llama.cpp, útil para prototipos y pruebas offline sin depender de servicios en la nube.
- Despliegue en dispositivos con recursos limitados: las variantes IQ2 e IQ3 reducen el tamaño del modelo a un rango de aproximadamente 1-2 GB, adecuadas para entornos embebidos o portátiles antiguos, a costa de una mayor pérdida de calidad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte variantes del mismo modelo, lo que permite medir el impacto de cada nivel de cuantización en tareas concretas de generación de texto.
- Integración en pipelines con llama.cpp u Ollama: el formato GGUF es compatible con estas herramientas, lo que facilita su uso como componente en aplicaciones de procesamiento de texto por lotes.
- Experimentación académica con modelos de tamaño medio: útil para estudios sobre degradación de calidad por cuantización en modelos de ~3B parámetros.
- Servidores de bajo coste: la variante Q6_K o Q5_K_M puede servir en entornos con una única GPU de gama media para tareas de generación de texto con requisitos de calidad moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (orientativa, según el tamaño típico de un modelo de ~3B parámetros en GGUF): Q2_K ~1,2-1,5 GB; Q4_K_M ~2,0-2,5 GB; Q6_K ~2,8-3,2 GB; FP32 del modelo base ~12 GB.
- GPU recomendadas: modelos de 3B en Q4 caben en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) con margen amplio; en Q6 también caben en GPUs de 8 GB.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más para cuantizaciones Q4 y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se menciona compatibilidad con vLLM o TGI (que suelen requerir safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos del modelo base (arquitectura, contexto, rendimiento, licencia) que permitan una comparación rigurosa con alternativas de la misma categoría, como Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini. La ausencia de benchmarks y de especificaciones del modelo base impide establecer una comparativa fundamentada.

## Limitaciones y advertencias

- La información sobre el modelo base es mínima: no se conocen arquitectura, datos de entrenamiento, idiomas ni licencia.
- La licencia no está especificada en el repositorio de cuantizaciones; antes de un uso comercial es imprescindible consultar el repositorio fuente TitleOS/Themis-3B-FP32.
- Existe una discrepancia entre el nombre "3B" y el metadato del Hub (1.887.800 parámetros de pesos completos), lo que genera incertidumbre sobre el tamaño real del modelo.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) pueden degradar notablemente la calidad de generación; se recomienda Q4_K_M o superior para uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se han publicado evaluaciones de sesgo, alucinación ni comportamiento en producción.
- El tamaño del repositorio figura como 0.0 GB, lo que puede indicar que los archivos no están subidos o que los metadatos están incompletos.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Themis-3B-FP32-i1-GGUF
- Modelo base: https://huggingface.co/TitleOS/Themis-3B-FP32
