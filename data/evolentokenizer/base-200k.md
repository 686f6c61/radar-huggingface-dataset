# EvoLenTokenizer/base-200k

## Resumen

`base-200k` (denominado `base_5120` en su model card) es un modelo de lenguaje de ADN basado en BERT, desarrollado por EvoLenTokenizer como modelo de control (baseline) para el artículo *EvoLen: Evolution-Guided Tokenization for DNA Language Model* (COLM 2026). Se trata de un BERT-base de 12 capas y dimensión oculta 768, con 89.980.160 parámetros, entrenado con enmascaramiento de tokens (masked language modeling) sobre el genoma humano hg38.

Su relevancia es metodológica: sirve como referencia para medir la ganancia del tokenizador guiado por evolución propuesto en EvoLen frente a un tokenizador BPE estándar de vocabulario 5.120. No es un modelo orientado a producción, sino a experimentación y ajuste fino en tareas genómicas. El repositorio ocupa 0,4 GB y se distribuye en formato safetensors bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, hidden size 768) |
| Parametros totales | 89.980.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_position_embeddings del modelo preentrenado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (secuencias de ADN, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder tipo BERT-base con 12 capas y dimensión oculta 768, preentrenada con masked language modeling sobre el genoma humano (hg38). Las secuencias se tokenizaron en ventanas de 512 tokens mediante un tokenizador BPE estándar con vocabulario de 5.120 tokens, que actúa como línea base frente al tokenizador EvoLen.

El entrenamiento usó learning rate 4e-5, batch size 96 (entrenamiento y evaluación), optimizador Adam con betas (0,9; 0,98) y epsilon 1e-6, scheduler lineal con 10.000 pasos de calentamiento y 200.000 pasos totales, semilla 42. Los resultados finales reportados son loss 5,0263, accuracy 0,2365 y perplexity 152,36. El framework de referencia es Transformers 4.35.2 con PyTorch 2.8.0+cu128.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre secuencias de ADN.
- Extracción de características (feature-extraction) del pipeline de Transformers.
- Representaciones contextuales de secuencias genómicas de hasta 512 tokens.
- Ajuste fino para tareas genómicas descendentes (clasificación, predicción de elementos regulatorios, etc.).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Evaluación comparativa de tokenizadores: sirve como control para cuantificar la mejora del tokenizador EvoLen frente al BPE estándar en tareas de modelado de ADN.
- Clasificación de regiones genómicas: ajuste fino de la cabeza de clasificación sobre las representaciones del encoder para distinguir regiones regulatorias o no codificantes.
- Predicción de actividad de elementos regulatorios: el repositorio de SFT asociado incluye la tarea NT/H3K27ac, lo que permite reutilizar el tokenizador y ajustar el modelo para predecir marcas de histona.
- Extracción de embeddings de secuencias: uso del pipeline feature-extraction para obtener vectores de ventanas de 512 tokens destinados a clustering o búsqueda de similitud entre fragmentos.
- Investigación en modelos de lenguaje biológico: reproducción de resultados del artículo EvoLen y experimentos de ablación sobre el tokenizador.
- Prototipado de pipelines genómicos: base para experimentos académicos con ventanas de 512 tokens sobre hg38 antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card declara un `model-index` con la entrada `base_5120` pero sin resultados de benchmarks (`results: []`). Los únicos datos de rendimiento publicados son métricas de entrenamiento: loss 5,0263, accuracy 0,2365 y perplexity 152,36 sobre el conjunto de evaluación reservado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,36 GB solo de pesos (89,98 M parámetros), más activaciones para 512 tokens; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 0,18 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes, e incluso CPU es viable para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier modelo actual (incluso integradas con suficiente memoria).
- Opciones de despliegue: Transformers (`AutoModelForMaskedLM.from_pretrained`), con posibilidad de exportación a otros formatos no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EvoLenTokenizer/base-200k | 89,98 M | 512 | MIT | Baseline BPE 5.120 tokens, BERT-base |
| EvoLen (tokenizador propuesto) | no disponible | no disponible | no disponible | Modelo principal del artículo, no detallado en la información disponible |
| Otros DNA LMs (p. ej. DNABERT) | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de control diseñado para evaluación de tokenizadores, no para uso en producción, según la propia model card.
- Contexto limitado a 512 tokens, lo que restringe el análisis de regiones genómicas largas.
- Accuracy de 0,2365 y perplexity de 152,36 indican un rendimiento de modelado moderado, coherente con un baseline.
- Riesgo de alucinación en el sentido de predicciones biológicas incorrectas: no debe usarse para decisiones clínicas o diagnósticas sin validación exhaustiva.
- Sesgos potenciales derivados de entrenar únicamente sobre genoma humano hg38; no cubre otras especies.
- El tokenizador no está en este repositorio: debe descargarse del repositorio de SFT asociado (`EvoLenTokenizer/base-200k-sft-checkpoints`, subcarpeta `NT/H3K27ac`).
- Licencia MIT permite uso comercial, pero el modelo no está validado para aplicaciones clínicas ni regulatorias.
- Idiomas no aplicables: opera sobre secuencias de ADN, no sobre texto en lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/EvoLenTokenizer/base-200k
- Paper: https://huggingface.co/papers/2604.08698
- Código: https://github.com/HN020719/EvoLen
- Repositorio de tokenizador/SFT: https://huggingface.co/EvoLenTokenizer/base-200k-sft-checkpoints
- Tokenizer directo: https://huggingface.co/EvoLenTokenizer/base-200k-sft-checkpoints/resolve/main/NT/H3K27ac/tokenizer.json
