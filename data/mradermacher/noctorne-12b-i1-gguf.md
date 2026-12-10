# mradermacher/Noctorne-12B-i1-GGUF

## Resumen

Noctorne-12B-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Noctorne-12B, publicada por el usuario mradermacher bajo su colección habitual de quants. El modelo base, alojado por priyansupanda, no dispone de model card pública en la información consultada, por lo que los detalles sobre arquitectura, datos de entrenamiento y capacidades no están documentados por el autor original. La relevancia de esta publicación radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos completos.

El repositorio se creó el 10 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes. El tamaño del repo aparece como 0.0 GB y el dato de parámetros totales en safetensors es de 3.719.336, una cifra que no concuerda con la denominación "12B" del nombre del modelo y que probablemente corresponda a un tensor parcial o a un error de metadatos. Se recomienda tratar ese dato con cautela.

La licencia no está indicada y no se han publicado idiomas soportados ni pipeline asociado. Todo apunta a un modelo derivado de la familia Mistral o similar por el tamaño nominal de 12B, pero no hay confirmación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, sin confirmar) |
| Parametros totales | 3.719.336 segun safetensors (no concuerda con el nombre "12B"; dato no fiable) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted quants) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Noctorne-12B. La model card del repositorio GGUF solo documenta el proceso de cuantización: se trata de cuantizaciones con matriz de importancia (imatrix) generadas a partir de los pesos del modelo original de priyansupanda. Los metadatos internos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que el punto de partida fueron pesos en formato Hugging Face convertidos a GGUF.

El tag `nicoboss` aparece en los metadatos, lo que sugiere el uso de la herramienta de cuantización desarrollada por ese autor. No hay información sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas. La omisión de `mmproj` en las cuantizaciones (`skip_mmproj: 1`) indica que no se ha incluido proyector multimodal, lo que apunta a un modelo puramente de texto, aunque no puede confirmarse.

## Capacidades

- Generación de texto: capacidad presumible por tratarse de un modelo de lenguaje de 12B nominales, aunque no está documentada.
- Razonamiento y código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la ausencia de `mmproj` sugiere que no hay visión.

## Casos de uso

- Inferencia local en hardware de consumo: al ofrecerse en cuantizaciones desde Q2_K hasta Q6_K, el modelo puede ejecutarse en equipos con GPU de gama media mediante llama.cpp u Ollama, siempre que el usuario valide previamente la calidad del modelo base.
- Experimentación con cuantizaciones: útil para comparar el impacto de distintas cuantizaciones (IQ2 frente a Q4_K_M, por ejemplo) sobre la perplejidad y la calidad de generación en un mismo modelo.
- Prototipado rápido de asistentes conversacionales: si el modelo base rinde aceptablemente, las variantes Q4_K_M o Q5_K_M permiten desplegar un chatbot local sin depender de APIs externas.
- Evaluación comparativa de modelos de 12B: sirve como punto de comparación frente a otras familias del mismo tamaño en tareas de generación y razonamiento, una vez validado el modelo original.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Integración en pipelines de generación por lotes: con llama.cpp server o vLLM (si se convierte a otro formato), puede procesar lotes de texto para tareas de resumen o clasificación, sujeto a validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 12B, las cuantizaciones Q4_K_M requieren en torno a 7-8 GB de VRAM; Q6_K alrededor de 10-11 GB; Q2_K en torno a 4-5 GB. Estas cifras son estimaciones basadas en el tamaño nominal, no en datos confirmados del modelo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para las cuantizaciones más altas y contextos largos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores con cuantizaciones Q4 y Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI requerirían convertir los pesos a safetensors (no incluidos en este repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Noctorne-12B-i1-GGUF | 12B nominales (dato safetensors no fiable) | no disponible | no disponible | GGUF en HF |
| Mistral Nemo 12B | 12B | 128k | Apache 2.0 | safetensors y GGUF |
| Gemma 2 9B | 9B | 8k | Gemma license | safetensors y GGUF |
| Qwen2.5 14B | 14B | 128k | Apache 2.0 | safetensors y GGUF |

La comparativa se ofrece como referencia de categoría; no hay datos de rendimiento de Noctorne-12B que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Model card del modelo base inexistente o no accesible: no se puede verificar qué contiene el modelo ni cómo se entrenó.
- El dato de parámetros en safetensors (3.719.336) contradice el nombre "12B"; podría tratarse de un tensor parcial o de un error de metadatos.
- Licencia no especificada: no se recomienda uso comercial sin aclaración previa con el autor del modelo base.
- Riesgo de alucinación y sesgos: desconocido, al no haber documentación ni evaluaciones publicadas.
- Idiomas soportados sin confirmar.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de que las cuantizaciones hayan sido probadas por terceros.
- Las cuantizaciones de baja precisión (IQ1, IQ2) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Noctorne-12B-i1-GGUF
- Modelo base: https://huggingface.co/priyansupanda/Noctorne-12B
