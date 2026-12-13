# mkieffer/pEEG-v4-6M-Edge

## Resumen

pEEG-v4-6M-Edge es un modelo fundacional de electroencefalografía (EEG) de escala compacta (6,46 M de parámetros) desarrollado por Max Kieffer y colaboradores en thepiglab, dentro de la cuarta generación de la familia pEEG. Resuelve el problema de obtener representaciones transferibles de señales EEG de cuero cabelludo en formato de onda continua a 200 Hz, sin necesidad de reentrenar desde cero para cada tarea clínica o de neurociencia, mediante un esquema auto-supervisado de flow matching (OT-CFM) con condicionamiento de desviación típica latente y regularización iREPA. Es relevante porque demuestra que un modelo de tan solo 6,46 M de parámetros puede superar a un ancla de 51,1 M (`v2_big`) en la media de 14 tareas (54,55 % frente a 53,06 %, con 8 victorias de 14), lo que lo hace viable en hardware de borde.

El modelo emplea una arquitectura `peeg_flow` con `d_model=192`, profundidad 6 y 6 cabezas de atención, procesando parches de 100 muestras sobre ventanas de 4 a 30 segundos. Es agnóstico al montaje: acepta cualquier configuración de 2 a 128 o más canales mediante codificación posicional de electrodos `ElectrodePE6D`, lo que cubre montajes 10-20, 10-10 y bipolares sin reajuste. Se distribuye como checkpoint PyTorch (`ckpt.pt`, 24,7 MB) bajo una licencia de uso responsable restringida a investigación y evaluación no comercial.

La relevancia inmediata del modelo reside en su relación rendimiento/tamaño: alcanza 95,64 % de AUROC en Siena (detección de crisis), 60,54 % de BAcc en TUEV (eventos) y 70,41 % de AUROC en ERP-BCI (P300), con un rendimiento de 2,14 ms por inferencia en 19 canales × 10 s y 2,96 veces el throughput de `v2_big` en GPU. Todo ello con splits `TEST` sellados bajo un protocolo de cero fugas entre sujetos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PEEGFlow v4 (transformer con OT-CFM continuo a 200 Hz, `flow_log_std_cond` e iREPA) |
| Parámetros totales | 6,46 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 4 a 30 s a 200 Hz (800 a 6000 muestras); sin límite de contexto de texto |
| Tipos de cuantización | no disponible (checkpoint en FP32/BF16; no se documentan variantes GGUF ni INT8) |
| Idiomas soportados | no aplica (modelo de series temporales EEG, no lingüístico) |
| Licencia | `peeg-responsible-use-research` (uso responsable, solo investigación y evaluación no comercial) |
| Formato de pesos | PyTorch (`ckpt.pt`, 24,7 MB) + `config.json` |
| Dimensión del backbone | `d_model=192`, `depth=6`, `n_heads=6`, `patch_samples=100` |
| Entrada | EEG de cuero cabelludo a 200 Hz, banda 0,3–75 Hz con notch de red, normalizado `uV/100` y recortado a `[-20, 20]` |
| Canales | arbitrarios de 2 a 128+ mediante `ElectrodePE6D` (10-20, 10-10, bipolar) |
| Throughput | 2,14 ms por inferencia (19 canales × 10 s); 2,96× vs `v2_big` |
| Corpus de preentrenamiento | Pre-Quarantine Commercial-27 (10.124 h; 0,42 % de un almacén auditivo verificado `CC BY-NC 4.0`) |
| Sujetos en holdout | 5.791 sujetos con protocolo de cero fugas entre sujetos |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PEEGFlow v4, que combina un backbone transformer con un objetivo de flow matching continuo (OT-CFM, optimal transport conditional flow matching) sobre formas de onda EEG a 200 Hz. A diferencia de los enfoques de enmascaramiento tipo MAE, el preentrenamiento formula la reconstrucción como un problema de transporte óptimo entre distribuciones, con condicionamiento de la desviación típica latente (`flow_log_std_cond`) y una regularización iREPA que alinea las representaciones internas con estadísticos de la señal. El backbone tiene 6 capas, `d_model=192` y 6 cabezas, con parches de 100 muestras (0,5 s a 200 Hz).

El preentrenamiento se realizó sobre ventanas de 4 a 30 segundos del corpus Pre-Quarantine Commercial-27 (10.124 horas de EEG), con un holdout unificado de 5.791 sujetos y protocolo estricto de cero fugas entre sujetos. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá del porcentaje del almacén auditivo. Tampoco se especifica si hubo fases de RLHF o DPO (no aplicables a un modelo de representación). La innovación técnica destacable es la codificación posicional de electrodos `ElectrodePE6D`, que permite al modelo generalizar a montajes arbitrarios sin reentrenamiento, y la eficiencia del checkpoint (6,46 M de parámetros) que habilita despliegue en hardware de borde.

## Capacidades

- Extracción de características EEG: produce representaciones agrupadas (`pooled`, `[B, 192]`) y por canal (`per_channel`, `[B, C, 192]`) listas para sondas lineales.
- Transferencia clínica: detección de crisis (Siena), clasificación de eventos (TUEV), predicción de estadios de sueño (HMC, Sleep-EDF) y monitorización en UCI (HMS-6).
- Interfaces cerebro-máquina: decodificación motora (BCIC-IV-2a, PhysioNet-MI), P300 (ERP-BCI), SSVEP (Nakanishi) y habla interna (Inner Speech).
- Neurociencia cognitiva: estimación de carga de trabajo (EEGMAT) y afecto (FACED).
- Agnosticismo de montaje: funciona con cualquier configuración de 2 a 128+ canales, referencial o bipolar, sin reajuste.
- Procesamiento de onda continua: opera directamente sobre señal cruda a 200 Hz, sin extracción manual de características espectrales.
- Inferencia eficiente: 2,14 ms por ventana de 19 canales × 10 s, apto para despliegue en tiempo real en GPU de consumo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Monitorización de crisis epilépticas en UCI: el modelo alcanza 95,64 % de AUROC en Siena y 60,54 % de BAcc en TUEV, por lo que puede integrarse en pipelines de detección de eventos sobre streams EEG continuos de 19 canales a 200 Hz con latencias de milisegundos.
- Clasificación automática de estadios de sueño: con 74,63 % de BAcc en HMC y 73,94 % en Sleep-EDF, sirve como extractor de características congelado para un clasificador lineal ligero en dispositivos de polisomnografía doméstica.
- Decodificación de interfaces cerebro-máquina motoras: sus 42,50 % de BAcc en BCIC-IV-2a y 46,71 % en PhysioNet-MI lo hacen adecuado como encoder congelado en sistemas BCI que necesitan adaptarse a nuevos usuarios con pocas muestras etiquetadas.
- Detección de potenciales evocados P300: los 70,41 % de AUROC en ERP-BCI permiten su uso en paradigmas de deletreo o selección basados en P300, donde el modelo reduce la necesidad de calibración por sujeto.
- Investigación en neurociencia cognitiva: la sonda lineal sobre `pooled` facilita estudios de carga mental (87,48 % de AUROC en EEGMAT) y afecto (FACED) sin diseñar características ad hoc por experimento.
- Despliegue en hardware de borde: con 6,46 M de parámetros, 24,7 MB de checkpoint y 2,14 ms por inferencia, cabe en GPUs de consumo y en plataformas embebidas para wearables EEG o cascos portátiles.
- Evaluación zero-shot de nuevos montajes: gracias a `ElectrodePE6D`, un laboratorio puede aplicar el modelo a su propia configuración de electrodos (10-10, bipolar, alta densidad) sin reentrenar, usando solo sondas lineales sobre las representaciones extraídas.

## Benchmarks y rendimiento

Resultados estrictos sobre splits `VAL` retenidos (splits `TEST` sellados), con sondas lineales congeladas (regresión logística L2 `TorchProbe`, máximo de 3 cabezas sobre `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`). Las deltas se miden frente al ancla `pEEG v2_big` (51,1 M, 53,06 % de media).

| Benchmark | Métrica | pEEG-v4-6M-Edge (VAL) | v2_big (VAL) | Δ vs v2_big |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 53,09 | 56,78 | -3,69 pp |
| TUEV (eventos) | BAcc (%) | 60,54 | 54,62 | +5,92 pp |
| Siena (crisis) | AUROC (%) | 95,64 | 97,86 | -2,22 pp |
| HMC (sueño) | BAcc (%) | 74,63 | 75,14 | -0,51 pp |
| Sleep-EDF | BAcc (%) | 73,94 | 74,13 | -0,19 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 42,50 | 38,28 | +4,22 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 30,11 | 28,40 | +1,71 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 46,71 | 45,62 | +1,09 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 32,71 | 34,10 | -1,39 pp |
| FACED (afecto) | BAcc (%) | 26,27 | 25,88 | +0,39 pp |
| ERP-BCI (P300) | AUROC (%) | 70,41 | 59,54 | +10,86 pp |
| EEGMAT (carga) | AUROC (%) | 87,48 | 90,34 | -2,86 pp |
| SSVEP-Nakanishi | BAcc (%) | 42,22 | 35,56 | +6,67 pp |
| Inner Speech | BAcc (%) | 27,41 | 26,54 | +0,88 pp |
| Media 14 tareas | Macro mean | 54,55 % | 53,06 % | +1,49 pp (8/14) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para el checkpoint (24,7 MB) más activaciones; en BF16 con `autocast` cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16 (RTX 4090, RTX 3090, A100, H100); también funciona en CPU, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, en cualquier modelo con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante); también en iGPU y en plataformas de borde tipo Jetson.
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder` del repositorio `thepiglab/pEEG`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales).
- Latencia y throughput: 2,14 ms por inferencia en 19 canales × 10 s en GPU; 2,96× el throughput de `v2_big`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v4-6M-Edge | 6,46 M | 4–30 s a 200 Hz | 54,55 % media 14 tareas; 95,64 % AUROC Siena | Uso responsable solo investigación | Hugging Face + GitHub |
| pEEG v2_big (ancla) | 51,1 M | no disponible | 53,06 % media 14 tareas; 97,86 % AUROC Siena | Uso responsable solo investigación | Repositorio thepiglab/pEEG |
| Otros modelos fundacionales EEG | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el ancla interno `v2_big` de la misma familia; no se dispone de datos de modelos fundacionales EEG de terceros (por ejemplo, LaBraM, BIOT o EEGPT) en el material consultado, por lo que la comparativa externa se marca como no disponible.

## Limitaciones y advertencias

- No es un dispositivo médico: la model card declara explícitamente que es un modelo de investigación e ingeniería, no apto para diagnóstico ni uso clínico.
- Licencia restrictiva: `peeg-responsible-use-research` limita el uso a investigación académica y evaluación no comercial; el uso comercial requiere autorización expresa del autor.
- Procedencia de datos: el corpus Pre-Quarantine Commercial-27 incluye un 0,42 % de un almacén auditivo verificado `CC BY-NC 4.0`, lo que refuerza la restricción no comercial.
- Sesgos de dominio: el rendimiento es desigual entre tareas; en Inner Speech (27,41 %), FACED (26,27 %) y BCIC-2a NA (30,11 %) los valores son cercanos al azar, lo que limita su uso en esas aplicaciones.
- Riesgo de sobreajuste a montajes frecuentes: aunque `ElectrodePE6D` es agnóstico al montaje, no se documenta el rendimiento en configuraciones de muy alta densidad o bipolares atípicas.
- Sin benchmarks `TEST`: todos los resultados son sobre `VAL`; los splits `TEST` permanecen sellados, por lo que las cifras pueden no reflejar el rendimiento en producción.
- Idiomas: no aplica, pero tampoco se documenta robustez ante artefactos no neuronales (movimiento, EMG, línea base) más allá del filtrado 0,3–75 Hz y el notch de red.
- Alucinación: no aplica en el sentido lingüístico, pero las representaciones pueden producir predicciones espurias en sujetos fuera de la distribución de entrenamiento (5.791 sujetos).
- Formato único: solo se distribuye checkpoint PyTorch; no hay versiones GGUF, ONNX ni quantizadas, lo que puede complicar el despliegue en algunos runtimes de borde.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-v4-6M-Edge
- Repositorio de código: https://github.com/thepiglab/pEEG
- Cita (BibTeX): Kieffer, M., Negoita, S., Kempa, E. (2026). *pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG*. https://github.com/thepiglab/pEEG
- Licencia: `LICENSE` dentro del repositorio de Hugging Face
- Configuración y evaluación: `config.json` y `bench_val_only.json` en el repositorio de Hugging Face
