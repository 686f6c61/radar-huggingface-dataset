# FarhanKO/kidney-disease-prediction

## Resumen

Kidney CT Classifier es un modelo de clasificación de imágenes médicas desarrollado por FarhanKO que identifica cortes de tomografía computarizada (TC) renal en cuatro categorías: quiste, normal, cálculo y tumor. Forma parte del módulo renal del proyecto Disease-Risk-Prediction y se distribuye como una cascada de inferencia que combina un detector de fuera de distribución (OOD) con un clasificador DenseNet121 afinado sobre ImageNet.

El modelo resuelve un problema concreto de triaje: dado un corte axial de TC renal de 224 × 224 píxeles, devuelve una etiqueta con probabilidad asociada y un estado (`accepted`, `review` o `rejected`) que permite derivar casos dudosos a revisión clínica. La arquitectura desplegada es DenseNet121 con fine-tuning completo, complementada por un ensemble opcional de cuatro modelos (ResNet50V2, EfficientNetV2B0 y ConvNeXtTiny) y una puerta OOD basada en Isolation Forest sobre embeddings.

Es relevante ahora por su enfoque de cascada con control de confianza y rechazo explícito de entradas no renales, poco habitual en modelos de clasificación médica de tamaño reducido. No obstante, se entrenó con solo 123 TC de hospitales de una única ciudad y el autor lo declara explícitamente como herramienta de investigación y educación, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN DenseNet121 (ImageNet, fine-tuning completo) + puerta OOD Isolation Forest sobre embeddings |
| Parametros totales | no disponible (pesos desplegados: 84 MB en formato .keras) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada 224 × 224 × 3) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints .keras en float32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | other (investigación y educación; no es dispositivo médico) |
| Formato de pesos | .keras (Keras 3, backend torch); puerta OOD en .joblib (pickle de scikit-learn) |

## Arquitectura y entrenamiento

El modelo desplegado es un DenseNet121 preentrenado en ImageNet y afinado completamente sobre cortes de TC renal. La entrada se preprocesa en escala de grises, se rellena a cuadrado con negro, se redimensiona a 224 × 224 con filtro BOX de PIL, se replica a tres canales y se mantiene en float32 en rango 0–255; cada modelo reescala internamente, por lo que no debe dividirse por 255. La salida es una distribución softmax sobre cuatro clases en el orden Cyst, Normal, Stone, Tumor.

El sistema completo es una cascada de tres etapas: primero una puerta OOD (Isolation Forest entrenada sobre embeddings de DenseNet121) descarta cortes que no son TC renal; después el clasificador asigna clase y confianza; finalmente el umbral de 0,75 decide entre `accepted` y `review`. El repositorio incluye además checkpoints de fase 1 con backbone congelado (solo cabeza), un CNN pequeño entrenado desde cero como línea base y cuatro miembros de ensemble (ResNet50V2, EfficientNetV2B0, ConvNeXtTiny y DenseNet121) que se combinan por voto suave con la opción `--ensemble`. El conjunto de entrenamiento declarado son 123 TC de hospitales de una misma ciudad, con split de test a nivel de escaneo y deduplicación.

## Capacidades

- Clasificación de cortes de TC renal en cuatro clases: quiste, normal, cálculo y tumor.
- Detección de fuera de distribución: rechaza entradas que no son TC renal antes de clasificar.
- Control de confianza con umbral configurable (0,75 por defecto) y estado `review` para casos dudosos.
- Ensemble opcional por voto suave de cuatro arquitecturas afinadas.
- Explicabilidad mediante Grad-CAM en el pipeline completo del repositorio de GitHub.
- Inferencia por línea de comandos y por API Python (`KidneyCTClassifier`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Triaje previo a lectura radiológica: el modelo clasifica cortes axiales y marca como `review` los que quedan por debajo de 0,75 de confianza, de modo que el radiólogo prioriza casos dudosos en lugar de revisar todo el volumen.
- Filtrado de datasets de TC renal: la puerta OOD permite descartar automáticamente imágenes que no corresponden a riñón antes de incorporarlas a un conjunto de entrenamiento o validación.
- Docencia y demostración de pipelines de imagen médica: el repositorio incluye checkpoints de fase 1, línea base desde cero y mapas Grad-CAM, lo que lo hace útil para comparar estrategias de transfer learning en un curso o taller.
- Prototipado de sistemas de segunda lectura: integrado como etapa de preanálisis en una herramienta de soporte que presenta al clínico la clase predicha y el mapa de calor asociado.
- Investigación en detección de anomalías: la combinación de embeddings DenseNet121 con Isolation Forest sirve como referencia para experimentos de OOD en imágenes médicas.
- Evaluación reproducible de ensembles: los cuatro checkpoints afinados permiten medir la ganancia de un voto suave frente al modelo único en un split de test a nivel de escaneo.
- No debe usarse para diagnóstico, decisión terapéutica ni como dispositivo médico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test del dataset CT KIDNEY DATASET Normal-Cyst-Tumor and Stone, deduplicado y con separación a nivel de escaneo:

| Metrica | Valor |
|---|---|
| Test accuracy | 0,894 |
| Test macro-F1 | 0,867 |
| Test macro ROC-AUC | 0,976 |
| Porcentaje de cortes rechazados por la puerta OOD | 3,64 % |

El autor indica que `inference.py` reproduce exactamente estas métricas (accuracy 0,8942) sobre el split completo de test.

## Requisitos de hardware

- VRAM estimada para el modelo desplegado: menos de 1 GB en float32 para DenseNet121 a 224 × 224; el checkpoint ocupa 84 MB.
- Descarga completa del repositorio: aproximadamente 1,1 GB (nueve checkpoints, puerta OOD y metadatos); la cascada desplegada requiere unos 90 MB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer; el ensemble de cuatro modelos eleva el uso de memoria pero sigue siendo modesto.
- Opciones de despliegue: script `inference.py` del repositorio de Hugging Face, pipeline `src/predict.py` del repositorio de GitHub, o carga directa con `keras.models.load_model` usando backend torch.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias: Keras 3 con backend torch, PyTorch, scikit-learn 1.8 (fijado en `requirements.txt`), numpy, pillow y huggingface_hub.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa de la misma categoría (clasificación de TC renal con transfer learning), podrían considerarse variantes de ResNet o EfficientNet afinadas sobre el mismo dataset, pero no se han publicado métricas comparables que permitan una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kidney CT Classifier (DenseNet121) | no disponible (84 MB de pesos) | no aplica | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 123 TC de hospitales de una única ciudad: la generalización a otros equipos, protocolos de adquisición y poblaciones no está validada.
- No es un dispositivo médico; el autor restringe su uso a investigación y educación y prohíbe explícitamente su empleo para diagnóstico o decisiones de tratamiento.
- Riesgo de alucinación en sentido clasificatorio: puede asignar una clase con alta confianza a cortes ambiguos o artefactados; el umbral de 0,75 mitiga pero no elimina este riesgo.
- La puerta OOD rechaza el 3,64 % de los cortes del propio test, lo que implica pérdida de cobertura en producción.
- El archivo `.joblib` de la puerta OOD es un pickle: solo debe cargarse desde fuentes de confianza y con la versión de scikit-learn fijada (1.8).
- Sesgos demográficos, de sexo o de etnia no documentados; la composición del dataset de entrenamiento no se detalla.
- Sin soporte multilingüe ni de texto; no apto para tareas fuera de clasificación de imagen.
- Licencia "other" sin texto completo en la información disponible: conviene revisar los términos antes de cualquier uso comercial.
- El ensemble y los checkpoints de fase 1 se ofrecen para comparación; solo DenseNet121 está desplegado en la cascada por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FarhanKO/kidney-disease-prediction
- Repositorio de pesos: https://huggingface.co/FarhanKO/kidney-ct-classifier
- Proyecto Disease-Risk-Prediction: https://github.com/FarhanKO/Disease-Risk-Prediction
- Dataset CT KIDNEY DATASET Normal-Cyst-Tumor and Stone: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
