# mkieffer/pEEG-v6-99M-2Hz

## Resumen

pEEG-v6-99M-2Hz es un codificador fundacional (*foundation encoder*) para EEG de cuero cabelludo, desarrollado por Max Kieffer (repositorio `thepiglab/pEEG`). Forma parte de la familia pEEG v6, en su variante "Large 2Hz", y se distribuye como modelo de extracción de características (pipeline `feature-extraction`) bajo una licencia de uso responsable restringida a investigación académica. No es un modelo generativo de texto ni un LLM: es un codificador auto-supervisado de series temporales fisiológicas que transforma ventanas de EEG en representaciones vectoriales de 768 dimensiones.

La arquitectura se denomina EEGV2 Fast-JEPA 2 Hz: un transformer de 12 capas y 768 dimensiones de modelo (12 cabezas, `patch_samples=100`) entrenado con un objetivo JEPA (Joint-Embedding Predictive Architecture) con profesor EMA y regularización SIGReg. El checkpoint total es de 99,29 M de parámetros (86,5 M en el encoder de inferencia), procesa EEG muestreado a 200 Hz y opera internamente a una tasa efectiva de 2 Hz, lo que le permite alcanzar 1,32 ms por ventana de 19 canales × 10 s (5,73× el throughput de la variante `v2_big`).

Su relevancia actual reside en que ofrece un rendimiento medio de 55,74 % en un conjunto estricto de 14 tareas clínicas y generalistas de EEG (evaluadas con sondas lineales congeladas sobre particiones `VAL` aisladas por sujeto), superando en +2,69 pp al ancla `v2_big` con 10 de 14 victorias por tarea. Es, por tanto, una pieza pensada para investigación en neurociencia computacional y para servir de base a clasificadores downstream, no para uso clínico directo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EEGV2 Fast-JEPA 2 Hz (transformer, d_model=768, depth=12, n_heads=12, patch_samples=100; EMA-JEPA + SIGReg) |
| Parámetros totales | 99,29 M (checkpoint completo); 86,5 M en el encoder de inferencia |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de 10 s a 200 Hz, es decir, 2000 muestras por canal; sin contexto autorregresivo definido) |
| Tipos de cuantización | no disponible (checkpoint en PyTorch; no se documentan variantes GGUF, INT8 ni FP8) |
| Idiomas soportados | no disponible (no es un modelo lingüístico; entrada multimodal de señales EEG) |
| Licencia | `peeg-responsible-use-academic` (uso exclusivamente académico y no comercial) |
| Formato de pesos | PyTorch (`ckpt.pt`, 378,8 MB), compatible con `eegfm.eval.run.load_encoder` |

## Arquitectura y entrenamiento

El modelo sigue la familia EEGV2 Fast-JEPA a 2 Hz. La entrada es EEG de cuero cabelludo a 200 Hz con filtrado paso banda de 0,3–75 Hz, notch de red y normalización `uV / 100` con recorte a `[-20, 20]`. Los canales se codifican mediante `ElectrodePE6D`, lo que permite manejar montajes referenciales o bipolares arbitrarios de 2 a 128+ canales en los sistemas 10-20 y 10-10 sin reentrenamiento. El backbone es un transformer de 12 capas con dimensión 768 y 12 cabezas de atención, con parches de 100 muestras.

El entrenamiento es auto-supervisado con un objetivo JEPA (predicción en el espacio de embeddings con un profesor EMA) más regularización SIGReg. El corpus de preentrenamiento es el `Academic-86` (Track A, aproximadamente 22,1 kh de señal) bajo un protocolo de retención sin fuga de 14.086 sujetos. El checkpoint publicado (`soup_99m_a15_v6`) se obtiene mediante *model souping* WiSE-FT 50/50 en el mismo *basin* entre el modelo `v5a15` y su continuación multiescala de la ola 2 de pEEG v6; según el autor, el resultado supera simultáneamente a ambos progenitores (55,51 % y 55,49 % respectivamente). Las particiones `TEST` permanecen selladas bajo el protocolo de cero fuga entre sujetos.

## Capacidades

- Extracción de características de EEG: genera embeddings globales (`pooled`, `[B, 768]`) y por canal (`per_channel`, `[B, C, 768]`), además de una representación temporal (`encoder_pooled_time`) para sondas lineales.
- Soporte zero-shot de montajes arbitrarios: cualquier configuración 10-20, 10-10 o bipolar de 2 a 128+ canales mediante `ElectrodePE6D`.
- Clasificación downstream mediante sondas lineales congeladas: el modelo no incluye cabezas de clasificación; se evalúa con regresión logística L2 sobre los embeddings.
- Tareas clínicas y generalistas cubiertas en la evaluación: detección de eventos (TUEV), crisis epilépticas (Siena), sueño (HMC, Sleep-EDF), interfaz cerebro-computador (BCIC-IV-2a, PhysioNet-MI), potenciales evocados P300 (ERP-BCI), carga cognitiva (EEGMAT), afecto (FACED), SSVEP e imaginación del habla (Inner Speech).
- Procesamiento de alta tasa: inferencia a 1,32 ms por ventana de 19 canales × 10 s, adecuada para pipelines de alto volumen.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión ni audio: es un codificador de señales, no un modelo generativo.

## Casos de uso

- Detección de crisis epilépticas en investigación clínica: extraer embeddings sobre ventanas de EEG de 10 s y entrenar un clasificador lineal para discriminar actividad ictal, aprovechando el AUROC de 96,99 % en Siena como referencia de la calidad de la representación.
- Clasificación de estadios de sueño: usar los embeddings por canal y temporales para alimentar un modelo ligero de puntuación de sueño en estudios de cohorts (HMC y Sleep-EDF), sustituyendo pipelines de extracción manual de bandas.
- Detección de eventos EEG en monitorización de unidades de cuidados intensivos: procesar señales de 19 canales a 2 Hz efectivos para clasificar eventos (TUEV) con un coste de inferencia de 1,32 ms por ventana, viable en lotes grandes.
- Interfaces cerebro-computador basadas en imaginación motora: extraer representaciones de BCIC-IV-2a para calibrar decodificadores de intención motora con pocos datos etiquetados por sujeto.
- Evaluación de carga cognitiva en entornos de investigación: usar los embeddings como entrada a un clasificador de carga de trabajo (EEGMAT, AUROC 91,50 %) en estudios de factores humanos.
- Análisis de potenciales evocados P300: emplear la representación del modelo para detectar respuestas P300 en paradigmas ERP-BCI (AUROC 69,05 %) sin ingeniería de características específica.
- Investigación en imaginación del habla: servir de base para experimentos exploratorios de decodificación de habla interna (27,85 % de BAcc), con expectativas moderadas dado el estado del arte en la tarea.
- Preentrenamiento y *feature engineering* para nuevos datasets: congelar el encoder y entrenar sondas lineales sobre cohorts propias, reduciendo el coste de anotación frente a entrenar desde cero.

## Benchmarks y rendimiento

Evaluación con sondas lineales congeladas (regresión logística L2, máximo de 3 cabezas sobre `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`), estrictamente sobre particiones `VAL` aisladas por sujeto. `TEST` sellado.

| Benchmark | Métrica | pEEG-v6-99M-2Hz (VAL) | v2_big (VAL) | Δ vs v2_big |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 55,95 | 56,78 | -0,83 pp |
| TUEV (eventos) | BAcc (%) | 61,77 | 54,62 | +7,15 pp |
| Siena (crisis) | AUROC (%) | 96,99 | 97,86 | -0,87 pp |
| HMC (sueño) | BAcc (%) | 75,60 | 75,14 | +0,46 pp |
| Sleep-EDF | BAcc (%) | 74,23 | 74,13 | +0,09 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 43,34 | 38,28 | +5,06 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 30,18 | 28,40 | +1,77 pp |
| PhysioNet-MI (64 ch) | BAcc (%) | 44,76 | 45,62 | -0,86 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 31,61 | 34,10 | -2,48 pp |
| FACED (afecto) | BAcc (%) | 28,70 | 25,88 | +2,82 pp |
| ERP-BCI (P300) | AUROC (%) | 69,05 | 59,54 | +9,50 pp |
| EEGMAT (carga) | AUROC (%) | 91,50 | 90,34 | +1,16 pp |
| SSVEP-Nakanishi | BAcc (%) | 48,89 | 35,56 | +13,33 pp |
| Inner Speech | BAcc (%) | 27,85 | 26,54 | +1,32 pp |
| Media 14 tareas | Macro mean | 55,74 % | 53,06 % | +2,69 pp (10/14) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 378,8 MB en FP32; en FP16/BF16 ronda los 190 MB, y en FP32 con activaciones de lote pequeño queda holgadamente por debajo de 2 GB. Cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y BF16 (RTX 3060 en adelante, RTX 4090, A100, H100). El código de ejemplo usa `torch.amp.autocast` con BF16 en CUDA.
- Cabe en GPU consumer: sí, en todas las GPU modernas con al menos 2-4 GB de VRAM; también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: PyTorch nativo mediante la librería `peeg` / `thepiglab/pEEG` (`eegfm.eval.run.load_encoder`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 1,32 ms por ventana de 19 canales × 10 s en GPU, lo que supone 5,73× el throughput de `v2_big`. No se publican cifras de throughput absoluto (ventanas/s) ni latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v6-99M-2Hz | 99,29 M (86,5 M encoder) | 10 s @ 200 Hz, 2-128+ canales | 55,74 % media 14 tareas (VAL) | Académica, no comercial | Hugging Face |
| pEEG v2_big (ancla) | no disponible | no disponible | 53,06 % media 14 tareas (VAL) | no disponible | Repositorio del autor |
| pEEG v5a15 | no disponible | no disponible | 55,51 % media 14 tareas (VAL) | no disponible | Repositorio del autor |
| pEEG v6 continued | no disponible | no disponible | 55,49 % media 14 tareas (VAL) | no disponible | Repositorio del autor |

No se dispone en la información proporcionada de comparaciones con modelos fundacionales de EEG de otros autores (por ejemplo, arquitecturas tipo LaBraM, BIOT o EEGPT); por tanto, la comparativa se limita a las variantes de la propia familia pEEG.

## Limitaciones y advertencias

- No es un dispositivo médico: el propio autor lo etiqueta como modelo de investigación e ingeniería; los resultados no deben interpretarse como validez clínica.
- Licencia restrictiva: la presencia de HBN (CC BY-SA 4.0) y Stieger 2021 (CC BY-NC 4.0) en el corpus Track A restringe permanentemente el checkpoint a uso académico y no comercial. Cualquier uso comercial requiere autorización expresa.
- Riesgo de sobreajuste a las tareas evaluadas: las cifras proceden de sondas lineales sobre particiones `VAL`; las particiones `TEST` están selladas y no se han publicado resultados en ellas, lo que impide verificar la generalización final.
- Rendimiento desigual por tarea: tareas como Inner Speech (27,85 % BAcc) o FACED (28,70 % BAcc) están cerca del azar o muy por debajo de lo utilizable en producción; el rendimiento en imaginación motora (BCIC-IV-2a, 43,34 %) sigue siendo limitado.
- Dependencia del montaje y del preprocesado: el modelo asume EEG a 200 Hz con filtrado 0,3–75 Hz, notch de red y normalización `uV / 100` con recorte a `[-20, 20]`; desviarse de este pipeline puede degradar los embeddings.
- Sin idiomas ni texto: no procesa lenguaje natural, por lo que no aplican evaluaciones multilingües ni de alucinación textual; el riesgo de alucinación no es aplicable en el sentido habitual, pero sí existe riesgo de representaciones poco informativas en señales fuera de distribución.
- Sesgos de cohorte: el corpus `Academic-86` condiciona la distribución de sujetos, equipos y patologías; el rendimiento en poblaciones o hardware no representados puede ser inferior.
- No se documentan cuantizaciones ni formatos alternativos: el despliegue está atado a PyTorch y a la librería `peeg`, lo que limita la portabilidad a entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v6-99M-2Hz
- Repositorio de código: https://github.com/thepiglab/pEEG
- Checkpoint de evaluación `VAL`: incluido en el repositorio (`bench_val_only.json`)
- Licencia de uso responsable: `LICENSE` en el repositorio del modelo
- Cita: Kieffer, Max y Negoi (2026), "pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG"
