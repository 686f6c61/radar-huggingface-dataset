# Hooshaai/svd-linear-attention-distilbert-mnli-full-unified-rope

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-mnli-full-unified-rope` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, ajustado para la tarea MNLI del benchmark GLUE y sometido a un proceso experimental de compresión post-entrenamiento mediante factorización SVD de las proyecciones de atención lineal (Q, K, V y O). Lo publica el usuario Hooshaai (Hoosha AI Research Team) en Hugging Face bajo licencia MIT, con fecha de creación en septiembre de 2026.

El modelo está orientado a la inferencia eficiente: la factorización SVD busca reducir el rango de las matrices de proyección de atención manteniendo la representación, y se emplea una asignación simétrica de valores singulares (raíz de sigma) para preservar la estabilidad numérica en FP16. El repositorio incluye además pesos de tipo "rope" (post-training compression), según la model card.

Es relevante como ejemplo de técnicas de compresión estructurada aplicadas a transformers pequeños de tipo encoder, aunque la información publicada sobre resultados cuantitativos es muy limitada: la propia model card marca los valores de accuracy, F1, parámetros tras factorización, VRAM y throughput como "N/A". El tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los pesos no están realmente alojados o no son accesibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con factorización SVD de proyecciones de atención lineal |
| Parametros totales | 66.955.779 (modelo denso de referencia); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base usa típicamente 512 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state_dict); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta 768, con 66.955.779 parámetros en su versión densa. Sobre ese backbone se aplica una etapa de factorización mediante SVD de las proyecciones Q, K, V y O de la atención lineal, con asignación simétrica de valores singulares (raíz de sigma) para mantener la estabilidad numérica en FP16 sin perder rango de representación. La model card menciona también un módulo denominado "rope" y una etapa de "post-training compression", pero no detalla si se trata de Rotary Position Embeddings o de una técnica propia de compresión.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset más allá de la referencia a GLUE/MNLI, ni si hubo RLHF, DPO o ajuste supervisado adicional. La model card cita un artículo arXiv de 2026 titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models" del Hoosha AI Research Team, pero no se incluye enlace ni identificador del paper.

## Capacidades

- Clasificación de texto (pipeline `text-classification`), orientada a la tarea MNLI de GLUE (inferencia de lenguaje natural multigénero).
- Generación de texto: no aplica, es un modelo encoder de clasificación.
- Razonamiento y matemáticas: no disponible como capacidad declarada.
- Código: no disponible como capacidad declarada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades especiales: factorización SVD de proyecciones de atención y compresión post-entrenamiento; el resto de capacidades no están documentadas.

## Casos de uso

- Clasificación de pares de frases para NLI: el modelo está ajustado a MNLI, por lo que puede usarse para determinar si una hipótesis se sigue, contradice o es neutral respecto a una premisa, en pipelines de verificación de afirmaciones o detección de contradicciones.
- Filtrado de contenido en inglés: clasificación binaria o multietiqueta de textos cortos en inglés (reseñas, titulares, comentarios) en entornos donde el coste de inferencia importa más que la precisión máxima.
- Investigación en compresión de modelos: como referencia reproducible para comparar el impacto de la factorización SVD en un DistilBERT ajustado a MNLI frente al modelo denso original.
- Prototipado académico de atención lineal eficiente: permite estudiar el efecto de la asignación simétrica de valores singulares en FP16 sobre la estabilidad numérica de un encoder pequeño.
- Servicio de inferencia ligero en CPU: con 66,9 M de parámetros en el modelo denso de referencia, el modelo puede desplegarse en contenedores pequeños para tareas de clasificación en inglés con baja latencia.
- Evaluación comparativa de técnicas de compresión post-entrenamiento: útil como baseline en estudios que midan la degradación de accuracy/F1 al truncar el rango de las proyecciones de atención.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos están marcados como "N/A", por lo que no hay resultados cuantitativos publicados para este checkpoint factorizado.

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS), sin cifra |
| F1 Score | N/A | ~0,8190 | Representación preservada, sin cifra |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Sin reducción declarada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | — |
| Throughput | N/A tok/s | Baseline | — |

No se han publicado resultados de benchmarks con cifras verificables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para la versión factorizada; el baseline denso de referencia se cita con 420,0 MB de VRAM pico en la model card.
- GPU recomendadas: no se especifican. Por tamaño (66,9 M de parámetros en el baseline), cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también cabe en CPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del backbone.
- Opciones de despliegue: la model card muestra carga manual con `huggingface_hub.hf_hub_download` y `torch.load` del fichero `weights.pt`; los tags incluyen `text-embeddings-inference` y `endpoints_compatible`, por lo que podría servirse mediante TEI o Inference Endpoints. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (marcados como N/A en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-unified-rope | 66,9 M (denso de referencia); tras factorización no disponible | no disponible | N/A en la model card | MIT | Repositorio HF con tamaño 0,0 GB |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (típico) | MNLI ~82% accuracy en la referencia citada | Apache 2.0 | Ampliamente disponible |
| Modelos DistilBERT ajustados a MNLI (p. ej. variantes de la comunidad) | ~66,9 M | 512 tokens | ~82% accuracy en MNLI | Apache 2.0 / MIT según variante | Disponibles en HF |

La comparativa cuantitativa detallada con alternativas no está disponible en la información proporcionada; los datos del baseline denso proceden de la propia model card.

## Limitaciones y advertencias

- Los valores de accuracy, F1, parámetros tras factorización, VRAM y throughput aparecen como "N/A" en la model card: no hay evidencia cuantitativa publicada del rendimiento real del checkpoint factorizado.
- El repositorio figura con tamaño 0,0 GB, lo que sugiere que los pesos pueden no estar alojados o no ser descargables; conviene verificar antes de usarlo en producción.
- Solo soporta inglés (`language: en`), lo que limita su uso en entornos multilingües.
- Es un modelo de clasificación, no de generación: no sirve para chat, razonamiento libre ni tool calling.
- La factorización SVD con rango adaptativo puede introducir degradación de precisión no cuantificada; la model card afirma "Validated (PASS)" pero sin cifras que lo respalden.
- La asignación simétrica de valores singulares busca estabilidad en FP16, pero no se documentan pruebas de estabilidad numérica en otras precisiones (BF16, INT8).
- La referencia al paper arXiv de 2026 no incluye enlace ni identificador, por lo que la técnica no es verificable de forma independiente.
- Licencia MIT: permite uso comercial, pero el modelo base DistilBERT tiene licencia Apache 2.0, por lo que conviene revisar la compatibilidad de obligaciones de atribución.
- Riesgo de alucinación: no aplica directamente (modelo de clasificación), pero sí riesgo de clasificaciones erróneas en dominios distintos de MNLI.
- No se documenta el proceso de entrenamiento ni la composición exacta del dataset, lo que dificulta evaluar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-unified-rope
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Paper citado (sin enlace ni identificador en la información disponible): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026.
