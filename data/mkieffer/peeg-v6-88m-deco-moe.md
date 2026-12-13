# mkieffer/pEEG-v6-88M-DeCo-MoE

## Resumen

pEEG-v6-88M-DeCo-MoE es un modelo fundacional de electroencefalografía (EEG) de scalp desarrollado por mkieffer (thepiglab), diseñado para extracción de características y modelado generativo sobre señales EEG continuas. Pertenece a la generación pEEG v6 y se posiciona como el modelo "Large Sparse-MoE" de esa familia, con 79,40M parámetros totales en el checkpoint (79,27M en el encoder de inferencia). Resuelve el problema de obtener representaciones transferibles de EEG con montajes arbitrarios y ventanas largas de alta densidad de canales, sin reentrenamiento por sujeto ni por montaje.

La arquitectura combina un backbone BiGDN de tiempo lineal con Block AttnRes, capas SparseSwiGLUMoE (configuración 1S+2/8R), un decoder asimétrico DeCo 0.5x y supervisión espectral L_FreqFM, además de flow matching continuo (OT-CFM) a 200 Hz con condicionamiento de montaje arbitrario mediante ElectrodePE6D. Está pensado para contextos de hasta 128 canales por 60 segundos, donde supera a la atención cuadrática en coste computacional.

Es relevante ahora porque reporta un 55,90% de media estricta en 14 tareas de validación (VAL) con sondas lineales congeladas, superando en +2,84 pp a su ancla v2_big con 9 victorias de 14 tareas, y porque distribuye pesos en PyTorch listos para extracción de características en investigación clínica y neurocientífica. No es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow BiGDN + Block AttnRes + SparseSwiGLUMoE (1S+2/8R) + DeCo 0.5x + L_FreqFM |
| Parametros totales | 79,40M (checkpoint); 79,27M encoder de inferencia |
| Parametros activos | no disponible (MoE disperso, configuración 1S+2/8R; no se detalla el recuento activo) |
| Longitud de contexto | hasta 128 canales x 60 s a 200 Hz (ventana de alta densidad); patch_samples=100 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (señal EEG; sin soporte de lenguaje natural) |
| Licencia | peeg-responsible-use (license: other) |
| Formato de pesos | PyTorch (`ckpt.pt`, 303,0 MB); no se distribuye GGUF ni safetensors |

Otras especificaciones: `d_model=512`, `depth=8`, `n_heads=8`, entrada a 200 Hz con filtro paso banda 0,3–75 Hz y notch de red, normalización `uV/100` y recorte a `[-20, 20]`. Montajes arbitrarios de 2 a 128+ canales (10-20, 10-10 o bipolar) mediante ElectrodePE6D.

## Arquitectura y entrenamiento

El modelo es un backbone híbrido de tiempo lineal: BiGDN (atención/mezcla bidireccional con coste lineal) combinado con Block AttnRes para el modelado temporal, sobre el que se insertan capas SparseSwiGLUMoE con enrutamiento disperso (configuración 1S+2/8R, es decir, expertos compartidos más expertos enrutados). La decodificación usa DeCo 0.5x, un decoder asimétrico que reduce los FLOPs aproximadamente un 14% respecto a la variante completa, y la supervisión incluye L_FreqFM, una pérdida de velocidad espectral unitaria que guía el aprendizaje de la dinámica frecuencial. El modelo incorpora además un cabezal generativo de flow matching continuo (OT-CFM) a 200 Hz, lo que permite generar formas de onda EEG condicionadas al montaje mediante ElectrodePE6D.

El preentrenamiento es auto-supervisado sobre el corpus pEEG v6.2 Track C (Commercial-78 Clean Corpus), con 20.787 horas de EEG y un holdout de 14.086 sujetos disjuntos por sujeto (protocolo de cero fuga), sin grabaciones `-NC`/`-SA`. La destilación REPA utilizó el profesor congelado v5a12. No se detalla el número exacto de tokens ni la composición fina del dataset más allá de las horas y el régimen de licencia comercial del corpus.

## Capacidades

- Extracción de características EEG: devuelve representaciones `pooled` [B, 512] y `per_channel` [B, C, 512] para cualquier montaje de scalp.
- Soporte zero-shot de montajes arbitrarios de 2 a 128+ canales (10-20, 10-10 y bipolar) mediante ElectrodePE6D.
- Modelado de contexto largo y alta densidad: ventanas de hasta 128 canales x 60 s con coste lineal.
- Generación de formas de onda EEG mediante flow matching continuo (OT-CFM) a 200 Hz.
- Transferencia a tareas clínicas y de BCI con sondas lineales congeladas (regresión logística L2 sobre `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`).
- Tareas cubiertas en evaluación: detección de crisis (Siena), eventos (TUEV), sueño (HMC, Sleep-EDF), imaginación motora (BCIC-IV-2a, PhysioNet-MI), afecto (FACED), P300 (ERP-BCI), carga cognitiva (EEGMAT), SSVEP e inner speech.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo de señal, no de lenguaje.

## Casos de uso

- Detección de crisis epilépticas: usar las representaciones `per_channel` como entrada a un clasificador ligero para puntuar ventanas EEG de 60 s; el modelo alcanza 97,07% AUROC en Siena con sonda lineal congelada, lo que permite prototipar rápidamente sin reentrenar el backbone.
- Monitorización de sueño: extraer características `pooled` de registros nocturnos y entrenar un cabezal de estadificación; los resultados de 74,80% BAcc en Sleep-EDF y 75,63% en HMC indican que las representaciones separan fases del sueño de forma útil.
- Interfaces cerebro-computadora (BCI) de imaginación motora: emplear el encoder para generar características de ensayos de 4 s en BCIC-IV-2a (44,19% BAcc) y alimentar un decodificador específico del usuario, aprovechando el soporte de montajes reducidos.
- Detección de P300 en paradigmas ERP: usar la salida `pooled_time` para clasificar ensayos individuales; el 73,47% AUROC en ERP-BCI supone +13,92 pp frente al ancla, útil para speller BCIs.
- Análisis de carga cognitiva: procesar EEG de tareas de esfuerzo mental con ventanas largas y usar las características para un clasificador de carga (88,07% AUROC en EEGMAT), aplicable a estudios de factores humanos.
- Investigación en afecto y emoción: extraer representaciones de EEG de sujetos vistos en vídeo y correlacionar con etiquetas de valencia/arousal (29,38% BAcc en FACED), como base para estudios de neurociencia afectiva.
- Preentrenamiento y ajuste fino en nuevos datasets: usar el modelo como inicialización congelada o parcialmente descongelada para transferir a cohortes clínicas propias, reduciendo la necesidad de datos etiquetados.
- Generación sintética de EEG: emplear el cabezal OT-CFM para generar formas de onda condicionadas al montaje, útil para aumentación de datos y simulación de escenarios.

## Benchmarks y rendimiento

Resultados estrictos en splits VAL con sondas lineales congeladas (TEST sellado), comparados con el ancla v2_big:

| Benchmark | Métrica | pEEG-v6-88M-DeCo-MoE (VAL) | v2_big (VAL) | Δ vs v2_big |
|---|---|---|---|---|
| HMS-6 (ICU) | BAcc (%) | 53,73 | 56,78 | -3,05 pp |
| TUEV (eventos) | BAcc (%) | 57,47 | 54,62 | +2,85 pp |
| Siena (crisis) | AUROC (%) | 97,07 | 97,86 | -0,80 pp |
| HMC (sueño) | BAcc (%) | 75,63 | 75,14 | +0,48 pp |
| Sleep-EDF | BAcc (%) | 74,80 | 74,13 | +0,67 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 44,19 | 38,28 | +5,92 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 31,53 | 28,40 | +3,13 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 48,27 | 45,62 | +2,65 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 32,71 | 34,10 | -1,38 pp |
| FACED (afecto) | BAcc (%) | 29,38 | 25,88 | +3,50 pp |
| ERP-BCI (P300) | AUROC (%) | 73,47 | 59,54 | +13,92 pp |
| EEGMAT (carga) | AUROC (%) | 88,07 | 90,34 | -2,27 pp |
| SSVEP-Nakanishi | BAcc (%) | 50,83 | 35,56 | +15,28 pp |
| Inner Speech | BAcc (%) | 25,44 | 26,54 | -1,10 pp |
| Media 14 tareas | Macro mean | 55,90% | 53,06% | +2,84 pp (9/14 victorias) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 303,0 MB en FP32; con activaciones y lotes pequeños cabe holgadamente en 2–4 GB de VRAM en bfloat16.
- GPU recomendadas: cualquier GPU con soporte CUDA y bfloat16; el modelo es pequeño (79,27M parámetros de encoder) y no requiere A100 ni H100 para inferencia. Una RTX 4090, RTX 3090 o incluso una GPU consumer de gama media (RTX 3060, 8 GB) es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna; también se ejecuta en CPU con `device="cpu"` (el código de ejemplo lo contempla).
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder` del repositorio thepiglab/pEEG; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; el autor destaca un backbone de tiempo lineal con reducción del 14% de FLOPs en el decoder DeCo 0.5x, lo que abarata el coste frente a atención cuadrática en contextos de 128 canales x 60 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v6-88M-DeCo-MoE | 79,40M totales | 128 ch x 60 s | 55,90% media 14 tareas (VAL) | peeg-responsible-use | Hugging Face (mkieffer) |
| pEEG v2_big (ancla) | no disponible | no disponible | 53,06% media 14 tareas (VAL) | no disponible | no disponible |
| pEEG v4q2 88M | ~88M | no disponible | 55,36% implícito (+0,54 pp por debajo de v6) | no disponible | no disponible |

No se dispone de datos de modelos fundacionales EEG de terceros (por ejemplo, LaBraM, BIOT, EEGPT) en la información proporcionada, por lo que la comparativa externa se limita a las variantes de la propia familia pEEG.

## Limitaciones y advertencias

- Modelo de investigación e ingeniería: no es un dispositivo médico y no debe usarse para diagnóstico o decisión clínica sin validación regulatoria.
- Los benchmarks se reportan solo en splits VAL; los TEST permanecen sellados, por lo que las cifras no son directamente comparables con literatura que reporte TEST.
- Rendimiento desigual: pierde frente al ancla en HMS-6 (-3,05 pp), EEGMAT (-2,27 pp), PhysMI NA (-1,38 pp), Inner Speech (-1,10 pp) y Siena (-0,80 pp); el 55,90% de media oculta tareas con BAcc cercano al azar (Inner Speech 25,44%).
- Riesgo de sobreajuste a la cohorte Commercial-78 y al protocolo de preentrenamiento; la transferencia a poblaciones clínicas distintas no está garantizada.
- La destilación REPA usó el profesor congelado v5a12: el autor recomienda revisar la procedencia upstream antes de un despliegue comercial.
- Licencia `peeg-responsible-use` con términos adicionales en `LICENSE`; el uso comercial está sujeto a esas condiciones y no es licencia abierta estándar.
- Sin soporte de lenguaje natural ni de tool calling; no es un LLM y no debe evaluarse como tal.
- No se distribuyen grabaciones clínicas ni restringidas en el repositorio; los usuarios deben aportar sus propios datos cumpliendo normativa de privacidad (RGPD, IRB).
- Sin datos publicados sobre cuantización, por lo que no se puede afirmar compatibilidad con GGUF u otros formatos ligeros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v6-88M-DeCo-MoE
- Repositorio de código: https://github.com/thepiglab/pEEG
- Licencia: https://huggingface.co/mkieffer/pEEG-v6-88M-DeCo-MoE/blob/main/LICENSE
- Configuración: https://huggingface.co/mkieffer/pEEG-v6-88M-DeCo-MoE/blob/main/config.json
- Resultados de benchmark VAL: https://huggingface.co/mkieffer/pEEG-v6-88M-DeCo-MoE/blob/main/bench_val_only.json
- Checkpoint: https://huggingface.co/mkieffer/pEEG-v6-88M-DeCo-MoE/blob/main/ckpt.pt
