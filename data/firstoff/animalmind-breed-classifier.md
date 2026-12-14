# firstoff/animalmind-breed-classifier

## Resumen

animalmind-breed-classifier es un modelo de clasificación de imágenes basado en la arquitectura Vision Transformer (ViT) y ajustado para identificar 120 razas de perro del dataset Stanford Dogs. Lo desarrolla el autor "firstoff" como componente del ecosistema PeloNaRoupa, una aplicación orientada a la identificación de razas caninas. El modelo resuelve una tarea acotada de visión por computador: dada una imagen, devolver la raza canina más probable entre las presentes en el conjunto de entrenamiento.

Con unos 85,9 millones de parámetros y un repositorio de 0,7 GB, es un modelo compacto pensado para inferencia ligera. La versión publicada de los pesos corresponde a la v2.0 de junio de 2026, entrenada durante 10 épocas sobre Stanford Dogs. La model card declara una precisión de validación del 86,08 % (aunque menciona una discrepancia sin resolver con un 86,5 % registrado en el mensaje del commit de los pesos).

Es relevante para quienes necesitan un clasificador de razas caninas listo para usar con la librería transformers, licencia MIT y compatibilidad con endpoints. No obstante, conviene tratarlo como un modelo de nicho: su alcance se limita a las 120 razas del dataset y su documentación presenta inconsistencias métricas que el propio autor reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | 85.890.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | portugués (etiqueta de idioma del Hub: pt) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, framework PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Vision Transformer (ViT), adecuada para clasificación de imágenes mediante atención sobre parches de la imagen de entrada. Se ha ajustado (fine-tuning) sobre el dataset Stanford Dogs, que contiene imágenes de 120 razas caninas. El entrenamiento documentado corresponde a 10 épocas en la versión v2.0 de junio de 2026.

La model card no detalla el número de tokens de imagen, la composición exacta del dataset más allá de Stanford Dogs, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se especifica la resolución de entrada ni el tamaño de parche del ViT. Las métricas declaradas son accuracy y ECE (expected calibration error), lo que sugiere que se evaluó también la calibración de las probabilidades, aunque no se aportan los valores de ECE.

## Capacidades

- Clasificación de imágenes de perros en 120 razas del dataset Stanford Dogs.
- Salida de probabilidades por clase mediante el pipeline `image-classification` de transformers.
- Integración directa con la librería transformers y compatibilidad con endpoints del Hub.
- Métricas de evaluación declaradas: accuracy y ECE (calibración).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la imagen.
- No se documentan capacidades multilingües en el sentido textual; la etiqueta de idioma "pt" refleja el contexto del ecosistema PeloNaRoupa, no una función lingüística del modelo.

## Casos de uso

- Identificación de raza en aplicaciones móviles: integrado en la app PeloNaRoupa, el modelo recibe una foto y devuelve la raza probable entre las 120 del dataset, con un coste de inferencia bajo gracias a sus ~86 M de parámetros.
- Etiquetado asistido de imágenes en bases de datos: permite preclasificar lotes de fotos caninas para revisión humana posterior, reduciendo el trabajo manual en catálogos o refugios.
- Filtrado y organización de contenido en plataformas: clasificar automáticamente imágenes subidas por usuarios para moderación o categorización temática por raza.
- Funcionalidad educativa o de divulgación: mostrar la raza estimada y su probabilidad en aplicaciones de aprendizaje sobre razas caninas.
- Investigación en visión por computador: servir como línea base ViT ajustada a Stanford Dogs para comparar experimentos de calibración o aumento de datos.
- Preprocesado en pipelines veterinarios o de seguros: como primera estimación de raza para formularios, siempre con validación profesional posterior, dado que el modelo no sustituye una evaluación veterinaria.

## Benchmarks y rendimiento

| Metrica | Valor | Fuente |
|---|---|---|
| Accuracy (validación, v2.0, junio 2026) | 86,08 % | Model card |
| Accuracy (mensaje del commit de pesos) | 86,5 % | Mensaje del commit (discrepancia no resuelta) |
| Prueba en vivo (10 imágenes públicas, 2026-12-11) | 6/10 aciertos | Model card (muestra pequeña) |
| ECE | no disponible (métrica declarada sin valor) | Model card |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de clasificación de imágenes. La model card advierte que los 91,40 % publicados anteriormente fueron retirados por falta de soporte en ficheros de métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para un modelo de ~86 M de parámetros; aún menos en fp16 o int8.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090, A100 o H100 ofrecen holgura sobrada, pero el modelo es igualmente viable en GPUs de gama media e incluso en CPU para cargas moderadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer actual (por ejemplo, RTX 3060 o superior) e incluso en hardware integrado para inferencia puntual.
- Opciones de despliegue: pipeline de transformers, endpoints compatibles del Hub; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| animalmind-breed-classifier | 85,9 M | Clasificación de 120 razas de perro | no aplica | MIT | Hugging Face |
| ViT-base (ImageNet) | ~86 M | Clasificación de imágenes general | no aplica | según variante | Amplia |
| Otros clasificadores de razas caninas | no disponible | Clasificación de razas | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de alternativas específicas de clasificación de razas caninas en la información proporcionada, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo reconoce las 120 razas presentes en Stanford Dogs; razas fuera del dataset no se identifican correctamente.
- El autor reconoce una discrepancia sin resolver entre el 86,08 % de la model card y el 86,5 % del mensaje del commit; además, retiró un 91,40 % previo sin soporte documental.
- La prueba en vivo reportada (6/10 aciertos sobre 10 imágenes) es una muestra demasiado pequeña para extraer conclusiones fiables.
- Riesgo de alucinación en el sentido de asignar una raza con alta confianza a imágenes que no corresponden a ninguna del dataset.
- No sustituye la evaluación veterinaria profesional; los resultados son estimaciones, no diagnósticos.
- La documentación no detalla sesgos del dataset ni composición demográfica de las imágenes, lo que impide evaluar equidad entre razas.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del dataset Stanford Dogs subyacente.
- El modelo no ofrece capacidades de texto, tool calling ni razonamiento; su uso en producción debe limitarse a clasificación de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firstoff/animalmind-breed-classifier
- App PeloNaRoupa: https://pelonaroupa.app
- Dataset Stanford Dogs: no disponible enlace directo en la información proporcionada
- Paper o blog del autor: no disponible
