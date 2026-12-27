# mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF es una reedición en formato GGUF del modelo base inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicada por el usuario mradermacher. Se trata de una fusión (merge) de 16 dominios construida sobre la arquitectura Qwen3.5 de 9B parámetros, orientada a uso conversacional. El autor original del merge es inclusionAI, y esta versión aplica cuantización con imatrix (metodología i1) para generar múltiples niveles de compresión Q_K, IQ y Q4.

El modelo tiene 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) según los metadatos del Hub. La relevancia de esta publicación radica en que traduce el modelo base a formatos GGUF consumibles por llama.cpp y derivados (Ollama, LM Studio, etc.), con una matriz de cuantizaciones que cubre desde IQ1_S/S hasta Q6_K, lo que permite ejecutarlo en hardware consumer de gama media. El repositorio ocupa 4,0 GB.

No obstante, se trata de una publicación reciente con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin licencia explícita y sin idiomas declarados. La información técnica disponible se limita a los metadatos del Hub y a la model card del cuantizador, que únicamente remite al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M (imatrix, i1) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (conversion de pesos originales HF; imatrix, quantize_version 2) |

## Arquitectura y entrenamiento

La arquitectura base corresponde a la familia Qwen3.5, un transformer de 9,2 B parámetros. El modelo es una fusión de 16 dominios (DomainMix-16in1) realizada por inclusionAI, no un entrenamiento convencional desde cero: consta como merge de pesos. La publicación de mradermacher es una derivación en GGUF que aplica cuantización con matriz de importancia (imatrix) bajo la metodología etiquetada como i1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni innovaciones técnicas concretas del merge. Las etiquetas de la card del cuantizador mencionan "conversational" y "endpoints_compatible", así como los metadatos internos de tipo de conversión ("convert_type: hf", "output_tensor_quantised: 1", "quantize_version: 2").

## Capacidades

- Generación de texto conversacional, según los metadatos de pipeline declarados ("conversational").
- Razonamiento y generación de código: presuntamente heredados de la familia Qwen, no documentados en la información disponible.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking): no documentado en la información disponible.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere uso mediante la Inference API/Endpoints de Hugging Face.

## Casos de uso

- Inferencia local con llama.cpp: la disponibilidad de GGUF con niveles de cuantización desde IQ1 hasta Q6_K permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, ajustando el nivel de compresión al presupuesto de memoria disponible.
- Asistente conversacional de escritorio: el modelo está etiquetado como "conversational" y puede desplegarse en Ollama o LM Studio para tareas de chat multirronda sobre ventana de contexto limitada, aunque la longitud exacta no está documentada.
- Evaluación comparativa de methodologies de fusión: investigadores interesados en modelos mixtos de 16 dominios pueden usarlo como referencia para pruebas de calidad frente a checkpoints individuales de Qwen3.5.
- Integración vía Hugging Face Endpoints: la etiqueta "endpoints_compatible" permite consumirlo como servicio gestionado sin infraestructura propia.
- Prototipado de aplicaciones con modelos de ~9B en hardware consumer: útil para validar pipelines de extracción de información, resumen y generación asistida con coste de hardware reducido.
- Investigación sobre cuantización imatrix: el repositorio ofrece un abanico amplio de niveles (incluyendo IQ1_S/IQ1_M para compresión extrema) que permite estudiar la degradación de calidad frente al modelo original en FP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de manera oficial. Como referencia orientativa, un modelo de ~9,2 B en GGUF se adapta al nivel de cuantización: IQ1_S/IQ1_M (menores de 2 GB), IQ2/IQ3 (2 a 4 GB), Q4_K_M (5 a 6 GB), Q5_K_M (6 a 7 GB), Q6_K (7 a 8 GB). Tamaño de repo total: 4,0 GB.
- GPU recomendadas: no especificadas por el autor. Para las cuantizaciones Q4 y superiores se recomienda una GPU con al menos 8 a 10 GB de VRAM (RTX 4070/4080/4090); en el rango IQ2/IQ3 puede funcionar en RTX 3060 12 GB o similares; IQ1_S/IQ1_M podría caber en GPUs de 4 a 6 GB o en CPU.
- Cabe en GPU consumer: sí, la mayoría de niveles de cuantización son compatibles con GPUs consumer de gama media; los niveles IQ1 y IQ2 también permiten ejecución en GPUs de gama baja o incluso en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio, y otros clientes compatibles con GGUF; no consta soporte oficial de vLLM ni TGI para este repo, aunque pueden cargar GGUF mediante conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF (este) | 9,2 B | no disponible | no disponible | GGUF | Cuantización i1 de un merge de 16 dominios |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9,2 B (mismo) | no disponible | no disponible | safetensors (HF) | Modelo original del que deriva esta публикация |
| Checkpoints base Qwen3.5-9B | ~9 B | no disponible | no disponible | safetensors, GGUF | Alternativa equivalente en tamaño de la familia base |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido; debe verificarse en el repositorio original (inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1).
- Idioma y contexto no declarados: el soporte multilingüe y la ventana de contexto son desconocidos en esta publicación.
- Modelo derivado por cuantización: las versiones IQ1/IQ2 pueden presentar degradación de calidad apreciable frente al modelo original; conviene validar en las tareas objetivo.
- Merge de 16 dominios: los modelos fusionados pueden exhibir comportamientos inconsistentes o sesgos heredados de los checkpoints origen; no hay documentación al respecto en esta repo.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; conviene auditar el checkpoint antes de usarlo en producción.
- Riesgo de alucinación: inherente a modelos generativos de ~9B; no hay evaluación específica publicada.
- No hay información sobre tool calling, agentes o modo de razonamiento; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
