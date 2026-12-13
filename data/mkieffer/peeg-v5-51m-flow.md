# mkieffer/pEEG-v5-51M-Flow

## Resumen

pEEG-v5-51M-Flow es un modelo fundacional para electroencefalografía de cuero cabelludo (EEG) desarrollado por el equipo de investigación pEEG (Max Kieffer, Serban Negoita y Edward Kempa). Se trata de un modelo de extracción de características y restauración generativa de forma de onda continua, entrenado de forma auto-supervisada sobre un corpus de 10.124 horas de EEG clínico. Su propósito es servir como codificador genérico ("backbone") que produzca representaciones útiles para múltiples tareas downstream de neurociencia y BCI (interfaz cerebro-computador) sin necesidad de reentrenamiento específico por tarea.

La arquitectura se denomina internamente PEEGFlow alt_full y combina predicción en el espacio `x` (JiT, clean-manifold), optimización matricial ortogonalizada NorMuon y un campo de flujo continuo de tipo OT-CFM (optimal transport conditional flow matching) a 200 Hz, con alineación iREPA a un profesor de 314,5M de parámetros. El checkpoint liberado tiene 51,12M de parámetros, `d_model=512`, profundidad 8 y 8 cabezas de atención, y procesa ventanas variables de 4 a 50 segundos sobre montajes de 2 a 128 o más canales.

Es relevante porque elimina la tokenización del EEG (trata la señal como forma de onda continua a 200 Hz), admite montajes arbitrarios 10-20, 10-10 y bipolares de forma zero-shot, y reporta una media estricta de 56,21% en 14 tareas de validación con ganancias notables en SSVEP y ERP-BCI. Su licencia es de uso responsable restringido a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow alt_full (transformer con predicción `x` JiT, NorMuon y flujo continuo OT-CFM a 200 Hz) |
| Parametros totales | 51,12 M (51,1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas variables de 4 a 50 s a 200 Hz; `patch_samples=100` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de señal EEG, no lingüístico) |
| Licencia | peeg-responsible-use-research (uso académico y evaluación no comercial) |
| Formato de pesos | `ckpt.pt` (checkpoint PyTorch), `config.json` |
| Dimensiones del backbone | `d_model=512`, `depth=8`, `n_heads=8` |
| Entrada | EEG a 200 Hz, banda 0,3-75 Hz con notch de red, normalizado `uV/100`, recortado a [-20, 20] |
| Canales | 2 a 128+ canales, montajes 10-20 / 10-10 / bipolares vía `ElectrodePE6D` |
| Throughput | 1,00x baseline (7,80 ms @ 19 canales x 10 s) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas con `d_model=512` y 8 cabezas que opera directamente sobre la forma de onda EEG muestreada a 200 Hz, sin tokenizador discreto. La innovación central es el uso de flow matching de transporte óptimo condicional (OT-CFM) que aprende un campo de velocidad continuo sobre la señal, lo que permite tanto la extracción de representaciones congeladas (`pooled`, `per_channel`) como la restauración generativa de la forma de onda. La predicción se realiza en el espacio `x` con el esquema JiT (clean-manifold), y la optimización usa NorMuon, una variante ortogonalizada del optimizador Muon. La incorporación de canales se hace mediante `ElectrodePE6D`, un embedding de posición de electrodo en 6D que permite generalizar a montajes no vistos.

El entrenamiento es auto-supervisado sobre el corpus pre-cuarentena "Commercial-27" de 10.124 horas de EEG clínico, con ventanas variables de 4 a 50 segundos y un protocolo de retención de sujetos con cero fuga (subject-disjoint). Se aplicó alineación iREPA de un solo profesor contra un modelo `v5a12` de 314,5M de parámetros. La receta interna se identifica como `w1_a0_ctrl_v5_51m`. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las horas y del porcentaje de datos de un almacén auditivo (0,42%) posteriormente verificado como CC BY-NC 4.0.

## Capacidades

- Extracción de características EEG congeladas para probes lineales: salidas `pooled` [B, 512] y `per_channel` [B, C, 512].
- Soporte zero-shot de montajes 10-20, 10-10 y bipolares arbitrarios de 2 a 128+ canales.
- Procesamiento de ventanas variables de 4 a 50 segundos a 200 Hz.
- Restauración generativa de forma de onda continua mediante flow matching.
- Decodificación de tareas de BCI: imaginación motora (BCIC-IV-2a, PhysioNet-MI), SSVEP, P300/ERP, habla interna.
- Clasificación de eventos EEG (TUEV), detección de crisis (Siena), sueño (HMC, Sleep-EDF), carga cognitiva (EEGMAT), afecto (FACED) e ICU (HMS-6).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un codificador de señal, no un modelo de lenguaje.
- Capacidades multilingües: no aplica.

## Casos de uso

- Decodificación de interfaces cerebro-computador: usar las representaciones `pooled` como entrada a un clasificador lineal para tareas de imaginación motora o SSVEP, aprovechando el 60,3% en SSVEP-Nakanishi y el 41,5% en BCIC-IV-2a reportados con probes congelados.
- Detección de eventos epilépticos y artefactos: el 58,5% de BAcc en TUEV permite integrar el codificador en pipelines de revisión automática de EEG clínico para priorizar segmentos anómalos.
- Estadificación del sueño: con 75,6% en HMC y 73,8% en Sleep-EDF, sirve como extractor de características para sistemas de scoring automático de sueño a partir de montajes reducidos.
- Monitorización de carga cognitiva en entornos de trabajo: el 90,1% de AUROC en EEGMAT lo hace adecuado para prototipos de neuroergonomía con evaluación no comercial.
- Investigación en afecto y ERP: el 29,0% en FACED y el 75,2% de AUROC en ERP-BCI permiten estudios de reconocimiento emocional y potenciales evocados con un backbone congelado.
- Restauración y aumentación de señal: el campo de flujo continuo permite generar o completar formas de onda EEG, útil para simulación de datos y aumentación en entrenamiento de modelos downstream.
- Estandarización de pipelines de investigación: al aceptar montajes arbitrarios sin reentrenamiento, facilita comparaciones entre laboratorios con configuraciones de electrodos distintas.

## Benchmarks y rendimiento

Resultados de probes lineales congelados (`TorchProbe` L2, 3 cabezas: `encoder_pooled`, `encoder_per_channel`, `encoder_pooled_time`) sobre splits `VAL` estrictos con retención de sujetos. Los splits `TEST` permanecen sellados.

| Benchmark | Metrica | pEEG-v5-51M-Flow (VAL) | v2_big (VAL) | Delta |
|---|---|---|---|---|
| HMS-6 (ICU) | BAcc (%) | 53,33 | 56,78 | -3,45 pp |
| TUEV (eventos) | BAcc (%) | 58,47 | 54,62 | +3,85 pp |
| Siena (crisis) | AUROC (%) | 93,40 | 97,86 | -4,47 pp |
| HMC (sueño) | BAcc (%) | 75,55 | 75,14 | +0,40 pp |
| Sleep-EDF | BAcc (%) | 73,84 | 74,13 | -0,29 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 41,49 | 38,28 | +3,22 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 29,87 | 28,40 | +1,47 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 46,02 | 45,62 | +0,40 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 33,23 | 34,10 | -0,87 pp |
| FACED (afecto) | BAcc (%) | 29,01 | 25,88 | +3,13 pp |
| ERP-BCI (P300) | AUROC (%) | 75,18 | 59,54 | +15,64 pp |
| EEGMAT (carga) | AUROC (%) | 90,07 | 90,34 | -0,27 pp |
| SSVEP-Nakanishi | BAcc (%) | 60,28 | 35,56 | +24,72 pp |
| Inner Speech | BAcc (%) | 27,19 | 26,54 | +0,66 pp |
| Media 14 tareas | Macro mean | 56,21% | 53,06% | +3,15 pp (9/14 victorias) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 195,1 MB en `ckpt.pt`; con 51,12M de parámetros, la inferencia en bf16 requiere del orden de 0,1-0,2 GB de pesos más activaciones, por lo que cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA y bf16; el ejemplo oficial usa autocast bf16 en CUDA. A100 y H100 no son necesarias para inferencia, pero pueden acelerar el procesamiento por lotes a gran escala.
- Cabe en GPU consumer: sí, en toda la gama RTX y equivalentes; también en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 7,80 ms por ventana de 19 canales x 10 s a 1,00x de throughput baseline (según la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v5-51M-Flow | 51,12M | 4-50 s a 200 Hz | 56,21% media 14 tareas (VAL) | responsible-use-research | Hugging Face |
| pEEG v2_big (ancla interna) | no disponible | no disponible | 53,06% media 14 tareas (VAL) | no disponible | no disponible |
| pEEG v5a12 (profesor) | 314,5M | 4-50 s | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas con otros modelos fundacionales de EEG externos (por ejemplo, de otras familias como LaBraM o BIOT); por tanto, la comparación se limita a las variantes internas de pEEG documentadas.

## Limitaciones y advertencias

- No es un dispositivo médico: la model card lo declara explícitamente como modelo de investigación e ingeniería, no apto para diagnóstico o uso clínico.
- Licencia restrictiva: peeg-responsible-use-research limita el uso a investigación académica y evaluación no comercial; el uso comercial requiere verificar los términos del archivo `LICENSE`.
- Corpus de entrenamiento pre-cuarentena: incluye un 0,42% de datos de un almacén auditivo posteriormente verificado como CC BY-NC 4.0, lo que refuerza la restricción no comercial.
- Riesgo de sobreajuste a los splits `VAL`: los `TEST` están sellados, por lo que las cifras reportadas no son comparables directamente con literatura que use `TEST`.
- Rendimiento desigual entre tareas: caídas respecto a v2_big en HMS-6 (-3,45 pp) y Siena (-4,47 pp), y valores bajos en Inner Speech (27,19%) y FACED (29,01%), lo que indica escasa fiabilidad en tareas de habla interna y afecto.
- Dependencia de normalización específica: requiere banda 0,3-75 Hz con notch de red, escala `uV/100` y recorte a [-20, 20]; desviarse de este preprocesado puede degradar las representaciones.
- Idiomas: no aplica, pero la cobertura de montajes y poblaciones depende del corpus clínico de entrenamiento, con posible sesgo demográfico y de configuración de electrodos.
- Sin datos publicados sobre cuantización, por lo que no se garantiza un despliegue en formatos distintos de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-v5-51M-Flow
- Repositorio de código: https://github.com/thepiglab/pEEG
- Licencia (archivo en el repo): LICENSE
- Configuración del modelo: config.json
- Resultados de evaluación: bench_val_only.json
- Checkpoint: ckpt.pt
