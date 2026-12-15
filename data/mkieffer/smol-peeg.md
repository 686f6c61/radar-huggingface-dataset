# mkieffer/smol-pEEG

## Resumen

smol-pEEG es un codificador compacto de EEG de cuero cabelludo con 4,88 millones de parámetros, destilado del conjunto de profesores pEEG v9.5 (650M y 314M) por el autor mkieffer. Su objetivo es la extracción de características de señales EEG en formato 10-20 (referencial o bipolar) a 200 Hz, produciendo un vector de 256 dimensiones por canal más un embedding agregado de ventana. Está diseñado específicamente para inferencia rápida en navegador (WebAssembly) y CPU, con un peso de solo 5,12 MB en cuantización int8.

El modelo se distribuye con 13 cabezas lineales congeladas de regresión logística para tareas EEG abiertas (detección de crisis epilépticas, estadificación del sueño, detección de Alzheimer frente a demencia frontotemporal, imaginería motora, etc.). Es un modelo de investigación, no un dispositivo médico, y su licencia de uso responsable restringe explícitamente aplicaciones de reidentificación, vigilancia y decisiones clínicas únicas.

Su relevancia actual radica en la combinación de tamaño reducido, latencia de 51-150 ms por ventana en WebAssembly y paridad numérica verificada frente a PyTorch float32 (coseno mínimo de 0,999979 en int8), lo que permite desplegar extracción de características EEG directamente en el cliente sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder espacio-temporal convolucional y transformer compacto (`distill_v10`, tier smol), con condicionamiento de canal consciente de coordenadas y RMSNorm |
| Parametros totales | 4.875.876 (4,88M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de 10 s a 200 Hz para montaje 19×10 s; 30 s en HMC; 4 s en PhysioNet) |
| Tipos de cuantizacion | f32 (referencia PyTorch), f16 (9,88 MB), int8 por fila simétrico con escalas float32 (5,12 MB) |
| Idiomas soportados | No aplica (señales EEG; no es modelo de lenguaje) |
| Licencia | `eegfm-responsible-use` (términos de uso responsable) |
| Formato de pesos | `.npz` (bundles leídos por runtime Rust/WebAssembly); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone `distill_v10` en tier smol es un encoder híbrido convolucional-transformer con `d_model = 256`. La entrada es EEG de cuero cabelludo a 200 Hz en unidades de 100 µV, con coordenadas 6D de electrodo consultadas en un vocabulario de 95 canales, lo que permite condicionamiento de canal consciente de coordenadas y soporte de montajes variables (referenciales o bipolares). La salida son embeddings por canal más un embedding agregado de 256 dimensiones por ventana.

El entrenamiento se basa en destilación de conocimiento desde el conjunto de profesores pEEG v9.5 (650M y 314M) sobre únicamente los splits de entrenamiento de un corpus multi-tarea de 21 conjuntos de datos EEG (incluyendo splits de entrenamiento de varios corpus de evaluación). Todos los sujetos de validación y test fueron excluidos estrictamente de la destilación y del ajuste de las cabezas lineales posteriores (solapamiento de sujetos en test = 0). No se menciona RLHF ni DPO (no aplica a este dominio). Las cabezas de predicción son regresiones logísticas lineales congeladas con regularización `C` elegida sobre sujetos de validación de cada tarea.

## Capacidades

- Extracción de características EEG: un embedding de 256 dimensiones por canal más un embedding agregado de ventana.
- Soporte de cualquier montaje de cuero cabelludo del sistema 10-20 (referencial o bipolar) mediante vocabulario de 95 electrodos.
- Clasificación mediante 13 cabezas lineales congeladas: crisis epiléptica (CHB-MIT, Siena, HMS), patrones de UCI (6 clases), descargas periódicas lateralizadas vs. generalizadas, registros normales vs. anormales (NMT), tipo y lateralidad de evento (NMT), estadificación del sueño (HMC, 5 clases), Alzheimer vs. demencia frontotemporal vs. sano (ADFTD) e imaginería motora (PhysioNet, 4 clases).
- Inferencia en WebAssembly con SIMD y multihilo (bit-idéntica a single-threaded SIMD).
- Paridad numérica verificada frente a PyTorch float32 en 4 montajes estándar.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en aprendizaje de representaciones EEG: usar el encoder como extractor congelado para entrenar clasificadores lineales o no lineales sobre nuevos corpus sin reentrenar el backbone, aprovechando la paridad numérica con PyTorch y el bajo coste de cómputo.
- Aplicaciones web de análisis EEG en el navegador: desplegar el runtime Rust/WebAssembly con pesos int8 (5,12 MB, 11-28 MB de memoria) para procesar ventanas de 19 canales × 10 s en 51-150 ms sin servidor GPU, por ejemplo en herramientas educativas o demos de investigación.
- Detección retrospectiva de crisis epilépticas en conjuntos abiertos: aplicar la cabeza `chbmit` (AUROC 0,954, balanced accuracy 0,881 en 675 ventanas de test) o `siena` (AUROC 0,916) para experimentos de reproducibilidad sobre datos públicos.
- Estadificación del sueño en investigación: usar la cabeza `hmc` (5 clases, balanced accuracy 0,738, kappa 0,675 sobre 5.760 ventanas de test) como línea base ligera en pipelines de análisis de sueño.
- Análisis de patrones de UCI en unidades de cuidados intensivos: emplear `hms_seizure` (AUROC 0,769) o `hms_lat_pd` (AUROC 0,857) para estudios de caracterización de descargas periódicas sobre el corpus HMS.
- Extracción de características en dispositivos de borde o CPU sin GPU: integrar el encoder en herramientas de escritorio o embebidas para preprocesar señales EEG en tiempo casi real (latencia mediana de 51 ms con 8 hilos en Node 22 V8 sobre x86-64).
- Educación en neurociencia computacional: usar el modelo y sus cabezas como ejemplo reproducible de destilación de un foundation model EEG a un tamaño de 4,88M parámetros con métricas de paridad documentadas.

## Benchmarks y rendimiento

Resultados de las 13 cabezas lineales congeladas sobre sujetos de test estrictamente reservados (comparar con azar: 0,500 en AUROC, 1/clases en balanced accuracy):

| Cabeza | Tarea | Clases | Resultado en test | Ventanas de test |
|---|---|---|---|---|
| `chbmit` | Crisis vs. fondo, CHB-MIT (niños) | 2 | AUROC 0,954; balanced accuracy 0,881 | 675 |
| `siena` | Crisis vs. fondo, Siena Scalp EEG | 2 | AUROC 0,916; balanced accuracy 0,859 | 686 |
| `hms_seizure` | Crisis vs. otros patrones, HMS (UCI) | 2 | AUROC 0,769; balanced accuracy 0,700 | 2.359 |
| `hms6` | Patrón UCI (crisis, LPD, GPD, LRDA, GRDA, otro), HMS | 6 | balanced accuracy 0,435; kappa 0,303; KL a votos expertos 1,119 | 2.359 |
| `hms_lat_pd` | Descargas periódicas lateralizadas vs. generalizadas, HMS | 2 | AUROC 0,857; balanced accuracy 0,798 | 607 |
| `hms_lat_rda` | Delta rítmico lateralizado vs. generalizado, HMS | 2 | AUROC 0,639; balanced accuracy 0,567 | 452 |
| `nmt_abnormal` | Registro normal vs. anormal, NMT | 2 | AUROC 0,709; balanced accuracy 0,645 | 642 |
| `nmt_event` | Evento vs. fondo, NMT | 2 | AUROC 0,801; balanced accuracy 0,720 | 1.252 |
| `nmt_event_side` | Evento izquierdo vs. derecho, NMT | 2 | AUROC 0,530; balanced accuracy 0,450 | 30 |
| `nmt_event_type` | Tipo de evento, NMT | 5 | balanced accuracy 0,433; kappa 0,409 | 703 |
| `hmc` | Estadio de sueño, HMC | 5 | balanced accuracy 0,738; kappa 0,675 | 5.760 |
| `adftd` | Alzheimer vs. demencia frontotemporal vs. sano, por ventana | 3 | balanced accuracy 0,504; kappa 0,271 | 1.800 |
| `physionet_mi` | Imaginería motora, PhysioNet | 4 | balanced accuracy 0,370; kappa 0,159 | 1.803 |

Paridad numérica y latencia (verificadas en 4 montajes: 19×10 s 10-20 referencial, 16×10 s CHB-MIT bipolar, 4×30 s HMC sueño, 64×4 s PhysioNet imaginería motora):

| Formato | Coseno mínimo a PyTorch | Máx. \|Δ score test\| vs f16 (13 cabezas) | Máx. \|Δ prob clase\| en ventanas de test |
|---|---|---|---|
| `f32` | 1,00000000 | — | — |
| `f16` | 1,0000000 | 0,0000 (referencia) | — |
| `i8` | 0,999979 | 0,0023 | 0,087 |

Latencia mediana en WebAssembly (int8, 19 canales × 10 s, Node 22 V8 sobre x86-64): 150 ms/ventana single-threaded (SIMD); 59 ms y 51 ms/ventana con 4 y 8 hilos respectivamente (bit-idéntica a SIMD single-threaded). Memoria WebAssembly: 11-28 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos ocupan 5,12 MB (int8) o 9,88 MB (f16), por lo que la huella de memoria es mínima incluso en CPU.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y WebAssembly, no para GPU.
- Cabe en GPU consumer: sí, con cualquier GPU moderna (incluso integradas), dado el tamaño de 4,88M parámetros; también cabe en CPU sin aceleración.
- Opciones de despliegue: runtime Rust/WebAssembly propio (`meta.arch = "distill_v10"`), Node 22 V8 con SIMD y multihilo; referencia PyTorch float32 para validación. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: 150 ms/ventana single-threaded SIMD; 59 ms (4 hilos) y 51 ms (8 hilos) por ventana de 19 canales × 10 s en Node 22 V8 sobre x86-64. Memoria WebAssembly 11-28 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato int8 | Contexto / ventana | Licencia | Notas |
|---|---|---|---|---|---|
| smol-pEEG (este) | 4,88M | 5,12 MB | 10 s (19 canales, 200 Hz) | `eegfm-responsible-use` | Destilado de pEEG v9.5; 13 cabezas lineales incluidas |
| piglet-pEEG | 1,0M | 1,2 MB | No disponible | No disponible | Mismo lineup browser-ready; menor tamaño |
| mid-pEEG-67M | 56,1M (encoder de inferencia) | 60,9 MB | No disponible | No disponible | Mismo lineup browser-ready; mayor tamaño |
| pEEG v9.5 (profesor) | 650M y 314M | No disponible | No disponible | No disponible | Conjunto de profesores del que se destila smol-pEEG |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- No es un dispositivo médico: no debe usarse para diagnóstico, triaje, tratamiento ni ninguna decisión clínica. Las puntuaciones de benchmark son retrospectivas y no establecen validez clínica.
- Generalización limitada: el rendimiento puede degradarse con hardware, montajes, configuraciones de muestreo o poblaciones de pacientes distintos de los corpus de entrenamiento.
- Riesgo de sobreajuste en tareas con pocas ventanas: `nmt_event_side` tiene solo 30 ventanas de test (AUROC 0,530, balanced accuracy 0,450, cercano al azar) y no es fiable; `physionet_mi` (balanced accuracy 0,370, kappa 0,159) y `adftd` (balanced accuracy 0,504, kappa 0,271) muestran rendimiento bajo.
- Restricciones de licencia: la licencia `eegfm-responsible-use` permite uso, modificación y redistribución con fines de investigación y comerciales, pero prohíbe reidentificar individuos a partir de EEG o vincular EEG a identidades, usar el modelo para vigilancia, perfilado o inferencia de atributos sensibles sin consentimiento informado, usarlo como única base de una decisión clínica, o violar leyes aplicables o los términos de los datos de entrenamiento/evaluación. Las redistribuciones deben conservar estos términos.
- El repositorio no incluye grabaciones EEG; el tamaño del repo es 0,0 GB.
- No es un modelo de lenguaje: no tiene capacidades multilingües, de generación de texto, tool calling ni agentes.
- La cuantización int8 introduce una desviación máxima de 0,087 en probabilidad de clase en ventanas de test frente a f16; para aplicaciones sensibles a calibración conviene usar f16 o f32.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/smol-pEEG
- Modelo hermano piglet-pEEG: https://huggingface.co/mkieffer/piglet-pEEG
- Modelo hermano mid-pEEG-67M: https://huggingface.co/mkieffer/mid-pEEG-67M
- Licencia (referenciada en la model card como `LICENSE` en el repositorio): https://huggingface.co/mkieffer/smol-pEEG/blob/main/LICENSE
