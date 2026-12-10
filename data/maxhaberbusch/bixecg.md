# maxhaberbusch/BixECG

## Resumen

BixECG es un modelo compacto de delineación de electrocardiograma (ECG) a nivel de muestra, desarrollado por el grupo de Max Haberbusch (Medical University of Vienna) y descrito en el manuscrito "A Compact, Uncertainty-Aware mLSTM Model for Real-Time ECG Delineation on Edge Devices" (Lung et al., 2026, en revisión). El modelo clasifica cada muestra de un ECG de una sola derivación en una de cuatro clases: ausencia de onda (NW), onda P, complejo QRS u onda T. Frente a los enfoques habituales basados en transformers de gran tamaño, BixECG apuesta por una arquitectura recurrente bidireccional con memoria matricial (mLSTM, el bloque de la familia xLSTM) que cabe en microcontroladores.

El interés principal reside en su extrema eficiencia: 2.522 parámetros (unos 10 kB en float32) y una ventana de entrada de 300 muestras a 250 Hz (un latido, 1,2 s). Esto permite ejecutar la delineación en tiempo real en hardware de clase Cortex-M7 (Arduino Portenta H7), algo inviable para modelos de ECG basados en transformers. El modelo se distribuye con pesos PyTorch y también en formato de firmware (cabecera C y binario float32 plano) para despliegue embebido.

La versión v1.1.0 introduce un cambio de protocolo de evaluación: las ventanas se anclan al pico R detectado por el mismo detector que corre en el dispositivo (Pan-Tompkins), en lugar de a la anotación ideal, lo que alinea la métrica con la cadena de señal real de despliegue. Los resultados reportados con este protocolo son macro-F1 de 0,921 en LUDB y 0,878 en LVAD-DB, con calibración de incertidumbre (ECE) de 0,054 y 0,038 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mLSTM bidireccional (familia xLSTM): 3 bloques, dimensión de embedding 8, 1 cabeza, convolución causal de kernel 11; una pila compartida entre el pase directo y el invertido en el tiempo |
| Parametros totales | 2.522 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 300 muestras (1,2 s a 250 Hz); no es un modelo de contexto textual |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float32; formato de firmware float32 plano) |
| Idiomas soportados | no aplica (modelo de señal, no de lenguaje) |
| Licencia | GPL-2.0-only (© Medical University of Vienna) |
| Formato de pesos | PyTorch `state_dict` (`.pt`), cabecera C y binario float32 plano para firmware |

## Arquitectura y entrenamiento

BixECG emplea una arquitectura recurrente bidireccional basada en el bloque mLSTM de xLSTM, con memoria matricial en lugar de la memoria vectorial de las LSTM clásicas. Consta de 3 bloques con dimensión de embedding 8, una sola cabeza y una convolución causal de kernel 11. Una única pila de parámetros se comparte entre el pase hacia delante y el pase sobre la señal invertida en el tiempo, lo que reduce el recuento de parámetros a 2.522. La entrada es un ECG de una sola derivación a 250 Hz, filtrado paso banda 0,5–40 Hz, con ventana de 300 muestras que comienza en el inicio del QRS derivado del detector, y normalización z-score por ventana. La salida son logits por muestra sobre las cuatro clases {NW, P, QRS, T}.

El entrenamiento se realizó sobre QTDB (PhysioNet). La receta por defecto (`bixecg_mlstm_2522_detaug.pt`) usa ventanas ancladas al detector (picos R segmentados con Pan-Tompkins) y aumento de datos: jitter del ancla con σ de 40 ms, estiramiento temporal de ±10 %, deriva de línea base y ruido gaussiano. Se conserva además una receta anterior (`bixecg_mlstm_2522.pt`) con ventanas ancladas a la anotación y sin aumento, que fue la desplegada en el piloto en dispositivo. El modelo incorpora conciencia de incertidumbre (ECE reportado), aunque la model card no detalla el mecanismo exacto de calibración más allá de la evaluación con ECE.

## Capacidades

- Delineación de ECG a nivel de muestra: clasifica cada muestra en NW, P, QRS o T.
- Procesamiento de señal de una sola derivación a 250 Hz con ventana de 300 muestras.
- Inferencia en tiempo real en microcontroladores de clase Cortex-M7 (Arduino Portenta H7).
- Estimación de incertidumbre calibrada (ECE de 0,054 en LUDB y 0,038 en LVAD-DB).
- Robustez a jitter de ancla, estiramiento temporal, deriva de línea base y ruido gaussiano gracias al aumento de datos.
- Despliegue en firmware mediante pesos en cabecera C y binario float32 plano.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de señal, no de lenguaje.

## Casos de uso

- Monitorización cardíaca en wearables: el modelo cabe en un microcontrolador de bajo consumo y puede delimitar ondas P, QRS y T en tiempo real sobre el propio dispositivo, sin enviar la señal a la nube.
- Dispositivos médicos implantables o portátiles: con 2.522 parámetros y ~10 kB de pesos, es viable en hardware con memoria y energía muy limitadas, como marcapasos o parches ECG.
- Detección de arritmias como etapa previa: la delineación por muestra alimenta módulos posteriores de análisis de intervalos (PR, QT, QRS) para clasificación de arritmias.
- Investigación clínica con incertidumbre: el ECE bajo permite filtrar latidos de baja confianza en estudios con ruido o artefactos, derivando la revisión manual.
- Telemedicina y ECG domiciliario: procesamiento local en dispositivos de bajo coste para triaje inicial antes de la revisión por un cardiólogo.
- Sistemas de ayuda a la decisión en LVAD (dispositivos de asistencia ventricular): el modelo fue evaluado en LVAD-DB, un escenario con morfologías alteradas y ruido específico.
- Educación y prototipado: al ser un modelo pequeño y con código abierto, sirve para experimentar con arquitecturas mLSTM en señales biomédicas.

## Benchmarks y rendimiento

Evaluación con tolerancias de frontera P ±52 ms, QRS ±48 ms, T ±124 ms y ventanas ancladas al detector (protocolo v1.1.0):

| Conjunto de test externo | Macro-F1 | Cohen's κ | ECE |
|---|:---:|:---:|:---:|
| LUDB | 0,921 | 0,894 | 0,054 |
| LVAD-DB (agregado de dos anotadores) | 0,878 | 0,837 | 0,038 |

No se han publicado en la información disponible resultados comparativos con otros modelos de delineación (por ejemplo, redes profundas tipo U-Net o transformers de ECG) ni métricas de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable (2.522 parámetros, ~10 kB en float32); no requiere GPU.
- GPU recomendadas: no aplica; el modelo está pensado para CPU y microcontroladores.
- Cabe en cualquier GPU de consumo e incluso en hardware embebido; el objetivo declarado es Cortex-M7 (Arduino Portenta H7).
- Opciones de despliegue: PyTorch (paquete `bixecg`, Python ≥ 3.11), firmware en C con pesos en cabecera y binario float32 plano. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se proporcionan cifras concretas; la model card afirma ejecución en tiempo real en microcontroladores, pero sin valores medidos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de delineación de ECG (por ejemplo, enfoques basados en U-Net, CNN o transformers). La model card no incluye tabla comparativa ni referencias a alternativas. No disponible.

## Limitaciones y advertencias

- Modelo específico de señal: no es un modelo de lenguaje y no admite prompts, tool calling ni razonamiento textual.
- Entrenado únicamente con QTDB; la generalización a otras poblaciones, derivaciones o dispositivos requiere validación adicional.
- Requiere preprocesado estricto: filtrado 0,5–40 Hz, 250 Hz, ventana de 300 muestras anclada al QRS y normalización z-score por ventana; desviarse de este pipeline degrada el rendimiento.
- La evaluación con ventanas ancladas a la anotación (v1.0.0) era optimista y no es comparable con la tabla actual; hay que usar el protocolo v1.1.0 para comparaciones justas.
- Los datos de LVAD-DB y del piloto D-Heart no se distribuyen por protección de datos; solo están disponibles bajo petición al autor correspondiente.
- Licencia GPL-2.0-only: el uso comercial implica obligaciones de copyleft sobre el software derivado; revisar compatibilidad antes de integrar en productos propietarios.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí existe riesgo de clasificación errónea en latidos con morfologías anómalas o ruido intenso; el ECE reportado ayuda a filtrar casos dudosos.
- No se han publicado métricas de latencia, consumo energético ni throughput en la información disponible.
- Modelo con muy pocas descargas (17) y sin likes: ecosistema pequeño y poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/maxhaberbusch/BixECG
- Repositorio de código: https://github.com/CellularSyntax/BixECG
- Firmware y scripts de despliegue: https://github.com/CellularSyntax/BixECG/tree/v1.1.0/deployment
- Script de reentrenamiento con anclaje al detector: `scripts/retrain_anchor_experiment.py` en el repositorio
- Archivo software y pesos (Zenodo): https://doi.org/10.5281/zenodo.23196330
- QTDB (PhysioNet): no disponible en la información proporcionada
- LUDB (PhysioNet): no disponible en la información proporcionada
