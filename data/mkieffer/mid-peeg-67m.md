# mkieffer/mid-pEEG-67M

## Resumen

mid-pEEG-67M es un codificador fundacional de EEG de cuero cabelludo desarrollado por el usuario mkieffer, orientado a la extraccion de caracteristicas (feature extraction) en neurociencia. El modelo toma senales EEG de cualquier montaje del sistema 10-20 (referencial o bipolar) muestreadas a 200 Hz y produce un vector de 512 dimensiones por canal, ademas de una representacion agregada de la ventana temporal.

El modelo se distribuye como un paquete `.npz` optimizado para inferencia rapida en navegador y CPU mediante un runtime en Rust y WebAssembly, con pesos en `f16` (115,23 MB) e `i8` (60,86 MB). El checkpoint completo de entrenamiento tiene 67,1 millones de parametros, mientras que la ruta de inferencia exportada contiene 56,1 millones. Se acompana de 13 cabezas lineales congeladas para tareas EEG abiertas como deteccion de crisis epilepticas, clasificacion de patrones en UCI, estadificacion del sueno e imagenes motoras.

Es relevante porque demuestra que un codificador de EEG de tamano medio puede ejecutarse en WebAssembly con latencias de cientos de milisegundos por ventana, lo que habilita prototipado y educacion en neurociencia sin infraestructura GPU dedicada. Es un modelo de investigacion, no un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `sr_v95` (Titans-v8 espacio-temporal) con rama Riemanniana SPD y rama espectral multibanda; `d_model = 512` |
| Parametros totales | 67,1 M (checkpoint completo de entrenamiento); 56,1 M (ruta de inferencia exportada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de entrada variables; ejemplos verificados de 10 s (19 canales), 10 s (16 canales), 30 s (4 canales) y 4 s (64 canales) |
| Tipos de cuantizacion | `f32` (referencia PyTorch), `f16` (matrices en float16), `i8` (int8 simetrico por fila con escalas float32) |
| Idiomas soportados | no disponible (modelo de senales, no de texto) |
| Licencia | `eegfm-responsible-use` (terminos de uso responsable) |
| Formato de pesos | `.npz` (bundles leidos por runtime Rust/WebAssembly); cabezas en JSON |

## Arquitectura y entrenamiento

El backbone `sr_v95` combina un preprocesado neurofisicamente equivariante, un backbone espacio-temporal Titans-v8 con `d_model = 512`, una rama Riemanniana de covarianza SPD (simetria definida positiva) y una rama espectral multibanda que se fusionan en una representacion de ventana de 512 dimensiones. La entrada son senales EEG a 200 Hz en unidades de 100 microvoltios acompanadas de coordenadas 6D de electrodos consultadas en un vocabulario de 95 canales. Las capas de prediccion de doble cabeza usadas solo en entrenamiento se omiten en la exportacion de inferencia.

El modelo se preentreno y entreno de forma multitarea unicamente con los splits de entrenamiento de un corpus de 14 conjuntos de datos EEG. Los splits de validacion y test de las 13 tareas de benchmark se mantuvieron estrictamente fuera tanto del entrenamiento del codificador como del ajuste de las cabezas lineales (solapamiento de sujetos en test = 0). CHB-MIT, ADFTD y NMT no formaron parte del corpus de entrenamiento multitarea.

## Capacidades

- Extraccion de caracteristicas EEG: un vector de 512 dimensiones por canal mas una embedding agregada de ventana.
- Soporte de montajes arbitrarios del sistema 10-20, tanto referenciales como bipolares.
- Procesado de senales a 200 Hz con coordenadas 6D de electrodos.
- Rama Riemanniana para geometria de matrices de covarianza SPD.
- Rama espectral multibanda para caracteristicas frecuenciales.
- 13 cabezas lineales congeladas para tareas downstream: deteccion de crisis (CHB-MIT, Siena, HMS), patrones en UCI (6 clases), descargas periodicas lateralizadas vs generalizadas, delta ritmica lateralizada, normal vs anormal (NMT), tipo de evento, estadificacion del sueno (HMC), Alzheimer vs demencia frontotemporal vs sano (ADFTD) e imagenes motoras (PhysioNet).
- Inferencia en navegador y CPU mediante Rust/WebAssembly con soporte SIMD y multihilo.
- No es un modelo generativo de texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Prototipado de investigacion en neurociencia: usar el codificador como extractor de caracteristicas congelado para entrenar clasificadores lineales sobre datos EEG propios, aprovechando que las cabezas de referencia ya validan el espacio de representacion en 13 tareas.
- Aplicaciones educativas en navegador: ejecutar el modelo en WebAssembly (i8, 60,86 MB) para demostrar conceptos de aprendizaje profundo en EEG sin instalacion de GPU ni Python.
- Deteccion de crisis epilepticas en investigacion retrospectiva: las cabezas `chbmit` (AUROC 1,000, balanced accuracy 0,988) y `siena` (AUROC 0,971) sirven como referencia para validar pipelines de senales antes de estudios clinicos.
- Analisis de patrones en UCI: la cabeza `hms6` clasifica seis patrones (crisis, LPD, GPD, LRDA, GRDA, otro) con balanced accuracy 0,608 y kappa 0,475 sobre 2.359 ventanas de test.
- Estadificacion del sueno: la cabeza `hmc` alcanza balanced accuracy 0,779 y kappa 0,720 sobre 5.760 ventanas, util para experimentos de polisomnografia automatizada.
- Investigacion en enfermedades neurodegenerativas: la cabeza `adftd` distingue Alzheimer, demencia frontotemporal y sano con balanced accuracy 0,527 (kappa 0,321), adecuada como linea base en estudios exploratorios.
- Interfaz cerebro-computadora en imagenes motoras: la cabeza `physionet_mi` clasifica 4 clases con balanced accuracy 0,527 (kappa 0,369) sobre 1.803 ventanas, util como punto de partida para pipelines BCI.
- Despliegue en entornos con recursos limitados: la latencia de 275 ms por ventana con 8 hilos en WebAssembly permite procesamiento casi en tiempo real en CPU sin GPU.

## Benchmarks y rendimiento

Resultados de las 13 cabezas lineales congeladas sobre sujetos de test estrictamente reservados:

| Cabeza | Tarea | Clases | Resultado en test | Ventanas de test |
|---|---|---|---|---|
| `chbmit` | Crisis vs fondo, CHB-MIT (ninos) | 2 | AUROC 1,000; balanced accuracy 0,988 | 675 |
| `siena` | Crisis vs fondo, Siena Scalp EEG | 2 | AUROC 0,971; balanced accuracy 0,920 | 686 |
| `hms_seizure` | Crisis vs otros patrones, HMS (UCI) | 2 | AUROC 0,840; balanced accuracy 0,749 | 2.359 |
| `hms6` | Patron UCI (6 clases), HMS | 6 | balanced accuracy 0,608; kappa 0,475; KL 0,804 | 2.359 |
| `hms_lat_pd` | Descargas periodicas lateralizadas vs generalizadas, HMS | 2 | AUROC 0,965; balanced accuracy 0,919 | 607 |
| `hms_lat_rda` | Delta ritmica lateralizada vs generalizada, HMS | 2 | AUROC 0,894; balanced accuracy 0,805 | 452 |
| `nmt_abnormal` | Normal vs anormal, NMT | 2 | AUROC 0,747; balanced accuracy 0,706 | 642 |
| `nmt_event` | Evento vs fondo, NMT | 2 | AUROC 0,839; balanced accuracy 0,746 | 1.252 |
| `nmt_event_side` | Evento izquierdo vs derecho, NMT | 2 | AUROC 0,680; balanced accuracy 0,650 | 30 |
| `nmt_event_type` | Tipo de evento, NMT | 5 | balanced accuracy 0,503; kappa 0,453 | 703 |
| `hmc` | Estadio de sueno, HMC | 5 | balanced accuracy 0,779; kappa 0,720 | 5.760 |
| `adftd` | Alzheimer vs DFT vs sano | 3 | balanced accuracy 0,527; kappa 0,321 | 1.800 |
| `physionet_mi` | Imagenes motoras, PhysioNet | 4 | balanced accuracy 0,527; kappa 0,369 | 1.803 |

Paridad numerica frente a PyTorch float32 en 4 montajes estandar:

| Formato | Minimo coseno vs PyTorch | Max delta test score vs f16 | Max delta prob. clase |
|---|---|---|---|
| `f32` | 1,00000000 | — | — |
| `f16` | 1,0000000 | 0,0000 (referencia) | — |
| `i8` | 0,999965 | 0,0150 | 0,043 |

Latencia mediana en WebAssembly (i8, 19 canales x 10 s, Node 22 V8 sobre x86-64): 1.149 ms por ventana en modo monohilo SIMD; 446 ms con 4 hilos y 275 ms con 8 hilos. Memoria WebAssembly: 90-114 MB.

## Requisitos de hardware

- Inferencia en CPU: viable gracias al runtime Rust/WebAssembly; latencias de 275-1.149 ms por ventana segun hilos.
- Memoria: 90-114 MB en WebAssembly con pesos `i8`; el bundle `i8` ocupa 60,86 MB y el `f16` 115,23 MB.
- GPU: no se requiere GPU; no hay datos publicados de aceleracion GPU en la informacion disponible.
- Cabe en cualquier equipo consumer, incluido navegador, con los bundles `i8` o `f16`.
- Opciones de despliegue: runtime Rust/WebAssembly (`meta.arch = "sr_v95"`), PyTorch para referencia float32.
- Throughput estimado: aproximadamente 0,9 a 3,6 ventanas por segundo por hilo efectivo segun configuracion multihilo.
- Encoders destilados alternativos en la misma linea: `piglet-pEEG` (1,0 M, 1,2 MB int8) y `smol-pEEG` (4,9 M, 5,1 MB int8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| mid-pEEG-67M | 56,1 M inferencia / 67,1 M entrenamiento | Ventanas EEG a 200 Hz, montajes 10-20 | `eegfm-responsible-use` | Hugging Face, formato `.npz` |
| piglet-pEEG | 1,0 M | misma linea browser-ready | no disponible en la informacion | Hugging Face, 1,2 MB int8 |
| smol-pEEG | 4,9 M | misma linea browser-ready | no disponible en la informacion | Hugging Face, 5,1 MB int8 |

No se dispone de datos de benchmarks de los encoders destilados en la informacion proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- No es un dispositivo medico: no debe usarse para diagnostico, triaje, tratamiento ni decisiones clinicas. Las puntuaciones de benchmark son retrospectivas y no establecen validez clinica.
- La generalizacion puede degradarse en hardware, montajes, configuraciones de muestreo o poblaciones distintas de los corpus de entrenamiento.
- La tarea `nmt_event_side` solo tiene 30 ventanas de test, insuficiente para una evaluacion fiable.
- Las tareas de menor rendimiento (`adftd` balanced accuracy 0,527; `physionet_mi` 0,527; `nmt_event_type` 0,503) estan cerca del azar y no deben interpretarse como capacidad clinica.
- La licencia `eegfm-responsible-use` permite uso, modificacion y redistribucion con fines de investigacion y comerciales, pero prohibe re-identificar individuos a partir de EEG o vincular EEG a identidades; existen restricciones adicionales de vigilancia en los terminos (texto truncado en la informacion).
- No se incluyen grabaciones EEG en el repositorio.
- El modelo no es generativo: no produce texto ni respuestas conversacionales; solo embeddings y predicciones de las cabezas lineales.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/mid-pEEG-67M
- Encoder destilado `piglet-pEEG`: https://huggingface.co/mkieffer/piglet-pEEG
- Encoder destilado `smol-pEEG`: https://huggingface.co/mkieffer/smol-pEEG
