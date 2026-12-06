# mradermacher/MiRAI-2.5-i1-GGUF

## Resumen

MiRAI-2.5-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo MiRAI-2.5, publicada por el usuario mradermacher. No se trata de un modelo original, sino de una conversión y cuantización del checkpoint base alojado en K-Ai-Official/MiRAI-2.5, generada con cuantizaciones ponderadas mediante imatrix (importance matrix). El modelo base cuenta con 7.248.023.552 parámetros (aproximadamente 7,25 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio aptos para despliegue en hardware de consumo.

La relevancia de esta publicación radica en que facilita el uso del modelo MiRAI-2.5 en entornos con recursos limitados mediante el ecosistema GGUF (llama.cpp, Ollama, LM Studio, etc.), ofreciendo un amplio abanico de niveles de cuantización que van desde Q2_K hasta Q6_K, pasando por variantes IQ (IQ1_M, IQ2_XXS, IQ3_XXS, IQ4_XS, entre otras). El repositorio ocupa 2,7 GB, lo que sugiere que no incluye todas las cuantizaciones posibles o que estas se distribuyen en archivos individuales.

La información disponible sobre el modelo base es muy limitada: no se especifican arquitectura, licencia, idiomas soportados ni datos de entrenamiento en la información proporcionada. El pipeline no está declarado y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.248.023.552 (aprox. 7,25 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base MiRAI-2.5 en los datos proporcionados. El recuento de parámetros (7,25 B) es compatible con un transformer denso de escala 7B, pero no se confirma el tipo de arquitectura (transformer, MoE, híbrida o SSM). Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

En cuanto al proceso de cuantización, la model card indica que se trata de cuantizaciones ponderadas con imatrix (importance matrix), una técnica que mejora la calidad de las cuantizaciones de baja precisión al ponderar los pesos según su importancia para la perplejidad del modelo. El campo `output_tensor_quantised: 1` y `convert_type: hf` sugieren una conversión desde pesos Hugging Face. La etiqueta `nicoboss` aparece en los metadatos, pero no se explica su significado.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` sugiere que el modelo está orientado a diálogo, aunque no se detallan capacidades específicas.
- Razonamiento y generación de código: no confirmado en la información disponible.
- Matemáticas: no confirmado.
- Visión: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en GPUs con 6-8 GB de VRAM, lo que permite prototipar asistentes conversacionales sin infraestructura cloud.
- Experimentación en investigación: las múltiples variantes IQ permiten estudiar el impacto de la cuantización en la calidad de las respuestas para un modelo de 7B, comparando Q2_K frente a Q6_K en tareas de generación.
- Integración en aplicaciones de escritorio: al estar en formato GGUF, puede cargarse con llama.cpp u Ollama dentro de aplicaciones de escritorio o plugins de editores, ofreciendo inferencia offline.
- Chatbot de soporte en entornos air-gapped: la posibilidad de ejecución totalmente local sin conexión a internet lo hace adecuado para entornos con requisitos de privacidad estrictos, siempre que se valide la licencia.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar el conjunto de cuantizaciones para medir la degradación de perplejidad y coherencia en distintos niveles de compresión.
- Fine-tuning ligero sobre la versión desquantizada: aunque no se confirma, las cuantizaciones Q6_K o Q5_K_M podrían servir como base para experimentos de adaptación con LoRA tras desquantizar, si la licencia lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 7,25 B):
  - Q2_K: aproximadamente 2,5-3 GB.
  - Q4_K_M: aproximadamente 4,5-5 GB.
  - Q5_K_M: aproximadamente 5,5-6 GB.
  - Q6_K: aproximadamente 6,5-7 GB.
  - IQ4_XS: aproximadamente 4-4,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para mayor velocidad; A100/H100 para despliegue en servidor con mayor throughput.
- Cabe en GPU de consumo: sí, desde GPUs con 6 GB de VRAM en cuantizaciones bajas (Q2_K, IQ3) y 8 GB en Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp; vLLM y TGI no soportan GGUF de forma nativa (requerirían el modelo base en safetensors).
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiRAI-2.5-i1-GGUF | 7,25 B | no disponible | no disponible | GGUF | Hugging Face |
| Mistral-7B-Instruct (GGUF) | 7,24 B | 32 K | Apache 2.0 | GGUF, safetensors | Amplia |
| Llama 3.1 8B Instruct (GGUF) | 8,03 B | 128 K | Llama 3.1 Community | GGUF, safetensors | Amplia |
| Qwen2.5-7B-Instruct (GGUF) | 7,62 B | 128 K | Apache 2.0 | GGUF, safetensors | Amplia |

La comparación se limita a parámetros y disponibilidad, ya que no hay datos de rendimiento ni de contexto para MiRAI-2.5. Los tres modelos alternativos cuentan con licencias claras y contextos documentados, ventajas significativas frente a la ausencia de información del modelo evaluado.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base K-Ai-Official/MiRAI-2.5 antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce si el modelo soporta castellano u otros idiomas distintos del inglés.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas sin antes verificar la longitud de contexto del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin datos de benchmarks ni de alineación, no es posible estimar su fiabilidad.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K u otras pruebas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria.
- Cuantizaciones de muy baja precisión (IQ1, IQ2, Q2_K): pueden degradar notablemente la coherencia y la calidad de las respuestas; se recomienda Q4_K_M o superior para uso práctico.
- Metadatos incompletos: la model card no documenta el proceso de conversión más allá de los campos técnicos, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiRAI-2.5-i1-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/MiRAI-2.5
