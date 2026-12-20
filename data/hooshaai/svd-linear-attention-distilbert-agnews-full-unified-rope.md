# Hooshaai/svd-linear-attention-distilbert-agnews-full-unified-rope

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-unified-rope` es un checkpoint de clasificación de texto derivado de `distilbert-base-uncased`, publicado por el autor Hooshaai bajo licencia MIT. Se presenta como una variante experimental en la que se aplica factorización por descomposición en valores singulares (SVD) a las proyecciones de atención (Q, K, V, O) y se incorpora un módulo denominado `rope` (unified rope) sobre el backbone DistilBERT de 6 capas, 12 cabezas y dimensión oculta 768.

El objetivo declarado es la compresión post-entrenamiento con preservación de representación, mediante asignación simétrica de valores singulares ($\sqrt{\Sigma}$) para mantener estabilidad numérica en FP16. El repositorio se etiqueta como validado (PASS) y se asocia al dataset `glue` con métricas de accuracy y F1, aunque la propia model card deja los valores numéricos de rendimiento como "N/A".

La relevancia práctica es limitada: el repositorio tiene 1 descarga y 0 likes, el tamaño declarado es de 0.0 GB y los pesos se distribuyen como un único fichero `weights.pt` en lugar de un `safetensors` estándar cargable directamente con `AutoModelForSequenceClassification`. Debe tratarse como un experimento de investigación reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención y módulo `rope` |
| Parametros totales | 66.955.779 en el modelo denso de referencia; el número tras la factorización figura como "N/A" en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state_dict de PyTorch descargado con `hf_hub_download`); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta 768, inicializado desde `distilbert/distilbert-base-uncased`. Sobre ese backbone, el autor aplica una etapa de factorización que descompone por SVD las matrices de proyección de atención (query, key, value y output) con rango adaptativo, y una asignación simétrica de valores singulares ($\sqrt{\Sigma}$) para preservar la estabilidad numérica en FP16 sin perder rango de representación. El módulo `rope` se describe como "unified rope" en el nombre del repositorio y como "Module Engine: rope" en la model card, sin detalle técnico adicional sobre su implementación.

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. La model card declara el dataset `glue` como referencia y las métricas `accuracy` y `f1`, pero no aporta cifras. El nombre del repositorio menciona `agnews`, lo que sugiere un ajuste sobre AG News, aunque no se documenta el procedimiento. El ratio de compresión reportado es 1.00x y el rango SVD se indica como "adaptive", sin valores concretos.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Extracción de embeddings de texto (etiqueta `text-embeddings-inference`).
- Inferencia compatible con endpoints (`endpoints_compatible`).
- No se declara soporte de generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No se declara soporte multilingüe: solo inglés.
- No se declara visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de titulares y noticias en inglés: el modelo puede asignar categorías temáticas (por ejemplo, las clases de AG News) a textos cortos, aprovechando el ajuste aparente sobre ese corpus y el pipeline `text-classification`.
- Filtrado de contenido en pipelines de ingesta: usar la salida de clasificación para descartar o enrutar documentos antes de pasarlos a un modelo generativo, reduciendo coste computacional.
- Etiquetado automático de tickets o correos: clasificar mensajes entrantes por categoría para su enrutamiento a colas de soporte, con un modelo de 66,9 M de parámetros que cabe en CPU.
- Extracción de embeddings para búsqueda semántica: emplear la salida del encoder como representación vectorial de documentos en un índice, gracias a la etiqueta `text-embeddings-inference`.
- Experimentación académica en compresión de modelos: servir como referencia reproducible para evaluar el efecto de la factorización SVD con rango adaptativo sobre las proyecciones de atención de DistilBERT.
- Validación de técnicas de atención lineal: comparar el comportamiento del módulo `rope` unificado frente al backbone denso en tareas de clasificación del benchmark GLUE.
- Prototipado en entornos con recursos limitados: el modelo denso de referencia ocupa unos 420 MB de VRAM en pico según la model card, lo que permite ejecutarlo en GPU de gama media o en CPU para pruebas rápidas.

## Benchmarks y rendimiento

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptive | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card declara el estado "Verification: PASS" pero deja las métricas principales como "N/A"; los valores de baseline (~82,00% de accuracy y ~0,8190 de F1) no se asocian explícitamente a una tarea concreta de GLUE.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 420 MB en pico para el modelo denso de referencia; el valor tras la factorización figura como "N/A".
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3060, T4).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 1-2 GB de VRAM disponibles, y también en CPU.
- Opciones de despliegue: el repositorio declara compatibilidad con `text-embeddings-inference` y endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. La carga requiere descargar `weights.pt` manualmente con `hf_hub_download` y cargarlo con `torch.load`, no mediante `AutoModelForSequenceClassification.from_pretrained`.
- Latencia y throughput estimados: no disponibles (figuran como "N/A tok/s").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-unified-rope | 66,9 M (denso de referencia) | No disponible | Métricas N/A en la model card | MIT | Hugging Face, 1 descarga, pesos en `weights.pt` |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | GLUE ~82% accuracy (referencia del autor) | Apache 2.0 | Hugging Face, ampliamente usado, safetensors |
| DistilBERT fine-tuned en AG News (variantes de la comunidad) | 66,9 M | 512 tokens | No disponible | Variable según autor | Hugging Face, múltiples repositorios |
| BERT-base-uncased | 110 M | 512 tokens | GLUE superior a DistilBERT en tareas estándar | Apache 2.0 | Hugging Face, safetensors |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no hay datos de rendimiento publicados para el modelo evaluado. Frente a `distilbert-base-uncased`, la diferencia principal es el formato de pesos (`weights.pt` en lugar de safetensors) y la ausencia de métricas verificables; la licencia MIT es más permisiva que la Apache 2.0 del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de `distilbert-base-uncased` entrenado en inglés, hereda los sesgos del corpus original.
- Riesgo de alucinación: no aplica directamente a una tarea de clasificación, pero el modelo no genera texto y no debe usarse para tareas generativas.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no se documenta explícitamente.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `distilbert-base-uncased` está bajo Apache 2.0, cuyas condiciones deben respetarse.
- Caveat de producción: las métricas de rendimiento figuran como "N/A" en la model card; no hay evidencia numérica de que la factorización SVD preserve la precisión. El ratio de compresión reportado es 1,00x, lo que sugiere que no se ha logrado reducción real de parámetros.
- El repositorio tiene 1 descarga y 0 likes, y el tamaño declarado es 0.0 GB, lo que indica que los pesos pueden no estar realmente alojados o que el repositorio está incompleto.
- La carga no es estándar: requiere `torch.load` manual sobre `weights.pt` en lugar de `from_pretrained`, lo que complica la integración con pipelines de `transformers`.
- La model card incluye una cita a un preprint arXiv de 2026 sin identificador ni enlace verificable.
- El resultado de búsqueda web proporcionado (sobre bridges DeFi) no guarda relación con el modelo y no aporta información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-unified-rope
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
