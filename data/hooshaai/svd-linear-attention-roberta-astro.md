# Hooshaai/svd-linear-attention-roberta-astro

## Resumen

SVD Linear Attention: DistilBERT × ASTRO es un checkpoint experimental publicado por Hooshaai que aplica factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención de un transformer tipo RoBERTa/DistilBERT, con el objetivo de reducir el coste computacional y el espacio de parámetros en tareas de clasificación de texto. El repositorio se presenta como una validación de una técnica de compresión post-entrenamiento denominada "astro" y está etiquetado como compatible con el pipeline `text-classification` de Transformers.

El modelo se declara derivado de `FacebookAI/roberta-base` en los metadatos, aunque la model card describe internamente un backbone DistilBERT de 6 capas, 12 cabezas y dimensión oculta 768, lo que introduce una contradicción relevante entre ambos. La información publicada sobre métricas y parámetros tras la compresión es incompleta: la mayoría de valores aparecen como "N/A" o "no disponible". El interés actual del modelo es principalmente metodológico: explora si la factorización SVD de las matrices Q, K, V y O permite mantener la calidad de representación en FP16 sin degradar la tarea.

Con 14 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de investigación de baja adopción, con licencia MIT y soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base según metadatos; DistilBERT según model card) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 antes de la compresión; después: no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona estabilidad numérica en FP16, sin cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state dict descargado vía `huggingface_hub`); no se indica safetensors ni GGUF |
| Pipeline | `text-classification` |
| Modelo base | `FacebookAI/roberta-base` (metadatos) |
| Dataset de evaluación | GLUE |
| Métricas declaradas | accuracy, F1 |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer encoder con 6 capas, 12 cabezas de atención y dimensión oculta 768, descrito como DistilBERT en la model card, aunque los metadatos del repositorio apuntan a `FacebookAI/roberta-base` como modelo base. La innovación técnica principal es la factorización post-entrenamiento de las proyecciones lineales de atención (Q, K, V y O) mediante descomposición en valores singulares, con asignación simétrica de la raíz cuadrada de los valores singulares (√Σ) para mantener estabilidad numérica en FP16 sin perder rango de representación. El módulo de compresión se denomina "astro".

No se especifican datos de entrenamiento: no hay número de tokens, composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. El único dataset mencionado es GLUE, empleado para evaluación. El rango SVD se declara "adaptive", pero no se publica el rango efectivo ni la ratio de compresión final (la tabla muestra 1.00x, lo que sugiere que la compresión no se aplicó o no se midió). Tampoco se documenta ningún proceso de decodificación especulativa ni atención lineal real más allá del nombre del método.

## Capacidades

- Clasificación de texto en inglés mediante el pipeline `text-classification` de Transformers.
- Evaluación declarada sobre tareas de GLUE (accuracy y F1 como métricas).
- Compresión de proyecciones de atención mediante SVD post-entrenamiento, orientada a reducir huella de parámetros y memoria.
- Estabilidad numérica en FP16 gracias a la asignación simétrica √Σ de valores singulares.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Clasificación de reseñas o comentarios en inglés: el modelo puede usarse como clasificador binario o multiclase sobre textos cortos, aprovechando su pipeline nativo de `text-classification` y su tamaño reducido para despliegues en CPU.
- Filtrado de contenido en pipelines de moderación: al ser un encoder pequeño (66,9 M de parámetros antes de compresión), encaja en servicios de baja latencia que necesitan etiquetar grandes volúmenes de texto en inglés.
- Enrutamiento de tickets de soporte: clasificación de consultas por categoría o urgencia en un backend de atención al cliente, con coste de inferencia bajo y sin necesidad de GPU dedicada.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para estudiar el impacto de la factorización SVD en proyecciones de atención y comparar con el modelo denso base en GLUE.
- Evaluación de técnicas de cuantización y FP16: la asignación √Σ permite probar si la factorización mantiene la precisión en precisión media, útil en experimentos de eficiencia energética.
- Prototipado académico de clasificación de sentimiento o inferencia de lenguaje natural (NLI) sobre subconjuntos de GLUE, con la ventaja de que el autor proporciona un script de carga vía `huggingface_hub`.
- Base para destilación adicional: al ser un encoder pequeño y con licencia MIT, puede servir como punto de partida para fine-tuning en dominios específicos en inglés.

## Benchmarks y rendimiento

La model card incluye una tabla con valores mayoritariamente "N/A". Los únicos datos numéricos explícitos son los del baseline denso:

| Metrica | Valor medido | Baseline denso | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptive | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Sin reducción efectiva reportada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | — |
| Throughput | N/A tok/s | Baseline | — |

No se han publicado resultados de benchmarks completos ni comparaciones con modelos similares en la información disponible. Los valores de accuracy y F1 del modelo comprimido no están medidos, por lo que no es posible verificar la afirmación de "representación preservada".

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso reporta 420 MB de pico; para el modelo factorizado no hay dato publicado, pero por tamaño (66,9 M de parámetros en FP32) cabría esperar del orden de 250-300 MB en FP32 y menos en FP16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el checkpoint se distribuye como `weights.pt` y se carga manualmente con `torch.load`; no se declara compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI. El pipeline `text-classification` de Transformers es la vía natural si el state dict se integra en un `AutoModelForSequenceClassification`.
- Latencia y throughput estimados: no disponibles; la model card marca "N/A tok/s" para el modelo comprimido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SVD Linear Attention RoBERTa ASTRO (este) | 66,9 M antes de compresión; después no disponible | No disponible | MIT | Hugging Face, 14 descargas | Factorización SVD experimental; métricas sin publicar |
| `FacebookAI/roberta-base` | ~125 M | 512 tokens | MIT | Hugging Face, ampliamente adoptado | Modelo base declarado en metadatos; referencia densa |
| `distilbert-base-uncased` | ~66 M | 512 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado | Backbone descrito en la model card; alternativa destilada estándar |
| `distilroberta-base` | ~82 M | 512 tokens | MIT | Hugging Face | Compromiso entre RoBERTa y DistilBERT, con evaluación GLUE publicada |

La comparativa es aproximada: el modelo no publica métricas propias, por lo que no puede establecerse una comparación de rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Contradicción entre metadatos y model card: los metadatos indican `FacebookAI/roberta-base` como base, mientras la model card describe un backbone DistilBERT. Esto afecta a la reproducibilidad y a la carga correcta del tokenizer (el ejemplo usa `distilbert-base-uncased`).
- Métricas no publicadas: accuracy, F1, parámetros tras compresión, VRAM y throughput aparecen como "N/A". No hay evidencia cuantitativa de que la factorización SVD preserve el rendimiento.
- Ratio de compresión reportado de 1,00x: sugiere que la compresión efectiva no se aplicó o no se midió, lo que cuestiona la utilidad práctica del checkpoint frente al modelo denso.
- Sesgos conocidos: no documentados; al derivar de RoBERTa/DistilBERT en inglés, hereda los sesgos de esos corpus.
- Riesgo de alucinación: bajo en clasificación, pero el modelo no está diseñado para generación; no debe usarse como generador de texto.
- Limitaciones de idioma: solo inglés declarado; no hay evaluación multilingüe.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base (RoBERTa) también es MIT y DistilBERT es Apache 2.0; conviene verificar la cadena de licencias si se redistribuye.
- Caveat para producción: la carga requiere `torch.load` manual sobre `weights.pt`, sin integración declarada con servidores de inferencia estándar; el checkpoint no está verificado por terceros y tiene adopción muy baja (14 descargas, 0 likes).
- Fecha de creación futura (2026-09-07) en los metadatos: conviene tratar el artefacto con cautela y verificar su procedencia antes de usarlo en entornos productivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-roberta-astro
- Modelo base declarado: https://huggingface.co/FacebookAI/roberta-base
- Tokenizer usado en el ejemplo: https://huggingface.co/distilbert-base-uncased
- Dataset de evaluación: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
- Referencia bibliográfica citada en la model card: "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026 (sin enlace directo disponible)
