# lincbrain/axonsynth

## Resumen

AxonSynth es un modelo de segmentación de imágenes 3D basado en una U-Net tridimensional de MONAI, desarrollado por lincbrain, especializado en la segmentación de axones en imágenes de microscopía light-sheet. El modelo resuelve un problema concreto en neurociencia: la identificación automática de axones en volúmenes de tejido nervioso adquiridos con microscopía de hoja de luz, una tarea que manualmente resulta extremadamente costosa y propensa a errores. Se distribuye como un checkpoint de PyTorch (`best_model.pt`) para su uso con la librería MONAI.

La arquitectura es una U-Net 3D con aproximadamente 4,8 millones de parámetros, entrenada sobre parches de 128 × 128 × 128 vóxeles a resolución isotrópica de 0,8 µm. El modelo segmenta tres clases: fondo, envoltura del axón e interior del axón, permitiendo calcular la probabilidad de primer plano axonal sumando las dos últimas. Su innovación principal es el uso de datos sintéticos con aleatorización de dominio (domain randomization) para el entrenamiento, lo que busca mejorar la generalización a volúmenes reales de microscopía sin necesidad de anotaciones densas masivas.

Es relevante ahora porque aborda la escasez de datos anotados en neurociencia de imagen, un cuello de botella habitual en pipelines de reconstrucción axonal. El repositorio es pequeño (0,1 GB) y el modelo está pensado para inferencia sobre volúmenes preparados a 0,8 µm, con una CLI específica en el repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MONAI 3D U-Net |
| Parametros totales | aproximadamente 4,8 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best_model.pt`) |

## Arquitectura y entrenamiento

El modelo es una U-Net tridimensional implementada con MONAI, con codificador y decodificador convolucionales y conexiones de salto, adaptada a volúmenes de microscopía. Trabaja sobre parches de 128 × 128 × 128 vóxeles a resolución isotrópica de 0,8 µm y produce tres canales de salida correspondientes a fondo, envoltura del axón e interior del axón. La probabilidad binaria de primer plano axonal se obtiene sumando las probabilidades de envoltura e interior.

El entrenamiento se realizó sobre imágenes sintéticas generadas con aleatorización de dominio, según indica la model card. El checkpoint principal (`best_model.pt`) fue seleccionado en la época 136. No se especifican en la información disponible el número total de tokens o vóxeles de entrenamiento, la composición exacta del dataset sintético, ni si se emplearon técnicas de ajuste fino supervisado o RLHF/DPO (no aplicables a este tipo de modelo). La innovación destacable es precisamente el enfoque de datos sintéticos con domain randomization para reducir la dependencia de anotaciones reales en microscopía light-sheet.

## Capacidades

- Segmentación 3D de axones en imágenes de microscopía light-sheet.
- Clasificación en tres clases: fondo, envoltura del axón e interior del axón.
- Cálculo de probabilidad binaria de primer plano axonal mediante suma de canales.
- Inferencia sobre volúmenes preparados a 0,8 µm isotrópicos en el orden de ejes del modelo.
- Umbral de decisión configurable en la CLI de inferencia.
- Guardado de la entrada normalizada, probabilidad de primer plano, máscara binaria y ajustes de inferencia.
- Evaluación frente a volúmenes de ground-truth densos con métricas Dice y overlays de verdaderos positivos, falsos positivos y falsos negativos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Reconstrucción axonal en estudios de conectómica: el modelo segmenta axones en volúmenes de light-sheet a 0,8 µm, permitiendo generar máscaras binarias que alimentan pipelines de trazado y análisis de conectividad en tejido nervioso.
- Análisis de densidad axonal en muestras de tejido: con la máscara binaria y la probabilidad de primer plano, se puede cuantificar la fracción de volumen ocupada por axones en regiones de interés.
- Aceleración de anotación manual: las predicciones del modelo pueden servir como preanotaciones que un experto revisa y corrige, reduciendo el tiempo de etiquetado denso en neurociencia.
- Control de calidad en adquisición de microscopía: comparar la segmentación automática con ground-truth en casos de prueba permite detectar volúmenes con artefactos o resolución incorrecta.
- Investigación en generalización de datos sintéticos: el modelo sirve como referencia para estudiar cómo el domain randomization afecta a la transferencia a volúmenes reales, gracias a la evaluación con métricas Dice y overlays.
- Prototipado en pipelines de neuroimagen: al ser un checkpoint pequeño (0,1 GB) y una U-Net de 4,8 M de parámetros, se puede integrar en flujos de procesamiento por lotes con GPU para segmentar múltiples volúmenes de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,8 M de parámetros y parches de 128³, el checkpoint es pequeño (0,1 GB) y cabe holgadamente en GPUs de consumo, aunque el consumo real depende del tamaño del volumen y del modo de stitching.
- GPU recomendadas: no especificadas en la información disponible; la CLI incluye la opción `--require-cuda`, lo que indica que la inferencia está pensada para GPU.
- Cabe en GPU de consumo: sí, por tamaño del modelo (4,8 M de parámetros), aunque no se detallan modelos concretos.
- Opciones de despliegue: inferencia mediante el script `inference/infer_lsm.py` del repositorio de GitHub, con entorno conda (`environment.yml`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo muy específico de segmentación axonal 3D en light-sheet microscopy y no se han encontrado alternativas con datos verificables en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AxonSynth | ~4,8 M | no aplica | no disponible | AGPL-3.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado con datos sintéticos; su generalización a volúmenes reales de microscopía depende del domain randomization y no se cuantifica en la información disponible.
- Requiere que la entrada esté preparada a 0,8 µm isotrópicos y en el orden de ejes del modelo; volúmenes con otra resolución o ejes pueden producir resultados incorrectos.
- El umbral de decisión es configurable (por defecto 0,5); un umbral inadecuado altera la sensibilidad y especificidad de la máscara binaria.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación, evaluables con las métricas y overlays del repositorio.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red y distribución; es necesario revisar los términos antes de uso comercial o integración en servicios.
- No se especifican sesgos de dominio (por ejemplo, tipos de tejido, especies o condiciones de adquisición) en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lincbrain/axonsynth
- Repositorio de código: https://github.com/lincbrain/axonsynth
- Funciones de métricas: https://github.com/lincbrain/axonsynth/blob/main/paper_analysis/metrics.py
