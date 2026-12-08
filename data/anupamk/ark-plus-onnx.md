# AnupamK/ark-plus-onnx

## Resumen

Ark+ Swin-Large 768 ONNX es una exportación a formato ONNX en FP32 del checkpoint docente (teacher) del proyecto Ark+, un modelo de clasificación multi-etiqueta de radiografías de tórax. Lo desarrolla AnupamK como artefacto derivado del proyecto de investigación Ark del JLiangLab, y se distribuye únicamente para investigación académica y no comercial. El modelo resuelve el problema de detectar simultáneamente múltiples hallazgos radiológicos sobre una misma imagen, agregando las salidas de seis conjuntos de datos clínicos distintos en un único vector de 52 logits.

La arquitectura subyacente es una Swin Transformer de tamaño Large con resolución de entrada de 768 × 768 píxeles, exportada con opset 17 de ONNX. El artefacto pesa aproximadamente 804 MiB y conserva las seis cabeceras de clasificación originales del checkpoint `Ark6_swinLarge768_ep50.pth.tar`, cada una correspondiente a un corpus radiológico diferente (MIMIC-CXR, CheXpert, ChestX-ray14, RSNA Pneumonia, VinDr-CXR y Shenzhen).

Su relevancia actual es acotada pero concreta: permite ejecutar un modelo de visión médica de tamaño Large en entornos sin PyTorch, incluido ONNX Runtime en CPU y potencialmente el navegador, con una fidelidad numérica verificada frente a la referencia en PyTorch (diferencia absoluta máxima de 0,000003 sobre dos entradas sintéticas). No es un modelo generativo ni conversacional: es un clasificador de imagen puro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin Transformer (Swin-Large), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 768 × 768) |
| Tipos de cuantización | solo FP32 en el artefacto publicado; no se documentan otras variantes |
| Idiomas soportados | no aplica (clasificación de imagen; sin capacidades de texto) |
| Licencia | asu-github-project-license (other), uso académico y no comercial |
| Formato de pesos | ONNX (opset 17), fichero único `Ark6-Swin-Large-768-fp32.onnx` de ~804 MiB |

## Arquitectura y entrenamiento

El modelo es una Swin Transformer de escala Large con ventanas y parches equivalentes al checkpoint original, adaptada a una entrada de 768 × 768 píxeles en orden NHWC y normalización RGB estándar ImageNet (media [0,485, 0,456, 0,406], desviación [0,229, 0,224, 0,225]). La exportación conserva las seis cabeceras de clasificación del checkpoint docente Ark6, de modo que la salida `logits` de forma `[1,52]` se descompone en tramos por corpus: MIMIC-CXR (0:14), CheXpert (14:28), ChestX-ray14 (28:42), RSNA Pneumonia (42:45), VinDr-CXR (45:51) y Shenzhen (51:52). Cada logit debe interpretarse de forma independiente mediante una sigmoide, ya que el modelo es multi-etiqueta y no multiclase.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (improcedentes en un clasificador de imagen). La innovación técnica destacable es la propia exportación ONNX: mantiene el diseño de ventanas y parches del modelo original y reproduce los logits de referencia de PyTorch en ONNX Runtime CPU con un error máximo absoluto de 0,000003 sobre dos entradas sintéticas, lo que la hace apta para despliegues sin dependencia de PyTorch.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 52 salidas agregadas procedentes de seis conjuntos de datos clínicos.
- Detección simultánea de múltiples hallazgos por imagen (cada logit se evalúa con sigmoide independiente).
- Inferencia en ONNX Runtime, incluido el proveedor de ejecución CPU, con fidelidad numérica verificada frente a PyTorch.
- Posible ejecución en navegador, supeditada al proveedor de ejecución y a la memoria disponible del navegador.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades.

## Casos de uso

- Investigación en clasificación de radiografías de tórax: el modelo permite reproducir y comparar resultados sobre los seis corpus integrados sin necesidad de reconstruir el pipeline de PyTorch, usando directamente el fichero ONNX con ONNX Runtime.
- Evaluación de modelos de visión médica en entornos sin GPU: al ejecutarse en ONNX Runtime CPU, sirve para validar hipótesis en estaciones de trabajo convencionales con una fidelidad numérica contrastada frente a la referencia.
- Prototipado de aplicaciones web de demostración: la exportación ONNX puede cargarse en el navegador (sujeto a proveedor de ejecución y memoria) para mostrar la inferencia de un clasificador médico en una demo interactiva.
- Generación de etiquetas auxiliares para conjuntos de datos: las 52 salidas permiten anotar de forma automática imágenes de tórax con múltiples hallazgos y usar esas etiquetas como punto de partida en estudios de investigación.
- Comparación entre cabeceras y corpus: los tramos de logits por dataset (MIMIC-CXR, CheXpert, ChestX-ray14, RSNA, VinDr-CXR, Shenzhen) permiten analizar el comportamiento del modelo por fuente clínica en un mismo artefacto.
- Integración en pipelines de investigación con ONNX: al ser un grafo ONNX estándar de opset 17, se puede encadenar con herramientas de preprocesado y evaluación sin dependencias de PyTorch.
- Reproducibilidad de experimentos académicos: el artefacto documenta la conversión y la equivalencia numérica, lo que facilita replicar resultados en entornos heterogéneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad de la exportación: ONNX Runtime CPU reprodujo los logits de referencia de PyTorch sobre dos entradas sintéticas con una diferencia absoluta máxima de 0,000003.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto FP32 ocupa ~804 MiB en disco y la inferencia en FP32 requiere memoria proporcional al tamaño del modelo y a la resolución de entrada (768 × 768).
- GPU recomendadas: no documentadas por el autor; al tratarse de un grafo ONNX estándar, puede ejecutarse en GPU compatibles con los proveedores de ejecución de ONNX Runtime (CUDA, TensorRT) y en CPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con varios GiB de memoria, aunque el autor no publica requisitos mínimos; la ejecución en CPU está verificada.
- Opciones de despliegue: ONNX Runtime (CPU verificado), potencialmente navegador según proveedor de ejecución; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salidas | Licencia | Formato |
|---|---|---|---|---|---|
| Ark+ Swin-Large 768 ONNX (este) | Swin-Large | 768 × 768 RGB | 52 logits (6 cabeceras) | asu-github-project-license, solo investigación no comercial | ONNX FP32 |
| Checkpoint original Ark6 (`Ark6_swinLarge768_ep50.pth.tar`) | Swin-Large | 768 × 768 | 52 logits (6 cabeceras) | según proyecto Ark (no detallada aquí) | PyTorch |
| Otros clasificadores de tórax (p. ej. CheXpert/CheXnet) | CNN (DenseNet) | variable | variable | variable | PyTorch/TF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a arquitectura, formato y licencia.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: la licencia (asu-github-project-license) restringe el uso a fines académicos y no comerciales; no debe emplearse en producción clínica.
- No es un dispositivo médico ni ha sido validado para diagnóstico; sus salidas no deben interpretarse como consejo médico.
- Riesgo de sesgo y de generalización limitada: el modelo se entrenó sobre seis corpus clínicos concretos y puede comportarse de forma distinta en poblaciones, equipos o protocolos de imagen no representados.
- Riesgo de falsos positivos y falsos negativos inherente a la clasificación multi-etiqueta; cada logit requiere umbralización con sigmoide y validación específica por caso de uso.
- Sin datos publicados de benchmarks clínicos (AUROC, sensibilidad, especificidad) en la información disponible, lo que impide evaluar su rendimiento diagnóstico real.
- Dependencia del preprocesado exacto: normalización ImageNet y orden NHWC con entrada `[1,768,768,3]`; desviaciones en el pipeline degradan la fidelidad.
- La inferencia en navegador no está garantizada: depende del proveedor de ejecución y de la memoria disponible.
- No dispone de soporte multilingüe, tool calling ni razonamiento, por lo que no es adecuado para tareas conversacionales o de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnupamK/ark-plus-onnx
- Descarga del artefacto ONNX: https://huggingface.co/AnupamK/ark-plus-onnx/resolve/main/Ark6-Swin-Large-768-fp32.onnx?download=true
- Proyecto upstream Ark (JLiangLab): https://github.com/JLiangLab/Ark
- Licencia: LICENSE (referenciada en el repositorio de Hugging Face)
- Aviso de conversión: NOTICE (referenciado en el repositorio de Hugging Face)
