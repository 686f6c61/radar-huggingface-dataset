# mkieffer/pEEG-v5-314M-XL

## Resumen

pEEG-v5-314M-XL es un codificador fundacional (*encoder*) para electroencefalografía (EEG) de scalp, desarrollado por mkieffer (thepiglab) dentro de la familia pEEG v5. Se trata de un modelo auto-supervisado basado en la arquitectura Fast-JEPA con backbone EEGV2 de 2 Hz, disenado para extraer representaciones (embeddings) de senales EEG en lugar de generar texto. Resuelve el problema de disponer de un extractor de caracteristicas generalista y reutilizable que funcione sobre practicamente cualquier montaje de electrodos (2-128+ canales, 10-20, 10-10 o bipolar) sin reentrenamiento.

El checkpoint total tiene 314,53 M de parametros (279,2 M en el encoder de inferencia), con `d_model=1280`, profundidad 14 y 20 cabezas de atencion. Procesa EEG a 200 Hz y produce embeddings de 1280 dimensiones por canal y agregados (*pooled*). Es relevante porque unifica rendimiento clinico y generalista: alcanza un 55,92 % de media estricta en 14 tareas de validacion (probes lineales congelados), superando en 2,87 puntos porcentuales a la version anterior v2_big y siendo 1,96x mas rapido.

Se distribuye bajo una licencia de uso responsable restringida a investigacion academica y evaluacion no comercial. No es un dispositivo medico y no se redistribuyen grabaciones clinicas crudas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EEGV2 Fast-JEPA 2 Hz XL (transformer JEPA, d=1280, L=14, n_heads=20, patch_samples=100) |
| Parametros totales | 314,53 M (checkpoint); 279,2 M en el encoder de inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; entrada de ejemplo 10 s a 200 Hz (2000 muestras), soporta montajes de 2-128+ canales |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en punto flotante) |
| Idiomas soportados | No aplica (modelo de senal EEG, no de lenguaje) |
| Licencia | peeg-responsible-use-research (uso responsable, solo investigacion academica y evaluacion no comercial) |
| Formato de pesos | PyTorch (`ckpt.pt`, 1199,9 MB) + `config.json` |

## Arquitectura y entrenamiento

El modelo emplea una familia Fast-JEPA (Joint Embedding Predictive Architecture) adaptada a series temporales EEG, con backbone EEGV2. La senal de entrada se normaliza (`uV / 100`, recorte a `[-20, 20]`, paso banda 0,3-75 Hz y notch de red) y se procesa a 200 Hz. La representacion de electrodos se realiza mediante `ElectrodePE6D`, que permite codificar montajes arbitrarios de 2 a 128+ canales sin reentrenar. Produce dos salidas: `pooled` (vector de 1280 dims por muestra) y `per_channel` (1280 dims por canal).

El entrenamiento es auto-supervisado, desde cero, con lotes grandes (b=128) usando el optimizador NorMuon, objetivo EMA-JEPA combinado con SIGReg y una supervision espectral suave (`spec_weight=0.04`). Se entreno sobre el corpus "Commercial-27" pre-cuarentena bajo un protocolo de holdout sin fuga de sujetos que abarca 5.791 sujetos, con particiones TEST selladas. El modelo actua como profesor congelado (REPA teacher) para los modelos de flujo continuo de v5/v6.

## Capacidades

- Extraccion de caracteristicas EEG: genera embeddings agregados (1280 dims) y por canal para cualquier montaje de 2-128+ electrodos.
- Generalizacion de montaje cero-shot: soporta disposiciones 10-20, 10-10 y bipolares sin reentrenamiento.
- Transferencia a tareas clinicas y cognitivas mediante probes lineales congelados (clasificacion de sueno, crisis, eventos, carga mental, BCI).
- Procesamiento de senal temporal a 200 Hz con paso banda y notch integrados en el preprocesado esperado.
- Salida lista para *feature extraction* en pipelines de aprendizaje supervisado aguas abajo.
- No dispone de tool calling, agentes, generacion de texto ni capacidades multilingues: es un encoder de senal, no un modelo generativo de lenguaje.

## Casos de uso

- Deteccion de crisis epilepticas: usar los embeddings `pooled` como entrada a un clasificador lineal para la tarea Siena (AUROC 97,53 %), adecuado por su alto rendimiento en validacion.
- Monitorizacion de sueno: extraer caracteristicas por epoca para clasificar fases de sueno (HMC 74,87 %, Sleep-EDF 74,45 %) en estudios de polisomnografia.
- BCI basada en imaginacion motora: alimentar un decodificador con embeddings para BCIC-IV-2a (41,94 %) en prototipos de interfaz cerebro-computadora.
- Deteccion de potenciales evocados P300: usar los embeddings como base para sistemas ERP-BCI (AUROC 71,06 %), util en paradigmas de seleccion.
- Analisis de carga cognitiva: clasificar niveles de esfuerzo mental (EEGMAT, AUROC 89,85 %) en entornos de evaluacion de operadores.
- Investigacion en afecto y estados internos: emplear representaciones para tareas de afecto (FACED 28,23 %) o habla interna (Inner Speech 30,26 %) como punto de partida experimental.
- Preentrenamiento y destilacion: servir como profesor congelado (REPA) para entrenar modelos de flujo continuo en nuevos corpus EEG.

## Benchmarks y rendimiento

Resultados estrictos sobre particiones VAL (probes lineales congelados, TEST sellado), comparados con el ancla v2_big (53,06 %):

| Benchmark | Metrica | pEEG-v5-314M-XL (VAL) | v2_big (VAL) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 55,63 | 56,78 | -1,16 pp |
| TUEV (eventos) | BAcc (%) | 62,11 | 54,62 | +7,49 pp |
| Siena (crisis) | AUROC (%) | 97,53 | 97,86 | -0,33 pp |
| HMC (sueno) | BAcc (%) | 74,87 | 75,14 | -0,27 pp |
| Sleep-EDF | BAcc (%) | 74,45 | 74,13 | +0,32 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 41,94 | 38,28 | +3,66 pp |
| BCIC-2a NA (4-40Hz) | BAcc (%) | 29,40 | 28,40 | +1,00 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 47,05 | 45,62 | +1,43 pp |
| PhysMI NA (4-40Hz) | BAcc (%) | 32,19 | 34,10 | -1,91 pp |
| FACED (afecto) | BAcc (%) | 28,23 | 25,88 | +2,35 pp |
| ERP-BCI (P300) | AUROC (%) | 71,06 | 59,54 | +11,52 pp |
| EEGMAT (carga) | AUROC (%) | 89,85 | 90,34 | -0,49 pp |
| SSVEP-Nakanishi | BAcc (%) | 48,33 | 35,56 | +12,78 pp |
| Inner Speech | BAcc (%) | 30,26 | 26,54 | +3,73 pp |
| Media 14 tareas | Macro mean | 55,92 % | 53,06 % | +2,87 pp (9/14 victorias) |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1199,9 MB; en bfloat16 el encoder de inferencia (279,2 M) requiere del orden de 0,6 GB de pesos, mas activaciones segun tamano de lote y numero de canales.
- GPU recomendadas: cualquier GPU con soporte bfloat16; el ejemplo oficial usa autocast bf16 en CUDA. Una RTX 4090 o superior es holgada; tambien funciona en CPU.
- Cabe en GPU de consumo: si, dado el reducido tamano del encoder.
- Opciones de despliegue: PyTorch via `thepiglab/pEEG` (`eegfm.eval.run.load_encoder`); no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplican a un encoder de senal).
- Throughput: 3,56 ms por muestra de 19 canales x 10 s, 1,96x mas rapido que v2_big en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|
| pEEG-v5-314M-XL | 314,53 M (279,2 M inferencia) | 200 Hz, 2-128+ canales | Media 14 tareas 55,92 % (VAL) | Uso responsable, solo investigacion |
| pEEG v2_big | 51 M | EEG multi-canal | Media 14 tareas 53,06 % (VAL) | Uso responsable |
| Otros modelos EEG fundacionales | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: los resultados son de investigacion y no deben usarse para diagnostico clinico.
- Licencia restringida a investigacion academica y evaluacion no comercial; el uso comercial requiere autorizacion expresa.
- Particiones TEST selladas: el rendimiento real fuera de validacion puede diferir; los numeros son sobre VAL.
- Algunas tareas muestran degradacion frente a v2_big (HMS-6, Siena, HMC, PhysMI NA, EEGMAT).
- Depende de un preprocesado concreto (200 Hz, paso banda 0,3-75 Hz, notch, normalizacion `uV/100`, recorte `[-20,20]`); desviarse puede degradar los embeddings.
- No genera texto ni soporta razonamiento, tool calling ni agentes; su uso es exclusivamente como extractor de caracteristicas.
- Riesgo de sesgo por composicion del corpus de entrenamiento (Commercial-27), no documentado en detalle.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-v5-314M-XL
- Repositorio de codigo: https://github.com/thepiglab/pEEG
- Licencia: https://huggingface.co/mkieffer/pEEG-v5-314M-XL/blob/main/LICENSE
- Cita (BibTeX): incluida en la model card (kieffer2026peeg)
