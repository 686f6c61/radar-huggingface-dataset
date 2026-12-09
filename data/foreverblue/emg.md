# ForeverBlue/EMG

## Resumen

PhysioWave-T-sEMG es un codificador (*encoder*) de electromiografía de superficie (sEMG) preentrenado de forma auto-supervisada, publicado por el autor ForeverBlue bajo el paraguas de la familia PhysioWave-T. Se distribuye a través del repositorio `ForeverBlue/EMG` en Hugging Face y está pensado como extractor de características (`feature-extraction`) para señales biosignal, no como modelo generativo. Con 12,1 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a servir de base para tareas downstream sobre señales musculares.

El modelo aborda un problema clásico en el procesamiento de sEMG: la heterogeneidad de los montajes de electrodos (pulseras, arrays de antebrazo y rejillas de alta densidad). PhysioWave-T resuelve esto mediante un transformer compartido que atiende tres disposiciones de electrodos a través de frontends wavelet específicos de ruta, con la identidad del electrodo codificada como un *embedding* aprendido del nombre del electrodo y no de su índice. El preentrenamiento emplea una auto-codificación enmascarada con doble reconstrucción.

Es relevante ahora porque propone una arquitectura token-eficiente (wavelet) para señales biosignal y porque forma parte de un ecosistema de tres codificadores (EEG, ECG y sEMG) más un modelo de fusión (RALF), lo que permite reutilizar representaciones entre modalidades fisiológicas. La licencia Apache 2.0 facilita su adopción tanto en investigación como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido con frontends wavelet específicos de ruta (masked autoencoder) |
| Parametros totales | 12,1 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de señales biosignal, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El modelo se basa en un transformer compartido de 10,63 M de parámetros (88,2 % del total) que actúa como codificador y que, según la model card, "siempre transfiere" en tareas downstream. A este núcleo se le añaden tres frontends wavelet específicos de ruta que adaptan las distintas disposiciones de electrodos (pulsera, array de antebrazo y rejilla de alta densidad) a un espacio común de tokens. La identidad del electrodo se introduce como un *embedding* aprendido del nombre del electrodo, lo que permite generalizar entre montajes sin depender de índices posicionales. El resto de parámetros corresponde a los patchers y a los dos decodificadores de reconstrucción.

El preentrenamiento es auto-supervisado mediante enmascaramiento con doble reconstrucción. El objetivo combina `0,5·L_spec + 0,5·L_raw + 0,001·L_foldKL`: una cabeza predice parches wavelet plegados y otra predice la forma de onda sEMG preprocesada de los mismos parches enmascarados. El enmascaramiento se aplica antes del frontend wavelet con una ratio de 0,7, y el objetivo espectral se normaliza por parche. Se entrenó durante 45 épocas (de 60 configuradas) sobre 16 GPUs y seis corpus públicos de sEMG, con validación registrada durante las primeras 39 épocas. El checkpoint principal liberado es el de la época 38 (época 39 contando desde 1), seleccionado por tener la menor pérdida de forma de onda cruda y por ser el usado en los resultados downstream del artículo.

## Capacidades

- Extracción de características (*feature extraction*) de señales sEMG de superficie para tareas downstream.
- Codificación de tres montajes de electrodos distintos mediante un transformer compartido y frontends wavelet por ruta.
- Generalización entre disposiciones de electrodos gracias al *embedding* del nombre del electrodo.
- Reconstrucción de parches wavelet y de la forma de onda sEMG (capacidad de preentrenamiento, útil para *fine-tuning*).
- Integración en el ecosistema PhysioWave-T junto con los codificadores EEG y ECG y el modelo de fusión RALF.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo de señales, no de lenguaje.

## Casos de uso

- Clasificación de gestos musculares: el codificador puede congelarse y alimentar un clasificador ligero para reconocer gestos a partir de sEMG de pulsera, aprovechando que el transformer compartido transfiere entre montajes.
- Detección de eventos de crisis en fusión multimodal: junto con los codificadores EEG y ECG y el modelo RALF, el codificador sEMG aporta la rama muscular para la detección de crisis (el repositorio de fusión se llama `RALF-SeizeIT2`).
- Prótesis y interfaces humano-máquina: las representaciones extraídas sirven para decodificar intención motora en tiempo real con un modelo de solo 12,1 M de parámetros, adecuado para hardware embebido.
- Rehabilitación y seguimiento de fatiga muscular: el modelo extrae características de la forma de onda sEMG que pueden alimentar modelos de estimación de fatiga o activación muscular.
- Investigación en biosignales: uso como extractor de características preentrenado para comparar criterios de selección de checkpoint (total, macro, raw, spec) en tareas downstream, tal como propone la model card.
- *Fine-tuning* sobre montajes propios: se descarga `emg_c1_encoder.pth` para adaptar el codificador a una disposición de electrodos concreta sin arrastrar componentes específicos de ruta.
- Extracción de características en pipelines de datos fisiológicos: al ser un modelo pequeño y con licencia permisiva, puede integrarse en procesos batch de anotación o preprocesado de corpus sEMG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí reporta métricas de validación del preentrenamiento en el checkpoint liberado (época 39):

| Metrica | Valor | Referencia |
|---|---|---|
| Pérdida total | 0,2580 | — |
| Spec MSE | 0,3207 | — |
| Spec NMSE | 0,321 | 1,0 = predecir cero |
| Spec Pearson r | 0,822 | 1,0 = perfecto |
| Raw SmoothL1 | 0,1953 | — |
| Raw NMSE | 0,381 | 1,0 = predecir cero |
| Raw Pearson r | 0,782 | 1,0 = perfecto |
| Total macro por ruta | 0,2315 | — |

Las dos pérdidas de reconstrucción no son comparables entre sí (una es MSE sobre coeficientes wavelet normalizados y la otra SmoothL1 sobre la forma de onda normalizada por ventana); las columnas comparables entre cabezas son las correlaciones y los NMSE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 12,1 M de parámetros en precisión completa el modelo ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; para entrenamiento se usaron 16 GPUs (modelo no especificado en la información disponible).
- Cabe en GPU consumer: sí, con margen amplio, incluidas GPUs de gama baja.
- Opciones de despliegue: al ser pesos PyTorch (`.pth`) y no estar en formatos GGUF u ONNX, el despliegue se realiza mediante PyTorch nativo y el código del repositorio `ForeverBlue816/PhysioWave`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de la misma categoría (codificadores sEMG preentrenados). Los únicos modelos relacionados citados son los propios codificadores EEG y ECG de la familia PhysioWave-T y el modelo de fusión RALF, que no son alternativas sino componentes del mismo ecosistema.

## Limitaciones y advertencias

- Modelo especializado en señales sEMG: no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Sesgos conocidos: no disponibles; la validación está dominada por los corpus más grandes, lo que puede favorecer a los montajes mejor representados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la reconstrucción de señal puede producir salidas plausibles no fieles en regímenes poco representados.
- Limitaciones de contexto o idioma: no aplica idioma; la longitud de contexto (ventana de señal) no está documentada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los corpus públicos de sEMG usados en el preentrenamiento.
- Caveat de producción: el checkpoint principal (`epoch38`) no es el de menor pérdida total; la model card advierte que la selección de checkpoint debe validarse en la tarea downstream concreta.
- El repositorio tiene pocas descargas (24) y un solo *like*, por lo que la validación comunitaria es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ForeverBlue/EMG
- Paper PhysioWave-T: https://huggingface.co/papers/2611.08969
- arXiv 2611.08969: https://arxiv.org/abs/2611.08969
- arXiv 2506.10351: https://arxiv.org/abs/2506.10351
- Codificador EEG: https://huggingface.co/ForeverBlue/EEG
- Codificador ECG: https://huggingface.co/ForeverBlue/ECG
- Modelo de fusión RALF: https://huggingface.co/ForeverBlue/RALF-SeizeIT2
- Código: https://github.com/ForeverBlue816/PhysioWave
