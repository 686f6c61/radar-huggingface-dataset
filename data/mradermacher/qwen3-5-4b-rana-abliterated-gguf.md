# mradermacher/Qwen3.5-4B-RANA-abliterated-GGUF

## Resumen

Qwen3.5-4B-RANA-abliterated-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo de abliteración QQwen3.5-4B-RANA-abliterated publicado por el usuario abliterant. Se trata, por tanto, de una conversión a GGUF de un derivado "abliterated" de una supuesta base Qwen3.5-4B, no de un modelo entrenado desde cero ni de una publicación oficial del equipo Qwen.

El repositorio contiene una única serie de ficheros GGUF con distintos niveles de cuantización (de Q2_K a F16), pensados para ejecución local con llama.cpp y derivados. La model card únicamente documenta los metadatos de conversión generados por la herramienta de mradermacher y enlaza al repositorio original; no se incluye ninguna descripción técnica del modelo base, del proceso de abliteración ni de los datos de entrenamiento.

Su relevancia actual es limitada y de nicho: sirve para probar variantes alineadas de forma deliberadamente laxa en un tamaño de 4B ejecutable en hardware de consumo, pero el repositorio presenta cifras de descargas e interacción nulas o mínimas y no aporta licencia, idiomas ni parámetros declarados, lo que impide evaluarlo con rigor para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base según el nombre: Qwen3.5-4B; arquitectura no documentada en el repositorio) |
| Parámetros totales | no disponible (el tamaño de 4B procede únicamente del nombre; el recuento no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas; convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en el contenido disponible. El nombre del modelo apunta a una base Qwen3.5-4B, y el sufijo "abliterated" indica que se ha aplicado una técnica de abliteración, consistente en editar los pesos para eliminar la dirección de rechazo en la representación interna y reducir las negativas del modelo ante ciertas peticiones. El repositorio evaluado no es el original, sino una reelaboración de cuantizaciones generadas por mradermacher a partir del modelo de abliterant.

Los metadatos de conversión indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, y se aplica una conversión estándar a GGUF desde pesos Hugging Face. No se documentan datos de entrenamiento, número de tokens, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones de inferencia. Tampoco se especifica si la abliteración se aplicó por capas, con qué metodología ni con qué impacto medido en las evaluaciones de seguridad del modelo base.

## Capacidades

- Generación de texto en general, heredada del modelo base Qwen3.5-4B; no verificada en el repositorio.
- Capacidad de razonamiento y código: no disponible como dato documentado; depende del modelo base.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial derivada de la abliteración: reducción de negativas ante contenido que el modelo base rechazaría; el alcance y la fiabilidad de este efecto no están documentados.

## Casos de uso

- Investigación en seguridad de modelos: sirve para estudiar cómo la abliteración altera las tasas de rechazo y la calidad de las respuestas, siempre que se compare con el modelo base y con la versión oficial no modificada.
- Experimentos de dumping de pesos en laboratorio: los ficheros de Q4_K_M y superior permiten reproducir la conversión en llama.cpp y analizar qué capas se ven afectadas por la abliteración.
- Ajuste fino de bajo coste en hardware de consumo: el formato GGUF y el tamaño de 4B facilitan pruebas de LoRA o fine-tuning con recursos limitados, aunque la licencia no declarada impide confirmar el uso comercial.
- Benchmarking comparativo de cuantizaciones: los 12 niveles de cuantización disponibles permiten medir la degradación de calidad perceptual y de perplejidad entre Q2_K y F16.
- Despliegue en entornos aislados sin conexión: al ser GGUF con licencia no documentada, encaja mejor en pruebas internas y sandbox que en producción, combinando llama.cpp u Ollama para validar comportamientos antes de escalar.
- Generación de contenido creativo sin restricciones: es el uso típico de los modelos abliterated, pero no hay evidencia de calidad ni de seguridad en este repositorio, por lo que solo se recomienda en contextos de investigación controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Si se confirma un tamaño de 4B, orientativamente F16 no cabría en GPU de 8 GB, Q8_0 y Q6_K rondarían 4-5 GB, y Q4_K_M sería apto para tarjetas de 6-8 GB; estas cifras son estimaciones y no datos del repositorio.
- GPU recomendadas: ninguna documentada. Para un supuesto 4B en cuantización de 4 bits, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en servidor, A100 o H100 serían sobredimensionadas.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, text-generation-webui con backend GGUF y vLLM (solo si existe soporte para GGUF).
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización, sin que se hayan documentado valores.
- El repositorio ocupa 1.0 GB, lo que es coherente con la suma de los 12 niveles de cuantización de un modelo de ~4B, pero el tamaño de los pesos concretos no se detalla.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3.5-4B-RANA-abliterated-GGUF | no disponible (4B según el nombre) | no disponible | no disponible | GGUF | repositorio único, 0 descargas, 1 like |
| abliterant/Qwen3.5-4B-RANA-abliterated | no disponible | no disponible | no disponible | pesos HF | repositorio origen citado en la model card |
| Qwen3.5-4B (oficial, referencia) | no disponible en esta búsqueda | no disponible | no disponible | safetensors, GGUF | no consultado en esta ficha |

No se dispone de información verificada de las alternativas ni de resultados cuantitativos que permitan una comparación de rendimiento; la tabla refleja únicamente lo documentado en el repositorio analizado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede determinar si el uso comercial está permitido; en la práctica, debe considerarse no apto para producción hasta que el autor de aclare la licencia.
- Sesgos conocidos: no documentados, pero la abliteración puede alterar el comportamiento del modelo base de forma desigual en distintas lenguas y dominios.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas de calidad.
- El proceso de abliteración elimina parte de las salvaguardas del modelo base, por lo que las respuestas ante contenido sensible son impredecibles y no aptas para entornos con usuarios finales.
- El recuento de parámetros no está verificado y el tamaño "4B" solo aparece en el nombre; la VRAM estimada debe considerarse orientativa.
- Idiomas y longitud de contexto no disponibles; no se asuma un contexto largo sin confirmarlo en el repositorio origen.
- Repositorio sin descargas y con un único like: no hay evidencia comunitaria de funcionamiento ni de calidad de las cuantizaciones.
- Los ficheros locales requieren verificar su integridad frente a los hashes publicados, dado el carácter no oficial de la conversión.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/mradermacher/Qwen3.5-4B-RANA-abliterated-GGUF
- Modelo origen citado: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- No se han encontrado más enlaces (papers, blogs, demos o repositorios) en la búsqueda web proporcionada.
