# mkieffer/pEEG-v4-10M-MoE

## Resumen

pEEG-v4-10M-MoE es un modelo fundacional para electroencefalografía (EEG) de cuero cabelludo desarrollado por Max Kieffer y colaboradores bajo el paraguas del proyecto pEEG (thepiglab). Se trata de un encoder de extracción de características auto-supervisado que transforma señales EEG multicanal en representaciones vectoriales (embeddings) reutilizables para tareas downstream como clasificación de estados de sueño, detección de crisis epilépticas, interfaces cerebro-computador o estimación de carga cognitiva. No es un modelo generativo de texto: su dominio es la serie temporal biomédica.

La versión v4 introduce una arquitectura híbrida poco habitual en este dominio: un backbone Bidirectional Gated DeltaNet (BiGDN) con atención lineal, complementado con Block AttnRes y una capa Sparse MoE (SparseSwiGLUMoE) con 8 expertos y 2 activos. El checkpoint completo pesa 9,87 millones de parámetros (etiquetado como "10M* MoE" por el autor) y opera sobre ventanas de 200 Hz con montajes arbitrarios de 2 a 128+ canales mediante embeddings posicionales de electrodo (ElectrodePE6D). Su relevancia radica en que iguala o supera a modelos casi 5 veces mayores en la media de 14 tareas de validación estricta (55,82 % frente a 53,06 %), con mejoras notables en SSVEP y ERP.

El modelo se distribuye únicamente para investigación académica y evaluación no comercial, bajo una licencia de uso responsable propia. No redistribuye datos clínicos crudos y mantiene los splits de test sellados bajo un protocolo de cero filtración entre sujetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow v4: BiGDN (Bidirectional Gated DeltaNet) + Block AttnRes + SparseSwiGLUMoE (1S+2/8R) |
| Parametros totales | 9,87 M (checkpoint completo) |
| Parametros activos | 2 de 8 expertos en la capa MoE (el autor no detalla el recuento exacto de parámetros activos) |
| Longitud de contexto | No disponible (ventanas de ejemplo de 10 s a 200 Hz = 2000 muestras; el autor no especifica límite máximo) |
| Tipos de cuantizacion | No disponible (checkpoint en PyTorch, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | No aplica (modelo sobre señales EEG, no texto); idiomas del repositorio no disponibles |
| Licencia | peeg-responsible-use-research (uso responsable, solo investigación académica y evaluación no comercial) |
| Formato de pesos | PyTorch (`ckpt.pt`, 37,8 MB) + `config.json` |
| Dimensiones del backbone | `d_model=192`, `depth=6`, `n_heads=6`, `patch_samples=100` |
| Entrada | EEG a 200 Hz, filtro paso banda 0,3–75 Hz + notch de red, normalización `uV/100`, recorte `[-20, 20]` |
| Canales | Montajes 10-20 / 10-10 / bipolares arbitrarios, 2–128+ canales vía `ElectrodePE6D` |
| Rendimiento | 3,86 ms por ventana de 19 canales × 10 s; 1,23× throughput GPU frente a v2_big |
| Pipeline | `feature-extraction` |

## Arquitectura y entrenamiento

El backbone combina tres piezas. En primer lugar, un Bidirectional Gated DeltaNet (BiGDN), una variante de atención lineal con compuertas que permite escalado en tiempo lineal respecto a la longitud de secuencia, lo que resulta crítico para señales EEG de alta frecuencia y ventanas largas. En segundo lugar, Block AttnRes (atención residual por bloques), que estabiliza el flujo de gradiente en profundidades moderadas. Por último, una capa Sparse MoE con 8 expertos y 2 activos por token (SparseSwiGLUMoE), que incrementa la capacidad efectiva sin disparar el coste computacional de inferencia. El modelo produce dos salidas: un embedding pooled de 192 dimensiones y un embedding por canal de forma `[B, C, 192]`.

El entrenamiento es auto-supervisado (self-supervised) con un objetivo de flow matching, según indican las etiquetas de la model card. El corpus de preentrenamiento es "Commercial-27" en su versión pre-cuarentena, con un 0,42 % de almacenamiento upstream marcado como no comercial, y se apoya en un holdout unificado de 5.791 sujetos con protocolo de cero filtración entre sujetos. La versión v4f3 se obtuvo mediante destilación multi-profesor. No se especifican en la información disponible el número total de tokens ni la composición detallada del dataset más allá de la mención al corpus Commercial-27.

## Capacidades

- Extracción de características EEG: genera embeddings pooled y por canal listos para probes lineales o fine-tuning.
- Clasificación downstream zero-shot mediante probes congelados (regresión logística L2) sobre 14 tareas: sueño, crisis, interfaces cerebro-computador, carga cognitiva, afecto, P300, SSVEP, habla interna.
- Soporte de montajes heterogéneos: cualquier configuración 10-20, 10-10 o bipolar con 2–128+ canales, sin reentrenamiento.
- Robustez temporal: ventanas de 10 s a 200 Hz con filtrado y normalización estandarizados.
- Rendimiento destacado en SSVEP (66,7 %) y ERP/P300 (76,3 % AUROC), tareas de paradigma evocado.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales: es un encoder de series temporales, no un LLM.
- No se documentan capacidades multilingües (no aplica al dominio).

## Casos de uso

- Monitorización de sueño automatizada: el modelo obtiene 74,97 % de balanced accuracy en HMC y 72,34 % en Sleep-EDF con probes lineales, por lo que puede integrarse como extractor de características en pipelines de estadificación del sueño a partir de EEG de cuero cabelludo.
- Detección de crisis epilépticas: con 96,26 % de AUROC en Siena, sirve como etapa de representación previa a un clasificador clínico de apoyo, siempre bajo supervisión médica y sin uso diagnóstico autónomo.
- Interfaces cerebro-computador basadas en SSVEP: el 66,67 % de balanced accuracy en SSVEP-Nakanishi (frente al 35,56 % del ancla v2_big) lo hace adecuado para prototipos de selección de comandos por mirada/atención.
- Paradigmas P300/ERP: con 76,32 % de AUROC en ERP-BCI, puede alimentar sistemas de deletreo o detección de eventos evocados en entornos de investigación.
- Investigación en carga cognitiva: 88,66 % de AUROC en EEGMAT permite usarlo como extractor en estudios de neuroergonomía y evaluación de esfuerzo mental.
- Análisis de habla interna (inner speech): 28,29 % de balanced accuracy, útil como línea base en investigación exploratoria de decodificación del habla silenciosa.
- Preentrenamiento y transferencia: al ser un encoder de 10 M con embeddings de 192 dimensiones, es viable como inicialización para fine-tuning en datasets propios de EEG con recursos limitados.
- Evaluación de afecto: 24,78 % en FACED, adecuado únicamente como componente de investigación en reconocimiento emocional, no para producción.

## Benchmarks y rendimiento

Resultados strict-VAL con probes lineales congelados (splits TEST sellados). Deltas frente al ancla `pEEG v2_big` (53,06 % de media).

| Benchmark | Metrica | pEEG-v4-10M-MoE | v2_big | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 48,01 | 56,78 | -8,78 pp |
| TUEV (eventos) | BAcc (%) | 58,23 | 54,62 | +3,61 pp |
| Siena (crisis) | AUROC (%) | 96,26 | 97,86 | -1,61 pp |
| HMC (sueño) | BAcc (%) | 74,97 | 75,14 | -0,18 pp |
| Sleep-EDF | BAcc (%) | 72,34 | 74,13 | -1,79 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 38,54 | 38,28 | +0,27 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 31,47 | 28,40 | +3,07 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 45,84 | 45,62 | +0,22 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 31,09 | 34,10 | -3,01 pp |
| FACED (afecto) | BAcc (%) | 24,78 | 25,88 | -1,10 pp |
| ERP-BCI (P300) | AUROC (%) | 76,32 | 59,54 | +16,78 pp |
| EEGMAT (carga) | AUROC (%) | 88,66 | 90,34 | -1,68 pp |
| SSVEP-Nakanishi | BAcc (%) | 66,67 | 35,56 | +31,11 pp |
| Inner Speech | BAcc (%) | 28,29 | 26,54 | +1,75 pp |
| Media 14 tareas | Macro mean | 55,82 % | 53,06 % | +2,76 pp (7/14 victorias) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,87 M de parámetros ≈ 40 MB de pesos); el checkpoint ocupa 37,8 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y bfloat16 (RTX 3060 en adelante, A100, H100). El autor reporta 3,86 ms por ventana de 19 canales × 10 s en GPU, con 1,23× throughput frente a v2_big.
- Cabe en GPU consumer: sí, en todas las RTX modernas e incluso en iGPU con suficiente memoria; también es viable en CPU para evaluación.
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder` del repositorio thepiglab/pEEG. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput: 3,86 ms por ventana de 10 s a 19 canales en GPU; el throughput escala de forma aproximadamente lineal con la longitud de secuencia gracias al backbone BiGDN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Media 14 tareas (VAL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v4-10M-MoE | 9,87 M (MoE 2/8) | EEG 200 Hz, 2–128+ canales, ventanas de 10 s | 55,82 % | Responsible-use (solo investigación) | Hugging Face + GitHub |
| pEEG v2_big (ancla del autor) | 51,1 M | EEG, montajes estándar | 53,06 % | No especificada en la información | Referenciado en la model card |
| Otros modelos fundacionales EEG (p. ej. LaBraM, EEGPT, BIOT) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar de forma directa con el ancla interna v2_big. No se aportan resultados de modelos EEG externos, por lo que la comparativa con LaBraM, EEGPT, BIOT u otros queda como no disponible.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara explícitamente como modelo de investigación e ingeniería, no apto para diagnóstico ni uso clínico.
- Licencia restrictiva: `peeg-responsible-use-research` limita el uso a investigación académica y evaluación no comercial; cualquier uso comercial requiere autorización expresa.
- Corpus de preentrenamiento con un 0,42 % de almacenamiento upstream marcado como no comercial (Commercial-27 pre-cuarentena), lo que condiciona la redistribución y el uso.
- Sesgos potenciales por composición del corpus y por los protocolos de adquisición (200 Hz, filtrado 0,3–75 Hz); el rendimiento puede degradarse con equipos o muestreos distintos.
- Riesgo de sobreajuste a los 14 benchmarks reportados: las cifras son strict-VAL con probes lineales, no resultados de test ciego; los splits TEST permanecen sellados y no se han publicado.
- Rendimiento desigual: cae 8,78 pp en HMS-6 y 3,01 pp en PhysMI NA frente a v2_big, y FACED (24,78 %) e Inner Speech (28,29 %) están cerca del azar, por lo que no son fiables para producción.
- Sin soporte documentado de cuantización ni de formatos GGUF/ONNX; el despliegue requiere el stack PyTorch del repositorio.
- No disponible información sobre longitud máxima de contexto, por lo que ventanas muy largas pueden no estar soportadas o degradar la calidad.
- No aplica a texto, visión ni audio; cualquier uso fuera de EEG carece de validación.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-v4-10M-MoE
- Repositorio de código: https://github.com/thepiglab/pEEG
- Cita (BibTeX en model card): Kieffer, Negoita, Kempa (2026), "pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG"
- Archivos del repo: `ckpt.pt`, `config.json`, `bench_val_only.json`, `LICENSE`
