# fengpeisheng1/Qwen3.8-9B-Distill-Defiant-Fable-SLERP

## Resumen

Qwen3.8-9B-Distill-Defiant-Fable-SLERP es un modelo de lenguaje multimodal (image-text-to-text) resultado de la fusión de dos modelos derivados de la familia Qwen: DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP y petruhonk/Qwen3.8-9B-Distill-uncensored-heretic. El autor de la ficha en Hugging Face es el usuario fengpeisheng1, que lo publica bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un merge de pesos realizado con la herramienta mergekit.

El modelo combina dos linajes con orientación explícita a la eliminación de restricciones de contenido (etiquetados como "uncensored" y "heretic" en los nombres de los modelos base). Ambos modelos originales rondan los 9.000 millones de parámetros, por lo que el resultado conserva un tamaño aproximado de 9.400 millones de parámetros totales, con un repositorio de 18,8 GB en precisión bfloat16.

La relevancia de esta ficha es limitada en términos de innovación técnica: se trata de un experimento de fusión de pesos sin model card propia más allá de la configuración YAML del merge, sin datos de entrenamiento, benchmarks ni evaluación publicados. Es útil como ejemplo de aplicación de SLERP con parámetros de interpolación variables por tipo de capa, pero no debe considerarse un modelo listo para producción sin una evaluación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), linaje Qwen3.5/Qwen3.8 |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento. La arquitectura subyacente corresponde al linaje Qwen multimodal con torre de visión: la configuración YAML del merge opera sobre `model.language_model.layers` (32 capas) y `model.visual.blocks` (27 bloques), lo que confirma una estructura de transformer de lenguaje acoplado a un encoder visual por bloques. El tamaño total de 9.409.813.744 parámetros es coherente con un modelo denso de ~9B con componentes multimodales.

El método de fusión es SLERP (interpolación esférica) aplicado capa a capa, con parámetros `t` variables según el tipo de subcapa: para `self_attn` se usa la secuencia [0, 0.5, 0.3, 0.7, 1], para `mlp` la secuencia inversa [1, 0.5, 0.7, 0.3, 0], y un valor por defecto de 0.5 para el resto. El modelo base de referencia para la interpolación es petruhonk/Qwen3.8-9B-Distill-uncensored-heretic. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO) en los modelos de origen, más allá de sus nombres que sugieren ajustes orientados a reducir el rechazo de contenido.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del pipeline `conversational` declarado en los tags.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con torre visual fusionada por SLERP.
- Razonamiento y generación de código: capacidad esperable por el linaje Qwen, aunque no verificada en esta ficha.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Modo thinking con etiquetas think: no disponible (no declarado en la model card).
- Comportamiento "uncensored": los modelos base están etiquetados explícitamente como tales, pero no hay evaluación publicada del efecto real del merge.

## Casos de uso

- Investigación sobre fusión de modelos: el modelo sirve como caso de estudio reproducible del método SLERP con parámetros `t` por subcapa, útil para analizar cómo afecta la interpolación diferenciada de atención y MLP a la coherencia del modelo resultante.
- Experimentación con modelos multimodales sin restricciones: para investigadores que estudian el comportamiento de modelos con menor rechazo de contenido, en entornos controlados y con revisión humana.
- Prototipado de asistentes conversacionales con entrada de imagen: el pipeline image-text-to-text permite probar flujos de descripción de imágenes o respuesta a consultas visuales, aunque sin garantías de calidad por falta de benchmarks.
- Comparación de linajes Qwen3.5 frente a Qwen3.8: al fusionar ambos linajes, permite estudiar diferencias de comportamiento entre versiones de la familia en tareas concretas definidas por el evaluador.
- Base para nuevos merges: el modelo puede actuar como punto de partida para experimentos de fusión adicionales (TIES, DARE, model stock) dentro de la comunidad de mergekit.
- Evaluación de sesgos y seguridad: útil como sujeto de pruebas en pipelines de red teaming que midan la eficacia de las salvaguardas en modelos derivados de bases "uncensored".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la model card ni los metadatos de Hugging Face incluyen evaluaciones de MMLU, HumanEval, GSM8K, MMMU ni métricas multimodales.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 24 GB para inferencia con contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB (requiere cuantización propia, no publicada por el autor).
- VRAM estimada en cuantización de 4 bits: en torno a 6-7 GB (requiere cuantización propia).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bfloat16 con gestión cuidadosa de memoria, y en GPUs de 12-16 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en producción una vez validado el modelo, llama.cpp/Ollama si se generan cuantizaciones GGUF propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-Defiant-Fable-SLERP | 9,41B | no disponible | Sí (image-text-to-text) | Apache 2.0 | No |
| petruhonk/Qwen3.8-9B-Distill-uncensored-heretic (base) | ~9B | no disponible | Sí (según linaje) | no disponible en esta ficha | No |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP (base) | ~9B | no disponible | no disponible | no disponible en esta ficha | No |

La comparativa con modelos de la familia Qwen oficial (Qwen2.5-VL-7B, Qwen3-8B) no puede completarse con datos verificados en esta ficha, ya que no se dispone de benchmarks del modelo fusionado. Cualquier comparación de rendimiento sería especulativa.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, ni evaluación de calidad, ni pruebas de regresión publicadas; el rendimiento real es desconocido.
- Riesgo de degradación por merge: la fusión SLERP de dos modelos con ajustes distintos puede producir incoherencias, olvidos de capacidades o respuestas degeneradas que solo se detectan con pruebas empíricas.
- Contenido sin filtros: los modelos base están etiquetados como "uncensored" y "heretic"; es previsible una menor adherencia a salvaguardas, con riesgo de generar contenido inapropiado, ofensivo o dañino. No apto para aplicaciones de cara al público sin capas adicionales de moderación.
- Sesgos desconocidos: no se han documentado sesgos de género, raza, idioma o cultura; al no haber evaluación, el riesgo es indeterminado.
- Riesgo de alucinación: no cuantificado; los merges de modelos conversacionales suelen mantener o aumentar la propensión a inventar datos.
- Idiomas y contexto no documentados: se desconoce la ventana de contexto efectiva y la cobertura lingüística, lo que impide planificar su uso en producción multilingüe o con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; conviene verificar la licencia de los modelos base por si impusieran restricciones adicionales.
- Modelo de autor individual sin mantenimiento conocido: creado y actualizado el mismo día (13 de diciembre de 2026), con 0 descargas y 0 likes; no hay hoja de ruta ni soporte.
- Fecha de creación futura en los metadatos: el timestamp de creación (2026-12-13) es posterior a la fecha actual de redacción; conviene tratar los metadatos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3.8-9B-Distill-Defiant-Fable-SLERP
- Modelo base 1: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Modelo base 2: https://huggingface.co/petruhonk/Qwen3.8-9B-Distill-uncensored-heretic
- Repositorio de mergekit: https://github.com/cg123/mergekit
- Referencia sobre SLERP: https://en.wikipedia.org/wiki/Slerp
