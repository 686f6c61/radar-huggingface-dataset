# Hooshaai/svd-linear-attention-distilbert-agnews-full-replaceme

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-replaceme` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai bajo licencia MIT. Se presenta como un experimento de compresión post-entrenamiento mediante factorización SVD de las proyecciones de atención (Q, K, V, O) y sustitución del mecanismo de atención estándar por uno de atención lineal, con el objetivo declarado de reducir la huella del modelo manteniendo la representación.

La información publicada es incompleta y presenta incoherencias: el identificador y el título mencionan `agnews`, pero la model card declara evaluación sobre GLUE; el campo `replaceme` aparece literalmente sin sustituir en el nombre del repositorio y en el motor de módulos; y las métricas de precisión, F1, parámetros tras la factorización, VRAM y throughput figuran como «N/A» en la propia tabla del autor. El repositorio tiene un tamaño de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto de investigación no validado.

Por tanto, no debe considerarse un modelo listo para producción: es relevante únicamente como referencia metodológica para quienes investigan compresión de transformers mediante SVD y atención lineal, y requiere verificación independiente antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con factorización SVD de proyecciones de atención y sustitución por atención lineal |
| Parametros totales | 66.955.779 (modelo denso base); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT base, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `hf_hub_download`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT base uncased: 6 capas de transformer, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa. Sobre ese backbone, el autor aplica una factorización SVD de las proyecciones Q, K, V y O de la atención, con asignación simétrica de valores singulares (√Σ) para mantener estabilidad numérica en FP16 sin perder rango de representación. El mecanismo de atención se sustituye por atención lineal, y el módulo de compresión se denomina `replaceme`, etiqueta que no ha sido sustituida por un nombre real.

No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. La model card cita `datasets: glue` como referencia de evaluación, aunque el nombre del repositorio apunta a AG News; esta discrepancia no se resuelve en la información disponible. Tampoco se especifica el rango SVD efectivo (figura como «adaptive») ni el ratio de compresión real (declarado 1.00x, es decir, sin reducción efectiva de parámetros).

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Generación de embeddings de secuencia mediante el encoder DistilBERT.
- Atención lineal con proyecciones factorizadas por SVD, orientada a reducir coste computacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de titulares y noticias en inglés: el modelo está etiquetado para `text-classification` y su nombre sugiere entrenamiento o evaluación sobre AG News (4 clases), por lo que encaja en tareas de categorización de noticias, siempre que se valide la precisión real antes de desplegar.
- Filtrado de contenido en pipelines de ingesta: al ser un encoder pequeño (66,9 M de parámetros en la versión densa), puede ejecutarse en CPU o GPU de gama baja para descartar documentos irrelevantes antes de pasarlos a un modelo mayor.
- Clasificación de tickets de soporte en inglés: la arquitectura DistilBERT es adecuada para etiquetado de categorías y prioridad en textos cortos, con latencia baja en hardware modesto.
- Extracción de embeddings para búsqueda semántica: el encoder puede usarse para generar representaciones de frases y alimentar un índice vectorial, aunque no se documenta la calidad de los embeddings tras la factorización SVD.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para comparar atención lineal factorizada frente a atención densa en tareas de clasificación.
- Evaluación de estabilidad numérica en FP16: el autor declara el uso de asignación simétrica √Σ para evitar pérdida de rango; el modelo puede emplearse en experimentos que midan el impacto de esa técnica en precisión y throughput.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos figuran como «N/A» y solo se aportan referencias del modelo denso base. No se han publicado resultados de benchmarks completos en la información disponible.

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptive | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Sin reducción efectiva |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | — |
| Throughput | N/A tok/s | Baseline | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para la versión factorizada; el baseline denso declara 420,0 MB de VRAM pico.
- GPU recomendadas: no especificadas. Por tamaño (66,9 M de parámetros en denso), el modelo cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- Cabe en GPU consumer: sí, con amplio margen, incluso en FP32.
- Opciones de despliegue: el pipeline de `transformers` (`AutoModelForSequenceClassification`) y `text-embeddings-inference` están declarados en los tags; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El autor carga los pesos con `torch.load` sobre `weights.pt`, lo que exige un script propio en lugar de `from_pretrained` estándar.
- Latencia y throughput estimados: no disponibles; el autor marca «N/A tok/s».

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-replaceme | 66,9 M (denso base); tras factorización no disponible | no disponible | Métricas N/A en la ficha | MIT | Hugging Face, 0 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | GLUE ~82% accuracy en clasificación (referencia del autor) | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | GLUE superior a DistilBERT en varias tareas | Apache 2.0 | Hugging Face |
| MiniLM-L6 (p. ej. sentence-transformers) | ~22,7 M | 512 tokens | Buen rendimiento en clasificación y embeddings | Apache 2.0 / MIT según variante | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamaño; no hay datos publicados que permitan afirmar que la versión factorizada iguale o supere al DistilBERT denso.

## Limitaciones y advertencias

- Las métricas de precisión, F1, parámetros tras compresión, VRAM y throughput figuran como «N/A»: no hay evidencia publicada de que el modelo funcione correctamente.
- El nombre del repositorio y el título mencionan `agnews`, pero la model card declara evaluación sobre GLUE; la tarea real de entrenamiento no está clara.
- El campo `replaceme` no ha sido sustituido en el identificador ni en la descripción del motor de módulos, lo que indica que el artefacto no ha pasado una revisión final.
- El ratio de compresión declarado es 1,00x, es decir, no se demuestra reducción de parámetros ni de memoria.
- El checkpoint se distribuye como `weights.pt` y se carga con `torch.load`, no mediante `from_pretrained` estándar; esto complica la integración y puede requerir mapeo manual del `state_dict`.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero sí el riesgo de etiquetas incorrectas si la factorización degrada la representación.
- Sesgos conocidos: no documentados; hereda los sesgos de DistilBERT base uncased, entrenado con datos web en inglés.
- Licencia MIT: permite uso comercial, pero al no haber validación de rendimiento, el uso en producción conlleva riesgo técnico no cuantificado.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-replaceme
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita declarada por el autor (referencia sin enlace verificado): «Unified SVD Linear Attention and Post-Training Factorization in Large Language Models», Hoosha AI Research Team, arXiv preprint, 2026.
