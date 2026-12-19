# ArGoN1/sc-save

## Resumen

SAVE (Single-cell Attention VAE, ICLR 2026) es un modelo generativo para datos de scRNA-seq desarrollado por Jiahao Li y el laboratorio fdu-wangfeilab, empaquetado como la librería `sc-save` (v0.2.0) en PyPI. Aborda la generación condicional de perfiles de expresión génica de células individuales, la corrección de efectos de lote y la predicción de perturbaciones, tareas donde los transformers estándar sobre ~20.000 genes desordenados sufren un cuello de botella de atención O(G²).

La innovación principal es la partición de genes en bloques coherentes con rutas biológicas mediante clustering por transporte óptimo sobre embeddings semánticos de GenePT (1.536 dimensiones derivados de resúmenes funcionales de NCBI Gene), lo que reduce la complejidad de atención a O(L²) y reporta una aceleración de entrenamiento de 191× en una RTX 3090. Sobre esos bloques se entrena un VAE con atención por bloques de genes y un denoiser DiT de flow matching con transporte óptimo condicional, muestreado en 20 pasos ODE.

El repositorio de Hugging Face (2,6 GB) aloja cinco bundles preentrenados verificados para generación de múltiples condiciones, corrección de efectos de lote y transferencia de perturbaciones. Es relevante ahora por su enfoque unificado para ocho benchmarks de biología computacional y su empaquetado listo para usar con `SAVE.load()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE con Gene-Block Attention + DiT (Diffusion Transformer) con flow matching por transporte óptimo condicional |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre perfiles de genes, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch (`vae.pt`, `fm.pt`) dentro de bundles con `config.json`, `vocab.json`, `metadata.json`, `scaler.npz` |

## Arquitectura y entrenamiento

SAVE combina dos etapas. En la primera, un VAE con atención por bloques de genes comprime perfiles de expresión estructurados en bloques en latentes con estructura de rutas z ∈ R^(N×L×d). Los genes se agrupan mediante clustering iterativo por transporte óptimo sobre embeddings GenePT de 1.536 dimensiones, generando L bloques equilibrados y coherentes con rutas biológicas (K = 3200 por defecto para genoma completo; K = 400 para tareas con 2.000 genes de alta variabilidad). Esta partición reduce la complejidad de autoatención de O(G²) a O(L²), con una aceleración de entrenamiento reportada de 191× en una RTX 3090 (de 2.391,2 min a 12,5 min).

En la segunda etapa, un denoiser DiT condicional con flow matching por transporte óptimo (AdaLN, enmascaramiento independiente de condiciones con p = 0,6 y Classifier-Free Guidance multi-condición) se muestrea en 20 pasos ODE. El marco cubre generación de células con 1 a 5 condiciones (incluidas combinaciones de covariables no vistas), corrección de efectos de lote zero-shot evaluada con scIB y predicción contrafactual de perturbaciones leave-one-out. Los bundles preentrenados cubren Human Heart Atlas (20k), Human PBMC multi-plataforma, Human Lung Atlas, Salcher Lung Cancer Atlas y Kang PBMC IFN-β.

## Capacidades

- Generación condicional de perfiles de expresión génica de células individuales con 1 a 5 covariables (batch, cell_type, assay, development_stage, disease, uicc_stage, condition).
- Generación de combinaciones de covariables no vistas durante el entrenamiento.
- Corrección de efectos de lote zero-shot evaluada con métricas scIB.
- Predicción contrafactual de perturbaciones leave-one-out (transferencia de condición).
- Inspección de pesos de atención modulados por condición mediante `generate_with_attention`.
- Muestreo eficiente con 20 pasos ODE y Classifier-Free Guidance configurable (`guidance_weight`).
- Integración con el ecosistema Python de biología computacional: `anndata`, `scanpy`, `huggingface_hub`.
- No soporta tool calling, agentes, visión, audio ni razonamiento textual: es un modelo especializado en datos de expresión génica.

## Casos de uso

- Generación de células sintéticas para aumento de datos: `model.generate({"batch": "D1", "cell_type": "Atrial_Cardiomyocyte"}, n_cells=500, steps=20)` produce perfiles de expresión plausibles para entrenar clasificadores o modelos downstream cuando hay escasez de muestras por tipo celular.
- Corrección de efectos de lote en integración de atlas: el modelo aplica corrección zero-shot evaluada con scIB, útil para armonizar datasets de PBMC procedentes de múltiples plataformas antes de análisis de clustering o anotación.
- Predicción de respuesta a perturbaciones: el bundle `pbmc_ifn` (Kang PBMC IFN-β) permite predecir el estado transcripcional tras estimulación con IFN-β mediante transferencia de condición, sustituyendo experimentos piloto costosos.
- Análisis contrafactual en oncología: el bundle `lung_cancer` con cinco covariables (assay, development_stage, disease, uicc_stage, cell_type) permite simular cómo cambiaría el perfil de expresión al variar estadio UICC o tipo celular.
- Exploración de rutas biológicas: los bloques de genes coherentes con rutas y los pesos de atención inspeccionables (`generate_with_attention`) permiten identificar qué bloques génicos modulan una condición concreta, apoyando interpretación biológica.
- Generación de atlas de referencia a escala de genoma completo: los bundles con K = 3200 (heart, pbmc, lung_atlas) generan perfiles sobre el genoma completo, adecuados para construir referencias sintéticas en estudios de transcriptómica de tejidos humanos.
- Reproducción de investigación: los notebooks de Colab incluidos permiten reproducir los resultados del paper ICLR 2026 y servir de base para experimentos propios con `sc-save`.

## Benchmarks y rendimiento

La model card declara las métricas evaluadas (Wasserstein distance, MMD, Pearson r, R², scIB) y referencia ocho benchmarks en el paper, pero no se han publicado resultados numéricos de benchmarks en la información disponible.

Sí se reporta un dato de eficiencia concreto: aceleración de entrenamiento de 191× en una RTX 3090 (2.391,2 min → 12,5 min) gracias a la reducción de O(G²) a O(L²) en la atención.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los bundles de generación pesan entre 562 y 629 MB (VAE + DiT), y el bundle de transferencia `pbmc_ifn` 145,1 MB, lo que sugiere que caben en GPUs consumer de gama media, aunque no se confirma el pico de VRAM.
- GPU recomendadas: el entrenamiento se validó en 1× RTX 3090; `device="auto"` en `SAVE.load()` selecciona el dispositivo disponible.
- Cabe en GPU consumer: sí, según el tamaño de los pesos y la validación en RTX 3090.
- Opciones de despliegue: librería `sc-save` (v0.2.0) con `SAVE.load()`, descarga vía `huggingface_hub.snapshot_download`, demo interactivo en Hugging Face Spaces y notebooks de Colab.
- Latencia y throughput estimados: no disponibles; el muestreo se realiza en 20 pasos ODE.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. SAVE se posiciona frente a transformers estándar para scRNA-seq (~20.000 genes) que sufren atención O(G²) y frente a enfoques de flow matching sin estructura de bloques génicos, pero no hay cifras comparativas publicadas en la model card.

## Limitaciones y advertencias

- No se han publicado resultados numéricos de benchmarks en la información disponible; las afirmaciones de rendimiento (8 benchmarks, 191× de aceleración) provienen del paper y la model card, no de una tabla verificable aquí.
- El modelo está especializado en datos de scRNA-seq; no es un modelo de lenguaje y no debe usarse para tareas de texto, código o razonamiento general.
- Idioma declarado: inglés (etiquetas y documentación); no aplica a la salida del modelo, que son perfiles de expresión.
- Riesgo de alucinación biológica: como modelo generativo, puede producir perfiles de expresión plausibles pero biológicamente incorrectos; toda predicción de perturbación o generación sintética requiere validación experimental.
- Los bundles preentrenados están ligados a datasets concretos (heart, pbmc, lung_atlas, lung_cancer, pbmc_ifn); su uso fuera de esos dominios o vocabularios de condiciones no está garantizado.
- Licencia MIT: permisiva para uso comercial, sin restricciones conocidas más allá de la atribución.
- Dependencia de la partición en bloques génicos (K = 3200 o K = 400): el rendimiento puede degradarse si se aplica a vocabularios de genes distintos de los usados en el entrenamiento.
- Repositorio con 20 descargas y 0 likes: ecosistema de usuarios todavía muy reducido, con menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/ArGoN1/sc-save
- Project Page: https://save.argonx.dev
- GitHub: https://github.com/fdu-wangfeilab/sc-save
- PyPI: https://pypi.org/project/sc-save/
- Paper (OpenReview): https://openreview.net/forum?id=l7QEoK4uDP
- arXiv: https://arxiv.org/abs/2604.16776
- Hugging Face Paper: https://huggingface.co/papers/2604.16776
- Demo Space: https://huggingface.co/spaces/ArGoN1/sc-save-demo
- Colección HF: https://huggingface.co/collections/ArGoN1/save-iclr-2026-multi-condition-single-cell-flow-matching-6b1ccf5a35749c569b38576b
- Colab (reproducción ICLR 2026): https://colab.research.google.com/github/fdu-wangfeilab/sc-save/blob/main/notebooks/SAVE_ICLR2026_Reproduce_Colab.ipynb
- Colab (tutorial rápido): https://colab.research.google.com/github/fdu-wangfeilab/sc-save/blob/main/notebooks/SAVE_Quickstart_Tutorial.ipynb
- Autor: https://argonx.dev · https://github.com/l1jiahao
