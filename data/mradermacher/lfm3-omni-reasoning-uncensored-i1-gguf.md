# mradermacher/LFM3-Omni-Reasoning-Uncensored-i1-GGUF

## Resumen

`mradermacher/LFM3-Omni-Reasoning-Uncensored-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo base `mrzenin/LFM3-Omni-Reasoning-Uncensored`. El nombre sugiere que el modelo original deriva de la familia LFM3 (Liquid Foundation Model 3) en una variante "Omni" con capacidades de razonamiento y un ajuste orientado a eliminar restricciones de contenido ("uncensored"). La cuantización se ha realizado con el metodo i1 (imatrix), que emplea una matriz de importancia para reducir la perdida de calidad en precisiones bajas.

El repositorio ofrece un conjunto amplio de niveles de cuantizacion (desde IQ1_S hasta Q6_K) pensados para ejecucion en llama.cpp y derivados, lo que permite desplegar el modelo en hardware con VRAM limitada. El modelo base tiene 899 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos aptos para equipos de consumo.

La relevancia de esta ficha radica en que se trata de un artefacto de cuantizacion derivado, sin model card tecnica propia ni datos de evaluacion publicados; la informacion disponible se limita a los metadatos del repositorio y a las notas del proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 899.013 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "LFM3" sugiere que deriva de la familia Liquid Foundation Model de Liquid AI, pero no hay datos confirmados sobre si emplea un transformer clasico, una arquitectura hibrida o un modelo de espacio de estados (SSM). Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: se han generado cuantizaciones ponderadas con imatrix (metodo i1) a partir del modelo `mrzenin/LFM3-Omni-Reasoning-Uncensored`, con `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`. El etiquetado "nicoboss" aparece en los metadatos de la model card, sin mas contexto. No se ha omitido el modulo multimodal (`skip_mmproj` vacio), lo que sugiere que las cuantizaciones conservan los tensores del proyector multimodal si el modelo base los incluye.

## Capacidades

- Generacion de texto y razonamiento, segun indica el nombre del modelo ("Reasoning").
- Capacidades multimodales potenciales, segun el nombre "Omni" y la ausencia de `skip_mmproj` en la cuantizacion.
- Modo de razonamiento explicito (etiquetas think), inferido del nombre "Reasoning"; no confirmado en la documentacion.
- Ajuste "uncensored": el modelo base ha sido modificado presumiblemente para reducir rechazos de contenido, aunque no se documenta el metodo.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible.

## Casos de uso

- Ejecucion local en equipos de consumo: las cuantizaciones Q4_K_M o Q3_K_M permiten ejecutar un modelo de ~900M de parametros en GPU con 4-8 GB de VRAM mediante llama.cpp u Ollama, con latencia baja para tareas interactivas.
- Prototipado de asistentes conversacionales sin conexion: al ser un modelo pequeno y cuantizado, puede integrarse en aplicaciones de escritorio o moviles para generacion de texto offline.
- Experimentacion con modelos "uncensored": util para investigadores que estudian el comportamiento de modelos sin filtros de seguridad, siempre que se respeten las obligaciones legales y eticas aplicables.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 niveles de cuantizacion distintos, lo que permite medir el impacto de la precision en la calidad de salida sobre el mismo modelo base.
- Generacion de texto en entornos con recursos muy limitados: las variantes IQ1_S e IQ2_M permiten ejecucion en CPU o en GPUs integradas, a costa de mayor degradacion de calidad.
- Filtrado o clasificacion de texto en pipelines ligeros: un modelo de ~900M de parametros cuantizado a Q4 puede procesar grandes volumenes de texto con bajo coste computacional.
- Base para fine-tuning o destilacion: las cuantizaciones no son adecuadas para reentrenamiento, pero el modelo base referenciado si podria servir como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~900M de parametros ocupa aproximadamente 0,5-0,6 GB en FP16, ~0,3-0,5 GB en Q8, ~0,25-0,3 GB en Q4_K_M y ~0,15-0,2 GB en IQ2/IQ1. Estas cifras son estimaciones basadas en el numero de parametros; no provienen de mediciones publicadas.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y superiores; las variantes IQ1/IQ2 pueden ejecutarse incluso en CPU.
- Compatibilidad con GPU de consumo: si, cabe en GPUs como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-Reasoning-Uncensored-i1-GGUF (este) | ~899M | no disponible | no disponible | GGUF | Cuantizaciones i1 de un modelo base no documentado |
| mrzenin/LFM3-Omni-Reasoning-Uncensored | ~899M | no disponible | no disponible | safetensors (presumible) | Modelo base del que derivan las cuantizaciones |
| Qwen2.5-0.5B-Instruct | ~500M | 32K | Apache 2.0 | safetensors, GGUF | Alternativa pequena con licencia permisiva y benchmarks publicados |
| Llama-3.2-1B-Instruct | ~1.2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto largo y evaluacion publicada |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el contexto, los idiomas ni la licencia del modelo base; estos datos deben verificarse en el repositorio `mrzenin/LFM3-Omni-Reasoning-Uncensored` antes de cualquier uso en produccion.
- El ajuste "uncensored" implica que el modelo puede generar contenido que otros modelos rechazarian; el usuario asume la responsabilidad legal y etica de su uso.
- Riesgo de alucinacion elevado en modelos de ~900M de parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad de salida; se recomienda Q4_K_M o superior para uso general.
- No se han publicado resultados de benchmarks, por lo que no es posible evaluar su rendimiento frente a alternativas.
- La licencia no esta disponible; no se puede confirmar si se permite uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamano del repo figura como 0.0 GB en los metadatos, lo que sugiere que los archivos GGUF podrian no estar subidos o que los metadatos estan incompletos; conviene verificar la lista de archivos antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-Omni-Reasoning-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/mrzenin/LFM3-Omni-Reasoning-Uncensored
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
