# ianpan/ct-head-hemorrhage-detection-crop576

## Resumen

El modelo `ct-head-hemorrhage-detection-crop576` es un ensemble de clasificación y segmentación de hemorragias intracraneales en tomografías computarizadas (TC) axiales de cabeza, desarrollado por el usuario ianpan. Detecta tanto la presencia global de cualquier hemorragia intracraneal como cinco subtipos específicos, operando a nivel de corte individual y de serie completa. Combina tres familias de backbones (arquitecturas timm) con cabezas de clasificación espacial de stride 16 y un decodificador U-Net binario para localización exploratoria.

El modelo resuelve un problema clínico concreto: el triaje retrospectivo de estudios de TC craneal para identificar hemorragias, una tarea de alta relevancia en radiología de urgencias. Su diseño prioriza la investigación retrospectiva sobre el uso clínico en tiempo real. Utiliza una ventana de contexto espacial de 576 píxeles en el lado largo, con lienzos rectangulares específicos por backbone, y emplea un recorte de cabeza aprendido a nivel de serie.

Con 91.831.972 parámetros totales y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a inferencia sobre imágenes médicas. La versión crop576 sustituye MaxViT-Tiny por MaxxViT-V2 Nano, entrena sobre la cohorte curada V7 e incorpora un cabezal de serie aprendido, diferenciándose de la variante `-alt` publicada anteriormente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de tres backbones timm con cabezas de clasificación espacial (stride 16) y decodificador U-Net binario |
| Parámetros totales | 91.831.972 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; ventana espacial de 576 píxeles en el lado largo) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres estudiantes encoder–decoder correspondientes a la época 50 de entrenamiento, cada uno basado en una familia de backbone distinta del ecosistema timm. Cada estudiante incorpora una cabeza de clasificación espacial con stride 16 y un decodificador U-Net binario que produce mapas de localización exploratorios. La inferencia a nivel de serie emplea un método de pooling de logits (mean-logit y series-pooling) idéntico al del modelo `-alt` publicado, combinando las predicciones de los tres estudiantes mediante media de logits.

El preprocesado incluye un recorte de cabeza aprendido a nivel de serie y un clasificador TotalClassifier utilizado para la selección de anatomía (intervalo cerebro/cráneo). Las imágenes se redimensionan a un lado largo de 576 píxeles con lienzos rectangulares específicos por backbone, y se aplican tres ventanas de HU (unidades Hounsfield) antes de apilar los canales en un tensor de 9 canales. El entrenamiento se realizó sobre la cohorte curada V7. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión de este tipo).

## Capacidades

- Clasificación de cualquier hemorragia intracraneal a nivel de corte individual y de serie completa.
- Clasificación de cinco subtipos de hemorragia intracraneal.
- Segmentación binaria exploratoria mediante decodificador U-Net (mapas de localización).
- Puntuación de cerebro y cráneo por corte, con indicador de retención.
- Procesamiento de series DICOM axiales MONOCHROME2 de un solo fotograma con calibración HU.
- Procesamiento de volúmenes NumPy en formato `(slices, rows, columns)` en orientación axial nativa.
- Generación de mapas de logits y probabilidades de segmentación en coordenadas de píxel nativas.
- Soporte de inferencia en GPU (CUDA) y CPU, con autocast bf16 en GPU compatibles.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Triaje retrospectivo de TC craneal: el modelo puntúa series completas y genera un JSON con las seis probabilidades por serie y por corte, permitiendo priorizar estudios con sospecha de hemorragia en revisiones de cohortes históricas.
- Investigación en detección de hemorragias: sirve como línea base reproducible para estudios comparativos, con revisión fijada por commit para garantizar la reproducibilidad de los resultados.
- Localización exploratoria de hemorragias: el decodificador U-Net produce mapas de segmentación y logits por corte que permiten inspeccionar visualmente las regiones sospechosas, útil para validación cualitativa por radiólogos.
- Control de calidad de pipelines DICOM: las puntuaciones de cerebro y cráneo por corte y el indicador de retención permiten verificar que el recorte de cabeza y la selección de anatomía funcionan correctamente en un lote de estudios.
- Procesamiento por lotes en entornos desconectados: con `local_files_only=True` y caché previa de los repositorios, puede ejecutarse en infraestructura sin acceso a internet, manteniendo los datos de pacientes en la máquina local.
- Integración en pipelines de investigación con NumPy: la API `prepare_series` y el preprocesado `resize` permiten incorporar el modelo a flujos que ya dispongan de volúmenes HU en memoria, sin depender de la lectura directa de DICOM.
- Evaluación de subtipos hemorrágicos: las seis probabilidades (cualquier hemorragia más cinco subtipos) permiten análisis estratificados por tipo de hemorragia en estudios poblacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara la métrica `roc_auc` en los tags, pero no se proporcionan valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 91,8 millones de parámetros y entrada de 576 píxeles en el lado largo, la huella es moderada. El ejemplo de la model card usa `batch_size` de 8 y sugiere reducirlo si la inferencia excede la memoria de GPU disponible.
- GPU recomendadas: no se especifican modelos concretos. El código soporta CUDA y CPU, con autocast bf16 en GPU que lo soporten.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo (0,4 GB de repositorio), aunque no se confirma en la información disponible.
- Opciones de despliegue: carga mediante `transformers.AutoModel` con `trust_remote_code=True`; requiere PyTorch 2.6.0 y torchvision 0.21.0, más las dependencias fijadas en `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ct-head-hemorrhage-detection-crop576 (este) | 91.831.972 | 576 px lado largo | Clasificación y segmentación de hemorragias en TC | Apache 2.0 | Hugging Face |
| ct-head-hemorrhage-detection-alt | No disponible | No disponible | Clasificación de hemorragias en TC | No disponible | Hugging Face |
| ct-head-hemorrhage-detection (MaxViT/BiGRU original) | No disponible | No disponible | Clasificación de hemorragias en TC | No disponible | Hugging Face |

Los tres modelos pertenecen al mismo autor y abordan la misma tarea; las diferencias principales son la composición del ensemble, el preprocesado y la cohorte de entrenamiento. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas de rendimiento.

## Limitaciones y advertencias

- Uso previsto exclusivamente retrospectivo y de investigación; no está validado para uso clínico ni diagnóstico en tiempo real.
- Requiere series DICOM axiales MONOCHROME2 de un solo fotograma con geometría y calibración HU por instancia; las sintaxis de transferencia comprimidas necesitan un decodificador de píxeles pydicom compatible.
- No soporta adquisiciones repetidas o intercaladas en el ejemplo de volumen NumPy; para esos casos debe usarse `predict_series` sobre la carpeta DICOM original.
- El recorte de cabeza y la selección de anatomía dependen de un modelo TotalClassifier externo que se carga y cachea en la primera llamada; en entornos desconectados debe precargarse.
- Riesgo de alucinación no aplicable en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, sin métricas publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponibles; la cohorte de entrenamiento (V7) no se describe en detalle, lo que impide evaluar su representatividad poblacional.
- Limitaciones de idioma: no aplica (modelo de imagen), pero la documentación y la API están en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso previsto declarado es investigación retrospectiva; el uso clínico queda fuera del alcance declarado por el autor.
- Los datos de pacientes y los archivos de salida permanecen en la máquina local, lo que es relevante para el cumplimiento de privacidad, pero no se detallan garantías adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianpan/ct-head-hemorrhage-detection-crop576
- Ensemble alternativo publicado: https://huggingface.co/ianpan/ct-head-hemorrhage-detection-alt
- Modelo original MaxViT/BiGRU: https://huggingface.co/ianpan/ct-head-hemorrhage-detection
- Reproducción del entrenamiento (GitHub): https://github.com/i-pan/ct-head-hemorrhage-detection/blob/2c3f64a9f50e91cc933460683762a5a8157a0cc7/docs/ICH_CROP576.md
- Dependencias de inferencia: https://huggingface.co/ianpan/ct-head-hemorrhage-detection-crop576/resolve/main/requirements.txt
