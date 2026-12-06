# nchapman/qwen3.5-0.8b-summarization-lora

## Resumen

El modelo `nchapman/qwen3.5-0.8b-summarization-lora` es un adaptador LoRA (Low-Rank Adaptation) de rango 16 desarrollado por el usuario nchapman sobre el modelo base `Qwen/Qwen3.5-0.8B`. No se trata de un modelo independiente, sino de un conjunto de pesos PEFT que debe cargarse junto al modelo base para funcionar. Su propósito concreto es la generación de resúmenes de páginas web en inglés, reforzando un contrato de respuesta basado en prosa objetiva y concisa.

El adaptador se entrenó con 512 actualizaciones, evaluándose el checkpoint 128, y emplea LoRA con rango 16, alpha 16 y dropout 0. La relevancia actual del modelo radica en que demuestra una mejora medible y estadísticamente significativa en factualidad y relevancia sobre el modelo base en una comparación alineada de 250 artículos de CNN/DailyMail, con un incremento de +1,048 puntos en factualidad según un juez automático. El repositorio incluye tanto los pesos del adaptador en formato safetensors como un sidecar GGUF para su uso directo con llama.cpp.

El modelo está pensado para desarrolladores que necesiten una solución ligera y desplegable de resumen extractivo/abstractivo en inglés, con la ventaja de que el adaptador ocupa apenas 0,1 GB y puede combinarse con cuantizaciones del modelo base para ejecutarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-0.8B |
| Parametros totales | 10.822.656 (pesos del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B; la evaluación usa un límite de generación de 1.024 tokens) |
| Tipos de cuantizacion | BF16 (adaptador); el base se evaluó con Q4_K_XL (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (adaptador); el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (PEFT) y GGUF (sidecar para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 16 y dropout 0, aplicado sobre el modelo base Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. El checkpoint evaluado corresponde a la actualización 128 de una ejecución de 512 pasos. Los ejemplos de entrenamiento emparejan un documento fuente con su resumen objetivo. La componente pública de los datos proviene del split de summarización SFT de `HuggingFaceTB/smoltalk2`, que incluye estilos de resumen de una línea y de tres frases; las ejecuciones mixtas también emplearon pares privados de documento web y resumen del autor. Ambas tallas de Qwen usaron el mismo pool congelado y las mismas asignaciones de train/validación.

El objetivo declarado de la adaptación es reforzar un contrato de respuesta de summarización compartido (prosa objetiva, breve cuando la fuente es simple y más detallada cuando lo merece) a través de distintas tallas de modelo. El autor advierte que se trata de una dirección pretendida, no de un resultado de normalización probado: no se ejecutó una métrica formal de varianza de estilo entre modelos, y los cambios de longitud y calidad dependen del modelo. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de resúmenes de páginas web y documentos en inglés, con estilos de una línea y de tres frases.
- Producción de prosa objetiva orientada a factualidad, con mejora medida en factualidad (+1,048) y relevancia (+0,316) frente al base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador está especializado en summarización.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: empaquetado como sidecar GGUF para uso directo con llama.cpp junto a cuantizaciones del base.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito para este adaptador.

## Casos de uso

- Resumen de artículos de noticias en inglés: el adaptador puede condensar artículos de tipo CNN/DailyMail en resúmenes factuales, aprovechando la mejora medida en factualidad y ROUGE-L frente al base.
- Enriquecimiento de agregadores de contenido: integrado en un pipeline que recibe páginas web y genera resúmenes de una o tres frases para listados y newsletters.
- Preprocesado para sistemas RAG: generar resúmenes de documentos largos antes de indexarlos, reduciendo el ruido y el coste de almacenamiento de embeddings.
- Moderación y triaje de contenido: producir resúmenes objetivos de páginas web para revisión humana, apoyándose en la orientación a prosa objetiva del adaptador.
- Despliegue en hardware modesto: al ser un adaptador de 0,1 GB combinable con cuantización Q4_K_XL del base, puede ejecutarse en CPU o GPU de consumo mediante llama.cpp para resumen en local.
- Generación de resúmenes en herramientas de lectura: integrar el sidecar GGUF en una extensión de navegador o app de lectura que resuma páginas en el dispositivo.
- Evaluación comparativa de adaptadores: servir como referencia reproducible para estudiar el efecto de LoRA en tareas de summarización sobre modelos pequeños.

## Benchmarks y rendimiento

Comparación alineada de 250 artículos de CNN/DailyMail con inferencia del base en Q4, adaptador BF16 en sidecar, decodificación greedy común `summary-v3` y el mismo juez fijado para los cuatro pares base/adaptador:

| Métrica | Base | Base + adaptador | Diferencia [IC 95% emparejado] |
|---|---:|---:|---:|
| Factualidad (juez, 1–5) | 3,296 | 4,344 | +1,048 [+0,896, +1,204] |
| Relevancia (juez, 1–5) | 3,832 | 4,148 | +0,316 [+0,200, +0,432] |
| Calidad global (juez, 1–5) | 3,184 | 3,400 | +0,216 [+0,076, +0,364] |
| Cobertura (juez, 1–5) | 3,812 | 3,824 | +0,012 [-0,112, +0,136] |
| ROUGE-L | 0,1400 | 0,1693 | +0,0292 [+0,0207, +0,0376] |
| Palabras medias | 303,9 | 310,5 | +6,6 [-22,9, +36,6] |
| Paradas por límite de 1.024 tokens | 10 | 24 | +14 |

El autor señala que factualidad, relevancia, calidad global y solapamiento con referencia mejoraron en esta muestra, mientras que cobertura y diferencias de longitud resultaron inconcluyentes. Las paradas por límite aumentaron de 10 a 24, por lo que estos resultados no constituyen una afirmación incondicional de calidad o despliegue. Se trata de una sola semilla de entrenamiento y un checkpoint temprano seleccionado sobre un conjunto público de noticias expuesto.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade ~0,1 GB; el modelo base de 0,8B en BF16 requiere aproximadamente 1,6 GB, y en cuantización Q4 en torno a 0,5–0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el base en Q4 puede ejecutarse en CPU o en GPU integradas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (con el sidecar GGUF `qwen3.5-0.8b-summarization-lora.gguf` y `general.architecture = "qwen35"`), PEFT + Transformers (entorno probado con Transformers 5.2.0), y potencialmente vLLM u Ollama si soportan el base Qwen3.5-0.8B.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nchapman/qwen3.5-0.8b-summarization-lora | 10,8M (adaptador sobre 0,8B) | no disponible | Summarización EN vía LoRA | Apache-2.0 | HF + GGUF |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo generalista | Licencia propia Qwen | HF |
| Adaptadores de summarización comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Es un adaptador PEFT, no un modelo autónomo: requiere cargar el base Qwen3.5-0.8B y una versión de Transformers que soporte Qwen3.5.
- Resultados basados en una sola semilla de entrenamiento y un único checkpoint temprano (128 de 512), sobre un conjunto público de noticias expuesto; la generalización no está garantizada.
- Las paradas por límite de 1.024 tokens aumentaron de 10 a 24, lo que puede truncar resúmenes en documentos largos.
- Cobertura y diferencias de longitud resultaron inconcluyentes estadísticamente.
- El adaptador está orientado al inglés; no se documenta soporte multilingüe.
- No se ejecutó una métrica formal de varianza de estilo entre modelos; el objetivo de contrato de respuesta compartido es una dirección pretendida, no un resultado probado.
- Riesgo de alucinación inherente a modelos de 0,8B, aunque la factualidad medida mejora con el adaptador.
- Los datos privados, archivos de entrenamiento derivados y el runner no se incluyen en el repositorio, lo que limita la reproducibilidad completa.
- La licencia Apache-2.0 cubre solo el adaptador; el modelo base conserva su propia licencia y términos, que deben consultarse antes de uso comercial.
- El prompt y las decisiones de decodificación afectan a los resultados; el autor recomienda consultar el informe completo antes de comparar generaciones.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/qwen3.5-0.8b-summarization-lora
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantización GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Informe de resultados (referenciado en la model card): `docs/results/aligned-adapter-comparison.md` en el repositorio Lillm Summarizer (no se proporciona URL directa)
