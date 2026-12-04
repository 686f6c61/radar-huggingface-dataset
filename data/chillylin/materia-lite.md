# chillylin/MaterIA-Lite

## Resumen

MaterIA-Lite es un modelo de clasificación de texto desarrollado por chillylin (vinculado a la investigación de Ma y Schiehll, 2026) que puntúa una frase de divulgación corporativa en cada una de las 26 categorías de cuestiones generales del estándar SASB (Sustainability Accounting Standards Board). Devuelve 26 puntuaciones independientes en el rango [0, 1], de modo que una misma frase puede obtener puntuación alta en varias categorías o en ninguna. Es la variante pequeña de la familia MaterIA; la grande es MaterIA-Large.

Técnicamente es un encoder DeBERTaV3-base (microsoft/deberta-v3-base) con 183,8 millones de parámetros y una cabeza lineal de 26 salidas, entrenado en cuatro etapas que incluyen adaptación de dominio sobre el SEC Filing Corpus v1.0. Está pensado para ejecutarse en el procesador de un portátil, sin necesidad de GPU, lo que lo hace adecuado para auditar divulgación ESG y contable a escala de grandes volúmenes de informes.

Su relevancia radica en la especialización: no es un modelo generativo generalista, sino una herramienta de extracción de features orientada a materialidad SASB, con identificador de pesos verificable y DOI académico, lo que facilita la reproducibilidad en investigación contable y de sostenibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTaV3-base + cabeza lineal de 26 salidas |
| Parámetros totales | 183.831.552 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncación en el tokenizador) |
| Tipos de cuantización | pesos almacenados en float16; cómputo en float32 tras carga; sin cuantizaciones GGUF/INT8 publicadas |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (ver LICENSE y NOTICE) |
| Formato de pesos | safetensors (encoder) + head.pt (PyTorch state dict, float32) + scoring_meta.json |

## Arquitectura y entrenamiento

MaterIA-Lite es un encoder DeBERTaV3-base con una cabeza de clasificación multilabel de 26 logits (una capa lineal de 768 entradas a 26 salidas). La puntuación final se obtiene aplicando sigmoid a cada logit dividido por una temperatura específica de categoría registrada en `scoring_meta.json`. El pooling es mean-pooling sobre los tokens no de padding, con truncación a 256 tokens.

El entrenamiento consta de cuatro etapas. La primera es adaptación de dominio mediante masked language modeling sobre el SEC Filing Corpus v1.0 (33.853.168 frases anonimizadas de formularios SEC 10-K, 10-Q y 8-K), durante tres épocas. Las etapas posteriores (no detalladas por completo en la información disponible) completan el ajuste hacia la tarea de puntuación SASB. El modelo se entrenó en float32 y se distribuye una copia en float16 que, según el autor, puntúa de forma equivalente. Incluye un identificador de pesos (SHA-256) para verificar la procedencia exacta de las puntuaciones.

## Capacidades

- Puntuación multilabel de frases de divulgación corporativa en 26 categorías SASB (Environment, Social Capital, Human Capital, Business Model & Innovation, Leadership & Governance).
- Extracción de features (feature-extraction) mediante el encoder DeBERTaV3.
- Clasificación de texto orientada a materialidad ESG y contabilidad.
- Salida de 26 puntuaciones independientes en [0, 1] por frase, con temperaturas por categoría.
- Ajuste de puntuaciones a una tasa base distinta mediante la fórmula `prior_adjustment` de `scoring_meta.json`.
- Integración con el programa de scoring `materia-lite` (entrada CSV/XLSX, salida con columnas de puntuación y unión por industria SICS).
- Ejecución en CPU de portátil; uso opcional de GPU con precisión mixta automática.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Auditoría de informes de sostenibilidad: procesar un 10-K o informe ESG frase a frase y obtener las 26 puntuaciones SASB para localizar qué categorías materiales cubre el documento y cuáles omite.
- Investigación académica en contabilidad: clasificar corpus de divulgación corporativa con un modelo reproducible (identificador de pesos y DOI) para estudios de materialidad y reporting.
- Screening de carteras ESG: puntuar automáticamente la divulgación de cientos de empresas y priorizar aquellas con cobertura alta en categorías como GHG, EHS o SCM.
- Cumplimiento normativo: detectar frases relacionadas con emisiones (GHG), seguridad de productos (PQ) o gobernanza (CB, LRE) para revisión por analistas.
- Análisis de materialidad por industria: combinar las puntuaciones con la matriz de materialidad SASB y el código SICS de la empresa mediante el programa de scoring.
- Procesamiento por lotes en portátil: ejecutar la clasificación sobre un CSV/XLSX sin GPU, útil para equipos con recursos limitados o para prototipado rápido.
- Extracción de features para modelos downstream: usar el encoder DeBERTaV3 adaptado al dominio financiero como base para otras tareas de NLP contable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que `scoring_meta.json` contiene figuras de evaluación y que la copia float16 puntúa de forma equivalente a la float32, pero no se proporcionan valores numéricos de benchmarks estándar (MMLU, etc.), que además no aplican a un modelo de clasificación especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el encoder en float32 ocupa aproximadamente 0,7 GB y el repositorio completo 0,4 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU de portátil. Cualquier GPU (RTX 3060 o superior, A100, H100) acelera el procesamiento por lotes.
- Cabe en GPU consumer: sí, en todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: programa `materia-lite` (GitHub), transformers con el snippet de la model card, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles. El autor indica que un procesador de portátil es suficiente y que en GPU se usa precisión mixta automática.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaterIA-Lite | 183,8 M | 256 tokens | 26 categorías SASB (multilabel) | MIT | Hugging Face + DOI |
| MaterIA-Large | no disponible | no disponible | 26 categorías SASB (multilabel) | no disponible | Zenodo (DOI 10.5281/zenodo.22005141) |
| microsoft/deberta-v3-base | ~184 M | 512 tokens | encoder generalista (MLM) | MIT | Hugging Face |

MaterIA-Lite se distingue de DeBERTaV3-base por la adaptación al dominio de formularios SEC y la cabeza SASB; frente a MaterIA-Large es la variante ligera para CPU. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado en castellano ni otros idiomas.
- Ventana de contexto limitada a 256 tokens: frases o fragmentos más largos se truncan.
- Riesgo de alucinación no aplica en sentido generativo, pero las puntuaciones son probabilísticas y pueden ser poco fiables en frases ambiguas o fuera del dominio de los formularios SEC.
- Sesgos potenciales derivados del corpus de entrenamiento (formularios SEC estadounidenses), lo que puede limitar su generalización a otros mercados o formatos.
- Las puntuaciones están calibradas a la tasa base de entrenamiento; para otra tasa base hay que aplicar `prior_adjustment` manualmente.
- Diferencias en el tercer decimal entre el snippet en CPU (float32) y la ejecución en GPU con precisión mixta.
- Licencia MIT permite uso comercial, pero debe respetarse el NOTICE de DeBERTaV3-base.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/chillylin/MaterIA-Lite
- DOI del modelo: https://doi.org/10.5281/zenodo.22005195
- DOI de MaterIA-Large: https://doi.org/10.5281/zenodo.22005141
- Paper (Ma y Schiehll, 2026, SSRN): https://doi.org/10.2139/ssrn.7714298
- Programa de scoring: https://github.com/chillylin/Materia
- Programa de entrenamiento: https://github.com/chillylin/Materia_training
- SEC Filing Corpus v1.0: https://doi.org/10.5281/zenodo.23817210
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
