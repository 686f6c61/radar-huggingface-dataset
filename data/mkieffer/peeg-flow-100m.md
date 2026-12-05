# mkieffer/pEEG-Flow-100M

## Resumen

pEEG-Flow-100M es un codificador de electroencefalografía (EEG) desarrollado por el autor independiente mkieffer dentro de la familia de modelos pEEG. Lee la forma de onda cruda de EEG de cuero cabelludo (cualquier subconjunto de canales del sistema 10-20, con derivaciones bipolares nombradas como "A-B") sin etapa de parcheado ni tokenización, y produce un vector de 640 dimensiones por canal más un vector agregado (pooled). El modelo está pensado como extractor de características congeladas que alimenta pequeñas cabezas de tarea, no como un clasificador de extremo a extremo.

La relevancia del modelo radica en su enfoque: combina flow matching sobre la forma de onda con alineación de características (REPA) hacia un codificador mayor de la misma familia (pEEG-605M), y se distribuye en formatos cuantizados (float16 e int8) empaquetados en `.npz` para un runtime en Rust/WebAssembly. Esto permite inferencia en navegador y en hardware modesto, algo poco habitual en modelos de EEG.

El codificador de inferencia tiene 65,2 M de parámetros, aunque el autor reporta 89,5 M para la red completa de entrenamiento (el resto corresponde al decodificador de forma de onda, que no se distribuye). Se publica junto a 13 cabezas lineales congeladas para tareas abiertas de EEG (crisis epilépticas, patrones de UCI, estadios de sueño, Alzheimer/demencia frontotemporal, imaginación motora). Es un modelo de investigación, no un dispositivo médico, y procede de una única ejecución de entrenamiento (una semilla), por lo que no se conoce la variabilidad entre ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 1-D sobre tiempo (4 etapas) + Transformer de 10 capas en el cuello de botella; atención entre electrodos condicionada por posición |
| Parametros totales | 89,5 M (red de entrenamiento); 65,2 M (codificador de inferencia distribuido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 10 s a 200 Hz de entrada (ventanas por tarea definidas en cada cabeza); sin contexto autorregresivo |
| Tipos de cuantizacion | float16 e int8 (cuantización por fila de salida con escalas float32) |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | eegfm-responsible-use (licencia propia, enlazada en LICENSE) |
| Formato de pesos | `.npz` (miembros almacenados con metadatos JSON, arch `peeg_flow`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La entrada es la forma de onda cruda a 200 Hz, tras un recorte (clamp) y una escala compresiva suave (asinh), sin parcheado. El codificador es una U-Net 1-D solo sobre el tiempo con cuatro etapas (200, 100, 50 y 25 Hz; anchuras 160, 320, 480 y 640) que mantiene una fila por electrodo en cada etapa, de modo que admite cualquier montaje. En tres de las etapas aplica atención entre electrodos en cada paso temporal, condicionada por la posición de cada electrodo (y, en canales bipolares, por la dirección del par) y por distancias por pares. El cuello de botella es un Transformer de 10 capas a 25 Hz sobre todos los electrodos y pasos temporales (640 de anchura, 10 cabezas, codificación posicional rotatoria en tiempo y codificación posicional de electrodo). La salida se promedia a 4 Hz, luego por canal y finalmente entre canales para obtener el vector agregado.

El entrenamiento usa dos pérdidas optimizadas con SOAP durante 20.000 pasos de 32 ventanas (4 GPU, 8 ventanas cada una): flow matching sobre la forma de onda (la ventana se mezcla con ruido gaussiano y la red, codificador más decodificador U-Net, predice la dirección del ruido hacia la señal limpia; en inferencia se descarta el decodificador) y alineación de características REPA, que atrae las características del cuello de botella hacia las del codificador congelado pEEG-605M sobre la misma ventana. No se mencionan datos de RLHF ni DPO, ni el número de tokens ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Extracción de características de EEG crudo: genera un vector de 640 dimensiones por canal y un vector agregado por ventana, sin necesidad de parcheado ni tokenización.
- Compatibilidad con cualquier montaje del sistema 10-20, incluidos subconjuntos de canales y derivaciones bipolares.
- Clasificación mediante cabezas lineales congeladas para 13 tareas: crisis vs. fondo (CHB-MIT, Siena, HMS), patrones de UCI (6 clases), descargas periódicas y rítmicas lateralizadas vs. generalizadas, normal vs. anormal y evento vs. fondo (NMT), estadios de sueño (HMC), Alzheimer/demencia frontotemporal vs. sano (ADFTD) e imaginación motora (PhysioNet).
- Inferencia en navegador mediante runtime Rust/WebAssembly con pesos float16 o int8.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni tool calling; es un modelo de señales, no de lenguaje.
- No se documentan capacidades multilingües ni modo de razonamiento (thinking).

## Casos de uso

- Detección de crisis epilépticas en investigación clínica: usar la cabeza `chbmit` o `siena` sobre ventanas de EEG para obtener una probabilidad de crisis vs. fondo; la AUROC reportada (0,999 y 0,955) sugiere utilidad como cribado en estudios retrospectivos, siempre con validación externa.
- Monitorización de patrones en UCI: la cabeza `hms6` clasifica seis patrones (crisis, LPD, GPD, LRDA, GRDA, otro) y `hms_lat_pd`/`hms_lat_rda` distinguen descargas lateralizadas de generalizadas, útil para anotación asistida de registros largos.
- Estadificación del sueño: la cabeza `hmc` clasifica cinco estadios con balanced accuracy 0,765 y kappa 0,700 sobre 5.760 ventanas de test, aplicable a pipelines de análisis de polisomnografía.
- Investigación en neurodegeneración: la cabeza `adftd` distingue Alzheimer, demencia frontotemporal y sano por ventana (balanced accuracy 0,577), adecuada como característica intermedia en estudios, no como diagnóstico.
- Interfaces cerebro-computador: la cabeza `physionet_mi` aborda imaginación motora de 4 clases (balanced accuracy 0,440), útil como extractor congelado para prototipos de BCI.
- Extracción de características para modelos propios: al ser un pipeline de `feature-extraction`, se pueden congelar los vectores de 640 dimensiones y entrenar cabezas ligeras (regresión logística u otras) sobre datos propios sin reentrenar el codificador.
- Despliegue en navegador o en dispositivos modestos: los bundles int8 permiten ejecutar el codificador en WebAssembly (unos 3 s por ventana de 10 s y 19 canales en un Apple M1 Max con build multihilo; unos 21 s en un solo hilo), útil para demos o herramientas educativas.

## Benchmarks y rendimiento

Resultados de las cabezas lineales congeladas sobre sujetos de test reservados (según la model card):

| Cabeza | Tarea | Clases | Resultado en test | Ventanas de test |
|---|---|---|---|---|
| `chbmit` | crisis vs. fondo, CHB-MIT | 2 | AUROC 0,999; balanced accuracy 0,982 | 675 |
| `siena` | crisis vs. fondo, Siena | 2 | AUROC 0,955; balanced accuracy 0,889 | 686 |
| `hms_seizure` | crisis vs. otros patrones, HMS | 2 | AUROC 0,871; balanced accuracy 0,789 | 2.359 |
| `hms6` | patrón de UCI, HMS | 6 | balanced accuracy 0,622; kappa 0,491; KL a votos expertos 0,780 | 2.359 |
| `hms_lat_pd` | descargas periódicas lateralizadas vs. generalizadas | 2 | AUROC 0,947; balanced accuracy 0,873 | 607 |
| `hms_lat_rda` | delta rítmica lateralizada vs. generalizada | 2 | AUROC 0,842; balanced accuracy 0,752 | 452 |
| `nmt_abnormal` | normal vs. anormal, NMT | 2 | AUROC 0,821; balanced accuracy 0,750 | 642 |
| `nmt_event` | evento vs. fondo, NMT | 2 | AUROC 0,865; balanced accuracy 0,781 | 1.252 |
| `nmt_event_side` | evento izquierdo vs. derecho, NMT | 2 | AUROC 0,615; balanced accuracy 0,475 | 30 |
| `nmt_event_type` | tipo de evento, NMT | 5 | balanced accuracy 0,297; kappa 0,254 | 703 |
| `hmc` | estadio de sueño, HMC | 5 | balanced accuracy 0,765; kappa 0,700 | 5.760 |
| `adftd` | Alzheimer vs. DFT vs. sano, por ventana | 3 | balanced accuracy 0,577; kappa 0,395 | 1.800 |
| `physionet_mi` | imaginación motora, PhysioNet | 4 | balanced accuracy 0,440; kappa 0,254 | 1.803 |

El autor advierte de que varias cabezas son débiles y deben compararse con el azar (0,5 para AUROC; 1/número de clases para balanced accuracy). Además, se reporta la concordancia entre el runtime WebAssembly y PyTorch en ventanas de test de las nueve tareas cuyas ventanas pueden compartirse: coseno mínimo 1,00000 en el vector agregado para float16 e int8; diferencia máxima en la probabilidad de clase de una cabeza de 7,5e-04 (f16) y 2,1e-02 (i8); cero ventanas con cambio de clase predicha en ambos formatos.

## Requisitos de hardware

- El codificador de inferencia son 65,2 M de parámetros; los bundles pesan 132,0 MB (float16) y 67,6 MB (int8), por lo que caben con holgura en cualquier GPU de consumo e incluso en CPU.
- El autor reporta velocidad en WebAssembly con pesos int8 sobre una ventana de 10 s y 19 canales: unos 3 s en navegador de escritorio (build multihilo) y unos 21 s en un solo hilo en un Apple M1 Max. Las máquinas más lentas y los móviles tardan más.
- Los builds nativos del runtime son mucho más rápidos que WebAssembly, según el autor, porque sus kernels enteros no están disponibles en el navegador; no se aportan cifras concretas de latencia nativa.
- Opciones de despliegue documentadas: runtime en Rust/WebAssembly que lee los `.npz` con metadatos `peeg_flow`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- No se especifican requisitos de VRAM concretos más allá del tamaño de los pesos; con 67,6 MB en int8 la huella es mínima.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-Flow-100M | 65,2 M (inferencia); 89,5 M (entrenamiento) | ventana de 10 s a 200 Hz | U-Net 1-D + Transformer, flow matching + REPA | eegfm-responsible-use | Hugging Face, `.npz` f16/i8 |
| pEEG-Flow-6M | no disponible (descrito como "mucho más pequeño y rápido") | no disponible | mismo diseño, entrenado solo con TUH | no disponible | Hugging Face |
| pEEG-605M | 605 M (según el nombre) | no disponible | codificador congelado usado como referencia REPA | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a tamaño, diseño y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no es un dispositivo médico; no debe usarse para diagnóstico o decisión clínica.
- Procede de una única ejecución de entrenamiento (una semilla), por lo que no se conoce la variabilidad entre ejecuciones.
- Varias cabezas tienen rendimiento débil: `nmt_event_type` (balanced accuracy 0,297 con 5 clases), `physionet_mi` (0,440 con 4 clases) y `adftd` (0,577 con 3 clases) están cerca del azar; `nmt_event_side` solo tiene 30 ventanas de test, insuficiente para evaluarla con justicia.
- Las cabezas se ajustaron sobre HMS, NMT y datasets abiertos de investigación; el repositorio no contiene grabaciones de esos conjuntos.
- No se documentan sesgos demográficos ni de otro tipo; al tratarse de EEG clínico, es esperable sensibilidad a la población, el montaje y el equipo de registro, pero no se cuantifica.
- Riesgo de alucinación no aplicable en el sentido de lenguaje, pero sí de falsos positivos/negativos en las clasificaciones; las probabilidades de las cabezas no deben interpretarse como calibradas más allá de lo reportado.
- La licencia `eegfm-responsible-use` es propia y remite a LICENSE; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que debe revisarse el texto de la licencia antes de cualquier despliegue productivo.
- El formato `.npz` propietario requiere el runtime `eegfm` (Rust/WebAssembly); no hay pesos en safetensors ni GGUF, lo que limita la integración con ecosistemas estándar de PyTorch/Hugging Face Transformers.
- No se especifican los idiomas ni la composición del dataset de entrenamiento, lo que dificulta evaluar la generalización a nuevas cohortes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-Flow-100M
- Modelo relacionado pEEG-Flow-6M: https://huggingface.co/mkieffer/pEEG-Flow-6M
- Codificador de referencia pEEG-605M: https://huggingface.co/mkieffer/pEEG-605M
- Licencia: LICENSE (incluida en el repositorio de Hugging Face)
