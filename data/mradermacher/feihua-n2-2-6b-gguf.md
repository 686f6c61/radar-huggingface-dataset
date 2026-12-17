# mradermacher/Feihua-n2-2.6B-GGUF

## Resumen

Feihua-n2-2.6B-GGUF es la versión cuantizada en formato GGUF del modelo Feihua-n2-2.6B, publicado por el usuario mradermacher como "static quants" del repositorio original de ZZRI. Se trata de un modelo de lenguaje de 2.600 millones de parámetros (2.6B) orientado a inferencia local mediante llama.cpp y entornos compatibles con GGUF, como Ollama o LM Studio.

La relevancia de esta ficha radica en que el repositorio original no está documentado en la información disponible: no se especifican arquitectura, datos de entrenamiento, idiomas ni licencia. El único valor añadido verificable de este repositorio es la disponibilidad de un conjunto amplio de cuantizaciones GGUF (desde Q2_K hasta Q8_0 e IQ4_XS) que permiten ejecutar el modelo en hardware de consumo con distintos compromisos de calidad y memoria.

El modelo no presenta descargas ni likes en el momento de la consulta, lo que sugiere un proyecto reciente o de baja difusión. Cualquier evaluación de producción debería contrastarse con la model card del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.6B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. El nombre "Feihua-n2" sugiere una familia de modelos denominada Feihua, versión n2, pero no se especifica si emplea un transformer estándar, una arquitectura híbrida o mecanismos de atención lineal. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El repositorio de mradermacher es únicamente un conjunto de cuantizaciones estáticas del modelo original alojado en ZZRI/Feihua-n2-2.6B. Los metadatos de conversión indican `convert_type: hf` y `quantize_version: 2`, lo que confirma que los pesos se convirtieron desde el formato Hugging Face antes de cuantizarse a GGUF.

## Capacidades

- Generación de texto: capacidad básica esperable en un modelo de lenguaje de 2.6B, aunque no está documentada explícitamente.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: al disponer de cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en GPUs de consumo con 4-8 GB de VRAM mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos y pruebas sin conexión.
- Despliegue en dispositivos con recursos limitados: las variantes Q2_K y Q3_K reducen el peso a aproximadamente 1-2 GB, permitiendo ejecución en CPU o en GPUs integradas para tareas de generación de texto de baja latencia.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantización del mismo modelo, lo que permite medir empíricamente la degradación de calidad entre Q2_K y Q8_0 en una tarea concreta.
- Integración en pipelines de llama.cpp: al ser GGUF estándar, puede cargarse directamente en servidores compatibles con la API de llama.cpp para servir peticiones HTTP.
- Experimentación académica con modelos pequeños: útil como línea base de 2.6B en estudios sobre destilación, cuantización o ajuste fino, siempre que se verifique la licencia del modelo base.
- Aplicaciones de generación de texto en entornos air-gapped: al no requerir conexión a servicios en la nube, puede emplearse en entornos con restricciones de red, sujeto a la licencia del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q2_K, 2-2,5 GB para Q3_K_M, 2,5-3 GB para Q4_K_M, 3,5-4 GB para Q5_K_M, 4,5-5 GB para Q6_K y 5,5-6 GB para Q8_0 (estimaciones basadas en el tamaño de 2.6B parámetros; no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, A100 o H100 para despliegues de mayor concurrencia; el modelo cabe holgadamente en cualquier GPU con 6 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base ni sobre sus benchmarks para establecer una comparativa rigurosa con alternativas de la misma categoría (por ejemplo, Qwen2.5-3B, Llama-3.2-3B o Gemma-2-2B). Los datos de parámetros, contexto, rendimiento y licencia de Feihua-n2-2.6B no están publicados en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Feihua-n2-2.6B-GGUF | 2.6B | no disponible | no disponible | Hugging Face (mradermacher) |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no haber model card del modelo base, no se puede evaluar el sesgo.
- Riesgo de alucinación: no cuantificado; los modelos de 2.6B suelen presentar mayor tasa de alucinación que modelos de mayor tamaño, pero no hay datos específicos.
- Limitaciones de contexto o idioma: no disponible; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está indicada en el repositorio; es imprescindible consultar la licencia del modelo original en ZZRI/Feihua-n2-2.6B antes de cualquier uso comercial.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria. Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar notablemente la calidad. No se han publicado evaluaciones de seguridad ni de robustez.
- El modelo no incluye información sobre tool calling, agentes ni capacidades multimodales, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Feihua-n2-2.6B-GGUF
- Modelo original: https://huggingface.co/ZZRI/Feihua-n2-2.6B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
