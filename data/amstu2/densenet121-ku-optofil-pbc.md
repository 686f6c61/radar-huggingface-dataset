# amstu2/densenet121-ku-optofil-pbc

## Resumen

`densenet121-ku-optofil-pbc` es un modelo de clasificación de imágenes de células sanguíneas periféricas desarrollado por el usuario amstu2. Se trata de una reproducción no oficial del baseline DenseNet-121 publicado en el artículo del dataset KU-Optofil PBC, entrenado desde cero sobre la split de entrenamiento del dataset para clasificar imágenes individuales de células sanguíneas en 13 clases (neutrófilos segmentados, linfocitos, monocitos, eosinófilos, basófilos, blastos, eritroblastos, plaquetas gigantes, agregados plaquetarios, neutrófilos en banda, metamielocitos, mielocitos y linfocitos reactivos).

El modelo emplea la arquitectura DenseNet-121 de torchvision, con 7.050.829 parámetros, y se distribuye en formato safetensors compatible con la librería `timm`. Su relevancia es acotada: sirve como referencia reproducible para tareas de hematología computacional y como punto de partida para investigación educativa, pero no constituye un dispositivo médico ni ha sido validado clínicamente. El autor declara una accuracy del 95,32 % en el split de test (6.310 imágenes), muy cercana al 95,23 % del artículo original, aunque con un Macro F1 inferior (77,89 % frente a 80,59 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (torchvision) |
| Parametros totales | 7.050.829 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 368 × 368 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (compatible con timm) |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional con conexiones densas entre capas, donde cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un mismo bloque. En esta implementación se usa la versión de torchvision, entrenada desde cero (sin pesos preentrenados de ImageNet) sobre la split de entrenamiento de KU-Optofil PBC a resolución 368 × 368, con píxeles escalados a [0, 1] y sin normalización por media/desviación típica.

El entrenamiento empleó AdamW con learning rate 3e-4 con annealing coseno hasta 1e-6, weight decay 0.01, batch size 16, y aumentación de datos basada en flip horizontal y variaciones de brillo/contraste. Se aplicó early stopping sobre la pérdida de validación, deteniéndose tras 73 de las 150 épocas previstas. El artículo original, en cambio, usa Adam a 1e-3 durante 200 épocas sin aumentación ni weight decay, por lo que esta reproducción iguala el resultado del paper pero no su receta exacta.

## Capacidades

- Clasificación de imágenes individuales de células sanguíneas periféricas en 13 clases hematológicas.
- Salida de probabilidades por clase (13 logits) utilizable para análisis de confianza y umbrales.
- Carga directa mediante `timm.create_model("hf_hub:amstu2/densenet121-ku-optofil-pbc", pretrained=True)`.
- Integración con el pipeline de transformaciones de `timm.data`.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales más allá de la clasificación de imagen.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- **Investigación en hematología computacional**: el modelo sirve como baseline reproducible para comparar nuevas arquitecturas (ViT, ConvNeXt, híbridos) sobre el mismo dataset KU-Optofil PBC, con métricas ya publicadas en el split de test.
- **Educación y docencia**: permite ilustrar el flujo completo de entrenamiento de un clasificador médico desde cero, incluyendo aumentación, early stopping y análisis de matriz de confusión.
- **Prototipado de pipelines de análisis de frotis**: puede integrarse en un pipeline que segmenta células de una imagen de frotis y luego clasifica cada recorte, siempre en entorno de laboratorio y no clínico.
- **Análisis de errores entre clases morfológicamente similares**: la matriz de confusión publicada permite estudiar confusiones sistemáticas (linfocito reactivo vs. linfocito, neutrófilo en banda vs. segmentado), útil para diseñar estrategias de reentrenamiento o clases auxiliares.
- **Generación de datasets sintéticos o aumentados**: las predicciones del modelo pueden usarse para etiquetado asistido en conjuntos no anotados, con revisión humana obligatoria.
- **Benchmarking de cuantización y despliegue**: al ser un modelo pequeño (7 M de parámetros), es adecuado para medir latencia en CPU/GPU y comparar formatos de exportación (ONNX, TorchScript) en entornos de laboratorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de KU-Optofil PBC (6.310 imágenes):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Este modelo (DenseNet-121, entrenamiento propio) | 95,32 % | 77,89 % |
| DenseNet-121 del artículo original | 95,23 % | 80,59 % |

Desglose por clase (F1 y número de imágenes de test):

| Clase | F1 | Imágenes de test |
|---|---|---|
| Band Neutrophil | 0,349 | 41 |
| Basophil | 0,991 | 110 |
| Blast | 0,863 | 164 |
| Eosinophil | 0,997 | 373 |
| Erythroblast | 0,900 | 49 |
| Giant Platelet | 0,990 | 568 |
| Lymphocyte | 0,929 | 1.154 |
| Metamyelocyte | 0,608 | 53 |
| Monocyte | 0,915 | 277 |
| Myelocyte | 0,083 | 21 |
| Platelet Cluster | 0,923 | 39 |
| Reactive Lymphocyte | 0,583 | 209 |
| Segmented Neutrophil | 0,993 | 3.252 |

Errores principales: 295 de 6.310 imágenes mal clasificadas, concentradas en pares morfológicamente próximos (linfocito reactivo predicho como linfocito: 87 casos; linfocito como linfocito reactivo: 31; neutrófilo en banda como segmentado: 24; blasto como linfocito: 17; mielocito como metamielocito: 13).

## Requisitos de hardware

- **VRAM estimada**: inferior a 1 GB en fp32 para inferencia por lotes pequeños; el modelo tiene 7,05 M de parámetros (unos 28 MB en fp32, 14 MB en fp16).
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU con latencia aceptable para uso offline.
- **GPU consumer**: cabe holgadamente en GTX 1060, RTX 2060, RTX 3050, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida.
- **Opciones de despliegue**: inferencia directa con `timm` y PyTorch; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no hay versiones GGUF ni soporte específico en llama.cpp u Ollama (no aplica a modelos de visión de este tipo).
- **Latencia y throughput**: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por imagen en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Accuracy (KU-Optofil PBC test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| densenet121-ku-optofil-pbc (este modelo) | 7,05 M | 368 × 368 px | 95,32 % (Macro F1 77,89 %) | CC BY 4.0 | Hugging Face (timm) |
| DenseNet-121 del artículo KU-Optofil PBC | ~7 M | no especificado en la ficha | 95,23 % (Macro F1 80,59 %) | no disponible | Solo resultados en el paper |
| Otras arquitecturas sobre KU-Optofil PBC | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única referencia directa es el baseline del artículo original.

## Limitaciones y advertencias

- **No validado clínicamente**: el modelo no es un dispositivo médico y no debe usarse en diagnóstico ni en decisiones clínicas.
- **Sesgo de dominio**: todas las imágenes provienen de un único hospital, escáner y tinción; se espera un rendimiento notablemente inferior en muestras de otros centros o protocolos de tinción.
- **Fuga potencial por paciente**: la split de test es por imagen y no por paciente, por lo que la accuracy puede estar sobreestimada para pacientes no vistos.
- **Clases raras poco fiables**: recall aproximado del 5 % para Myelocyte, 27 % para Band Neutrophil y 50 % para Reactive Lymphocyte; el Macro F1 de 77,89 % está dominado por estas clases.
- **Confusión entre clases morfológicamente próximas**: linfocito reactivo vs. linfocito, neutrófilo en banda vs. segmentado, blasto vs. linfocito.
- **Reproducción no oficial**: no está afiliado a los autores del dataset ni del artículo; es una única ejecución de entrenamiento, sin validación cruzada.
- **Licencia CC BY 4.0**: permite uso comercial con atribución, pero la licencia no sustituye la necesidad de validación regulatoria en contextos sanitarios.
- **Alucinación**: no aplica en el sentido de modelos generativos, pero sí existe riesgo de predicciones confiadas e incorrectas en clases raras, por lo que se recomienda umbral de confianza y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amstu2/densenet121-ku-optofil-pbc
- Dataset KU-Optofil PBC en Zenodo: https://doi.org/10.5281/zenodo.17333317
- Artículo del dataset (Scientific Data): https://doi.org/10.1038/s41597-026-06761-y
- Librería timm: https://github.com/huggingface/pytorch-image-models
