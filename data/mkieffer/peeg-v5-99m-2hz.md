# mkieffer/pEEG-v5-99M-2Hz

## Resumen

pEEG-v5-99M-2Hz es un codificador fundacional para electroencefalografía de cuero cabelludo (scalp EEG) desarrollado por el equipo de investigación thepiglab (Max Kieffer, Serban Negoita, Edward Kempa). No es un modelo generativo de texto: es un extractor de características auto-supervisado que convierte señales EEG en representaciones vectoriales de 768 dimensiones, pensadas para alimentar clasificadores ligeros (linear probes) en tareas clínicas y de neurociencia como detección de eventos epilépticos, clasificación de sueño, interfaces cerebro-ordenador o estimación de carga cognitiva.

Pertenece a la quinta generación de la familia pEEG y a la categoría "Large" de la misma, con 99,29 millones de parámetros en el checkpoint (86,5 M en el codificador de inferencia). La arquitectura es un transformer de 12 capas y 768 dimensiones internas entrenado con el marco Fast-JEPA (Joint-Embedding Predictive Architecture con media móvil exponencial, regularización SIGReg y fusión WiSE-FT), sobre EEG remuestreado a 2 Hz y procesado en parches de 100 muestras. Admite montajes arbitrarios de 2 a más de 128 canales mediante codificación posicional de electrodos (ElectrodePE6D).

La relevancia del modelo reside en dos factores: su velocidad de inferencia (1,32 ms por ventana de 19 canales x 10 s en CUDA, con una mejora de 5,73x de throughput frente al ancla v2_big) y su rendimiento medio en 14 tareas de validación estricta (55,80 %, +2,74 pp frente a v2_big, con victoria en 9 de 14 tareas). La licencia es de uso responsable, restringida a investigación académica y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (EEGV2 Fast-JEPA 2 Hz: EMA-JEPA + SIGReg + WiSE-FT) |
| Parametros totales | 99,29 M (checkpoint); 86,5 M en el codificador de inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de 10 s a 200 Hz = 2000 muestras de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de senal EEG, no de lenguaje) |
| Licencia | peeg-responsible-use-research (uso responsable; solo investigacion academica y evaluacion no comercial) |
| Formato de pesos | PyTorch `.pt` (ckpt.pt, 378,8 MB) |
| Dimensiones del backbone | d_model=768, depth=12, n_heads=12, patch_samples=100 |
| Frecuencia de entrada | 200 Hz (bandpass 0,3-75 Hz + notch de red, normalizado uV/100, recortado a [-20, 20]) |
| Canales soportados | Cualquier montaje 10-20 / 10-10 / bipolar, de 2 a 128+ canales |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la familia EEGV2 Fast-JEPA, una variante de las arquitecturas de predicción en espacio latente (JEPA) adaptada a series temporales EEG. El codificador es un transformer de 12 capas con 12 cabezas de atención y dimensión oculta de 768, que tokeniza la señal en parches de 100 muestras. La entrada se remuestrea a 2 Hz efectivos y se procesa con un esquema de atención estándar complementado por codificación posicional de electrodos (ElectrodePE6D), que permite al modelo generalizar a montajes arbitrarios sin reentrenamiento. El entrenamiento es auto-supervisado: se usa un objetivo JEPA con media móvil exponencial del codificador (EMA-JEPA) y regularización SIGReg para evitar el colapso de representaciones.

El checkpoint publicado (v5b1c) se forma mediante una fusión en espacio de pesos WiSE-FT al 50/50 entre un checkpoint generalista de 99 M y su continuación de "rescate clínico" con `spec_weight=0.00`, sobre un holdout unificado de 5.791 sujetos sin fuga de datos entre splits (protocolo subject-disjoint zero-leakage). El corpus de entrenamiento es el denominado Commercial-27 en su versión pre-cuarentena (el 0,42 % del almacén upstream marcado como -NC se excluyó en la generación v6). No se especifica en la información disponible el número total de tokens ni la composición detallada del dataset, ni si hubo fases de RLHF o DPO (no aplicables en un modelo de representación).

## Capacidades

- Extracción de características EEG: genera embeddings pooled (B, 768) y per_channel (B, C, 768) a partir de ventanas de señal de 10 s a 200 Hz.
- Soporte zero-shot de montajes arbitrarios: cualquier configuración 10-20, 10-10 o bipolar de 2 a 128+ canales mediante ElectrodePE6D.
- Clasificación de eventos epilépticos (TUEV) y detección de crisis (Siena) mediante probes lineales congelados.
- Clasificación de estadios de sueño (HMC, Sleep-EDF).
- Interfaces cerebro-ordenador: imaginación motora (BCIC-IV-2a, PhysioNet-MI) y SSVEP (Nakanishi).
- Detección de potenciales evocados P300 (ERP-BCI) y estimación de carga cognitiva (EEGMAT).
- Reconocimiento de afecto a partir de EEG (FACED) y decodificación de habla interna (Inner Speech).
- Inferencia de alta velocidad: 1,32 ms por ventana de 19 canales x 10 s en CUDA con EEGV2FastRuntime.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales: es exclusivamente un extractor de características.

## Casos de uso

- Monitorización de crisis epilépticas en UCI: el modelo obtiene 94,22 % de AUROC en Siena y 61,36 % de BAcc en TUEV, por lo que puede integrarse en pipelines de detección de eventos sobre streams EEG continuos, alimentando un clasificador lineal entrenado con pocos datos etiquetados.
- Clasificación automática de estadios de sueño: con 76,09 % de BAcc en HMC y 74,01 % en Sleep-EDF, sirve como extractor congelado para polisomnografía automatizada, reduciendo el etiquetado manual de hipnogramas.
- Interfaces cerebro-ordenador no invasivas: los embeddings per_channel permiten entrenar decodificadores de imaginación motora (43,09 % en BCIC-IV-2a) y SSVEP (49,72 %) para sistemas de comunicación asistida.
- Detección de P300 en paradigmas oddball: con 72,15 % de AUROC en ERP-BCI, es adecuado para speller BCIs y evaluación cognitiva basada en potenciales evocados.
- Estimación de carga cognitiva en entornos operativos: 91,10 % de AUROC en EEGMAT permite construir sistemas de monitorización de fatiga o sobrecarga mental en cabinas, simuladores o puestos de control.
- Investigación en neurociencia afectiva: 29,43 % de BAcc en FACED lo hace útil como extractor para estudios de reconocimiento emocional a partir de EEG, siempre con validación adicional por la baja precisión absoluta.
- Preentrenamiento y transferencia: al ser un codificador congelado con probes lineales, sirve como base para fine-tuning en dominios EEG con pocos datos (clínicos raros, nuevos montajes), aprovechando la ventana de 10 s y la velocidad de inferencia sub-2 ms.

## Benchmarks y rendimiento

Resultados de linear probes congelados (TorchProbe, regresión logística L2, 3 cabezas máximo sobre encoder_pooled, encoder_per_channel y encoder_pooled_time) estrictamente sobre splits VAL subject-disjoint. Los splits TEST permanecen sellados.

| Benchmark | Metrica | pEEG-v5-99M-2Hz (VAL) | v2_big (VAL) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 53,06 | 56,78 | -3,72 pp |
| TUEV (eventos) | BAcc (%) | 61,36 | 54,62 | +6,74 pp |
| Siena (crisis) | AUROC (%) | 94,22 | 97,86 | -3,65 pp |
| HMC (sueno) | BAcc (%) | 76,09 | 75,14 | +0,95 pp |
| Sleep-EDF | BAcc (%) | 74,01 | 74,13 | -0,12 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 43,09 | 38,28 | +4,81 pp |
| BCIC-2a NA (4-40Hz) | BAcc (%) | 30,74 | 28,40 | +2,34 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 45,61 | 45,62 | -0,01 pp |
| PhysMI NA (4-40Hz) | BAcc (%) | 33,81 | 34,10 | -0,29 pp |
| FACED (afecto) | BAcc (%) | 29,43 | 25,88 | +3,55 pp |
| ERP-BCI (P300) | AUROC (%) | 72,15 | 59,54 | +12,60 pp |
| EEGMAT (carga) | AUROC (%) | 91,10 | 90,34 | +0,76 pp |
| SSVEP-Nakanishi | BAcc (%) | 49,72 | 35,56 | +14,17 pp |
| Inner Speech | BAcc (%) | 26,75 | 26,54 | +0,22 pp |
| Media 14 tareas | Macro mean | 55,80 % | 53,06 % | +2,74 pp (9/14 victorias) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 378,8 MB en FP32; en bfloat16 la inferencia requiere aproximadamente 200-400 MB de VRAM, más el overhead de activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. La latencia reportada de 1,32 ms por ventana (19 canales x 10 s) se mide en CUDA.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con soporte CUDA y al menos 2 GB de VRAM; también puede ejecutarse en CPU (con latencia mayor, no cuantificada en la información disponible).
- Opciones de despliegue: el modelo se carga mediante `eegfm.eval.run.load_encoder` del repositorio thepiglab/pEEG (PyTorch). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo. El runtime específico es EEGV2FastRuntime.
- Latencia y throughput: 1,32 ms por ventana de 19 canales x 10 s en CUDA; 5,73x más throughput que el ancla v2_big. No se especifica throughput en ventanas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Media 14 tareas (VAL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v5-99M-2Hz | 99,29 M (86,5 M inferencia) | 10 s a 200 Hz | 55,80 % | Responsible-use (solo investigacion) | Hugging Face (mkieffer/pEEG-v5-99M-2Hz) |
| pEEG v2_big (ancla) | No disponible | No disponible | 53,06 % | No disponible en la informacion | Referenciado en la model card |
| Otros modelos EEG fundacionales (p. ej. LaBraM, EEGPT) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar de forma directa con el ancla interna v2_big de la propia familia pEEG. No se aportan datos de modelos EEG fundacionales de terceros (LaBraM, EEGPT, BIOT, etc.) que permitan una comparativa rigurosa; por tanto, esa comparación se marca como no disponible.

## Limitaciones y advertencias

- Modelo de investigación, no dispositivo médico: la model card lo declara explícitamente. No debe usarse para diagnóstico clínico sin validación regulatoria independiente.
- Licencia restrictiva: peeg-responsible-use-research limita el uso a investigación académica y evaluación no comercial; el uso comercial requiere autorización expresa del autor.
- Los benchmarks se reportan solo sobre splits VAL; los splits TEST permanecen sellados, por lo que las cifras pueden no reflejar el rendimiento en datos completamente no vistos.
- Rendimiento desigual entre tareas: FACED (29,43 %), Inner Speech (26,75 %) y BCIC-2a NA (30,74 %) están cerca del azar, lo que limita su uso en esos dominios sin fine-tuning adicional.
- Regresión en algunas tareas frente a v2_big: HMS-6 (-3,72 pp) y Siena (-3,65 pp) empeoran, lo que sugiere un compromiso de la fusión WiSE-FT hacia el generalista clínico.
- Entrada restringida a 200 Hz con bandpass 0,3-75 Hz y normalización uV/100; señales fuera de ese preprocesado requerirán reacondicionamiento y pueden degradar el rendimiento.
- Ventana fija de 10 s: no se documenta soporte para contextos más largos ni para streaming continuo más allá del runtime.
- Sesgos: no se documentan análisis de sesgo por demografía, patología o centro clínico; el corpus Commercial-27 puede no ser representativo de todas las poblaciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir clasificaciones erróneas con alta confianza en probes mal calibrados.
- El checkpoint se distribuye "sanitizado" (sin rutas de host/clúster), pero no se redistribuyen grabaciones clínicas crudas; la reproducibilidad completa del entrenamiento no es posible con los ficheros publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v5-99M-2Hz
- Repositorio de código: https://github.com/thepiglab/pEEG
- Cita (BibTeX): Kieffer, M., Negoita, S., Kempa, E. (2026). "pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG". https://github.com/thepiglab/pEEG
- Ficheros del repositorio: ckpt.pt (378,8 MB), config.json, bench_val_only.json, LICENSE
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
