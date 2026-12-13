# mkieffer/pEEG-v4-88M-MoE

## Resumen

pEEG-v4-88M-MoE es un modelo fundacional de representación para electroencefalografía (EEG) de cuero cabelludo, desarrollado por el grupo thepiglab (Max Kieffer, Serban Negoita, Edward Kempa). No es un modelo generativo de texto: es un codificador que transforma señales EEG multicanal en embeddings, pensado para extracción de características y evaluación mediante sondas lineales congeladas en tareas clínicas y de neurociencia. Su relevancia radica en que unifica arquitecturas de atención lineal (BiGDN) con mezcla de expertos dispersa (SparseSwiGLUMoE) para escalar a montajes de hasta 128 canales y ventanas largas sin el coste cuadrático de la atención estándar.

El checkpoint contiene 87,36 millones de parámetros totales, con un backbone de 8 capas, dimensión 512 y 8 cabezas de atención, operando sobre EEG a 200 Hz con parches de 100 muestras. Incorpora acondicionamiento de montaje arbitrario mediante `ElectrodePE6D`, lo que permite usar el modelo zero-shot con montajes 10-20, 10-10 o bipolares de entre 2 y más de 128 canales. Según la model card, obtiene una media macro de 55,36 % en 14 tareas evaluadas sobre splits de validación estrictos, con 9 victorias frente a su ancla anterior `v2_big`.

La licencia es de uso responsable restringido a investigación académica y evaluación no comercial (`peeg-responsible-use-research`), y el propio autor lo declara explícitamente como modelo de investigación e ingeniería, no como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PEEGFlow v4 BiGDN + Block AttnRes + SparseSwiGLUMoE (1S+2/8R) |
| Parámetros totales | 87,36 M (checkpoint de 333,4 MB) |
| Parámetros activos | no disponible (el autor indica "1S+2/8R" pero no publica el recuento de parámetros activos) |
| Longitud de contexto | no disponible en número de tokens; admite ventanas de al menos 60 s a 200 Hz con 128 canales en los benchmarks reportados |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (señal EEG); no disponible |
| Licencia | `peeg-responsible-use-research` (uso responsable, solo investigación y evaluación no comercial) |
| Formato de pesos | PyTorch (`ckpt.pt`), compatible con `eegfm.eval.run.load_encoder` |

Otras especificaciones: `d_model=512`, `depth=8`, `n_heads=8`, `patch_samples=100`; entrada a 200 Hz con filtro paso banda 0,3–75 Hz, notch de red, normalización `uV/100` y recorte a `[-20, 20]`; montajes arbitrarios de 2–128+ canales vía `ElectrodePE6D`.

## Arquitectura y entrenamiento

El modelo combina tres piezas: BiGDN como bloque de atención lineal en tiempo, `Block AttnRes` como mecanismo de atención residual por bloques y una capa `SparseSwiGLUMoE` con enrutamiento disperso (la notación "1S+2/8R" sugiere 1 experto compartido y 2 de 8 enrutados, aunque el autor no detalla el recuento exacto). El backbone procesa parches de 100 muestras a 200 Hz, es decir, 0,5 s por parche, y proyecta la señal a una dimensión latente de 512. La inclusión de `flow_log_std_cond` indica que el checkpoint se destiló desde un modelo mayor, `v4t5` de 314 M, bajo un esquema de flow matching con condicionamiento de log-varianza.

El entrenamiento es auto-supervisado sobre un corpus pre-cuarentena denominado "Commercial-27", con un holdout unificado de 5.791 sujetos y protocolo de cero fugas entre sujetos (subject-disjoint). El autor indica que solo el 0,42 % del almacén upstream tiene licencia `-NC`. No se detalla el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplica en un codificador). La innovación destacable es el acondicionamiento de montaje arbitrario mediante `ElectrodePE6D`, que permite generalizar a configuraciones de electrodos no vistas durante el entrenamiento.

## Capacidades

- Extracción de embeddings EEG: salida `pooled` de 512 dimensiones por ventana y `per_channel` de `[B, C, 512]` por electrodo.
- Acondicionamiento zero-shot de montajes arbitrarios 10-20, 10-10 y bipolares, de 2 a más de 128 canales.
- Procesamiento de ventanas largas de alta densidad (evaluado a 128 canales × 60 s) con escalado lineal en tiempo, más rápido que una alternativa cuadrática de 51 M.
- Evaluación mediante sondas lineales congeladas (`TorchProbe`, regresión logística L2) sobre tres cabezas: `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`.
- Soporte de tareas clínicas y de neurociencia: detección de eventos, crisis epilépticas, estadificación del sueño, imaginación motora, potenciales evocados P300, SSVEP, carga cognitiva y afecto.
- No soporta tool calling, agentes, generación de texto, visión ni audio; no es un modelo de lenguaje.
- No se documentan capacidades multilingües (no aplica) ni modo de razonamiento explícito.

## Casos de uso

- Detección de eventos epileptiformes en monitorización continua: el modelo alcanza 59,96 % de BAcc en TUEV y 96,77 % de AUROC en Siena, por lo que puede usarse como extractor congelado y sonda lineal para triaje de segmentos con actividad anómala antes de revisión humana.
- Estadificación automática del sueño: con 75,15 % de BAcc en HMC y 73,91 % en Sleep-EDF, es adecuado para pipelines de scoring nocturno donde se necesita un codificador ligero que procese noches completas por epochs.
- Interfaces cerebro-computador basadas en imaginación motora: 42,10 % de BAcc en BCIC-IV-2a y 47,23 % en PhysioNet-MI a 64 canales lo sitúan como base para decodificadores en tiempo real con calibración mínima.
- Sistemas P300 para comunicación asistida: 73,72 % de AUROC en ERP-BCI permite construir speller BCIs con un codificador preentrenado y una sonda ligera por usuario.
- Evaluación de carga cognitiva en entornos operativos: 90,52 % de AUROC en EEGMAT lo hace útil para monitorización de fatiga o carga mental en cabinas, simuladores o puestos de control.
- Análisis de SSVEP para selección de objetivos: 48,33 % de BAcc en SSVEP-Nakanishi sirve como extractor en paradigmas de frecuencia codificada con montajes occipitales reducidos.
- Investigación en afecto y estados internos: 26,62 % de BAcc en FACED y 25,66 % en Inner Speech son valores bajos, pero permiten usar el modelo como línea base reproducible para estudiar representaciones de emoción y habla interna.
- Preentrenamiento congelado para nuevos datasets: al aceptar montajes arbitrarios y ventanas largas, se puede aplicar zero-shot a cohortes con configuraciones de electrodos no vistas y entrenar solo una sonda logística.

## Benchmarks y rendimiento

Resultados estrictos sobre splits `VAL` con sondas lineales congeladas (los splits `TEST` permanecen sellados). Las deltas se miden frente al ancla `pEEG v2_big` (53,06 %).

| Benchmark | Métrica | pEEG-v4-88M-MoE (VAL) | v2_big (VAL) | Δ vs v2_big |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 53,83 | 56,78 | -2,95 pp |
| TUEV (eventos) | BAcc (%) | 59,96 | 54,62 | +5,34 pp |
| Siena (crisis) | AUROC (%) | 96,77 | 97,86 | -1,09 pp |
| HMC (sueño) | BAcc (%) | 75,15 | 75,14 | +0,01 pp |
| Sleep-EDF | BAcc (%) | 73,91 | 74,13 | -0,22 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 42,10 | 38,28 | +3,83 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 29,73 | 28,40 | +1,33 pp |
| PhysioNet-MI (64 ch) | BAcc (%) | 47,23 | 45,62 | +1,61 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 31,49 | 34,10 | -2,61 pp |
| FACED (afecto) | BAcc (%) | 26,62 | 25,88 | +0,74 pp |
| ERP-BCI (P300) | AUROC (%) | 73,72 | 59,54 | +14,18 pp |
| EEGMAT (carga) | AUROC (%) | 90,52 | 90,34 | +0,18 pp |
| SSVEP-Nakanishi | BAcc (%) | 48,33 | 35,56 | +12,78 pp |
| Inner Speech | BAcc (%) | 25,66 | 26,54 | -0,88 pp |
| Media 14 tareas | Macro mean | 55,36 % | 53,06 % | +2,30 pp (9/14 victorias) |

No se han publicado comparaciones con modelos externos a la familia pEEG en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 333,4 MB en fp32; en bfloat16 ronda los 175 MB de pesos, más activaciones. Para lotes pequeños y ventanas de 10 s a 19 canales cabe holgadamente en 2-4 GB de VRAM.
- Para el caso de alta densidad reportado (128 canales × 60 s), las activaciones dominan el consumo; se recomienda al menos 16-24 GB de VRAM para lotes moderados.
- GPU recomendadas: RTX 4090, A100 y H100 para los escenarios de 128 canales y ventanas largas; RTX 3060/4060 o incluso CPU son suficientes para ventanas cortas y pocos canales.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más para los casos habituales de 19-64 canales y ventanas de 10-30 s.
- Opciones de despliegue: PyTorch nativo mediante el paquete `thepiglab/pEEG` (`eegfm.eval.run.load_encoder`), con autocast bfloat16 en CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador EEG).
- Latencia y throughput: el autor afirma escalado lineal en tiempo y ser más rápido que una alternativa cuadrática de 51 M en 128 canales × 60 s, pero no publica cifras absolutas de latencia ni de muestras por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v4-88M-MoE | 87,36 M | EEG 200 Hz, 2-128+ canales, ventanas largas | Media 55,36 % en 14 tareas VAL | `peeg-responsible-use-research` (no comercial) | Hugging Face, repo 0,3 GB |
| pEEG v2_big (ancla interna) | no disponible | EEG multicanal | Media 53,06 % en 14 tareas VAL | misma familia | referenciado en la model card |
| pEEG v4t5 (modelo profesor) | 314 M | EEG multicanal | no disponible | misma familia | no distribuido en este repo |
| Alternativa cuadrática de 51 M | 51 M | EEG 128 canales × 60 s | más lenta que pEEG v4 según el autor | no disponible | no disponible |

No se dispone de comparaciones con modelos fundacionales EEG externos (por ejemplo, de otras familias publicadas) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara explícitamente como modelo de investigación e ingeniería; no debe usarse para diagnóstico ni decisión clínica.
- Licencia restrictiva: `peeg-responsible-use-research` limita el uso a investigación académica y evaluación no comercial; el uso comercial requiere acuerdo aparte.
- Los benchmarks se reportan solo sobre `VAL`; los splits `TEST` están sellados, por lo que las cifras no son directamente comparables con literatura que reporte `TEST`.
- Rendimiento desigual: pierde frente a `v2_big` en HMS-6 (-2,95 pp), PhysMI NA (-2,61 pp), Siena (-1,09 pp) e Inner Speech (-0,88 pp); las tareas de afecto y habla interna rondan el azar (26,62 % y 25,66 % de BAcc).
- El corpus de preentrenamiento es "pre-cuarentena Commercial-27" con un 0,42 % de almacén upstream `-NC`; el autor no redistribuye grabaciones crudas, pero la procedencia de los datos exige revisión legal antes de uso industrial.
- No se documentan sesgos por subpoblación, calibración por sujeto ni robustez ante artefactos (movimiento, EMG, impedancia alta); la normalización fija `uV/100` y el recorte a `[-20, 20]` pueden degradar señales de amplitud atípica.
- Sin cuantizaciones publicadas (GGUF, AWQ, etc.) ni soporte declarado en runtimes de inferencia estándar; el despliegue depende del paquete `thepiglab/pEEG`.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en detección de eventos y crisis al usar sondas lineales sobre embeddings.
- El recuento de parámetros activos del MoE no se publica, lo que impide estimar con precisión el coste real de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v4-88M-MoE
- Repositorio de código: https://github.com/thepiglab/pEEG
- Licencia de uso responsable: https://huggingface.co/mkieffer/pEEG-v4-88M-MoE/blob/main/LICENSE
- Configuración del modelo: https://huggingface.co/mkieffer/pEEG-v4-88M-MoE/blob/main/config.json
- Resultados de evaluación VAL: https://huggingface.co/mkieffer/pEEG-v4-88M-MoE/blob/main/bench_val_only.json
- Checkpoint: https://huggingface.co/mkieffer/pEEG-v4-88M-MoE/blob/main/ckpt.pt
