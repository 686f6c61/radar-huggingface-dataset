# braindecode/iclabel-pretrained

## Resumen

ICLabel es un clasificador de componentes independientes de EEG que estima el origen de cada componente ICA devolviendo una matriz de probabilidades sobre siete clases: cerebro, músculo, ojo, corazón, ruido de línea, ruido de canal y otro. El modelo original procede del Swartz Center for Computational Neuroscience (SCCN, Universidad de California San Diego) y fue descrito por Pion-Tonachini, Kreutz-Delgado y Makeig en 2019. Braindecode publica en este repositorio una conversión standalone a PyTorch y ONNX del modelo 1.8 sin reentrenamiento.

El modelo tiene 2.903.817 parámetros en su variante por defecto y no procesa la señal EEG cruda: trabaja sobre características previamente extraídas (topografía del mapa de potencial, densidad espectral de potencia y autocorrelación). Las entradas son tensores de forma `(N, 1, 32, 32)` para `topo` y `(N, 1, 1, 100)` para `psd` y `autocorr`.

Su relevancia actual es de infraestructura: facilita el flujo ICA en pipelines de neurociencia en Python sin depender de MATLAB, con equivalencia numérica verificada frente a la implementación original de SCCN y frente a MNE-ICALabel. La conversión conserva los 48 tensores en float32 sin eliminar parámetros aprendidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para clasificación de componentes ICA de EEG (grafo equivalente al de ICLabel 1.8) |
| Parametros totales | 2.903.817 (variante por defecto); 2.792.776 (lite y beta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; trabaja componente a componente con entradas fijas (32x32 y 100 valores) |
| Tipos de cuantizacion | No disponible; los tensores se mantienen en float32 |
| Idiomas soportados | No aplica (modelo sobre señales EEG, no sobre texto) |
| Licencia | BSD 2-Clause |
| Formato de pesos | safetensors (PyTorch) y ONNX (opset 17) |
| Entradas | `topo` (N, 1, 32, 32), `psd` (N, 1, 1, 100), `autocorr` (N, 1, 1, 100) |
| Salida | Matriz (N, 7) de probabilidades: Brain, Muscle, Eye, Heart, Line Noise, Channel Noise, Other |
| Tamano del repositorio | 0.1 GB |
| Libreria | PyTorch (con exportacion ONNX) |

## Arquitectura y entrenamiento

El modelo es una red convolucional que recibe tres tipos de características por componente ICA y genera siete logits, ya normalizados como probabilidades con softmax en el propio grafo (según la model card, no hay que aplicar softmax adicional). Internamente la conversión renombra parámetros, permuta kernels de la disposición HWIO a OIHW y aplana los sesgos, manteniendo la semántica del grafo MATLAB original de SCCN.

Esta versión no ha sido reentrenada: es una conversión fiel de los ficheros ICLabel 1.8 de MATLAB a PyTorch y ONNX opset 17. Los pesos de las tres variantes (default, lite y beta) permanecen sin cambios desde la versión 1.0 hasta la 1.8 según el historial de versiones de SCCN. El modelo promedia las probabilidades calculadas sobre ambos signos del mapa topográfico original y sobre su versión volteada horizontalmente.

En cuanto a validación de la conversión: los 20 tensores distintos de la variante por defecto coinciden con los pesos PyTorch de MNE-ICALabel, y la salida ONNX de la variante default coincide exactamente con la de MNE-ICALabel en el test sintético. Las comprobaciones en CPU con PyTorch 2.6 y ONNX Runtime muestran que cada variante coincide con una ejecución independiente en NumPy del grafo MATLAB sobre 30 componentes de datos continuos y 30 de datos epocheados; la variante default coincide además con las etiquetas top archivadas de MATLAB, con error máximo absoluto de probabilidad inferior a 0.000002. No se dispone de salida MATLAB archivada para lite y beta en esas pruebas.

## Capacidades

- Clasificación automática de componentes independientes ICA de EEG en siete clases (cerebro, músculo, ojo, corazón, ruido de línea, ruido de canal y otro).
- Procesamiento por lotes: admite N componentes a la vez, siempre en el mismo orden.
- Inferencia numéricamente equivalente a la implementación MATLAB de SCCN y a MNE-ICALabel.
- Ejecución en CPU vía ONNX Runtime o PyTorch, sin requerir GPU.
- Tres variantes con distinto conjunto de características (default con topografía, PSD y autocorrelación; lite y beta solo con topografía y PSD).
- Integración con MNE-ICALabel mediante `get_iclabel_features`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador puro sobre características numéricas.
- No procesa texto ni tiene capacidades multilingües.

## Casos de uso

- **Limpieza de registros EEG en investigación**: tras ejecutar ICA con Infomax extendido sobre datos referenciados a promedio común y filtrados en 1–100 Hz, el modelo asigna probabilidad a cada componente; los componentes con alta probabilidad de ojo, músculo o ruido de línea se marcan para exclusión antes del análisis posterior (potencias por banda, ERP, conectividad).
- **Pipelines reproducibles sin MATLAB**: laboratorios que han migrado de EEGLAB/MATLAB a Python pueden sustituir la llamada al plugin ICLabel por el modelo ONNX o PyTorch de este repositorio, manteniendo la salida numéricamente equivalente.
- **Control de calidad en estudios multicéntrico**: en un BIDS pipeline con muchos sujetos, el modelo se aplica a cada sesión para cuantificar automáticamente la proporción de componentes de artefacto y detectar sesiones con mala calidad de señal.
- **Análisis offline en entornos sin GPU**: ONNX Runtime en CPU permite procesar lotes de componentes en servidores sin acelerador, algo relevante cuando el volumen de registros no justifica hardware especializado.
- **Ingeniería de características para modelos posteriores**: las probabilidades por clase pueden usarse como variables de entrada en modelos de detección de artefactos o de fenotipado EEG.
- **Validación cruzada entre implementaciones**: investigadores que mantienen comparaciones entre EEGLAB, MNE-ICALabel y Braindecode pueden usar este repositorio como referencia de paridad numérica.
- **Procesamiento de datos epocheados**: la validación incluye tanto datos continuos (raw) como epocheados; el modelo se aplica igual sobre los componentes extraídos de epochs.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks del tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo. Los datos de validación disponibles son de fidelidad de conversión:

| Comprobacion | Resultado |
|---|---|
| Coincidencia de los 20 tensores default con pesos PyTorch de MNE-ICALabel | Coincidencia total |
| Salida ONNX default frente a ONNX de MNE-ICALabel (test sintetico) | Coincidencia exacta |
| Coincidencia con ejecucion independiente en NumPy del grafo MATLAB (30 componentes raw + 30 epocheados) | Las tres variantes coinciden |
| Etiquetas top archivadas de MATLAB (variante default, 60 componentes) | Coincidencia total, error maximo absoluto de probabilidad < 0.000002 |

No hay métricas de precisión del clasificador sobre grabaciones nuevas en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el modelo tiene 2,9 millones de parámetros en float32, alrededor de 12 MB de pesos; cabe holgadamente en memoria de CPU.
- **GPU recomendadas**: no necesita GPU; cualquier CPU moderna es suficiente para lotes típicos de decenas o cientos de componentes. GPU opcional, sin beneficio documentado.
- **Consumer GPU**: cabe en cualquier tarjeta, incluso integrada; no es un caso de uso realista.
- **Opciones de despliegue**: ONNX Runtime (provider CPU), PyTorch con safetensors y el loader propio `iclabel.py` del repositorio. No hay pipeline de vLLM, TGI, llama.cpp ni Ollama porque no es un modelo de lenguaje.
- **Latencia y throughput**: no documentados en la información disponible. Por el tamaño (2,9 M de parámetros) y las entradas fijas, la inferencia es prácticamente instantánea en CPU, pero no se cita una cifra concreta.
- **Requisitos software**: Python 3.10+ para PyTorch; para el ejemplo ONNX, `huggingface_hub`, `onnxruntime`, `numpy` y `mne-icalabel`.

## Comparativa con modelos similares

| Modelo | Parametros | Caracteristicas | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICLabel SCCN original (MATLAB/EEGLAB) | 2.903.817 (default) | Topografía, PSD, autocorrelación | Ficheros MATLAB del plugin | BSD 2-Clause | Plugin EEGLAB de SCCN |
| MNE-ICALabel (PyTorch/ONNX) | Los mismos pesos de ICLabel | Topografía, PSD, autocorrelación | PyTorch y ONNX | BSD 2-Clause (heredada de SCCN) | Paquete `mne-icalabel` |
| braindecode/iclabel-pretrained (este repo) | 2.903.817 / 2.792.776 | Topografía, PSD, autocorrelación (default); topografía y PSD (lite, beta) | ONNX opset 17 y safetensors | BSD 2-Clause | Hugging Face Hub |
| Lite y Beta | 2.792.776 | Topografía y PSD | ONNX y safetensors | BSD 2-Clause | Incluidas en este repo |

Las tres implementaciones comparten pesos o son conversiones de los mismos; la diferencia es de formato y de facilidad de despliegue, no de capacidad predictiva. No hay modelos comparables de otra familia publicados en la información disponible.

## Limitaciones y advertencias

- Las predicciones dependen críticamente del preprocesado: ICLabel se desarrolló para EEG referenciado a promedio común, filtrado en 1–100 Hz y con ICA Infomax extendido. Otros preprocesados pueden degradar la exactitud.
- Las comprobaciones disponibles miden fidelidad de la conversión, no exactitud sobre grabaciones nuevas ni validez clínica.
- El modelo no valida la etapa de ICA ni la extracción de características; esos pasos deben ejecutarse por separado (por ejemplo con `get_iclabel_features` de mne-icalabel).
- No es una herramienta de diagnóstico: el propio autor recomienda revisar los componentes antes de excluirlos.
- La variante beta existe solo para replicación histórica; su metadato de última capa declara 1.300 canales aunque su kernel almacenado y su entrada real tienen 612 canales, discrepancia corregida en esta conversión.
- La variante lite y la beta no tienen salida MATLAB archivada en los fixtures de validación, por lo que su fidelidad no está contrastada contra MATLAB en los datos disponibles.
- No hay datos de idiomas porque no aplica; los sesgos relevantes serían de tipo de registro o de población, y no se documentan en la información disponible.
- Licencia BSD 2-Clause, permisiva y apta para uso comercial y modificaciones, con obligación de conservar el aviso de copyright de SCCN y la cláusula de exención de responsabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/iclabel-pretrained
- Repositorio original de SCCN ICLabel: https://github.com/sccn/ICLabel
- Paper: https://doi.org/10.1016/j.neuroimage.2019.05.026
- Guía de MNE-ICALabel para extracción de características: https://mne.tools/mne-icalabel/stable/generated/api/mne_icalabel.iclabel.iclabel_label_components.html
- Pesos PyTorch de referencia en MNE-ICALabel: https://github.com/mne-tools/mne-icalabel/tree/2bde994c100093ca15cbdcf1c21eaf3208e81c51/src/mne_icalabel/iclabel/network/assets
- Fixtures de validación: https://github.com/adam2392/mne-testing-icalabel-data/tree/4e39409af23dd983f98cc08d43b445866f3e04c9/iclabel
