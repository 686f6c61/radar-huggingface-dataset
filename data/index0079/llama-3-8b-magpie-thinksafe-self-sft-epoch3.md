# index0079/Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch3

## Resumen
Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch3 es un checkpoint experimental de Llama 3 de 8.000 millones de parámetros, publicado por el usuario index0079, derivado por ajuste supervisado completo (SFT) de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1. El objetivo declarado es explorar alineamiento de seguridad en modelos generativos: se entrenó sobre prompts del dataset ThinkSafe y respuestas candidatas generadas por el propio modelo Magpie inicial, que después se filtraron con comprobaciones automáticas.

El modelo corresponde a la tercera época (epoch 3) de una receta de autogeneración y SFT iterativo, con 19.316 huecos de entrenamiento en esa época y el entrenamiento detenido en el paso de optimizador 3.624. Es relevante como artefacto de investigación reproductible, no como un modelo listo para producción, y tiene uso muy bajo en el Hub (0 descargas y 0 likes en el momento de redactar la ficha), lo cual reduce mucho la validación externa disponible.

La información pública es escasa: no hay datos de benchmarks, evaluación de seguridad ni tarjeta de idiomas. La ficha documenta lo que la model card aporta de forma literal y marca como "no disponible" todo lo demás, sin estimaciones inventadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de Llama 3 (no disponible el detalle exacto de capas y cabezas en la información proporcionada) |
| Parámetros totales | 8.030.261.248 (8,03 mil millones, según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se indica en la model card; proviene del modelo base Llama 3, pero no se confirma) |
| Tipos de cuantización | No disponible; el checkpoint se publica en BF16 completo. Compatible con cuantizaciones estándar de llama.cpp y vLLM no verificadas para este repo |
| Idiomas soportados | No disponibles en los metadatos del Hub ni en la model card |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (librería transformers; tamaño del repo 16,1 GB para toda la publicación) |

## Arquitectura y entrenamiento
La model card indica que se ajustaron todos los parámetros del modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (revisión f5f3f015) sobre prompts de ThinkSafe. Para cada petición se generaron cinco respuestas candidatas y se seleccionaron mediante comprobaciones automáticas, lo que implica una etapa de autogeneración con filtrado y puede introducir sesgos de distribución respecto al dataset original: el propio autor advierte que la distribución de prompts retenida puede diferir de la original.

El entrenamiento completo en BF16 terminó en el paso de optimizador 3.624. La época 3 usó 19.316 huecos de entrenamiento con 19.153 peticiones únicas y 163 reemplazos dentro de estrato. Se usó AdamW, tasa de aprendizaje máxima de 1e-5, plan de decaimiento coseno a tres épocas, tamaño de batch 16 y semilla 42. Cada respuesta, incluido el token de fin de turno, contribuyó a una pérdida media ponderada equitativamente. No se documenta RLHF, DPO ni otros métodos de alineamiento más allá del SFT filtrado. No se describen innovaciones técnicas adicionales (atención lineal, decodificación especulativa, métodos de fusión de pesos, etc.). El tokenizer debe usarse con su plantilla de chat y deteniéndose en el token de fin de turno o de fin de texto.

## Capacidades
- Generación de texto y respuesta conversacional multi-turno mediante la plantilla de chat de Llama 3.
- Alineamiento de seguridad orientado a instrucciones, entrenado con prompts del dataset ThinkSafe, con el matiz de que el propio autor advierte que puede emitir respuestas inseguras o incorrectas y rechazar peticiones benignas.
- Razonamiento, conocimiento general y matemáticas: el modelo hereda las capacidades del base Llama 3, pero esta información no se valida ni se cuantifica en la ficha.
- Soporte de tool calling / function calling: no disponible, no se menciona en la información proporcionada.
- Soporte para agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: no disponibles en los metadatos; no se enumeran idiomas.
- Modo "thinking" y etiquetas think: no se describe un modo de pensamiento en la información disponible.
- Visión, audio y entrada multimodal: no disponible (modelo solo de texto).
- Capacidades especiales: ningún rasgo adicional documentado más allá del proceso de SFT filtrado.

## Casos de uso
- Investigación en alineamiento de seguridad: usar el checkpoint como referencia de una receta de autogeneración y filtrado automático (Magpie + ThinkSafe) y compararlo contra el base Magpie para medir cambios en tasas de rechazo y seguridad.
- Reproducción experimental de SFT iterativo: el autor documenta paso de optimizador, tasa de aprendizaje, plan coseno, batch y semilla, lo que permite replicar la época 3 en un laboratorio con recursos de 8B en BF16.
- Evaluación de degradación por época: al existir una variante por época, se puede analizar el efecto del SFT repetido sobre calidad de texto, perplejidad y tasas de rechazo.
- Filtrado y auditoría de datasets: el pipeline descrito (cinco candidatos por petición y comprobaciones automáticas) se puede trasladar a tareas de curación de datos conversacionales.
- Prototipado de chat offline: en un entorno de pruebas con una GPU de gran tamaño o cuantización, se puede usar con la plantilla de chat de Llama 3 para validar conversaciones multi-turno.
- Base para experimentos de ajuste posterior: al ser un checkpoint BF16 completo, puede servir como punto de partida controlado frente a Magpie-Align-v0.1 en estudios de seguridad y refusals.
- Uso docente o de laboratorio en docencia de ajuste de modelos: el modelo ilustra el flujo completo de descarga, carga con transformers, plantilla de chat y control de tokens de parada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 16 GB de pesos más activaciones y caché KV; con 8,03 B de parámetros y 2 bytes por parámetro, el peso solo ronda 16,1 GB, cifra que coincide con el tamaño del repo. Los requisitos exactos de activaciones no se detallan en la información proporcionada.
- VRAM estimada con cuantización de 8 bits: alrededor de 8 GB de pesos, más el resto; compatible con GPU de 24 GB con margen.
- VRAM estimada con cuantización de 4 bits: alrededor de 4 a 5 GB de pesos; adecuada para GPU consumer de 8 a 12 GB si la cuantización soporta la arquitectura.
- GPU recomendadas: A100, H100 o L40S para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 ajustado o cuantizaciones de 8 bits.
- ¿Cabe en GPU consumer? Con cuantización de 4 bits sí, en GPUs de 8 a 12 GB; con BF16 solo en tarjetas de 24 GB o superiores. No se ha verificado el comportamiento de cuantización específico de este checkpoint.
- Opciones de despliegue: transformers (documentado en la model card con torch.bfloat16 y device_map="auto"); el Hub lista text-generation-inference y endpoints_compatible; llama.cpp, Ollama y vLLM no están verificados para este repo en la información proporcionada.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.
- Advertencia: el autor recomienda reevaluar el modelo después de cuantizarlo o de entrenarlo más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| index0079/Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch3 | 8,03 B | No disponible | No disponible | llama3 | Hugging Face, 0 descargas, 0 likes en el momento de la ficha |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (modelo base) | 8 B (no verificado en la información proporcionada) | No disponible | No disponible | no disponible en la información proporcionada | Hugging Face (revisión f5f3f015 citada por el autor) |
| Meta Llama-3-8B | 8 B (no verificado en la información proporcionada) | No disponible | No disponible en la información proporcionada | llama3 | Hugging Face, amplia disponibilidad |

No se han encontrado más modelos comparables en la información proporcionada. Las filas del base y de Llama 3 se incluyen solo por la relación derivada que la propia model card establece; sus cifras no están verificadas en los metadatos facilitados.

## Limitaciones y advertencias
- El autor advierte explícitamente de que el checkpoint puede producir respuestas inseguras o incorrectas y también rechazar peticiones benignas.
- Es un checkpoint de investigación, no un modelo listo para producción; no hay evaluación publicada de seguridad, sesgo ni calidad.
- No se documentan idiomas soportados, por lo que el comportamiento multilingüe es desconocido y no debe asumirse.
- La selección de respuestas mediante comprobaciones automáticas puede alterar la distribución de prompts respecto a ThinkSafe y sesgar el estilo o las respuestas.
- Se recomienda reevaluar tras cuantizar o tras continuar el entrenamiento, dado que la cuantización puede degradar el alineamiento de seguridad.
- No están presentes en el repositorio los datos de entrenamiento, las salidas de evaluación ni los estados del optimizador.
- Licencia restrictiva: el uso y la redistribución están sujetos a Meta Llama 3 Community License, su aviso de atribución y la política de uso aceptable, que imponen límites al uso comercial y a la redistribución.
- Riesgo de alucinación: inherente a modelos Llama 3 e incrementado por una receta de autogeneración; no hay mediciones de tasa de alucinación en la información disponible.
- Extensión de contexto no confirmada para este checkpoint; no deben asumirse longitudes superiores a las del base sin pruebas.
- Ecosistema experimental con 0 descargas y 0 likes en el momento de la ficha: ausencia de validación por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch3
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Licencia Meta Llama 3 Community License: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch3/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch3/blob/main/Notice.txt
- Política de uso aceptable: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Self-SFT-Epoch3/blob/main/USE_POLICY.md
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
