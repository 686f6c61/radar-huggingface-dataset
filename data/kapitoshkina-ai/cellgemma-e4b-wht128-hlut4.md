# kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4

## Resumen

CellGemma-E4B-WHT128-HLUT4 es una variante cuantizada y calibrada del modelo google/cellgemma-e4b, un modelo de lenguaje especializado en biología de célula única (single-cell) y predicción de perturbaciones transcriptómicas. Lo publica el usuario kapitoshkina-ai bajo licencia Apache-2.0, manteniendo la compatibilidad con el modelo base de Google. El repositorio combina pesos en BF16 con un archivo cuantizado a 4 bits (WHT128-HLUT4) de 1.323 GiB, orientado a ejecución en hardware modesto como TPU v5e-1 de Colab.

El modelo hereda la arquitectura de la familia Gemma 4 (variante E4B, presumiblemente una mezcla de expertos con aproximadamente 4 mil millones de parámetros activos según la nomenclatura) y está afinado para tareas científicas: predicción de expresión génica bajo perturbaciones (knockouts, tratamientos farmacológicos), análisis de distribuciones de error tipo Kolmogorov y evaluación de fidelidad numérica en entornos de cómputo heterogéneos (AMD MI50, Blackhole P150A, TPU Trillium).

La relevancia actual radica en que documenta de forma exhaustiva el impacto de la cuantización en dominios científicos de alta precisión, demostrando que la cuantización a 4 bits degrada la correlación de Pearson en colas activas (r = 0.6568 frente a BF16) mientras que BF16 mantiene paridad entre arquitecturas (cos = 0.9999998). Es un caso de estudio sobre cuantización calibrada aplicada a modelos científicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B; detalles de atención no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | 8.192 tokens (mencionado en las pruebas de horizonte) |
| Tipos de cuantizacion | BF16 (lossless), WHT128-HLUT4 (4 bits calibrado, archivo de 1.323 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 11.7 GB), más archivo cuantizado WHT128-HLUT4 |
| Modelo base | google/cellgemma-e4b, google/gemma-4-E4B-it |
| Pipeline | text-generation |
| Tamano del repositorio | 11.7 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura de Gemma 4 en su variante E4B, heredada de google/cellgemma-e4b y google/gemma-4-E4B-it. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, ni si hubo fases de RLHF o DPO. La información disponible se centra en el proceso de cuantización y calibración más que en el entrenamiento original.

La innovación técnica principal documentada es el esquema de cuantización WHT128-HLUT4 (transformada de Walsh-Hadamard de 128 puntos combinada con tablas de búsqueda de 4 bits), calibrado específicamente para preservar la estructura de colas pesadas de los residuales de perturbación génica. El autor demuestra que los residuales activos presentan curtosis excesiva de 44.9 a 263.9 (frente a 0 gaussiano) y que solo entre 183 y 256 de los 18.238 a 19.720 genes (1.003% a 1.404%) portan señal no nula, lo que justifica el uso de BF16 para trabajo cuantitativo definitivo. También se documenta un motor C++17/C++20 para AMD MI50 y 2x Blackhole P150A, y un runtime para TPU Trillium v6e y v5e-1.

## Capacidades

- Generación de texto especializada en biología de célula única y transcriptómica.
- Predicción de perturbaciones génicas (knockouts como MYC_ko, TNF_ko, ERAP1_ko) y respuestas a fármacos (tahoe_panobinostat, tahoe_trametinib).
- Razonamiento científico multi-etapa con decodificador de expresión (ExpressionDecoder) en dos etapas.
- Ejecución en múltiples backends de hardware: AMD Instinct MI50 (gfx906), 2x Blackhole P150A (Tensix), TPU Trillium v6e y TPU v5e-1.
- Soporte de cuantización BF16 sin pérdida y WHT128-HLUT4 para exploración en recursos limitados.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Predicción de expresión génica bajo knockout: el modelo genera distribuciones de expresión condicionadas a la perturbación de un gen concreto, útil para priorizar experimentos de laboratorio antes de validación wet-lab.
- Screening exploratorio en Colab gratuito: el archivo WHT128-HLUT4 de 1.323 GiB permite ejecutar el modelo en TPU v5e-1 de Colab para cribados preliminares, reservando BF16 para confirmación.
- Análisis de respuesta a fármacos: con contexto de 8.192 tokens, permite modelar ensayos como tahoe_panobinostat y tahoe_trametinib y comparar rankings de vías biológicas.
- Auditoría de fidelidad numérica en infraestructura heterogénea: sirve como referencia para validar que kernels de atención en Blackhole P150A o MI50 no introducen deriva en contextos largos (más de 4.096 tokens).
- Investigación en cuantización de modelos científicos: el repositorio documenta el impacto medible de la cuantización 4-bit sobre métricas de correlación y Jaccard en colas activas, útil para diseñar esquemas de compresión en dominios de alta precisión.
- Reproducibilidad de biología computacional: los monográficos y recetas PDCA-14/PDCA-15 permiten replicar resultados entre arquitecturas con paridad verificada (cos = 0.9999998).
- Docencia e investigación metodológica: los informes en SVG vectorial y el monográfico en PDF sirven como material de estudio sobre evaluación de cuantización en modelos científicos.

## Benchmarks y rendimiento

| Backend | Modo / precisión | Huella de memoria | Prefill (tok/s) | Decode (tok/s, M=1) | Paridad verificada |
|---|---|---|---|---|---|
| 2x Blackhole P150A | BF16 lossless | 4.575 GiB/card GDDR6 + 14.22 MiB/card L1 | 2587.8 | 62.96 | step0_cos = 0.9999965; Greedy vs MI50 r = 0.6681; MC32 r = 0.9834 |
| 3x AMD Instinct MI50 (gfx906) | BF16 lossless | 9.997 GiB HBM2/GPU | 658.9 | 27.11 | min_layer_cos = 0.999979 vs FP32; Greedy vs TPU r = 0.6598; MC32 r = 0.9817 |
| Cloud TPU Trillium v6e-1 | BF16 lossless | 14.44 GiB pesos / 26.35 GiB pico | 23761.4 (M=512) / 48647 (largo) | 103.8 | no disponible en el extracto |

Métricas de cuantización comparadas (suite de 8.192 tokens, natural-EOS):

| Métrica | BF16 (referencia) | WHT128-HLUT4 (4 bits) |
|---|---|---|
| D_KL media | 0 (referencia) | 0.01308 nats |
| Pico D_KL por perturbación | 0 | 0.01885 (MYC_ko), 0.02261 (TNF_ko), 0.03142 (ERAP1_ko) |
| Pearson r (concordancia 20/20) | ~1.0 | 0.6568 (mín. 0.1725) |
| Jaccard cola activa top-4% (J_4) | 1.0 | 0.5133 |
| \|ΔCVaR_0.96\| medio | 0 | 0.1205 |

Rung 2 (7 bits SrcB, HiFi2): suite05 256-tok single-pass r = 0.9719, cos = 0.9999965. Rung 3 (BF16/HiFi4): cos = 0.9999998 (7 nueves).

## Requisitos de hardware

- VRAM estimada: 9.997 GiB por GPU en MI50 (BF16); 4.575 GiB por tarjeta en Blackhole P150A (BF16); 14.44 GiB de pesos y 26.35 GiB de pico en TPU v6e-1.
- GPU recomendadas: AMD Instinct MI50 (gfx906, HBM2), 2x Tenstorrent Blackhole P150A, Cloud TPU Trillium v6e-1, TPU v5e-1 (Colab gratuito, con cuantización WHT128-HLUT4).
- Cabe en GPU consumer: no disponible explícitamente; la variante 4-bit de 1.323 GiB sugiere que podría caber en GPUs con 8-16 GB, pero no se confirma compatibilidad con CUDA ni con llama.cpp.
- Opciones de despliegue: motor propio en C++17/C++20 para MI50 + P150A; runtime JAX/Pallas para TPU v6e y v5e-1; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 658.9 tok/s (MI50), 2587.8 tok/s (P150A), 23761.4 tok/s (TPU v6e-1, M=512); decode de 27.11 tok/s (MI50), 62.96 tok/s (P150A), 103.8 tok/s (TPU v6e-1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CellGemma-E4B-WHT128-HLUT4 | no disponible (E4B) | 8.192 | Apache-2.0 | Hugging Face | Variante cuantizada calibrada |
| google/cellgemma-e4b | no disponible (E4B) | no disponible | Apache-2.0 | Hugging Face | Modelo base original |
| google/gemma-4-E4B-it | no disponible (E4B) | no disponible | Gemma license | Hugging Face | Modelo generalista base |

No se dispone de datos de benchmarks comparativos con otros modelos de predicción de perturbaciones (como scGPT, Geneformer o scFoundation) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización WHT128-HLUT4 degrada la concordancia en colas activas: Pearson r = 0.6568 y J_4 = 0.5133, insuficiente para trabajo cuantitativo definitivo según el propio autor; debe reservarse para cribado exploratorio.
- Solo el 1.003%-1.404% de los genes portan señal no nula; el modelo concentra su capacidad predictiva en una cola extrema, lo que implica alta sensibilidad a perturbaciones mínimas en los logits de etapa 1.
- La curtosis excesiva (44.9-263.9) indica distribuciones muy alejadas de la gaussiana, lo que puede provocar inestabilidad numérica en kernels de atención con contextos superiores a 4.096 tokens si no se aplican las correcciones documentadas (PDCA-15).
- No se documentan sesgos demográficos, lingüísticos ni culturales; el modelo es de dominio científico y los idiomas soportados no están especificados.
- Riesgo de alucinación en la generación de expresiones génicas no presentes en los datos de entrenamiento; la validación experimental wet-lab es imprescindible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/cellgemma-e4b puede tener términos adicionales; conviene revisar la licencia del modelo base.
- El despliegue requiere hardware específico (MI50, Blackhole P150A, TPU) o adaptación manual; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama.
- El repositorio incluye correcciones de kernels (cb_m_cur -> cb_tmp) que, si no se aplican, provocan deriva en contextos largos; usar versiones sin parchear puede invalidar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4
- Modelo base google/cellgemma-e4b: https://huggingface.co/google/cellgemma-e4b
- Modelo base google/gemma-4-E4B-it: no disponible enlace directo en la información proporcionada
- Motor C++17/C++20 para AMD MI50 + 2x Blackhole P150A: https://github.com/bespokeontology/cellgemma-e4b-mi50-p150a
- Runtime para Cloud TPU Trillium v6e y Colab v5e-1: https://github.com/bespokeontology/cellgemma-e4b-tpu
- Monográfico PDF (estudio Kolmogorov BF16 vs HLUT4): ./docs/cellgemma_e4b_kolmogorov_bf16_vs_hlut4_study.pdf (ruta relativa dentro del repositorio)
- Monográfico Markdown completo: ./docs/kolmogorov_distributional_study.md (ruta relativa dentro del repositorio)
