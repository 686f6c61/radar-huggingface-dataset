# hojayfa-sir/agrivision-plant-disease

## Resumen

AgriVision es un clasificador de imágenes especializado en enfermedades de hojas de plantas, desarrollado por hojayfa-sir. Resuelve un problema concreto: identificar 177 condiciones foliares en 36 cultivos distintos a partir de una única fotografía tomada con un teléfono móvil. El modelo está pensado para pequeños agricultores en Bangladés, donde el acceso a servicios de diagnóstico agrario es limitado y la conectividad a internet es intermitente.

Técnicamente se trata de un fine-tuning de ConvNeXt-Tiny sobre 157.001 imágenes procedentes de 14 fuentes públicas y de campo, exportado como un modelo ONNX cuantizado a INT8 de 28,3 MB que se ejecuta íntegramente en el dispositivo, sin servidor ni conexión. La innovación principal no es arquitectónica sino de producto: incorpora calibración de temperatura y un mecanismo de abstención que devuelve "unsure" (no lo sé) cuando la confianza calibrada es baja, en lugar de arriesgar un diagnóstico erróneo.

El modelo es relevante por su enfoque en la honestidad bajo condiciones de campo reales: métricas desglosadas entre entorno de laboratorio y de campo, filtrado de fugas de datos mediante hashing perceptual, y puertas de calidad autoimpuestas y reportadas sin redondeos favorables. Es un caso de estudio útil de despliegue edge para visión por computador en agricultura de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN, fine-tuning para clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen redimensionada a lado corto de 256 px) |
| Tipos de cuantizacion | INT8 con cuantización dinámica (ONNX) |
| Idiomas soportados | en, bn (etiquetas y aplicación orientadas a inglés y bengalí) |
| Licencia | other (Research / Education, según la model card) |
| Formato de pesos | ONNX (agrivision_int8.onnx, 28,3 MB); clases en classes.json; contrato de inferencia en inference_config.json |
| Tarea | Clasificación de imágenes (image-classification) |
| Numero de clases | 177 condiciones foliares en 36 cultivos |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo parte de ConvNeXt-Tiny, una red convolucional moderna que adopta decisiones de diseño propias de los transformers (convoluciones depthwise de 7x7, normalización LayerNorm, activación GELU) manteniendo la eficiencia de una CNN. Sobre esa base se realizó un fine-tuning de clasificación con 177 salidas, una por condición foliar, etiquetadas con el formato `plant__condition`.

El entrenamiento usó 157.001 imágenes combinadas de 14 fuentes públicas, incluyendo un corpus global unificado y conjuntos de datos de campo de Bangladés para arroz, mango, guayaba, maíz y hortalizas. Tras el proceso de limpieza quedaron 117.273 imágenes de entrenamiento, 14.381 de validación y 14.276 de test. Las imágenes se redimensionaron a lado corto de 256 px sin reescalado hacia arriba y se procesaron como JPEG. El conjunto de test se filtró contra fugas de datos mediante hashing perceptual de 64 bits (distancia de Hamming ≤ 4 en las 8 orientaciones), y los conjuntos locales se dividieron por clústeres de casi duplicados. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de clasificación. La innovación destacable es la calibración de temperatura (T = 0,77517, ajustada en validación) integrada en el contrato de inferencia, junto con un umbral de abstención calibrado de 0,76992.

## Capacidades

- Clasificación de imágenes de hojas de plantas en 177 condiciones patológicas y sanitarias, abarcando 36 cultivos (manzana, plátano, arroz, mango, tomate, patata, maíz, vid, cítricos, etc.).
- Inferencia totalmente offline en dispositivo, sin necesidad de servidor ni conexión a internet.
- Calibración de confianza mediante temperature scaling, con ECE de 0,0085 tras la calibración (frente a 0,0655 en bruto).
- Abstención explícita: devuelve "unsure" cuando la confianza calibrada cae por debajo de 0,76992, manteniendo el 95 % de las imágenes con una precisión del 98,1 %.
- Robustez ante condiciones adversas de captura: desenfoque, oscuridad, sobreexposición, bajo contraste, compresión JPEG agresiva (q25), ruido y baja resolución (64 px).
- Soporte de etiquetas en inglés y bengalí, orientado a la aplicación móvil AgriVision.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Diagnóstico agrícola en campo para pequeños agricultores: el agricultor fotografía una hoja con su teléfono y el modelo devuelve la condición detectada o "unsure" en menos de lo que dura una consulta a un servidor, funcionando sin cobertura en zonas rurales de Bangladés.
- Aplicación móvil de extensión agraria: integración en la app AgriVision (repositorio en GitHub) para que técnicos y cooperativas ofrezcan triaje inicial de enfermedades sin depender de conectividad.
- Detección temprana en cultivos de arroz y mango: el modelo cubre específicamente conjuntos de datos de campo bangladesíes para estos cultivos, lo que permite identificar patologías en variedades y condiciones locales.
- Sistemas de alerta temprana en cooperativas: procesamiento por lotes de fotografías enviadas por agricultores para detectar brotes de enfermedad y activar recomendaciones de tratamiento antes de que se extiendan.
- Herramienta educativa y de formación: dado que el modelo se abstiene cuando no está seguro, sirve para enseñar a identificar enfermedades mostrando casos de alta confianza y señalando los ambiguos para revisión humana.
- Investigación en agricultura de precisión: el modelo y sus informes por clase, por cultivo y por fuente de captura (`reports/`) permiten analizar confusiones sistemáticas y guiar la recolección de datos en clases raras.
- Despliegue en dispositivos de bajo coste: los 28,3 MB del ONNX INT8 permiten ejecutarlo en teléfonos de gama media y en hardware edge sin GPU dedicada, dentro de pipelines de inspección de cultivos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test retenido de AgriVision run2 (14.276 imágenes, filtrado de fugas). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Accuracy | 0,9590 (IC 95 %: 0,9561–0,9625) |
| Macro F1 | 0,8469 |
| Top-5 accuracy | 0,9966 |
| Field accuracy (n=7.417) | 0,9292 |
| Lab accuracy (n=6.508) | 0,9966 |
| Crop-known accuracy / Macro F1 | 0,9648 / 0,9079 |
| Target-crop Macro F1 (cultivo conocido) | 0,9324 |
| Novel-leaf accuracy | 0,9278 |
| ECE tras temperature scaling | 0,0085 (desde 0,0655) |

Robustez sobre un subconjunto de 2.000 imágenes:

| Limpio | Desenfoque | Oscuro | Brillante | Bajo contraste | JPEG q25 | Ruido | Baja resolución 64 px |
|---|---|---|---|---|---|---|---|
| 0,958 | 0,940 | 0,958 | 0,946 | 0,958 | 0,943 | 0,927 | 0,939 |

Puertas de calidad autoimpuestas: field accuracy ≥ 0,75 (cumplida: 0,9292), ECE calibrado ≤ 0,05 (cumplida: 0,0085), novel-leaf accuracy ≥ 0,85 (cumplida: 0,9278), target-crop macro F1 ≥ 0,90 (cumplida: 0,9324) y macro F1 ≥ 0,85 (no cumplida: 0,8469, por 0,003).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ONNX INT8 de 28,3 MB puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; en caso de usarse, cualquier GPU consumer moderna sirve, pero el diseño está orientado a CPU móvil y edge.
- Cabe en cualquier teléfono de gama media con al menos unos cientos de MB de RAM libre; también en dispositivos edge tipo Raspberry Pi.
- Opciones de despliegue: ONNX Runtime (recomendado para móvil y edge), integración mediante la app AgriVision; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño de 28,3 MB y la cuantización INT8 sugieren inferencia en tiempo real en dispositivo, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con los que contrastar parámetros, contexto, rendimiento y licencia. La model card no incluye una sección de comparación con alternativas. Se puede señalar como referencia genérica que otros clasificadores de enfermedades de plantas suelen basarse en MobileNet, EfficientNet o ResNet, pero no se aportan datos de rendimiento de esos modelos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgriVision (ConvNeXt-Tiny INT8) | no disponible | no aplica | Accuracy 0,959 / Macro F1 0,8469 en test propio | other (Research / Education) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La macro F1 de 0,8469 no alcanza la puerta autoimpuesta de 0,85; las clases raras con pocas imágenes de test son el principal punto débil.
- La licencia "other" etiquetada como Research / Education puede restringir el uso comercial; es necesario revisar los términos exactos antes de desplegar en producción.
- El modelo solo cubre las 177 condiciones y 36 cultivos del conjunto de entrenamiento; una hoja de un cultivo o patología no representados probablemente produzca una respuesta errónea o una abstención.
- Aunque la abstención reduce el riesgo, el 5 % de imágenes que no se abstienen pueden contener errores; la precisión del 98,1 % en ese subconjunto implica que una de cada cincuenta respuestas seguras puede ser incorrecta.
- El rendimiento en campo (0,9292) es notablemente inferior al de laboratorio (0,9966); condiciones de captura no representadas en el entrenamiento pueden degradar el diagnóstico.
- Existe riesgo de sesgo hacia los cultivos y regiones mejor representados en el corpus (arroz, mango, maíz, hortalizas de Bangladés); el rendimiento en otros contextos geográficos no está documentado.
- La calibración y el umbral de abstención están ajustados para este modelo concreto; alterar la temperatura o el umbral invalida las garantías de precisión reportadas.
- No es un modelo generativo: no explica síntomas, no recomienda tratamientos ni mantiene conversaciones; cualquier funcionalidad de ese tipo debe implementarse en la capa de aplicación.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hojayfa-sir/agrivision-plant-disease
- Repositorio de la aplicación AgriVision: https://github.com/Abu-Hojayfa/AgriVision
- Dataset de referencia: https://huggingface.co/datasets/cqin/unified_plant_disease
