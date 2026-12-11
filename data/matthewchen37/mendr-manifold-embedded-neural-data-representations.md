# MatthewChen37/MENDR-Manifold-Embedded-Neural-Data-Representations

## Resumen

MENDR (Manifold-Embedded Neural Data Representations) es un modelo fundacional para electroencefalografía (EEG) desarrollado por Matthew Chen y colaboradores, presentado en NeurIPS 2026. Su aportación principal es el modelado agnóstico al canal: el modelo puede procesar señales EEG con configuraciones de electrodos distintas sin necesidad de remuestrear ni seleccionar un subconjunto fijo de canales, algo habitual en los pipelines clásicos de EEG y que limita la generalización entre dispositivos y montajes.

La innovación técnica reside en la incorporación de geometría riemanniana sobre la variedad de matrices simétricas definidas positivas (SPD). Las representaciones de covarianza de la señal EEG se tratan como puntos en esta variedad, y el encoder aprende sobre esa estructura en lugar de sobre vectores euclídeos planos. El repositorio de Hugging Face distribuye únicamente pesos en formato PyTorch (`.pth`): un encoder preentrenado de forma auto-supervisada sobre el corpus TUH EEG y clasificadores afinados para seis tareas clínicas y cognitivas.

El modelo es relevante para investigadores que trabajan en interfaces cerebro-computador, detección de anomalías y clasificación de estados fisiológicos, porque ofrece un punto de partida preentrenado con verificación de integridad (checksums SHA256) y resultados por semilla publicados en un manifiesto. La licencia MIT facilita su reutilización, aunque los datasets subyacentes mantienen sus propias condiciones de uso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder neuronal con geometría riemanniana sobre variedad SPD; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (señales EEG, no texto) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no aplica (modelo de señales EEG) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), con `MANIFEST.json` y `SHA256SUMS` |
| Tamano del repositorio | 0,3 GB |
| Preentrenamiento | TUH EEG Corpus, 30 épocas, auto-supervisado |
| Tareas afinadas | Tuab, Tuev, Seedv, Chbmit, Isruc, Physio (motor imagery) |
| Semillas publicadas | 789, 1024, 31, 64, 99 (5 por tarea; Physio con 5 folds por semilla) |

## Arquitectura y entrenamiento

MENDR se apoya en el formalismo de la variedad SPD: las matrices de covarianza extraídas de ventanas de EEG son simétricas y definidas positivas, y por tanto viven en una variedad riemanniana con una métrica natural (típicamente la métrica afín invariante). El encoder opera sobre estas representaciones geométricas, lo que permite mantener coherencia entre montajes con distinto número y disposición de electrodos, es decir, un diseño agnóstico al canal. La model card no detalla el número de capas, dimensiones ocultas ni el mecanismo exacto de agregación entre canales.

El preentrenamiento es auto-supervisado sobre el TUH EEG Corpus durante 30 épocas, sin cabeza de tarea. Sobre ese encoder se afinan clasificadores supervisados para seis tareas: detección de EEG anormal (Tuab), clasificación de eventos EEG (Tuev), reconocimiento de emociones (Seedv), detección de crisis epilépticas (Chbmit), estadificación del sueño (Isruc) e imaginación motora (PhysioMI). Cada clasificador se entrena con cinco semillas independientes; PhysioMI emplea además validación cruzada de 5 folds por semilla. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento, algo esperable en un modelo de señales y no de lenguaje.

## Capacidades

- Clasificación de EEG agnóstica al canal: procesa montajes con distinto número y disposición de electrodos sin remuestreo manual.
- Detección de anomalías en EEG (tarea Tuab).
- Clasificación de eventos EEG (tarea Tuev).
- Reconocimiento de emociones a partir de señal cerebral (tarea Seedv).
- Detección de crisis epilépticas (tarea Chbmit).
- Estadificación del sueño (tarea Isruc).
- Imaginación motora para interfaces cerebro-computador (tarea PhysioMI).
- Extracción de representaciones preentrenadas reutilizables para nuevas tareas mediante fine-tuning.
- Verificación de integridad de pesos mediante SHA256 y manifiesto con métricas por fichero.

No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; el modelo es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- Detección de anomalías en EEG clínico: el clasificador Tuab afinado puede integrarse en un pipeline de triaje que marque registros sospechosos para revisión por un neurólogo, reduciendo el volumen de lectura manual.
- Monitorización de crisis epilépticas: el modelo Chbmit permite desplegar un detector de crisis sobre registros continuos, con la ventaja de que el encoder preentrenado se adapta a distintos montajes de electrodos presentes en unidades de cuidados intensivos.
- Estadificación automática del sueño: el clasificador Isruc puede sustituir o asistir en la puntuación manual de polisomnografías, agilizando estudios del sueño con múltiples canales.
- Interfaces cerebro-computador: el modelo PhysioMI, con validación cruzada de 5 folds, sirve como base para decodificar imaginación motora en sistemas de control asistivo, aprovechando el preentrenamiento para reducir datos etiquetados necesarios.
- Investigación en afectividad: el clasificador Seedv permite estudiar correlatos EEG de estados emocionales en experimentos de neurociencia afectiva.
- Transferencia a nuevas tareas con pocos datos: el encoder `pretrained.pth` puede afinarse sobre un dataset propio de EEG con etiquetas limitadas, usando el script `finetune.py` del repositorio de código.
- Reproducibilidad de resultados académicos: los pesos por semilla y fold, junto con `MANIFEST.json`, permiten reproducir las cifras de la Tabla 1 del paper y auditar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la Tabla 1 del paper para las métricas por tarea y semilla, y el fichero `MANIFEST.json` contiene las puntuaciones de validación y test por fichero, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,3 GB, lo que sugiere que el encoder es ligero y probablemente quepa en GPUs de consumo, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, una GPU de consumo media podría ser suficiente para inferencia; para fine-tuning se recomienda una GPU con al menos 8-16 GB, aunque es una estimación no verificada.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: PyTorch nativo mediante los scripts `finetune.py` y `evaluate.py` del repositorio de código. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| MENDR | Encoder EEG fundacional | Geometría riemanniana SPD, agnóstico al canal | MIT | Pesos en Hugging Face |
| Alternativas de EEG fundacional | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se inventan cifras ni nombres.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- El rendimiento está acotado a las tareas y datasets de afinamiento publicados; la generalización a otros dispositivos, poblaciones o patologías no está documentada.
- El preentrenamiento se realizó sobre TUH EEG Corpus, por lo que pueden existir sesgos demográficos y de adquisición propios de ese corpus.
- Riesgo de falsos negativos y positivos en contextos clínicos: no debe usarse como sustituto del diagnóstico médico sin validación prospectiva.
- La licencia MIT cubre los pesos, pero los datasets (TUH, CHB-MIT, SEED, ISRUC, PhysioNet) no se redistribuyen y mantienen sus propias condiciones; su uso comercial puede estar restringido.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.
- La fecha de creación del repositorio (2026) y la referencia a NeurIPS 2026 deben verificarse contra la publicación oficial.
- No se especifican limitaciones de contexto porque el modelo no opera sobre texto.

## Enlaces

- Hugging Face: https://huggingface.co/MatthewChen37/MENDR-Manifold-Embedded-Neural-Data-Representations
- Repositorio de código: https://github.com/MatthewChen37/MENDR-Manifold-Embedded-Neural-Data-Representations
- Paper: MENDR: Manifold-Embedded Neural Data Representations for Channel-Agnostic EEG Foundation Modeling, NeurIPS 2026 (enlace directo no disponible)
