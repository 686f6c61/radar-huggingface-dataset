# jiequan/GenDD

## Resumen

GenDD (CondKD, *Knowledge Distillation as Conditional Generation*) es un método de destilación de conocimiento para visión por computador desarrollado por Jiequan Cui, Beier Zhu, Qingshan Xu, Pengguang Chen, Bei Yu, Hanwang Zhang y Richang Hong, presentado en ICLR 2027. El repositorio `jiequan/GenDD` en Hugging Face publica cuatro checkpoints de PyTorch para clasificación en ImageNet-1K, con estudiantes ResNet-18, MobileNetV1 y ResNet-50 destilados a partir de profesores ResNet y BEiT.

La propuesta reformula la destilación como un problema de generación condicional: el estudiante aprende la distribución condicional p(F_t | F_s) de las características del profesor dadas las del estudiante, mediante una cabeza de difusión que reconstruye las características del profesor. Con este esquema, un ResNet-50 estudiante alcanza un 82,36 % de top-1 con un clasificador lineal entrenado por separado tras 600 épocas de destilación.

Es relevante ahora porque demuestra que un estudiante convolucional pequeño puede igualar o superar el rendimiento típico de estudiantes destilados con métodos de KL clásicos (mejora de 16,29 puntos porcentuales en top-1 en destilación no supervisada sobre CC3M con MobileNetV1), y porque la cabeza de difusión solo se usa durante el entrenamiento: en inferencia basta un clasificador lineal sobre las características congeladas del estudiante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-18, MobileNetV1, ResNet-50) como estudiante; cabeza de difusión para reconstruir características del profesor solo en entrenamiento |
| Parametros totales | no disponible (checkpoints por variante: ResNet-18, MobileNetV1, ResNet-50) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pth.tar`) |

## Arquitectura y entrenamiento

CondKD entrena conjuntamente al estudiante y a una cabeza de difusión que reconstruye las características del profesor a partir de las del estudiante. Dos componentes técnicos destacan: *Split Tokenization* (SplitTok), que divide las características de alta dimensión del profesor en tokens más pequeños, cada uno reconstruido usando la representación completa del estudiante para estabilizar el entrenamiento con imágenes sin etiquetar; y *Distribution Contraction*, que desplaza cada objetivo de reconstrucción hacia el prototipo de clase del clasificador del profesor, integrando las etiquetas en el mismo objetivo de denoising y evitando balancear pérdidas separadas de reconstrucción y clasificación.

El entrenamiento supervisado se realiza sobre ImageNet-1K (`ILSVRC/imagenet-1k`) con profesores ResNet-34, ResNet-50, BEiT-B y BEiT-L, y estudiantes ResNet-18, MobileNetV1 y ResNet-50, con esquemas de 100, 300 y 600 épocas. También se reporta destilación no supervisada sobre imágenes sin etiquetar de CC3M, evaluada en la validación de ImageNet-1K. En inferencia, la cabeza de difusión se descarta y se sustituye por un clasificador lineal ajustado sobre las características congeladas del estudiante.

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1.000 clases) mediante estudiantes convolucionales ligeros.
- Extracción de características de imagen con representaciones destiladas de profesores ResNet y BEiT.
- Destilación de conocimiento supervisada y no supervisada (CC3M sin etiquetas).
- Evaluación mediante *linear probe* sobre características congeladas.
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni visión generativa.

## Casos de uso

- Clasificación de imágenes en dispositivos con recursos limitados: un MobileNetV1 destilado con CondKD alcanza un 73,78 % de top-1 en ImageNet-1K, adecuado para inferencia en dispositivos móviles o embebidos.
- Destilación de modelos propia: usar el método CondKD (repositorio de GitHub) para comprimir profesores ResNet o BEiT en estudiantes convolucionales con código de entrenamiento reproducible.
- Investigación en representación visual: comparar la calidad de características destiladas mediante *linear probe* (82,36 % top-1 con ResNet-50 estudiante).
- Aprendizaje con datos no etiquetados: aprovechar la variante no supervisada sobre CC3M para entrenar estudiantes sin necesidad de etiquetas de ImageNet.
- Backbone para tareas posteriores: las características del estudiante congelado pueden servir como base para clasificadores lineales o tareas de transferencia.
- Reproducción de experimentos: los checkpoints y logs publicados permiten validar los resultados de ICLR 2027 con los scripts del repositorio.

## Benchmarks y rendimiento

Destilación supervisada en ImageNet-1K (top-1 con cabeza de difusión / linear probe):

| Profesor | Estudiante | Épocas | Top-1 | Linear probe | Checkpoint |
|---|---|---:|---:|---:|---|
| ResNet-34 | ResNet-18 | 100 | 72,38 % | 72,40 % | Sí |
| ResNet-50 | MobileNetV1 | 100 | 73,78 % | 73,76 % | Sí |
| BEiT-B | ResNet-50 | 300 (A2) | 82,01 % | 81,96 % | Sí |
| BEiT-L | ResNet-50 | 300 (A2) | 81,83 % | 81,79 % | No (solo logs) |
| BEiT-B | ResNet-50 | 600 (A1) | 82,31 % | 82,15 % | No (solo logs) |
| BEiT-L | ResNet-50 | 600 (A1) | 82,34 % | 82,36 % | Sí |

Destilación no supervisada sobre CC3M, evaluada en ImageNet-1K (top-1):

| Método | Profesor | Estudiante | Top-1 |
|---|---|---|---:|
| KL | ResNet-50 | MobileNetV1 | 51,60 % |
| CondKD | ResNet-34 | ResNet-18 | 66,90 % |
| CondKD | ResNet-50 | MobileNetV1 | 67,89 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los estudiantes (ResNet-18, MobileNetV1, ResNet-50) son modelos convolucionales pequeños, pero el repositorio no detalla requisitos.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada en la documentación.
- Despliegue: checkpoints PyTorch (`pth.tar`) con scripts de entrenamiento y evaluación en GitHub; el tamaño total del repo es de 1,8 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenDD (ResNet-50, BEiT-L) | no disponible | no aplica | 82,36 % top-1 (linear probe) | MIT | Hugging Face |
| CondKD (ResNet-18) | no disponible | no aplica | 72,40 % top-1 (linear probe) | MIT | Hugging Face |
| CondKD (MobileNetV1) | no disponible | no aplica | 73,78 % top-1 | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de destilación en la información proporcionada para comparar directamente.

## Limitaciones y advertencias

- El repositorio contiene checkpoints solo para imágenes; no es un modelo de lenguaje ni multimodal.
- Los resultados dependen del esquema de entrenamiento (100, 300 o 600 épocas) y de un clasificador lineal ajustado por separado; sin el *linear probe* los números pueden variar.
- Dos de las runs reportadas (BEiT-B 600 épocas y BEiT-L 300 épocas) no tienen checkpoint descargable, solo logs.
- Los archivos conservan la nomenclatura `gendd`; la tabla de GitHub etiqueta las runs BEiT-L como GenDD.
- No se reportan sesgos ni riesgos de alucinación (no aplica a clasificación de imágenes).
- Licencia MIT permite uso comercial, pero conviene revisar los términos de los datasets (ImageNet-1K y CC3M).
- No hay información sobre cuantización, latencia ni requisitos de GPU para producción.

## Enlaces

- Hugging Face: https://huggingface.co/jiequan/GenDD
- Repositorio de checkpoints: https://huggingface.co/jiequan/Representation-Learning-As-Conditional-Generation/tree/main
- Paper: https://arxiv.org/abs/2507.14503
- Código: https://github.com/jiequancui/Representation-Learning-As-Conditional-Generation
- Discusión del paper: https://huggingface.co/papers/2507.14503
