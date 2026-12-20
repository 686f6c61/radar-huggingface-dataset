# Hooshaai/svd-linear-attention-distilbert-agnews-full-soa-attn

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-soa-attn` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. El modelo aplica una factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención (Q, K, V, O) con el objetivo de reducir el coste computacional y de memoria en inferencia manteniendo la representación del backbone original.

La ficha del autor lo presenta como un experimento de compresión post-entrenamiento con atención lineal aproximada, orientado a tareas de clasificación de texto en inglés. El repositorio declara métricas de accuracy y F1 sobre GLUE, aunque los valores medidos aparecen como "N/A" en la tabla publicada. El tamaño del repositorio es de 0,0 GB, lo que sugiere que no se han subido pesos completos o que el artefacto es mínimo.

Su relevancia es limitada pero ilustrativa: sirve como ejemplo de técnicas de factorización SVD aplicadas a transformers pequeños para despliegue en entornos con restricciones de memoria, aunque la ausencia de métricas verificables y de pesos publicados impide considerarlo un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con proyecciones de atención factorizadas mediante SVD |
| Parametros totales | 66.955.779 (modelo denso de referencia); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; DistilBERT base soporta típicamente 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt` según el quickstart del autor); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT base uncased, un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta 768, con 66.955.779 parámetros en su versión densa. Sobre ese backbone se aplica una etapa de factorización post-entrenamiento que descompone las matrices de proyección Q, K, V y O mediante SVD, con asignación simétrica de valores singulares (√Σ) para mantener estabilidad numérica en FP16 sin perder rango de representación. El autor denomina a este módulo `attn` y lo enmarca dentro de una técnica de "linear attention".

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. El modelo declara el dataset GLUE como referencia de evaluación, pero no se detallan los hiperparámetros de entrenamiento ni el procedimiento exacto de factorización (rango adaptativo, umbral de truncamiento, etc.). El quickstart del autor carga un único archivo `weights.pt` mediante `torch.load`, lo que indica que el artefacto no sigue el formato estándar de `transformers` con `model.safetensors` y `config.json` completos.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante un encoder transformer de 6 capas con atención factorizada.
- Inferencia con menor huella de memoria potencial gracias a la descomposición SVD de las proyecciones de atención.
- Compatibilidad declarada con `text-embeddings-inference` y endpoints compatibles según los tags del repositorio.
- No se declaran capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se declara soporte multilingüe más allá del inglés.

## Casos de uso

- Clasificación de reseñas o noticias en inglés: el modelo puede emplearse como clasificador binario o multiclase sobre textos cortos (hasta 512 tokens), aprovechando el backbone DistilBERT y la reducción de memoria de la factorización SVD.
- Filtrado de contenido en pipelines de datos: integrado como etapa de scoring para descartar o etiquetar documentos en inglés antes de pasarlos a modelos mayores.
- Moderación de comentarios en foros o plataformas: clasificación rápida de toxicidad o categoría temática con un modelo de 67 M de parámetros que cabe en CPU.
- Enrutamiento de consultas en sistemas de atención al cliente: asignar tickets a departamentos mediante clasificación de texto corto, con latencia baja al ser un encoder pequeño.
- Análisis de sentimiento en lotes offline: procesamiento de grandes volúmenes de texto en inglés en entornos sin GPU, gracias al reducido tamaño del modelo.
- Prototipado de investigación en compresión de modelos: servir como referencia reproducible para estudiar el impacto de la factorización SVD en la precisión de clasificación frente al DistilBERT denso.
- Evaluación de técnicas de atención lineal: uso académico para comparar el comportamiento de proyecciones factorizadas frente a atención estándar en tareas GLUE.

## Benchmarks y rendimiento

El autor publica una tabla con métricas declaradas, pero los valores medidos aparecen como "N/A" en la mayoría de las filas. Los únicos datos numéricos son los del baseline denso y los parámetros antes de la factorización.

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la información disponible. La tabla del autor no permite confirmar que la factorización preserve la precisión del baseline, ya que el ratio de compresión declarado es 1,00x y los valores medidos están ausentes.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420,0 MB de VRAM pico; para el modelo factorizado no hay dato disponible.
- GPU recomendadas: no disponible. Por tamaño (67 M de parámetros en el baseline), el modelo denso cabría en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, en el caso del baseline denso; para la versión factorizada no se confirma al no haberse publicado pesos completos.
- Opciones de despliegue: `transformers` (según el quickstart del autor, cargando `weights.pt` manualmente con `torch.load`); los tags declaran compatibilidad con `text-embeddings-inference` y endpoints compatibles. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El autor indica "N/A tok/s" para el modelo factorizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-soa-attn | 66.955.779 (baseline denso); factorizado N/A | no disponible (típicamente 512 en DistilBERT) | MIT | Repositorio HF con tamaño 0,0 GB y 0 descargas | Métricas medidas N/A |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Apache 2.0 | Ampliamente disponible en HF | Baseline oficial de DistilBERT |
| distilbert-base-uncased-finetuned-sst-2-english | 66.955.779 | 512 tokens | Apache 2.0 | Disponible en HF | Fine-tune oficial para clasificación de sentimiento |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Disponible en HF | Modelo BERT base completo, mayor tamaño |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no se dispone de datos de rendimiento del modelo factorizado para contrastar con alternativas de compresión similares.

## Limitaciones y advertencias

- Los valores de accuracy, F1, parámetros tras factorización, VRAM y throughput aparecen como "N/A" en la model card, por lo que no hay evidencia publicada de que la factorización SVD preserve el rendimiento del baseline.
- El ratio de compresión declarado es 1,00x, lo que sugiere que no se ha logrado reducir el tamaño del modelo respecto al baseline denso.
- El repositorio tiene un tamaño de 0,0 GB y 0 descargas, lo que indica que los pesos pueden no estar publicados o ser incompletos; el quickstart requiere descargar `weights.pt` manualmente.
- El modelo no sigue el formato estándar de `transformers` (no se declara `config.json` ni `model.safetensors`), lo que complica su integración directa con pipelines estándar.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No se declaran capacidades de generación, razonamiento, tool calling ni agentes; es exclusivamente un clasificador.
- Riesgo de alucinación no aplica directamente al ser un modelo de clasificación, pero la ausencia de métricas verificables impide evaluar su fiabilidad en producción.
- La licencia MIT permite uso comercial, pero la falta de pesos y métricas verificables desaconseja su uso en producción sin validación propia.
- El modelo cita un paper de 2026 ("Unified SVD Linear Attention and Post-Training Factorization in Large Language Models") sin enlace verificable en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-soa-attn
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
