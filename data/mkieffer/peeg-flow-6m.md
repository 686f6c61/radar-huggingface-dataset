# mkieffer/pEEG-Flow-6M

## Resumen

pEEG-Flow-6M es un codificador de electroencefalografía (EEG) desarrollado por el usuario mkieffer que procesa directamente la forma de onda cruda de la señal de cuero cabelludo, sin etapa de troceado (patching) ni tokenización. Convierte una ventana de EEG multicanal del sistema 10-20 en un vector de 192 dimensiones por electrodo más una representación agregada, pensada para alimentar cabezas de predicción ligeras y congeladas. Es un modelo de investigación, no un dispositivo médico.

El modelo se entrenó con dos objetivos combinados: flow matching sobre la forma de onda (mezcla de señal y ruido gaussiano con predicción de la dirección de retorno a la señal limpia) y alineación de características (REPA) contra el codificador congelado pEEG-605M, del que actúa parcialmente como estudiante. La red de entrenamiento tiene 6,5 millones de parámetros, de los cuales solo 4,2 millones (4.190.408) corresponden al codificador de inferencia que se distribuye; el resto es un decodificador U-Net que solo se usa durante el entrenamiento.

La relevancia del modelo radica en su diseño agnóstico al montaje: mantiene una fila por electrodo en todas las etapas, admite cualquier subconjunto de canales del sistema 10-20 y derivaciones bipolares, y se ejecuta en el navegador mediante un runtime Rust/WebAssembly con pesos en float16 o int8. Está pensado para extracción de características y clasificación de tareas EEG con cabezas lineales, no para generación de texto ni tareas de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 1-D sobre tiempo (4 etapas) con atención entre electrodos y cuello de botella Transformer de 6 capas |
| Parametros totales | 6.457.426 en la red de entrenamiento; 4.190.408 en el codificador de inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 10 s a 200 Hz (19 canales); no aplica contexto de texto |
| Tipos de cuantizacion | float16 (f16) e int8 (i8, escalas float32 por fila de salida) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | eegfm-responsible-use (licencia "other" con nombre propio) |
| Formato de pesos | .npz (miembros almacenados con meta JSON, arch "peeg_flow"); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La entrada se recorta y se escala de forma compresiva y suave (asinh) a 200 Hz, sin troceado. El codificador es una U-Net 1-D sobre el eje temporal con cuatro etapas a 200, 100, 50 y 25 Hz y anchuras 48, 96, 144 y 192, que conserva una fila por electrodo en todas las etapas para admitir cualquier montaje. En tres de las etapas aplica atención entre electrodos en cada instante, condicionada por la posición de cada electrodo (y, en canales bipolares, por la dirección del par) y por las distancias por pares. El cuello de botella es un Transformer de 6 capas a 25 Hz sobre todos los electrodos e instantes temporales, de 192 de anchura, 6 cabezas, codificación posicional rotatoria en tiempo y codificación posicional de electrodo. La salida se promedia a 4 Hz, luego por canal y finalmente sobre canales para obtener la característica agregada.

El entrenamiento optimiza dos pérdidas con SOAP durante 20.000 pasos de 32 ventanas. La primera es flow matching sobre la forma de onda: la ventana se mezcla con ruido gaussiano y la red (codificador más decodificador U-Net) predice la dirección desde el ruido hacia la señal limpia; en inferencia el decodificador se descarta. La segunda es alineación de características (REPA), que aproxima las características del cuello de botella a las del codificador congelado pEEG-605M sobre la misma ventana, de modo que este modelo es en parte estudiante de aquel. Se trata de una única ejecución de entrenamiento (una semilla), por lo que no se conoce la variabilidad entre ejecuciones.

## Capacidades

- Extracción de características de EEG: produce un vector de 192 dimensiones por canal más una representación agregada a partir de la forma de onda cruda.
- Soporte de montajes arbitrarios: acepta cualquier subconjunto de canales del sistema 10-20 y derivaciones bipolares nombradas como "A-B".
- Clasificación mediante cabezas lineales congeladas: incluye 13 cabezas de regresión logística para tareas EEG abiertas (crisis, patrones de UCI, sueño, demencia, imaginación motora).
- Detección de crisis epilépticas frente a fondo en varios conjuntos (CHB-MIT, Siena, HMS).
- Clasificación de patrones de UCI: crisis, LPD, GPD, LRDA, GRDA y otros.
- Clasificación de estadios de sueño (5 clases) y de normal frente a anormal en grabaciones.
- Discriminación de Alzheimer frente a demencia frontotemporal frente a sano por ventana.
- Imaginación motora (4 clases) en PhysioNet.
- Ejecución en navegador: runtime Rust/WebAssembly con pesos f16 o i8.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje ni procesa texto.

## Casos de uso

- Detección automática de crisis epilépticas en monitorización: aplicar el codificador sobre ventanas de 10 s y la cabeza `chbmit` o `siena` para obtener probabilidad de crisis frente a fondo, con AUROC de 0,999 y 0,962 respectivamente en sus conjuntos de prueba.
- Triaje en unidades de cuidados intensivos: usar la cabeza `hms_seizure` (AUROC 0,856) para separar crisis de otros patrones en ventanas de EEG de UCI, como paso previo a la revisión por neurofisiólogo.
- Clasificación de patrones periódicos en UCI: las cabezas `hms_lat_pd` (AUROC 0,950) y `hms_lat_rda` (AUROC 0,803) distinguen descargas periódicas lateralizadas de generalizadas.
- Estadificación del sueño: la cabeza `hmc` (5 clases, balanced accuracy 0,751, kappa 0,685 sobre 5.760 ventanas) permite clasificar estadios a partir de ventanas de EEG sin reentrenar el codificador.
- Investigación en demencias: la cabeza `adftd` sirve como línea base débil (balanced accuracy 0,517) para discriminar Alzheimer, demencia frontotemporal y sano por ventana, útil para comparar con nuevas cabezas.
- Interfaces cerebro-computador: la cabeza `physionet_mi` (4 clases de imaginación motora, balanced accuracy 0,394) permite experimentar con decodificación de intención motora, aunque su rendimiento es bajo.
- Extracción de características para modelos posteriores: congelar el codificador y entrenar cabezas propias sobre las características de 192 dimensiones para nuevas tareas EEG.
- Despliegue en navegador o en el borde: ejecutar el runtime WebAssembly con pesos i8 (unos 0,5 s por ventana de 10 s y 19 canales en un Apple M1 Max con compilación multihilo) para demos o herramientas clínicas ligeras sin servidor GPU.

## Benchmarks y rendimiento

Resultados de las cabezas lineales incluidas, medidos sobre sujetos de prueba reservados:

| Cabeza | Tarea | Clases | Métrica | Ventanas de prueba |
|---|---|---|---|---|
| chbmit | crisis vs. fondo (CHB-MIT, niños) | 2 | AUROC 0,999; balanced accuracy 0,992 | 675 |
| siena | crisis vs. fondo (Siena) | 2 | AUROC 0,962; balanced accuracy 0,892 | 686 |
| hms_seizure | crisis vs. otros patrones (HMS, UCI) | 2 | AUROC 0,856; balanced accuracy 0,776 | 2.359 |
| hms6 | patrón de UCI (6 clases) | 6 | balanced accuracy 0,614; kappa 0,481; KL 0,816 | 2.359 |
| hms_lat_pd | descargas periódicas lateralizadas vs. generalizadas | 2 | AUROC 0,950; balanced accuracy 0,909 | 607 |
| hms_lat_rda | delta rítmico lateralizado vs. generalizado | 2 | AUROC 0,803; balanced accuracy 0,714 | 452 |
| nmt_abnormal | normal vs. anormal (NMT) | 2 | AUROC 0,768; balanced accuracy 0,698 | 642 |
| nmt_event | evento vs. fondo (NMT) | 2 | AUROC 0,854; balanced accuracy 0,786 | 1.252 |
| nmt_event_side | evento izquierdo vs. derecho | 2 | AUROC 0,850; balanced accuracy 0,625 | 30 |
| nmt_event_type | tipo de evento (NMT) | 5 | balanced accuracy 0,346; kappa 0,330 | 703 |
| hmc | estadio de sueño (HMC) | 5 | balanced accuracy 0,751; kappa 0,685 | 5.760 |
| adftd | Alzheimer vs. DFT vs. sano | 3 | balanced accuracy 0,517; kappa 0,303 | 1.800 |
| physionet_mi | imaginación motora (PhysioNet) | 4 | balanced accuracy 0,394; kappa 0,192 | 1.803 |

Concordancia con PyTorch medida a través del runtime WebAssembly (compilación monohilo con relaxed-SIMD):

| Formato | Ventanas | Coseno mínimo a PyTorch (agregado) | Diferencia máxima de probabilidad de clase | Ventanas con clase predicha cambiada |
|---|---|---|---|---|
| f16 | 191 | 1,00000 | 2,3e-03 | 0 |
| i8 | 191 | 0,99995 | 1,1e-01 | 2 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El codificador de inferencia es muy pequeño: 4,2 millones de parámetros; los pesos ocupan 9,0 MB en f16 y 5,0 MB en i8.
- No requiere GPU para funcionar: el runtime Rust/WebAssembly se ejecuta en CPU, incluido navegador de escritorio y móvil.
- Cabe en cualquier GPU de consumo y en CPU; no aplica el concepto de VRAM mínima de modelos grandes.
- Velocidad en WebAssembly: unos 0,5 s por ventana de 10 s y 19 canales con pesos i8 en un Apple M1 Max con compilación multihilo; unos 3,2 s en monohilo. Máquinas más lentas y teléfonos tardan más.
- Las compilaciones nativas del runtime son mucho más rápidas que WebAssembly porque sus kernels enteros no están disponibles en el navegador.
- Opciones de despliegue: runtime Rust/WebAssembly propio del modelo (lectura de los bundles .npz); el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- No se dispone de datos de latencia o throughput en GPU en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pEEG-Flow-6M | 4,2 M (codificador de inferencia); 6,5 M (entrenamiento) | ventanas de 10 s a 200 Hz, cualquier montaje 10-20 | eegfm-responsible-use | Hugging Face (mkieffer) | Codificador EEG con flow matching y REPA; cabezas lineales incluidas |
| pEEG-Flow-100M | no disponible (mayor que 6M) | mismo diseño, ventanas EEG | no disponible en la información | Hugging Face (mkieffer) | Mismo diseño entrenado sobre 24 colecciones |
| pEEG-605M | 605 M (por el nombre) | no disponible | no disponible en la información | Hugging Face (mkieffer) | Codificador congelado usado como profesor en REPA |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación, no un dispositivo médico; no debe usarse para diagnóstico o decisión clínica sin validación independiente.
- Entrenado en una única ejecución (una semilla); se desconoce la variabilidad entre ejecuciones.
- Varias cabezas incluidas son débiles: `adftd` (balanced accuracy 0,517), `physionet_mi` (0,394), `nmt_event_type` (0,346) y `nmt_event_side` (0,625 con solo 30 ventanas de prueba, insuficientes para evaluarla con rigor).
- Riesgo de sobreajuste a los conjuntos de entrenamiento y de generalización limitada a montajes, poblaciones o equipos distintos de los vistos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La licencia `eegfm-responsible-use` es una licencia "other" con nombre propio; las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repositorio.
- La cuantización i8 introduce diferencias apreciables en las probabilidades de las cabezas (hasta 1,1e-01) y cambió la clase predicha en 2 de 191 ventanas; para aplicaciones sensibles conviene usar f16.
- El decodificador de la red de entrenamiento no se distribuye, por lo que no es posible reproducir el flujo de flow matching completo con estos archivos.
- El tamaño del repositorio figura como 0,0 GB, aunque los archivos declarados suman varios MB; conviene verificar la integridad de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-Flow-6M
- Modelo mayor del mismo diseño: https://huggingface.co/mkieffer/pEEG-Flow-100M
- Codificador profesor usado en REPA: https://huggingface.co/mkieffer/pEEG-605M
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/mkieffer/pEEG-Flow-6M/blob/main/LICENSE
