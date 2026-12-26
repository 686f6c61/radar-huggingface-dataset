# kalandarX/starMeter-model

## Resumen

starMeter-model es un modelo de segmentación de instancias en imágenes de microscopía electrónica, orientado a la detección y medida de nanopartículas. Lo publica el usuario kalandarX en Hugging Face y se distribuye en formato transformers con pesos safetensors y exportación ONNX. Su uso previsto es el pipeline `image-segmentation`, con etiquetas específicas de segmentación de instancias (`instance-segmentation`) en el dominio de microscopía electrónica.

Técnicamente deriva de dos modelos base: `facebook/sam3` (segmentación genérica promptable de la familia Segment Anything) y `facebook/mask2former-swin-tiny-coco-instance` (Mask2Former con backbone Swin-Tiny, en variante cuantizada). El repo ocupa 5,8 GB y su acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia declarada es `sam-license`, con la etiqueta `license:other` en los metadatos.

Ahora mismo el modelo tiene 0 descargas y 0 likes y no publica idiomas soportados ni parámetros detallados en la información disponible, por lo que debe considerarse un modelo de nicho, en fase temprana de publicación (creado en junio de 2026, actualizado en diciembre de 2026). Su relevancia radica en aplicar segmentación de instancias a un dominio científico concreto (nanopartículas en microscopía electrónica), un caso donde los modelos de segmentación de propósito general rinden peor que los ajustados al dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segmentación de instancias/panóptica basada en Mask2Former (backbone Swin-Tiny) con componente derivado de SAM; detalles exactos de la integración no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no disponible) |
| Tipos de cuantizacion | No disponible (el modelo base aparece etiquetado como `quantized`) |
| Idiomas soportados | No disponibles |
| Licencia | `sam-license` (etiqueta `other` en Hugging Face); acceso restringido (gated) |
| Formato de pesos | safetensors, ONNX (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia Mask2Former, concretamente con el checkpoint `facebook/mask2former-swin-tiny-coco-instance`, una arquitectura transformer de segmentación universal que trata la segmentación de instancias como predicción de máscaras mediante queries y matching bipartito tipo DETR. El backbone es un Swin Transformer en variante tiny. Adicionalmente, el modelo declara `facebook/sam3` como modelo base, lo que sugiere el uso de la familia Segment Anything como componente de segmentación promptable o como fuente de pesos previos.

No hay información pública en la ficha de Hugging Face sobre el número de tokens de imagen, composición del dataset de microscopía electrónica, proceso de ajuste (fine-tuning supervisado, número de épocas, tamaño de las anotaciones de nanopartículas) ni sobre si hubo entrenamiento con refuerzo o destilación. Tampoco se documenta la estrategia de cuantización aplicada al modelo base ni la exportación ONNX (operadores, precisión, tamaño de entrada).

## Capacidades

- Segmentación de instancias en imágenes de microscopía electrónica: generación de máscaras por instancia, adecuada para contar y medir nanopartículas individuales.
- Segmentación de imagen en general (pipeline `image-segmentation` de transformers).
- Exportación ONNX para despliegue fuera del ecosistema PyTorch.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión generalista ni audio. Es un modelo puramente discriminativo de visión.
- Capacidades multilingües: no aplica / no disponibles.

## Casos de uso

- Medida automática de datos de microscopía electrónica: el modelo segmenta cada nanopartícula como instancia separada, lo que permite extraer área proyectada, diámetro equivalente y distribución de tamaños a partir de micrografías sin anotación manual.
- Control de calidad en síntesis de nanopartículas: integrado en un pipeline que procesa lotes de micrografías y calcula histogramas de tamaño y grado de agregación, útil para detectar lotes fuera de especificación.
- Automatización de conteo de partículas: sustituye el conteo manual en estudios donde se requiere contar cientos o miles de partículas por muestra.
- Investigación en ciencias de materiales: extracción de métricas morfológicas (relación de aspecto, dispersión, densidades locales) para comparar condiciones de síntesis.
- Etiquetado asistido (human-in-the-loop): generar máscaras preliminares para que un investigador las revise y corrija, reduciendo el coste de construir nuevos datasets anotados.
- Integración en flujos de análisis reproducibles: al exportarse en ONNX, puede desplegarse en servidores de laboratorio con inferencia acelerada en CPU/GPU sin depender de un entorno PyTorch completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de segmentación (por ejemplo, mAP de máscara, IoU o Dice) ni comparaciones frente a otros modelos en la ficha de Hugging Face.

## Requisitos de hardware

- El repositorio ocupa 5,8 GB, principalmente por los pesos safetensors y la exportación ONNX; la VRAM de inferencia exacta no está documentada.
- Para un backbone Swin-Tiny con Mask2Former, se espera que la inferencia quepa en GPU de consumo (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) en precisión FP16 o FP32, aunque el dato no está confirmado en la información proporcionada.
- GPU de datacenter (A100, H100) no son imprescindibles para inferencia; resultan útiles para procesar grandes lotes de micrografías en paralelo.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime y, previsiblemente, Hugging Face Inference Endpoints por la compatibilidad declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican o no están soportados para este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kalandarX/starMeter-model | Segmentación de instancias (Mask2Former + SAM) | 5,8 GB en repo (parámetros no disponibles) | Microscopía electrónica / nanopartículas | sam-license, acceso gated | Hugging Face (0 descargas) |
| facebook/mask2former-swin-tiny-coco-instance | Segmentación de instancias | Swin-Tiny (parámetros públicos, no incluir aquí cifras no verificadas) | COCO, propósito general | Licencia del modelo base de Facebook/Meta | Hugging Face, acceso abierto |
| facebook/sam3 | Segmentación promptable | No disponible en la información | Propósito general | Meta SAM license | Hugging Face, acceso abierto (sujeto a su licencia) |

El modelo de kalandarX se diferencia de sus bases por estar ajustado o especializado en microscopía electrónica y por la licencia `sam-license` heredada. No se dispone de comparativas de rendimiento cuantitativas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar; no es un modelo de uso directo sin registro.
- Licencia `sam-license`: la licencia de la familia SAM incluye restricciones específicas para uso comercial y redistribución; conviene revisar las condiciones exactas antes de desplegarlo en producción.
- Ausencia de documentación: no se han publicado parámetros, resolución de entrada, datos de entrenamiento ni benchmarks; el riesgo de alucinación no aplica, pero sí el riesgo de errores de segmentación en dominios de imagen distintos al entrenado.
- Sesgos de dominio: al estar especializado en nanopartículas y microscopía electrónica, el rendimiento fuera de ese dominio no está garantizado.
- Riesgo de sobreajuste a las condiciones de imagen del dataset de entrenamiento (resolución, contraste, tipo de detector); sin documentación no se puede evaluar la robustez.
- Número de descargas y likes nulo: no existe evidencia pública de uso ni de validación por la comunidad.
- Repo de 5,8 GB: el espacio de almacenamiento y la descarga por ancho de banda son considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalandarX/starMeter-model
- Modelo base 1: https://huggingface.co/facebook/sam3
- Modelo base 2: https://huggingface.co/facebook/mask2former-swin-tiny-coco-instance
