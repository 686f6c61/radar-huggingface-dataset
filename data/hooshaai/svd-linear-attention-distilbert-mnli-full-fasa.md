# Hooshaai/svd-linear-attention-distilbert-mnli-full-fasa

## Resumen

`Hooshaai/svd-linear-attention-distilbert-mnli-full-fasa` es un checkpoint de clasificación de texto derivado de `distilbert-base-uncased` (6 capas Transformer, 12 cabezas, dimensión oculta 768) al que se le ha aplicado una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención y un módulo de compresión post-entrenamiento denominado `fasa`. El objetivo declarado es reducir la huella estructurada del modelo manteniendo la representación aprendida, con fines de eficiencia en inferencia. Lo publica el usuario Hooshaai bajo licencia MIT, con el ajuste orientado a la tarea MNLI del benchmark GLUE.

El interés del repositorio es metodológico más que de rendimiento: propone una asignación simétrica de valores singulares (reparto en $\sqrt{\Sigma}$) para preservar la estabilidad numérica en FP16 tras truncar el rango de las matrices Q, K, V y O. Sin embargo, la propia model card deja la mayoría de métricas como "N/A" y el repositorio figura con 0.0 GB de tamaño, por lo que la evidencia pública de que el checkpoint contenga pesos funcionales es muy limitada.

Se trata, por tanto, de un artefacto experimental de compresión de modelos, no de un modelo listo para producción. Cualquier evaluación debe tratar sus cifras como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (Transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 (antes de la factorización; después: no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (se menciona estabilidad en FP16, sin detalle de cuantizaciones soportadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch descargado vía `huggingface_hub`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT en su variante `distilbert-base-uncased`, un encoder Transformer de 6 capas con 12 cabezas de atención y dimensión oculta 768, originalmente destilado desde BERT-base. Sobre ese backbone, el autor aplica una etapa de factorización SVD a las proyecciones lineales de atención (Q, K, V y O), con rango adaptativo en lugar de rango completo (768). La card describe una "asignación simétrica $\sqrt{\Sigma}$ de valores singulares" para mantener la estabilidad numérica en FP16 sin perder rango de representación, lo que sugiere que las matrices factorizadas se reescalan de forma equilibrada entre los dos factores de la descomposición.

El módulo de compresión se denomina `fasa` y se presenta como compresión post-entrenamiento, es decir, sin reentrenamiento posterior a la factorización. El ajuste declarado es sobre MNLI (parte de GLUE), con métricas objetivo de accuracy y F1. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino adicional, RLHF o DPO. Tampoco se especifica la técnica de "linear attention" más allá de la factorización de proyecciones, por lo que no puede confirmarse que se trate de una atención lineal en el sentido habitual (kernelizada o recurrente) y no de una simple reducción de rango de las matrices de proyección.

## Capacidades

- Clasificación de texto (pipeline `text-classification`), orientada a inferencia de relación entre pares de frases (MNLI) y, por extensión, a tareas de clasificación de secuencia.
- Generación de texto: no soportada; es un encoder de clasificación, no un modelo causal.
- Razonamiento, matemáticas y generación de código: no disponibles en este checkpoint.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidades especiales: ninguna declarada (sin modo de razonamiento, visión ni audio).
- Eficiencia: factorización SVD con rango adaptativo y asignación simétrica de valores singulares para estabilidad en FP16.

## Casos de uso

- Clasificación de pares de frases (NLI): el modelo está ajustado sobre MNLI y puede usarse para etiquetar pares premisa-hipótesis como implicación, contradicción o neutralidad en pipelines de verificación de afirmaciones. Es el caso de uso más directo, aunque las métricas publicadas no permiten confirmar su calidad.
- Filtrado de duplicados y near-duplicates en corpus: al ser un encoder de 6 capas con 66,9 M de parámetros, puede ejecutarse en CPU para puntuar similitud semántica o clasificar pares de documentos en procesos batch de limpieza de datos.
- Moderación de contenido basada en pares: clasificación de comentarios frente a políticas textuales (premisa = política, hipótesis = comentario) en un pipeline de moderación de baja latencia.
- Enrutamiento de consultas en sistemas de recuperación: usar la salida de clasificación para decidir si una consulta y un documento recuperado son consistentes antes de pasarlos a un generador, reduciendo alucinaciones en un RAG.
- Evaluación comparativa de técnicas de compresión: el checkpoint sirve como referencia experimental para medir el impacto de la factorización SVD en un backbone conocido, comparando contra `distilbert-base-uncased` sin factorizar.
- Prototipado en entornos con recursos limitados: al ser un encoder pequeño y con licencia MIT, es adecuado para pruebas de concepto en CPU o en GPU de gama baja, siempre que se valide primero la integridad de los pesos.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero la mayoría de los valores están sin rellenar ("N/A"). Los únicos datos numéricos son los del baseline denso y el recuento de parámetros antes de la factorización.

| Metrica | Valor medido | Baseline (denso) | Nota |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | "Validated (PASS)" sin cifra |
| F1 | N/A | ~0,8190 | "Preserved Representation" sin cifra |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Sin reducción efectiva reportada |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la información disponible. El ratio de compresión de 1,00x y la ausencia de cifras de accuracy y F1 impiden cuantificar la ganancia real de la factorización.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420,0 MB de pico; el checkpoint factorizado no reporta cifra. Con 66,9 M de parámetros en FP32 serían aproximadamente 268 MB de pesos, y en FP16 unos 134 MB, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para un encoder de este tamaño; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna, y también en CPU.
- Opciones de despliegue: la carga se documenta mediante `huggingface_hub.hf_hub_download` y `torch.load` sobre `weights.pt`, no mediante `AutoModel.from_pretrained` estándar; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints gestionados, pero no se detalla. No hay conversión a GGUF ni soporte declarado para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles (marcados como "N/A tok/s" en la card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-fasa | 66,9 M (antes de factorizar) | no disponible | Clasificación de texto (MNLI) | MIT | Repo HF con 0,0 GB y 1 descarga |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (estándar de DistilBERT) | Backbone encoder | Apache-2.0 | Ampliamente disponible |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Clasificación de sentimiento | Apache-2.0 | Ampliamente disponible |
| cross-encoder/nli-distilroberta-base | ~82 M | 512 tokens | NLI (MNLI/SNLI) | MIT | Ampliamente disponible |

La comparación relevante es con el backbone original y con cross-encoders NLI de tamaño similar. El checkpoint de Hooshaai no aporta métricas que permitan situarlo frente a ellos, y su ratio de compresión declarado (1,00x) no muestra ventaja de tamaño.

## Limitaciones y advertencias

- Métricas sin publicar: accuracy, F1, parámetros tras factorizar, VRAM y throughput figuran como "N/A", por lo que no hay evidencia cuantitativa de que el modelo funcione.
- Tamaño del repositorio de 0,0 GB: es posible que los pesos no estén realmente disponibles o que el artefacto esté incompleto; debe verificarse antes de cualquier uso.
- Carga no estándar: el quickstart usa `torch.load` sobre `weights.pt` en lugar de `AutoModelForSequenceClassification.from_pretrained`, lo que complica la integración con el ecosistema Transformers y con servidores de inferencia.
- Sesgos: al derivar de `distilbert-base-uncased` entrenado con datos web en inglés, hereda los sesgos de género, raza y dominio de ese corpus; no se documenta ninguna mitigación.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios fuera de MNLI.
- Idioma: solo inglés; el tokenizador `uncased` no está pensado para castellano ni para texto con acentos.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Apache-2.0 y el dataset GLUE tienen sus propias condiciones que conviene revisar.
- Advertencia de producción: no usar sin una evaluación propia sobre el conjunto de validación; la etiqueta "Verification PASS" de la card no está respaldada por cifras.
- La referencia bibliográfica de la card apunta a un preprint de 2026 sin identificador de arXiv, por lo que no es verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-fasa
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
- Paper citado en la card ("Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, 2026): sin enlace ni identificador disponible.
