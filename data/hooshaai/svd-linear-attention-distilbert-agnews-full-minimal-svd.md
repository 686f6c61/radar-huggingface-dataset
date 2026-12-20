# Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-svd

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-svd` es un checkpoint de clasificación de texto derivado de DistilBERT (base `distilbert/distilbert-base-uncased`) al que se ha aplicado una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención (Q, K, V, O). Lo publica Hooshaai, un perfil de investigación que explora compresión post-entrenamiento y atención lineal en transformers eficientes.

El objetivo declarado es reducir el coste computacional y de memoria del backbone mediante truncado de subespacios, manteniendo la representación en FP16 gracias a una asignación simétrica de valores singulares (raíz cuadrada de sigma). La model card lo presenta como validado frente a una línea base densa de 66.955.779 parámetros y lo asocia al dataset GLUE, con la etiqueta de pipeline `text-classification`.

Su relevancia práctica es limitada por ahora: el repositorio tiene 0 descargas y 0 likes, el tamaño de repo es de 0,0 GB y la propia model card deja vacíos los campos de accuracy, F1, parámetros tras compresión, VRAM y throughput. Es, por tanto, un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (6 capas transformer, 12 cabezas, dimensión oculta 768) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 (modelo denso de partida); parámetros tras factorización: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt` descargado vía `hf_hub_download`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas y 768 dimensiones ocultas, destilado desde BERT-base. Sobre ese backbone se aplica una etapa de compresión post-entrenamiento basada en SVD: las matrices de proyección de query, key, value y output se descomponen en factores de rango adaptativo, y los valores singulares se reparten de forma simétrica (raíz cuadrada de sigma) entre ambos factores para mantener estabilidad numérica en FP16 sin perder rango de representación.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. La model card menciona el dataset GLUE como referencia de evaluación y cita un artículo de 2026 titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models" de Hoosha AI Research Team, pero no se aporta el enlace ni detalles del procedimiento de entrenamiento. Tampoco se especifica si la atención lineal mencionada en el nombre del repositorio sustituye a la atención estándar o si se limita a la factorización de las proyecciones.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante representaciones de 768 dimensiones.
- Inferencia con pesos factorizados por SVD, orientada a reducir huella de memoria.
- Compatible con `transformers` y con `text-embeddings-inference` según las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Clasificación de reseñas o comentarios en inglés: el modelo puede asignar etiquetas binarias o multiclase a textos cortos aprovechando el encoder DistilBERT, con un coste de memoria inferior al del modelo denso si la factorización se aplica en producción.
- Filtrado de spam o moderación de contenido: al ser un clasificador ligero de 6 capas, es adecuado para prefiltrar grandes volúmenes de texto antes de pasar los casos dudosos a un modelo mayor.
- Enrutamiento de tickets de soporte: clasificar consultas entrantes por categoría en un pipeline de atención al cliente, siempre que el dominio y el idioma sean inglés.
- Análisis de sentimiento en lotes offline: procesar corpus de reseñas o encuestas con un modelo de huella reducida, útil cuando el presupuesto de VRAM es ajustado.
- Experimentación académica en compresión de modelos: sirve como punto de partida para reproducir la factorización SVD de proyecciones de atención y comparar curvas de precisión frente al backbone denso.
- Prototipado de clasificadores con `transformers`: integración rápida mediante `AutoModelForSequenceClassification` y el tokenizador `distilbert-base-uncased` para validar pipelines de clasificación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos están sin rellenar. Se reproduce tal cual, sin inventar cifras:

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobreconsumo minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos en la información disponible. El ratio de compresión declarado (1,00x) sugiere que, en la práctica, no se está reportando una reducción efectiva de parámetros respecto al modelo denso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La línea base densa de DistilBERT se reporta con 420,0 MB de pico, pero no se indica el consumo del checkpoint factorizado.
- GPU recomendadas: no disponible. Por el tamaño del backbone (66,9 M de parámetros), cualquier GPU consumer moderna (RTX 3060, RTX 4090) debería poder cargarlo en FP16, aunque no hay mediciones publicadas que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base; sin datos verificados en la model card.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `hf_hub_download`), y compatibilidad declarada con `text-embeddings-inference` y endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-svd | 66,9 M (denso de partida); tras SVD no disponible | no disponible | Accuracy y F1 sin publicar | MIT | Hugging Face, 0 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (estándar de DistilBERT) | GLUE ~79-82 según tarea | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | GLUE ~80-84 según tarea | Apache 2.0 | Hugging Face, ampliamente usado |

La comparación con `distilbert-base-uncased` es la más directa, ya que es el modelo base declarado. El checkpoint de Hooshaai no reporta métricas propias, por lo que no es posible establecer si la factorización SVD preserva el rendimiento del backbone original.

## Limitaciones y advertencias

- Métricas sin publicar: accuracy, F1, parámetros tras compresión, VRAM y throughput aparecen como "N/A" en la model card; no hay evidencia numérica de que la factorización preserve el rendimiento.
- Ratio de compresión declarado de 1,00x: no se demuestra una reducción efectiva de parámetros ni de memoria frente al modelo denso.
- Solo inglés: el modelo está etiquetado únicamente para `en`, sin capacidades multilingües documentadas.
- Sin datos de entrenamiento: no se especifican tokens, composición del dataset ni procedimiento de ajuste, lo que dificulta evaluar sesgos y riesgos de alucinación en clasificación.
- Repositorio sin tracción: 0 descargas y 0 likes, tamaño de repo de 0,0 GB, lo que sugiere un artefacto experimental sin validación comunitaria.
- Licencia MIT: permite uso comercial, pero al derivar de DistilBERT conviene revisar también las condiciones del modelo base (Apache 2.0) y la procedencia de los datos de ajuste.
- Formato de pesos en `weights.pt` en lugar de safetensors: requiere `torch.load`, con las precauciones de seguridad habituales al cargar checkpoints de terceros.
- La atención lineal del nombre del repositorio no está descrita en detalle; no se aclara si sustituye a la atención estándar o solo factoriza sus proyecciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-svd
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Artículo citado en la model card (sin enlace directo): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026.
