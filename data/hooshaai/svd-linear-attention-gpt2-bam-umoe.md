# Hooshaai/svd-linear-attention-gpt2-bam-umoe

## Resumen

`Hooshaai/svd-linear-attention-gpt2-bam-umoe` es un checkpoint experimental publicado por Hooshaai que aplica compresión post-entrenamiento mediante descomposición en valores singulares (SVD) y factorización de las proyecciones de atención lineal sobre un backbone de tipo GPT-2, con un módulo denominado "umoe" y evaluación sobre el conjunto GLUE. El repositorio se presenta con la etiqueta de pipeline `text-classification` y declara `openai-community/gpt2` como modelo base, aunque la model card describe internamente un backbone DistilBERT de 6 capas, 12 cabezas y dimensión oculta 768, lo que introduce una inconsistencia relevante entre metadatos y documentación.

El interés del proyecto es metodológico: explora si es posible reducir el coste computacional de las proyecciones Q, K, V y O mediante SVD con asignación simétrica de valores singulares (raíz de sigma) para mantener estabilidad numérica en FP16 sin perder rango de representación. Sin embargo, la propia model card deja la mayoría de métricas como "N/A" y el tamaño del repositorio es de 0,0 GB, por lo que no hay evidencia publicada de que los pesos estén realmente disponibles ni de que la compresión se haya materializado.

Se trata, por tanto, de un artefacto de investigación con muy baja adopción (12 descargas, 0 likes) y sin resultados verificables. Es útil como referencia de técnicas de factorización low-rank aplicadas a transformers, pero no es apto para uso en producción sin una validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con factorización SVD de proyecciones de atención lineal; backbone declarado como GPT-2 en metadatos y como DistilBERT (6 capas, 12 cabezas, 768 de dimensión oculta) en la model card |
| Parametros totales | 66.955.779 (según la model card, valor "antes" de la compresión); parámetros "después" no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state dict); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura parte de un transformer estándar al que se le aplica una etapa de factorización low-rank sobre las matrices de proyección de la atención (Q, K, V, O) mediante SVD. El rango de descomposición se describe como "adaptativo", y la asignación de valores singulares se hace de forma simétrica con raíz de sigma para preservar la estabilidad numérica en FP16. El módulo "umoe" actúa como motor de compresión post-entrenamiento, aunque la documentación no detalla su funcionamiento interno ni si introduce parámetros adicionales.

No se especifica el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a GLUE para evaluación) ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación adicional como decodificación especulativa o atención lineal propiamente dicha más allá de la factorización SVD. La model card incluye una cita a un preprint de arXiv de 2026 titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", pero no se proporciona enlace ni identificador verificable.

## Capacidades

- Clasificación de texto en inglés (pipeline declarado: `text-classification`), evaluada sobre GLUE.
- Generación de texto potencial a partir del backbone GPT-2, aunque no es la tarea declarada ni está validada.
- Factorización y compresión de pesos como capacidad técnica del propio artefacto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como referencia para estudiar cómo afecta la factorización SVD de las proyecciones de atención a la precisión en tareas de clasificación de GLUE, permitiendo reproducir el pipeline de descomposición descrito en la model card.
- Clasificación de texto en inglés en entornos de bajo presupuesto: si los pesos estuvieran disponibles y validados, un modelo de ~67M parámetros podría ejecutarse en CPU para tareas de análisis de sentimiento o clasificación de temas en documentos cortos.
- Prototipado académico de atención lineal: útil para comparar empíricamente el impacto de rangos SVD adaptativos frente a proyecciones densas en un backbone pequeño.
- Estudio de estabilidad numérica en FP16: la técnica de asignación simétrica de valores singulares puede evaluarse en condiciones de inferencia de precisión reducida para medir pérdida de representación.
- Base para experimentos de destilación y pruning: el checkpoint puede servir como punto de partida para combinar SVD con otras técnicas de compresión y medir sinergias.
- Evaluación de pipelines de Hugging Face: permite probar la integración de checkpoints con formato `weights.pt` no estándar en flujos de `transformers` y `huggingface_hub`.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero todos los valores medidos del modelo comprimido figuran como "N/A". Los únicos datos numéricos son los de la línea base densa, que no corresponden al modelo publicado.

| Metrica | Valor medido | Baseline (Dense) |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 Score | N/A | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresión | 1,00x | 1,00x |
| Parámetros antes | 66.955.779 | 66.955.779 |
| Parámetros después | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | Baseline |

No se han publicado resultados de benchmarks verificables del modelo comprimido en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia, la model card indica 420,0 MB de VRAM pico para el modelo denso de ~67M parámetros en FP32; en FP16 serían aproximadamente 134 MB de pesos más overhead de activaciones.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) sería sobrada; también cabría en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con más de 1 GB de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: el formato `weights.pt` requiere carga manual con `torch.load` y no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa a safetensors o GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-gpt2-bam-umoe | ~67M (segun model card) | No disponible | MIT | Repo de 0,0 GB, pesos no verificados | Experimental, sin metricas |
| openai-community/gpt2 | 124M | 1024 tokens | MIT | Pesos safetensors disponibles | Modelo base declarado en metadatos |
| distilbert-base-uncased | 66M | 512 tokens | Apache 2.0 | Pesos safetensors disponibles | Backbone descrito en la model card |

La comparación directa es difícil porque el artefacto no publica métricas ni pesos verificables. Frente a `gpt2` y `distilbert-base-uncased`, que son modelos ampliamente validados y con formatos estándar, este checkpoint aporta únicamente la técnica de factorización SVD como valor diferencial, sin evidencia de que preserve el rendimiento.

## Limitaciones y advertencias

- Inconsistencia entre metadatos y model card: los tags y el campo `base_model` apuntan a GPT-2, mientras que la documentación describe un backbone DistilBERT. Esto impide saber qué arquitectura se carga realmente.
- Ausencia de métricas: accuracy, F1, parámetros tras compresión, VRAM y throughput figuran como "N/A", por lo que no hay evidencia de que la compresión funcione.
- Tamaño del repositorio de 0,0 GB: sugiere que los pesos pueden no estar subidos o que el checkpoint está vacío.
- Formato de pesos no estándar (`weights.pt`): requiere código manual y no es compatible con herramientas de despliegue habituales.
- Riesgo de alucinación: no evaluado; al estar basado en un modelo pequeño de 67M-124M parámetros, la generación de texto libre sería de baja calidad.
- Limitación de idioma: solo inglés.
- Licencia MIT: permite uso comercial, pero la falta de validación técnica desaconseja su uso en producción.
- Sin soporte documentado de tool calling, agentes ni contexto largo.
- Proyecto con 12 descargas y 0 likes: sin comunidad ni mantenimiento verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-gpt2-bam-umoe
- Modelo base declarado: https://huggingface.co/openai-community/gpt2
- Tokenizer referenciado en la model card: https://huggingface.co/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita preprint (sin enlace verificable): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026
