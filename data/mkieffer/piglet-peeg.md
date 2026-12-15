# mkieffer/piglet-pEEG

## Resumen

piglet-pEEG es un codificador de EEG de cuero cabelludo ultraligero desarrollado por mkieffer, con 1,01 millones de parámetros (1.007.560) y destilado del conjunto de profesores pEEG v9.5 (650M y 314M). Su objetivo es la extracción de características en tiempo real en navegador y dispositivos edge, procesando montajes EEG del sistema 10-20 a 200 Hz y produciendo un vector de 128 dimensiones por ventana, además de embeddings por canal.

El modelo se distribuye en formato `.npz` con pesos en float16 e int8, y está pensado para ejecutarse en un runtime de Rust/WebAssembly. Incluye 13 cabezas lineales congeladas para tareas EEG abiertas (detección de crisis, estadificación del sueño, detección de eventos, etc.). Es un modelo de investigación, no un dispositivo médico, y su licencia es de uso responsable.

Su relevancia radica en demostrar que un codificador EEG de calidad razonable puede ejecutarse en WebAssembly con latencias de 20-51 ms por ventana y un consumo de memoria de 5-20 MB, lo que habilita aplicaciones de neurociencia en navegador sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional espaciotemporal + transformer compacto (`distill_v10`, tier piglet) con condicionamiento de canal por coordenadas y RMSNorm |
| Parametros totales | 1.007.560 (1,01M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de ejemplo: 4-30 s a 200 Hz según montaje) |
| Tipos de cuantizacion | f16 (float16 con matrices cuantizadas), i8 (int8 simétrico por fila con escalas float32) |
| Idiomas soportados | No disponible (modelo de señales EEG, no de texto) |
| Licencia | eegfm-responsible-use (términos de uso responsable) |
| Formato de pesos | `.npz` (float16 e int8), leído por runtime Rust/WebAssembly; `meta.arch = "distill_v10"` |

## Arquitectura y entrenamiento

El backbone `distill_v10` en tier piglet es un encoder convolucional espaciotemporal y transformer compacto con `d_model = 128`. La entrada es EEG de cuero cabelludo a 200 Hz en unidades de 100 µV, con coordenadas de electrodo 6D obtenidas de un vocabulario de 95 canales. La salida incluye embeddings por canal y un embedding de ventana de 128 dimensiones obtenido por pooling.

El modelo se destiló del conjunto de profesores pEEG v9.5 (650M y 314M) utilizando únicamente los splits de entrenamiento de un corpus multi-tarea de 21 datasets EEG. Todos los sujetos de validación y test fueron excluidos estrictamente de la destilación y del ajuste de las cabezas lineales posteriores (solapamiento de sujetos en test = 0). No se menciona RLHF ni DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Extracción de características de EEG de cuero cabelludo en montajes 10-20 (referencial o bipolar) a 200 Hz.
- Producción de un embedding de 128 dimensiones por ventana y embeddings por canal.
- 13 cabezas lineales congeladas para tareas EEG: detección de crisis (CHB-MIT, Siena, HMS), patrones ICU (6 clases), descargas periódicas lateralizadas, detección de eventos NMT, estadificación del sueño (HMC, 5 clases), Alzheimer vs. demencia frontotemporal vs. sano (ADFTD), y motor imagery (PhysioNet).
- Inferencia en WebAssembly con paridad verificada frente a PyTorch float32 (coseno mínimo 0.999951 en i8).
- Ejecución multihilo en WebAssembly (`mt`, 4/8 hilos) con resultados bit-idénticos a `simd` mono-hilo.
- No soporta tool calling, agentes, ni capacidades multilingües (no es un modelo de texto).

## Casos de uso

- Detección de crisis en investigación clínica retrospectiva: usar la cabeza `chbmit` (AUROC 0.990) o `siena` (AUROC 0.916) para clasificar ventanas de EEG como crisis vs. fondo en estudios de validación, no para decisiones clínicas.
- Estadificación del sueño en aplicaciones de investigación: la cabeza `hmc` (balanced accuracy 0.707, kappa 0.647) permite clasificar ventanas en 5 fases de sueño sobre registros HMC, integrándose en pipelines de análisis offline.
- Monitorización EEG en navegador: el runtime WebAssembly con latencia de 51 ms (mono-hilo) o 21 ms (multihilo) por ventana de 19 canales × 10 s permite prototipos interactivos de visualización y análisis en el navegador sin servidor.
- Extracción de características para modelos downstream: los embeddings de 128 dimensiones por ventana sirven como entrada a clasificadores propios en tareas de neurociencia, evitando entrenar codificadores desde cero.
- Investigación en motor imagery: la cabeza `physionet_mi` (balanced accuracy 0.350, kappa 0.133, apenas por encima del azar) puede usarse como línea base para comparar mejoras en decodificación de imaginación motora.
- Clasificación de patrones ICU: las cabezas `hms6`, `hms_lat_pd` y `hms_lat_rda` permiten estudiar patrones de crisis y descargas en registros de cuidados intensivos, con la advertencia de que `hms6` obtiene balanced accuracy 0.461 (cerca del azar para 6 clases).
- Educación en neurociencia computacional: el modelo y sus cabezas sirven para enseñar destilación de conocimiento, cuantización int8 y despliegue WebAssembly en un caso real de señales biomédicas.

## Benchmarks y rendimiento

Resultados de las 13 cabezas lineales congeladas sobre sujetos de test estrictamente reservados:

| Cabeza | Tarea | Clases | Resultado en test | Ventanas de test |
|---|---|---|---|---|
| `chbmit` | Crisis vs. fondo, CHB-MIT (niños) | 2 | AUROC 0.990, balanced accuracy 0.947 | 675 |
| `siena` | Crisis vs. fondo, Siena Scalp EEG | 2 | AUROC 0.916, balanced accuracy 0.869 | 686 |
| `hms_seizure` | Crisis vs. otros patrones, HMS (ICU) | 2 | AUROC 0.768, balanced accuracy 0.682 | 2.359 |
| `hms6` | Patrón ICU (6 clases), HMS | 6 | balanced accuracy 0.461, kappa 0.323, KL a votos de expertos 1.064 | 2.359 |
| `hms_lat_pd` | Descargas periódicas lateralizadas vs. generalizadas, HMS | 2 | AUROC 0.863, balanced accuracy 0.771 | 607 |
| `hms_lat_rda` | Delta rítmico lateralizado vs. generalizado, HMS | 2 | AUROC 0.648, balanced accuracy 0.630 | 452 |
| `nmt_abnormal` | Normal vs. anormal, NMT | 2 | AUROC 0.715, balanced accuracy 0.651 | 642 |
| `nmt_event` | Evento vs. fondo, NMT | 2 | AUROC 0.810, balanced accuracy 0.726 | 1.252 |
| `nmt_event_side` | Evento izquierdo vs. derecho, NMT | 2 | AUROC 0.465, balanced accuracy 0.475 | 30 |
| `nmt_event_type` | Tipo de evento, NMT | 5 | balanced accuracy 0.411, kappa 0.452 | 703 |
| `hmc` | Fase de sueño, HMC | 5 | balanced accuracy 0.707, kappa 0.647 | 5.760 |
| `adftd` | Alzheimer vs. demencia frontotemporal vs. sano | 3 | balanced accuracy 0.553, kappa 0.351 | 1.800 |
| `physionet_mi` | Motor imagery, PhysioNet | 4 | balanced accuracy 0.350, kappa 0.133 | 1.803 |

Paridad y velocidad frente a PyTorch float32 (4 montajes: 19×10 s 10-20 referencial, 16×10 s CHB-MIT bipolar, 4×30 s HMC sueño, 64×4 s PhysioNet motor imagery):

| Formato | Coseno mínimo a PyTorch | Máx. \|Δ score\| vs f16 (13 cabezas) | Máx. \|Δ prob. clase\| |
|---|---|---|---|
| `f32` | 1.00000000 | — | — |
| `f16` | 1.0000000 | 0.0000 (referencia) | — |
| `i8` | 0.999951 | 0.0100 | 0.083 |

Latencia mediana en WebAssembly (`i8`, 19 canales × 10 s, Node 22 V8 sobre CPU x86-64):

| Modo | Latencia por ventana |
|---|---|
| Mono-hilo (`simd`) | 51 ms |
| Multihilo (`mt`, 4 hilos) | 21 ms |
| Multihilo (`mt`, 8 hilos) | 20 ms |
| Memoria WebAssembly | 5-20 MB |

## Requisitos de hardware

- VRAM: no disponible como requisito de GPU; el modelo está diseñado para CPU vía WebAssembly. Con 1,01M parámetros, el peso f16 ocupa 2,11 MB y el i8 1,16 MB, por lo que cabe holgadamente en cualquier dispositivo.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU x86-64 con Node 22 V8 o navegador.
- Consumer GPU: el modelo cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada; no se han publicado requisitos específicos de GPU.
- Opciones de despliegue: runtime Rust/WebAssembly propio (`meta.arch = "distill_v10"`), con soporte `simd` y multihilo (`mt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput: 51 ms/ventana mono-hilo y 20-21 ms/ventana multihilo en WebAssembly i8 para ventana de 19 canales × 10 s; memoria WebAssembly 5-20 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / tamaño | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piglet-pEEG (este) | 1,01M | `.npz` f16 (2,11 MB) / i8 (1,16 MB) | Ventanas de 4-30 s a 200 Hz según montaje | eegfm-responsible-use | Hugging Face (mkieffer/piglet-pEEG) |
| smol-pEEG | 4,9M | int8 5,1 MB | No disponible | No disponible | Hugging Face (mkieffer/smol-pEEG) |
| mid-pEEG-67M | 56,1M (encoder de inferencia) | int8 60,9 MB | No disponible | No disponible | Hugging Face (mkieffer/mid-pEEG-67M) |

Los tres modelos forman una línea de encoders listos para navegador del mismo autor; piglet es el tier más pequeño y rápido, smol el intermedio y mid el mayor. No se han publicado comparativas frente a otros encoders EEG externos en la información disponible.

## Limitaciones y advertencias

- No es un dispositivo médico: no debe usarse para diagnóstico, triaje, tratamiento ni ninguna decisión clínica. Las puntuaciones de benchmark son retrospectivas y no establecen validez clínica.
- Rendimiento degradado en algunas cabezas: `hms6` (balanced accuracy 0.461 para 6 clases), `nmt_event_type` (0.411), `adftd` (0.553) y `physionet_mi` (0.350, kappa 0.133) están cerca del azar o son débiles.
- `nmt_event_side` solo tiene 30 ventanas de test, insuficiente para una evaluación fiable (AUROC 0.465).
- Generalización limitada: el rendimiento puede degradarse en hardware, montajes, configuraciones de muestreo o poblaciones de pacientes distintos a los corpus de entrenamiento.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento con 21 datasets EEG puede heredar sesgos de población, edad y condiciones de registro de esos corpus.
- Licencia de uso responsable: se permite uso comercial e investigación, pero se prohíbe reidentificar individuos a partir de EEG, vincular EEG a identidades, vigilancia o perfilado sin consentimiento informado, y usar el modelo como única base de una decisión clínica. Las redistribuciones deben mantener los términos (el texto de la model card se corta en ese punto).
- No se incluyen grabaciones EEG en el repositorio.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/piglet-pEEG
- smol-pEEG: https://huggingface.co/mkieffer/smol-pEEG
- mid-pEEG-67M: https://huggingface.co/mkieffer/mid-pEEG-67M
- Licencia (referenciada como `LICENSE` en el repo): https://huggingface.co/mkieffer/piglet-pEEG/blob/main/LICENSE
