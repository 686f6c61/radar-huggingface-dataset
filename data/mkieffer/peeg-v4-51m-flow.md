# mkieffer/pEEG-v4-51M-Flow

## Resumen

pEEG-v4-51M-Flow es un modelo fundacional para electroencefalografía (EEG) de cuero cabelludo, desarrollado por Max Kieffer y colaboradores (thepiglab). No es un modelo de lenguaje: es un codificador de series temporales que transforma ventanas de señal EEG en representaciones vectoriales reutilizables (feature extraction) para tareas clínicas y de interfaz cerebro-computador (BCI). Resuelve el problema de tener que entrenar un modelo específico para cada tarea y montaje de electrodos, ofreciendo una representación agnóstica al montaje y transferible mediante sondas lineales congeladas.

Pertenece a la generación v4 de la familia pEEG, en su variante Medium de 51,12 M de parámetros. La arquitectura se denomina PEEGFlow v4 alt_full y combina flow matching de onda continua a 200 Hz (OT-CFM), condicionamiento de log-varianza y iREPA sobre un backbone transformer de 8 capas y dimensión 512. Acepta montajes arbitrarios de 2 a 128 o más canales (10-20, 10-10 o bipolar) gracias a un codificador posicional de electrodos (ElectrodePE6D).

Es relevante ahora porque reporta un 55,43 % de media macro en 14 tareas con sondas lineales congeladas sobre splits de validación estrictos, superando en 2,38 puntos porcentuales a su ancla v2_big y ganando en 10 de 14 tareas. Destaca especialmente en detección de eventos EEG (TUEV, +7,31 pp) y en P300 (ERP-BCI, +17,13 pp). Su licencia es exclusivamente académica y de uso responsable, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow v4 alt_full (transformer con flow matching OT-CFM continuo a 200 Hz, flow_log_std_cond, iREPA) |
| Parametros totales | 51,12 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 4 a 30 s a 200 Hz (hasta 6000 muestras por canal); sin contexto autorregresivo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de senal EEG, no de lenguaje) |
| Licencia | peeg-responsible-use-academic (uso exclusivamente academico y de investigacion) |
| Formato de pesos | checkpoint PyTorch `ckpt.pt` (195,1 MB), compatible con `eegfm.eval.run.load_encoder` |
| Dimension del backbone | `d_model=512`, `depth=8`, `n_heads=8`, `patch_samples=100` |
| Frecuencia de muestreo de entrada | 200 Hz, banda 0,3-75 Hz con notch de red, normalizado `uV/100`, recortado a `[-20, 20]` |
| Canales soportados | 2 a 128+ (10-20, 10-10 o bipolar) mediante `ElectrodePE6D` |
| Salidas | `pooled` [B, 512], `per_channel` [B, C, 512] |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas y 512 dimensiones que opera directamente sobre la onda EEG continua muestreada a 200 Hz, con parches de 100 muestras. En lugar de un objetivo de enmascaramiento clásico, emplea flow matching de transporte óptimo (OT-CFM) sobre la señal continua, con condicionamiento de la desviación logarítmica (flow_log_std_cond) y una componente iREPA. La entrada se enriquece con un codificador posicional de electrodos (ElectrodePE6D) que permite al modelo procesar montajes arbitrarios sin reentrenamiento, incluyendo configuraciones bipolares.

El preentrenamiento es auto-supervisado y se realizó durante 25 000 pasos sobre ventanas de 4 a 30 s del corpus Academic-35 (Track A), que suma 11 440 horas de EEG e incluye conjuntos como HBN (CC BY-SA 4.0) y Stieger (CC BY-NC 4.0). El protocolo de evaluación usa un holdout de 5 791 sujetos disjuntos por sujeto (zero-leakage), con los splits de test permanentemente sellados. La evaluación se hace con sondas lineales congeladas (regresión logística L2, TorchProbe) sobre tres cabezas de pooling: `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`, tomando el máximo de las tres.

## Capacidades

- Extracción de características EEG: genera embeddings de 512 dimensiones por ventana (`pooled`) y por canal (`per_channel`) listos para clasificadores lineales.
- Agnóstico al montaje: procesa configuraciones referenciales 10-20 y 10-10, así como bipolares, con un rango de 2 a 128 o más canales sin ajuste.
- Detección de eventos EEG: entrenado y evaluado en TUEV para eventos paroxísticos y artefactos.
- Detección de crisis epilépticas: evaluación en Siena con AUROC del 96,65 %.
- Clasificación de sueño: evaluación en HMC y Sleep-EDF.
- BCI basado en imaginación motora: BCIC-IV-2a y PhysioNet-MI.
- BCI basado en potenciales evocados: ERP-BCI (P300) con AUROC del 76,67 %.
- BCI SSVEP: SSVEP-Nakanishi.
- Carga cognitiva: EEGMAT (workload).
- Reconocimiento de afecto: FACED.
- Habla interna: tarea Inner Speech.
- No soporta tool calling, function calling, agentes, generación de texto ni capacidades multilingües: es un codificador de señales, no un modelo generativo de lenguaje.
- Modo "thinking" o etiquetas think: no aplica.

## Casos de uso

- Monitorización de crisis epilépticas en UCI: extraer embeddings por ventana de 10 s y alimentar un clasificador lineal para detección de eventos, aprovechando el 96,65 % de AUROC en Siena y el 61,93 % de balanced accuracy en TUEV.
- Clasificación automática de fases de sueño: usar `pooled` sobre ventanas de 30 s como entrada a un modelo de sueño, con un rendimiento de referencia del 75,74 % en HMC y 74,14 % en Sleep-EDF.
- Interfaces cerebro-computador para imaginación motora: generar características por canal y entrenar un decodificador específico de sujeto para BCIC-IV-2a (44,94 %) o PhysioNet-MI (46,66 %), reduciendo el coste de ingeniería de características.
- Detección de P300 en paradigmas de deletreo: usar el embedding para un clasificador de potenciales evocados, con un AUROC de referencia del 76,67 % en ERP-BCI.
- Monitorización de carga cognitiva en entornos de trabajo: aplicar el modelo a registros EEG portátiles y clasificar niveles de carga con EEGMAT (AUROC 89,47 %).
- Investigación en neurociencia computacional: usar el modelo como extractor congelado en estudios de afecto (FACED), habla interna o SSVEP, evitando entrenar desde cero en cada cohorte.
- Preprocesado en pipelines de investigación clínica: integrar `model.embed` como etapa de representación en un pipeline existente, con soporte de bfloat16 en GPU para reducir el coste de inferencia.
- Desarrollo de sondas específicas: congelar el encoder y entrenar solo cabezas lineales ligeras sobre `encoder_pooled` o `encoder_per_channel`, lo que permite iterar rápido con cohortes pequeñas.

## Benchmarks y rendimiento

Evaluación con sondas lineales congeladas sobre splits de validación (VAL) con separación por sujeto; los splits de TEST permanecen sellados.

| Benchmark | Metrica | pEEG-v4-51M-Flow | v2_big (ancla) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 55,50 | 56,78 | -1,29 pp |
| TUEV (eventos) | BAcc (%) | 61,93 | 54,62 | +7,31 pp |
| Siena (crisis) | AUROC (%) | 96,65 | 97,86 | -1,22 pp |
| HMC (sueno) | BAcc (%) | 75,74 | 75,14 | +0,60 pp |
| Sleep-EDF | BAcc (%) | 74,14 | 74,13 | +0,01 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 44,94 | 38,28 | +6,66 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 30,00 | 28,40 | +1,60 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 46,66 | 45,62 | +1,04 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 30,93 | 34,10 | -3,17 pp |
| FACED (afecto) | BAcc (%) | 26,06 | 25,88 | +0,19 pp |
| ERP-BCI (P300) | AUROC (%) | 76,67 | 59,54 | +17,13 pp |
| EEGMAT (carga) | AUROC (%) | 89,47 | 90,34 | -0,87 pp |
| SSVEP-Nakanishi | BAcc (%) | 40,83 | 35,56 | +5,28 pp |
| Inner Speech | BAcc (%) | 26,54 | 26,54 | +0,00 pp |
| Media 14 tareas | Macro mean | 55,43 % | 53,06 % | +2,38 pp (10/14 victorias) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos fundacionales de EEG de terceros (por ejemplo, LaBraM, BIOT o EEGPT).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 195,1 MB en FP32, por lo que en FP32 ocupa aproximadamente 0,2 GB. Con bfloat16, alrededor de 0,1 GB. El coste dominante es la activación, no los pesos: con lotes pequeños y ventanas de 10 s a 19 canales cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve. Para investigación a escala (miles de ventanas) se recomienda A100, H100 o L40S; para uso individual, RTX 4090, RTX 3090 o incluso RTX 4060 Ti.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 4 GB de VRAM, incluidas GTX 1650 o superiores para lotes pequeños.
- CPU: viable para inferencia puntual; el autor no reporta tiempos en CPU.
- Opciones de despliegue: PyTorch nativo mediante `thepiglab/pEEG` (`eegfm.eval.run.load_encoder`), con soporte de autocast bfloat16 en CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput: 1,00x respecto a la línea base, 7,80 ms por ventana de 19 canales y 10 s. No se especifica la GPU empleada en esa medición.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos fundacionales de EEG comparables (LaBraM, BIOT, EEGPT, Brant-X u otros). La única comparación publicada es interna, contra el ancla pEEG v2_big.

| Modelo | Parametros | Contexto / ventana | Media 14 tareas (VAL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v4-51M-Flow | 51,12 M | 4-30 s a 200 Hz | 55,43 % | academica, uso responsable | Hugging Face |
| pEEG v2_big (ancla) | no disponible | no disponible | 53,06 % | no disponible | no disponible |
| LaBraM, BIOT, EEGPT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion e ingenieria, no un dispositivo medico. No debe usarse para diagnostico, triaje ni decision clinica sin validacion regulatoria independiente.
- Licencia `peeg-responsible-use-academic`: uso exclusivamente academico y de investigacion. El uso comercial esta prohibido por los terminos de uso responsable.
- El corpus de preentrenamiento incluye datos con licencias restrictivas (Stieger CC BY-NC 4.0), lo que condiciona la redistribucion y el uso derivado.
- Los resultados reportados son sobre splits de validacion (VAL); los splits de test estan sellados y no se han publicado resultados de test. Las cifras pueden no generalizar a cohortes externas.
- Riesgo de sobreajuste a la distribucion de los 5 791 sujetos del holdout: el rendimiento en poblaciones, edades o equipos distintos no esta cuantificado.
- Rendimiento bajo en tareas de imaginacion motora sin alineacion (BCIC-2a NA 30,00 %, PhysMI NA 30,93 %) y en habla interna (26,54 %) y afecto (26,06 %): cerca del azar en varios casos.
- Requiere un pipeline de preprocesado especifico (200 Hz, banda 0,3-75 Hz, notch de red, normalizacion `uV/100`, recorte a `[-20, 20]`); desviarse de ese pipeline degrada las representaciones.
- El modelo no genera texto ni mantiene conversaciones: no debe presentarse como un LLM ni usarse para tareas de lenguaje.
- Solo se publica `ckpt.pt` en PyTorch; no hay versiones GGUF, ONNX ni quantizadas, lo que limita el despliegue en entornos no Python.
- El checkpoint esta saneado (sin rutas de host ni cluster), pero el codigo de carga depende del repositorio `thepiglab/pEEG`, cuya API puede cambiar.
- No se documentan sesgos demograficos del corpus Academic-35; la representatividad por edad, sexo o geografia es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v4-51M-Flow
- Repositorio de codigo: https://github.com/thepiglab/pEEG
- Licencia del modelo: https://huggingface.co/mkieffer/pEEG-v4-51M-Flow/blob/main/LICENSE
- Configuracion: https://huggingface.co/mkieffer/pEEG-v4-51M-Flow/blob/main/config.json
- Resultados de validacion (14 tareas): https://huggingface.co/mkieffer/pEEG-v4-51M-Flow/blob/main/bench_val_only.json
- Checkpoint: https://huggingface.co/mkieffer/pEEG-v4-51M-Flow/blob/main/ckpt.pt
