# gatheluck/asis-inst-disc-imagenet1k

## Resumen

InstDisc · ImageNet-1K encoder es un codificador de características visuales basado en ResNet-50, entrenado con el método InstDisc (Instance Discrimination) de aprendizaje autosupervisado sobre ImageNet-1K. Lo publica el equipo Vision Model Baselines dentro del proyecto "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es ofrecer puntos de referencia reproducibles para métodos de visión por computador. El checkpoint no incluye cabeza de clasificación ni estado del optimizador: es exclusivamente un extractor de features de 2.048 dimensiones.

El modelo resuelve el problema de obtener representaciones visuales densas sin etiquetas, útiles para tareas posteriores como recuperación de imágenes, clustering o clasificación lineal con pocos datos. Su relevancia es metodológica más que de producto: sirve como baseline reproducible frente a otros métodos autosupervisados (SimCLR, MoCo, BYOL, DINO) y permite a investigadores comparar bajo un pipeline fijo y verificable.

Arquitectura ResNet-50 convolucional, salida de 2.048 dimensiones, entrada de 224 × 224 píxeles con preprocesado ImageNet estándar. El repositorio ocupa 0,1 GB y se distribuye en safetensors bajo licencia MIT. No es un modelo generativo ni conversacional: no procesa texto ni tiene ventana de contexto en el sentido de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN), aprendizaje autosupervisado InstDisc |
| Parametros totales | no disponible (ResNet-50 estándar, ~25,6 M en el backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |
| Dimension de features | 2.048 |
| Preprocesado | resize lado corto 256, center crop 224 × 224, normalización ImageNet (mean [0.485, 0.456, 0.406], std [0.229, 0.224, 0.225]) |
| Cabeza de clasificación | no incluida |
| Optimizador incluido | no |

## Arquitectura y entrenamiento

El modelo es una ResNet-50 convolucional entrenada con el objetivo InstDisc, un método de aprendizaje autosupervisado por discriminación de instancias que trata cada imagen como una clase propia y aprende a distinguirla del resto mediante una memoria de características. La implementación de referencia está fijada en un commit concreto del repositorio VisionModelBaselines (`methods/inst_disc`), y la model card verifica la integridad del código fuente y de los pesos mediante hashes SHA-256, lo que permite reproducir la carga exacta del encoder.

No se especifica en la información disponible el número de tokens o épocas de entrenamiento, la composición exacta del dataset más allá de ImageNet-1K, ni si se aplicaron etapas de ajuste fino posteriores. El checkpoint exportado contiene únicamente el submodelo `encoder.` y excluye explícitamente cabeza de clasificación y estado del optimizador. La model card indica que la comparación entre el checkpoint original y el exportado se hizo sobre tres imágenes de validación con preprocesado compartido, con diferencia absoluta máxima de features igual a cero, lo que valida la conversión pero no la precisión sobre el conjunto de validación completo.

## Capacidades

- Extracción de características visuales de 2.048 dimensiones a partir de imágenes RGB de 224 × 224.
- Aprendizaje autosupervisado: representaciones útiles sin necesidad de etiquetas durante el preentrenamiento.
- Base para clasificación lineal (linear probing) sobre las features congeladas.
- Base para recuperación de imágenes por similitud en el espacio de features.
- Base para clustering y análisis no supervisado de colecciones de imágenes.
- Integración con PyTorch y torchvision mediante la implementación fijada del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje.

## Casos de uso

- Baseline de investigación en aprendizaje autosupervisado: usar el encoder como referencia fija para comparar nuevos métodos de SSL bajo el mismo pipeline de evaluación y preprocesado, aprovechando que la implementación está anclada a un commit con hash verificable.
- Clasificación lineal con pocas etiquetas: congelar el encoder, extraer features de 2.048 dimensiones y entrenar un clasificador lineal sobre ellas; es el protocolo estándar para medir la calidad de representaciones autosupervisadas.
- Recuperación de imágenes por similitud: indexar las features de un catálogo y buscar vecinos más cercanos en el espacio de 2.048 dimensiones para motores de búsqueda visual o duplicados.
- Clustering y curación de datasets: agrupar imágenes no etiquetadas por similitud para detectar clases latentes, outliers o duplicados antes de anotar.
- Preentrenamiento para transferencia a dominios específicos: inicializar un backbone ResNet-50 con estos pesos y hacer fine-tuning en tareas de visión médica, industrial o satelital donde las etiquetas son escasas.
- Detección de anomalías visuales: usar la distancia de las features respecto a una distribución de referencia para señalar imágenes atípicas en control de calidad.
- Extracción de embeddings para pipelines de recomendación visual: alimentar sistemas de ranking o filtrado con representaciones densas de imágenes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 accuracy | 36,084 % | Reportado en la Figura 2 (v45) del paper; no remedido durante la exportación |

No se han publicado en la información disponible resultados adicionales de benchmarks (linear probing, k-NN, transferencia a otras tareas) ni comparativas numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un ResNet-50 en precisión FP32 ocupa del orden de 100 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las consumer son adecuadas.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch + torchvision con la implementación fijada del repositorio; exportación a TorchScript u ONNX no documentada en la información disponible; no aplica vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimension features | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InstDisc · ImageNet-1K (este) | ResNet-50 | 2.048 | InstDisc, autosupervisado | MIT | Hugging Face |
| SimCLR (ResNet-50) | ResNet-50 | 2.048 | Contrastivo, autosupervisado | MIT (implementación de referencia) | Repositorios de investigación |
| MoCo v2 (ResNet-50) | ResNet-50 | 2.048 | Contrastivo con cola de memoria | MIT (implementación de referencia) | Repositorios de investigación |
| DINO (ViT-S/16) | Vision Transformer | 384 | Autodestilación, autosupervisado | Apache 2.0 | Hugging Face / repositorio oficial |

Los datos numéricos de precisión de los modelos alternativos no se incluyen en la información proporcionada; la comparación se limita a arquitectura, dimensión de features y licencia.

## Limitaciones y advertencias

- La precisión top-1 reportada es del 36,084 %, muy por debajo de los métodos autosupervisados modernos; es un baseline histórico, no un modelo de producción.
- Es un artefacto de investigación: la propia model card advierte que su rendimiento en otros datos y configuraciones de despliegue no se ha evaluado.
- No incluye cabeza de clasificación; para clasificar hay que añadir una y entrenarla.
- No es un modelo generativo ni conversacional: no procesa texto, no responde preguntas y no soporta agentes.
- La verificación de la exportación se hizo sobre tres imágenes, no sobre el conjunto de validación completo; la equivalencia con el checkpoint original está garantizada solo para esas tres entradas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre ImageNet-1K hereda los sesgos de composición y etiquetado de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las features pueden no ser informativas en dominios muy alejados de ImageNet.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación conviene validar el rendimiento en el dominio objetivo antes de desplegarlo.
- El código de carga exige verificar hashes SHA-256 del fuente y de los pesos; cualquier modificación del repositorio rompe el pipeline de carga documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-inst-disc-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada de InstDisc: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/inst_disc
- Configuración del encoder: https://huggingface.co/gatheluck/asis-inst-disc-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-inst-disc-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-inst-disc-imagenet1k/blob/main/NOTICE
