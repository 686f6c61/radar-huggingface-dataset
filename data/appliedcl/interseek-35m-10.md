# appliedCL/interseek-35m-10

## Resumen

InterSeek 35M B128-E10 es un modelo de predicción de interacciones proteína-proteína (PPI) desarrollado por appliedCL. Se trata de un ajuste fino del backbone ESM-2 de 35M parámetros de Meta (concretamente `facebook/esm2_t12_35M_UR50D`), al que se añade una cabeza de interacción basada en el token CLS. El modelo recibe dos secuencias de aminoácidos y devuelve una puntuación entre 0 y 1 que estima la probabilidad de que ambas proteínas interactúen.

La relevancia de este modelo radica en su tamaño reducido (33,5 millones de parámetros, 0,3 GB de repositorio), lo que permite ejecutar inferencia en CPU, GPU consumer o Apple Silicon. Está pensado como herramienta de cribado y ranking de candidatos en investigación biológica, no como predictor definitivo de unión física. Esta variante concreta entrena todas las capas del backbone con un lote efectivo de 128 pares durante 10 épocas, completando 12.750 actualizaciones el 17 de noviembre de 2026.

El checkpoint publicado corresponde a la mejor validación (época 5, actualización 6.375), no al modelo final. Los resultados de validación son moderados (AUROC 0,6543), y el propio autor advierte que las pruebas held-out en Intra2 humano y D-SCRIPT levadura aún no se han evaluado para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (12 capas) con cabeza de interacción CLS y pooling log-mean-exp sobre dos vistas de ventana |
| Parametros totales | 33.518.687 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (secuencias concatenadas `[CLS] A [EOS] B [EOS]`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión original BF16 en entrenamiento) |
| Idiomas soportados | no aplica (modelo de secuencias proteicas, no de lenguaje natural) |
| Licencia | MIT (tanto InterSeek como los pesos upstream de ESM-2) |
| Formato de pesos | safetensors (`model.safetensors`, `esm2/`, `interaction_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del backbone ESM-2 de 35M parámetros (12 capas, dimensión oculta 480), un transformer encoder preentrenado con enmascaramiento de aminoácidos sobre grandes bases de datos proteicas. Sobre él se añade una cabeza de interacción que opera sobre el token CLS. Las dos secuencias se tokenizan conjuntamente como `[CLS] A [EOS] B [EOS]` con hasta 1.024 tokens y se generan dos vistas de ventana; la cabeza produce logits por vista que se agregan mediante log-mean-exp. En inferencia se promedian los logits de ambas órdenes de entrada antes de aplicar sigmoid, garantizando una puntuación simétrica respecto al orden de las proteínas.

El entrenamiento se realizó sobre 163.192 pares proteicos humanos derivados de HIPPIE, usando el split Intra1 gold-standard de Bernett (81.596 positivos y 81.596 negativos), con validación sobre 59.260 pares Intra0 también balanceados. Se empleó pérdida de entropía cruzada binaria más predicción enmascarada de aminoácidos con peso 0,1 y probabilidad de máscara 0,15. Hiperparámetros: microbatch 4, acumulación 32 (lote efectivo 128), semilla 17, AdamW con learning rates 2e-5 (encoder) y 1e-4 (cabeza), weight decay 0,01 y 100 actualizaciones de warm-up. Hardware: NVIDIA H100 PCIe en BF16, PyTorch 2.8.0+cu128 y Transformers 5.12.1. La selección del checkpoint se basó en AUROC de validación y el umbral en MCC de validación (0,6341).

## Capacidades

- Predicción binaria de interacción proteína-proteína a partir de secuencias de aminoácidos.
- Puntuación simétrica: el resultado no depende del orden de las dos proteínas de entrada.
- Manejo de secuencias concatenadas de hasta 1.024 tokens con dos vistas de ventana.
- Inferencia en CPU, GPU NVIDIA (CUDA) y Apple Silicon (MPS).
- Backbone ESM-2 fine-tuneado disponible por separado para extracción de embeddings o masked language modeling.
- Salida de puntuaciones continuas (0-1) y etiquetas binarias según umbral MCC de validación.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.
- No es un modelo multilingüe en sentido lingüístico; opera sobre alfabeto de aminoácidos.

## Casos de uso

- Cribado de candidatos en interactómica: dado un conjunto de pares proteicos de interés, el modelo puntúa cada par y permite priorizar los más probables para validación experimental, con coste computacional mínimo gracias a sus 33M de parámetros.
- Priorización en estudios de redes PPI: integrado en pipelines que generan miles de pares candidatos (por ejemplo, a partir de coexpresión o corregulación), el modelo filtra los más plausibles antes de experimentos de co-inmunoprecipitación.
- Análisis exploratorio en CPU: al caber en cualquier portátil, permite a investigadores sin GPU dedicada ejecutar predicciones sobre lotes moderados usando `--device cpu`.
- Enriquecimiento de bases de datos biológicas: anotar pares de proteínas en repositorios internos con una puntuación de interacción estimada para búsquedas posteriores.
- Generación de hipótesis en biología de sistemas: identificar interacciones no descritas entre proteínas de una misma vía o complejo para guiar experimentos de validación.
- Prototipado rápido en investigación académica: servir como baseline reproducible (con semilla, hiperparámetros y provenance documentados) frente al que comparar modelos PPI más grandes.
- Extracción de embeddings proteicos: usando el subdirectorio `esm2/` como backbone fine-tuneado para tareas downstream de representación de proteínas.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (conjunto Intra0, 59.260 pares):

| Checkpoint | Pares | AUROC | Average precision | MCC |
|---|---:|---:|---:|---:|
| Publicado: época 5, actualización 6.375 | 59.260 | 0,6543 | 0,6593 | 0,2262 |
| Final: época 10, actualización 12.750 | 59.260 | 0,6476 | 0,6542 | 0,2172 |
| Referencia B16-E3 original (validación) | 59.260 | 0,6532 | no disponible | no disponible |

No se han publicado resultados en test held-out (Intra2 humano ni D-SCRIPT levadura) para esta variante. El autor indica explícitamente que los resultados del modelo original no aplican a estos pesos y que la comparación con B16-E3 es de una sola semilla, por lo que no establece una mejora fiable de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16/FP16 para los 33,5M de parámetros; holgadamente por debajo de 2 GB con overhead de activaciones para secuencias de 1.024 tokens.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB (RTX 3050, RTX 4090, A100, H100); también funciona en Apple Silicon vía MPS.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: el paquete de inferencia propio (`predict.py` + wheel `interseek-0.3.0`), PyTorch nativo, y el backbone `esm2/` vía `transformers` (`EsmForMaskedLM`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | AUROC validación | Licencia |
|---|---:|---:|---|---:|---|
| InterSeek 35M B128-E10 | 33,5M | 1.024 tokens | PPI binaria | 0,6543 | MIT |
| InterSeek 35M B16-E3 (original) | 33,5M | 1.024 tokens | PPI binaria | 0,6532 | MIT |
| ESM-2 35M (base) | 35M | 1.024 tokens | Embeddings / MLM | no aplica | MIT |

No se dispone en la información proporcionada de resultados de otros modelos PPI comparables (D-SCRIPT, PIPR, MaSIF, etc.) sobre el mismo split, por lo que la comparación cuantitativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- Las puntuaciones no están calibradas como probabilidades de unión física; un valor alto no implica binding real ni causalidad.
- El checkpoint publicado es la época 5, no el modelo final; la época 10 rindió peor en validación.
- No se han evaluado los test held-out (Intra2 humano, D-SCRIPT levadura) para esta variante; los resultados del modelo original no son extrapolables.
- La comparación con B16-E3 es de una sola semilla y cambia simultáneamente batch y duración, por lo que no demuestra mejora de generalización.
- Los negativos del dataset son muestreados, lo que introduce sesgos de distribución respecto a pares reales no interactuantes.
- Posible exposición de las secuencias al preentrenamiento de ESM-2; no se ha ejecutado una auditoría nueva de homología all-against-all ni de exposición al pretraining.
- Ventana de secuencia acotada a 1.024 tokens, lo que limita proteínas largas o complejos de más de dos cadenas.
- El formato `model.safetensors` no es un checkpoint estándar de Transformers: requiere la implementación incluida (wheel InterSeek) para producir puntuaciones de interacción.
- Uso previsto exclusivamente en investigación; no validado para decisiones clínicas o biotecnológicas de producción.
- Licencia MIT permite uso comercial, pero el autor no garantiza idoneidad para producción sin validación experimental adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appliedCL/interseek-35m-10
- Modelo original B16-E3: https://huggingface.co/appliedCL/interseek-35m
- Repositorio y reporte de experimento: https://github.com/appliedCL/interseek
- Split Intra1 de Bernett (paper): https://doi.org/10.1093/bib/bbae076
- Secuencias corregidas Figshare v4: https://doi.org/10.6084/m9.figshare.21591618.v4
- Backbone ESM-2 35M de Meta: https://huggingface.co/facebook/esm2_t12_35M_UR50D
