# MHkhan50/chestxray14-densenet121-calibrated

## Resumen
`MHkhan50/chestxray14-densenet121-calibrated` es un clasificador de imagen torácica frontal basado en DenseNet121 que devuelve una probabilidad calibrada para cada uno de los 14 hallazgos del dataset NIH ChestX-ray14 (Wang et al., 2017). Lo publica Muzammal Hussain (ORCID 0009-0001-2570-5686) como artefacto de investigación asociado a su artículo sobre miscalibración por pesos de clase, y se distribuye en formato ONNX con los pesos y un fichero de parámetros de calibración de Platt por clase.

El problema que aborda es doble: la clasificación multi-etiqueta de patologías en radiografía de tórax y, sobre todo, la calibración de las probabilidades de salida. El modelo aplica una regresión logística univariante por hallazgo (`p_cal = sigmoid(a · logit(p_raw) + b)`) ajustada sobre las 8.805 imágenes de validación, lo que reduce el error de calibración esperado (ECE) medio de 0,261 a 0,011 y el Brier score de 0,174 a 0,058.

Es relevante porque demuestra de forma reproducible que los pesos de clase usados habitualmente en entrenamiento descalibran los clasificadores de radiografía de forma predecible y corregible, y porque incluye una validación externa sin reentrenamiento sobre CheXpert. El modelo es de uso exclusivamente investigador y no es un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DenseNet121 (CNN con conexiones densas), preentrenada en ImageNet y ajustada fina |
| Parámetros totales | no disponible (DenseNet121 estándar, no se indica recuento en la ficha) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada fija de 224 × 224 píxeles) |
| Tipos de cuantización | no disponible (se distribuye en ONNX float32) |
| Idiomas soportados | no aplica (entrada de imagen; etiquetas en inglés) |
| Licencia | MIT (con la restricción declarada de uso solo investigador) |
| Formato de pesos | ONNX (`chest_xray_densenet121.onnx`) + `platt_params.json` |
| Entrada | Tensor float32 `[1, 3, 224, 224]`, escala de grises replicada en tres canales, redimensionado bilineal, normalización ImageNet |
| Salidas | `probs` (14 sigmoides crudas) y `cams` (mapas de activación de clase) |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 50 descargas, 2 likes |

## Arquitectura y entrenamiento
La red es una DenseNet121 preentrenada en ImageNet y ajustada fina sobre NIH ChestX-ray14 con la partición oficial por paciente: 77.719 imágenes de entrenamiento, 8.805 de validación y 25.596 de test, sin pacientes compartidos entre particiones. La entrada es una radiografía frontal en escala de grises redimensionada a 224 × 224. El entrenamiento usa aumentación con volteos horizontales, optimizador AdamW con tasa de aprendizaje 1e-4, tamaño de lote 128, entropía cruzada binaria ponderada por clase y parada temprana según el AUROC medio de validación, sobre una GPU Kaggle T4.

Se entrenaron tres semillas y se publica la semilla 2, seleccionada por tener el mayor AUROC medio de validación (0,831), no por el de test. La innovación principal no está en la arquitectura sino en el post-procesado: la calibración de Platt por clase ajustada sobre validación convierte las sigmoides crudas en probabilidades que reflejan la prevalencia real de cada hallazgo, corrigiendo el sesgo inducido por los pesos de clase. El modelo ONNX reproduce las probabilidades del modelo PyTorch con una diferencia inferior a 0,2 puntos porcentuales en las tres imágenes de ejemplo de la demo.

## Capacidades
- Clasificación multi-etiqueta de 14 hallazgos torácicos: atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia.
- Salida de probabilidades calibradas por clase, comparables con prevalencias reales, mediante parámetros de Platt ajustados en validación.
- Generación de mapas de activación de clase (`cams`) para localización débil de los hallazgos en la imagen.
- Inferencia en navegador mediante ONNX Runtime Web, con demo pública en Hugging Face Spaces.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto; es un modelo puramente visual de una sola pasada.

## Casos de uso
- Investigación en calibración de modelos médicos: el modelo sirve como referencia reproducible para estudiar cómo los pesos de clase afectan al ECE y al Brier score, y para comparar métodos de recalibración sobre un dataset público.
- Docencia y formación en imagen médica: permite ilustrar clasificación multi-etiqueta, particiones por paciente y métricas de calibración con un artefacto ligero en ONNX.
- Prototipado de sistemas de triaje de investigación: las probabilidades calibradas permiten fijar umbrales con significado probabilístico, algo imposible con sigmoides sin calibrar.
- Análisis de transferencia entre dominios: los datos de validación externa en CheXpert permiten estudiar la caída de AUROC al cambiar de hospital y la necesidad de recalibrar por centro.
- Localización débil de hallazgos: los mapas de activación de clase permiten explorar qué regiones de la radiografía impulsan cada probabilidad en estudios de interpretabilidad.
- Integración en pipelines de evaluación con ONNX Runtime: al ser un único grafo ONNX con entradas y salidas fijas, se puede desplegar en entornos sin PyTorch para benchmarking o comparación de métodos de calibración.
- Auditoría de sesgo de prevalencia: el caso del neumotórax (media calibrada de 0,065 frente a una prevalencia de 0,104 en test) sirve para estudiar cómo la diferencia de prevalencia entre validación y test afecta a la calibración.

## Benchmarks y rendimiento

Resultados en el conjunto de test oficial (25.596 imágenes, partición por paciente):

| Métrica | Valor |
|---|---|
| AUROC medio (14 hallazgos) | 0,803 (intervalo bootstrap por paciente del 95 %: 0,797 a 0,808) |
| ECE medio, crudo → calibrado | 0,261 → 0,011 |
| Brier score medio, crudo → calibrado | 0,174 → 0,058 |

AUROC por hallazgo en test:

| Hallazgo | AUROC |
|---|---|
| Atelectasis | 0,759 |
| Cardiomegaly | 0,874 |
| Effusion | 0,822 |
| Infiltration | 0,692 |
| Mass | 0,807 |
| Nodule | 0,745 |
| Pneumonia | 0,703 |
| Pneumothorax | 0,857 |
| Consolidation | 0,733 |
| Edema | 0,835 |
| Emphysema | 0,918 |
| Fibrosis | 0,812 |
| Pleural thickening | 0,771 |
| Hernia | 0,911 |

Validación externa sin reentrenamiento sobre CheXpert (Stanford), con 64.534 pacientes con etiquetas extraídas de informes y 202 imágenes etiquetadas por radiólogos, para los siete hallazgos compartidos con NIH:

| Hallazgo | AUROC test NIH | CheXpert (etiquetas de informe) | CheXpert (etiquetas de radiólogo) |
|---|---|---|---|
| Atelectasis | 0,759 | 0,680 | 0,751 |
| Cardiomegaly | 0,874 | 0,791 | 0,794 |
| Effusion | 0,822 | 0,824 | 0,851 |
| Pneumonia | 0,703 | 0,580 | 0,840 |
| Pneumothorax | 0,857 | 0,693 | 0,675 |
| Consolidation | 0,733 | 0,683 | 0,872 |
| Edema | 0,835 | 0,728 | 0,808 |
| Media | 0,798 | 0,711 | 0,799 |

El autor señala que el orden de los hallazgos se transfiere de forma moderada: unos 0,09 de AUROC menos con etiquetas extraídas de informes y un rendimiento similar al de NIH en el conjunto pequeño etiquetado por radiólogos, aunque los valores de neumotórax y neumonía son inciertos por contar solo con 7-8 positivos.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; DenseNet121 con entrada de 224 × 224 en float32 ocupa del orden de cientos de megabytes, aunque la ficha no publica el dato exacto. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquiera moderna sirve; el entrenamiento se realizó en una Kaggle T4. Para inferencia en lote, A100, H100, L4 o RTX 4090 aportan margen de sobra; para uso individual, una RTX 3060 o superior es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con soporte CUDA, e incluso en CPU con ONNX Runtime para inferencia puntual.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), Hugging Face Spaces con ONNX Runtime Web; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que el modelo ONNX coincide con PyTorch dentro de 0,2 puntos porcentuales en tres imágenes de ejemplo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MHkhan50/chestxray14-densenet121-calibrated | DenseNet121 + calibración de Platt | no disponible | Imagen 224 × 224 | AUROC medio 0,803 en NIH test; ECE 0,011 | MIT (uso investigador) | ONNX en Hugging Face |
| DenseNet121 ChestX-ray14 sin calibrar (referencia habitual del dataset) | DenseNet121 | no disponible | Imagen 224 × 224 | AUROC medio en torno a 0,80 en la literatura; ECE sin corregir | variable según implementación | múltiples repositorios |
| CheXpert / CheXnet (DenseNet121) | DenseNet121 | no disponible | Imagen 224 × 224 | AUROC comparable en CheXpert; requiere reentrenamiento | variable | pesos públicos en distintos repositorios |

No se dispone en la información proporcionada de una comparativa oficial con otros modelos del mismo benchmark; los datos de la fila de referencia son orientativos y no provienen de la ficha.

## Limitaciones y advertencias
- Uso exclusivamente investigador: el autor declara explícitamente que no es un dispositivo médico y que las salidas no son diagnósticos ni deben usarse en atención al paciente.
- Etiquetas ruidosas: las etiquetas de NIH ChestX-ray14 se extrajeron de informes radiológicos mediante PLN y a veces son incorrectas, lo que limita el techo de rendimiento.
- Un solo centro: el entrenamiento procede de un único sistema hospitalario y la validación externa en CheXpert muestra una caída de unos 0,09 de AUROC con etiquetas extraídas de informes.
- Desplazamiento de prevalencia: el conjunto de test es "más enfermo" que el de validación (62 % frente a 43 % de imágenes con algún hallazgo), por lo que el neumotórax queda infravalorado tras la calibración (media de 0,065 frente a prevalencia de 0,104). Cualquier otro centro necesitaría recalibrar con sus propios pacientes.
- Hallazgos más débiles: infiltración (0,692) y neumonía (0,703), ambos por debajo de 0,71 de AUROC.
- Incertidumbre en la validación externa con etiquetas de radiólogo: solo 202 imágenes y 7-8 positivos para neumotórax y neumonía, por lo que esas cifras no son concluyentes.
- Licencia MIT con restricción declarada de uso investigador: conviene revisar la compatibilidad antes de cualquier uso comercial, aunque la etiqueta de licencia sea permisiva.
- Sesgos no evaluados: la ficha no documenta análisis de sesgo por sexo, edad, etnia ni tipo de equipo, ni evaluación de subgrupos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MHkhan50/chestxray14-densenet121-calibrated
- Demo en navegador: https://huggingface.co/spaces/MHkhan50/chest-xray-14-findings
- Artículo (Zenodo): https://doi.org/10.5281/zenodo.23840865
- Software, cuadernos y resultados (Zenodo): https://doi.org/10.5281/zenodo.23065563
- Repositorio de código: https://github.com/MHKhan50/lung-disease-classification
- Dataset NIH ChestX-ray14 (Wang et al., 2017): https://arxiv.org/abs/1705.02315
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
