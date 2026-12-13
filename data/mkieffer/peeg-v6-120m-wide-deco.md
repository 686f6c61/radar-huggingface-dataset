# mkieffer/pEEG-v6-120M-Wide-DeCo

## Resumen

pEEG-v6-120M-Wide-DeCo es un modelo fundacional de electroencefalografía (EEG) de scalp desarrollado por Max Kieffer y colaboradores (thepiglab), publicado en el repositorio `mkieffer` de Hugging Face. No es un modelo de lenguaje: es un encoder de series temporales diseñado para extraer representaciones (embeddings) de señales EEG a 200 Hz, con el objetivo de servir como base para tareas clínicas y de neurociencia mediante probing lineal o fine-tuning. Resuelve el problema de tener que entrenar un modelo específico para cada tarea EEG (sueño, epilepsia, BCI, carga cognitiva), ofreciendo una representación genérica preentrenada de forma auto-supervisada.

La arquitectura es `PEEGFlow` de anchura 768 (`d_model=768`, `depth=12`, `n_heads=12`, `patch_samples=100`) con un decoder asimétrico `DeCo 0.5x` y una pérdida unitaria `L_FreqFM` basada en flow matching. El checkpoint total tiene 125,08M de parámetros (124,79M en el encoder de inferencia). Acepta montajes EEG arbitrarios de 2 a 128+ canales mediante embeddings posicionales `ElectrodePE6D`, lo que permite usarlo zero-shot con configuraciones 10-20, 10-10 o bipolar.

Es relevante ahora porque reporta un 55,41% de media macro en 14 tareas con probes lineales congelados sobre splits `VAL` estrictos, superando en 2,35 pp a su ancla `v2_big` con 9 victorias de 14 tareas. Destacan mejoras notables en SSVEP (+17,22 pp), ERP-BCI (+12,84 pp) y FACED (+3,83 pp). El modelo se distribuye bajo licencia de uso responsable propia, no es un dispositivo médico y los splits `TEST` permanecen sellados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow Wide-768 (transformer, `d_model=768`, `depth=12`, `n_heads=12`, `patch_samples=100`) + decoder asimétrico DeCo 0.5x + pérdida L_FreqFM (flow matching) |
| Parametros totales | 125,08M (checkpoint); 124,79M en encoder de inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada en ventanas de tiempo arbitrarias, ejemplo de 10 s a 200 Hz = 2000 muestras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | peeg-responsible-use (uso responsable, ver LICENSE) |
| Formato de pesos | PyTorch (`ckpt.pt`, 477,2 MB), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `PEEGFlow` y escala el encoder a anchura `d=768` con 12 capas y 12 cabezas de atención. Procesa la señal EEG en parches de 100 muestras (0,5 s a 200 Hz) y emplea un decoder asimétrico `DeCo 0.5x` que reduce el coste del decoder a la mitad manteniendo la calidad de representación. La pérdida de preentrenamiento es `L_FreqFM`, una variante de flow matching en el dominio de la frecuencia, lo que constituye la innovación técnica principal frente a enfoques de reconstrucción en el dominio temporal. Se aplicó también destilación REPA desde un profesor congelado `v5a12`.

El preentrenamiento se realizó en la ola `pEEG v6.2` (`w3_120m_wide768_deco`) sobre el corpus `Commercial-78`, con 20.787 horas de EEG y un holdout de 14.086 sujetos con protocolo de cero fugas (subject-disjoint). El corpus excluye registros `-NC` y `-SA`. La entrada se normaliza con banda de paso 0,3–75 Hz, notch de red, escala `uV/100` y recorte a `[-20, 20]`. No se especifica el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Extracción de embeddings de EEG de scalp en dos formatos: `pooled` (vector de 768 dimensiones por ventana) y `per_channel` (768 dimensiones por electrodo).
- Soporte zero-shot de montajes arbitrarios de 2 a 128+ canales mediante `ElectrodePE6D`, incluyendo 10-20, 10-10 y bipolares.
- Representaciones útiles para clasificación de sueño (HMC, Sleep-EDF) con precisión balanceada superior al 75%.
- Detección de crisis epilépticas (Siena, AUROC 94,80%).
- Interfaces cerebro-computador: imaginación motora (BCIC-IV-2a, PhysioNet-MI), P300 (ERP-BCI, AUROC 72,38%) y SSVEP (52,78%).
- Estimación de carga cognitiva (EEGMAT, AUROC 88,17%) y afecto (FACED, 29,71%).
- Inferencia en `bfloat16` sobre GPU CUDA o en CPU.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un encoder de señales, no un modelo generativo de lenguaje.

## Casos de uso

- Monitorización automática de sueño: el modelo alcanza 76,37% de precisión balanceada en HMC y 75,50% en Sleep-EDF con probes lineales congelados, lo que permite estadiaje de fases del sueño con un clasificador ligero encima de los embeddings `pooled`.
- Detección de crisis epilépticas en UCI: con AUROC de 94,80% en Siena, se puede usar como extractor de características en un pipeline de alerta temprana, con un clasificador supervisado entrenado sobre `per_channel`.
- Interfaces cerebro-computador para pacientes con ELA o tetraplejia: los embeddings `per_channel` sirven de base para decodificar imaginación motora (BCIC-IV-2a, 42,42%) y SSVEP (52,78%, +17,22 pp frente al ancla), reduciendo el coste de entrenamiento por usuario.
- Sistemas P300 para escritura asistida: el AUROC de 72,38% en ERP-BCI permite construir speller basados en potenciales evocados con menos datos de calibración.
- Investigación en neurociencia cognitiva: extracción de representaciones para estudiar carga mental (EEGMAT, AUROC 88,17%) o respuesta afectiva (FACED) en estudios con muchos sujetos, aprovechando el holdout de 14.086 sujetos del preentrenamiento.
- Preentrenamiento y fine-tuning para nuevas tareas EEG: al aceptar montajes arbitrarios y ventanas de tiempo variables, sirve como inicialización para datasets propios con pocos sujetos, evitando entrenar desde cero.
- Feature extraction en pipelines de investigación clínica: el formato `pooled` de 768 dimensiones se integra directamente en modelos downstream (regresión logística, gradient boosting) sin reentrenar el encoder.

## Benchmarks y rendimiento

Resultados sobre splits `VAL` estrictos con probes lineales congelados (TorchProbe L2, 3 cabezas: `encoder_pooled`, `encoder_per_channel`, `encoder_pooled_time`). Los splits `TEST` permanecen sellados.

| Benchmark | Metrica | pEEG-v6-120M | v2_big (ancla) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 54,25 | 56,78 | -2,54 pp |
| TUEV (eventos) | BAcc (%) | 54,90 | 54,62 | +0,28 pp |
| Siena (crisis) | AUROC (%) | 94,80 | 97,86 | -3,07 pp |
| HMC (sueño) | BAcc (%) | 76,37 | 75,14 | +1,23 pp |
| Sleep-EDF | BAcc (%) | 75,50 | 74,13 | +1,37 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 42,42 | 38,28 | +4,14 pp |
| BCIC-2a NA (4-40Hz) | BAcc (%) | 29,36 | 28,40 | +0,96 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 47,75 | 45,62 | +2,13 pp |
| PhysMI NA (4-40Hz) | BAcc (%) | 31,45 | 34,10 | -2,65 pp |
| FACED (afecto) | BAcc (%) | 29,71 | 25,88 | +3,83 pp |
| ERP-BCI (P300) | AUROC (%) | 72,38 | 59,54 | +12,84 pp |
| EEGMAT (carga) | AUROC (%) | 88,17 | 90,34 | -2,17 pp |
| SSVEP-Nakanishi | BAcc (%) | 52,78 | 35,56 | +17,22 pp |
| Inner Speech | BAcc (%) | 25,88 | 26,54 | -0,66 pp |
| Media 14 tareas | Macro mean | 55,41 | 53,06 | +2,35 pp (9/14) |

No se han publicado resultados de benchmarks frente a modelos externos (por ejemplo, LaBraM, BIOT o EEGPT) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en `bfloat16` para el encoder de 124,79M de parámetros; el checkpoint completo ocupa 477,2 MB en disco.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o superiores son suficientes y de sobra.
- Cabe holgadamente en GPU de consumo: incluso iGPU o CPU son viables para lotes pequeños.
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder` del repositorio `thepiglab/pEEG`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles. El decoder `DeCo 0.5x` está diseñado para acelerar la inferencia, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos fundacionales de EEG (LaBraM, BIOT, EEGPT, Brant-X) en la información proporcionada, ya que los benchmarks solo comparan contra el ancla interna `v2_big` del propio proyecto.

| Modelo | Parametros | Contexto | Media 14 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v6-120M-Wide-DeCo | 125,08M | ventanas arbitrarias | 55,41% (VAL) | peeg-responsible-use | Hugging Face |
| pEEG v2_big (ancla interna) | no disponible | no disponible | 53,06% (VAL) | no disponible | no disponible |
| LaBraM | no disponible | no disponible | no disponible | no disponible | no disponible |
| BIOT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: la model card lo declara explícitamente como modelo de investigación e ingeniería, no apto para diagnóstico clínico sin validación regulatoria.
- Licencia `peeg-responsible-use` con términos propios; es necesario revisar `LICENSE` antes de cualquier uso comercial. La destilación REPA desde el profesor `v5a12` requiere revisar la procedencia upstream antes de un despliegue comercial.
- Los benchmarks se reportan solo sobre splits `VAL`; los `TEST` están sellados, por lo que no hay validación independiente pública.
- Rendimiento moderado o bajo en varias tareas: Inner Speech (25,88%), FACED (29,71%), BCIC-2a NA (29,36%) y PhysMI NA (31,45%) están cerca o por debajo del azar en clasificación balanceada, lo que limita su uso directo en esas aplicaciones.
- Regresiones frente al ancla en HMS-6 (-2,54 pp), Siena (-3,07 pp), EEGMAT (-2,17 pp) y PhysMI NA (-2,65 pp): no es uniformemente mejor que `v2_big`.
- Riesgo de sobreajuste a la distribución del corpus `Commercial-78` (20.787 h); el comportamiento en montajes, poblaciones o equipos fuera de esa distribución no está documentado.
- No redistribuye grabaciones clínicas crudas ni restringidas, pero el usuario debe garantizar el cumplimiento normativo (RGPD, HIPAA) al procesar datos de pacientes.
- No soporta generación de texto ni tareas de lenguaje: cualquier expectativa de uso como LLM es incorrecta.
- No se documentan sesgos demográficos ni análisis de subgrupos; el holdout de 14.086 sujetos no se describe por edad, sexo o patología.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v6-120M-Wide-DeCo
- Repositorio de código: https://github.com/thepiglab/pEEG
- Paper citado (BibTeX en model card): Kieffer, Negoita, Kempa, "pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG", 2026 (URL truncada en la información disponible)
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
