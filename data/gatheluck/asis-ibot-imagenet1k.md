# gatheluck/asis-ibot-imagenet1k

## Resumen

asis-ibot-imagenet1k es un codificador visual (encoder) basado en la arquitectura Vision Transformer Small con parches de 16x16 (ViT-S/16), entrenado con el método de aprendizaje autosupervisado iBOT sobre ImageNet-1K. Lo publica el equipo Vision Model Baselines, vinculado al usuario gatheluck, como parte del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era". No es un modelo generativo ni un clasificador completo: es un extractor de características que produce un vector de 1.536 dimensiones por imagen.

El checkpoint corresponde al teacher de iBOT, sin cabeza de clasificación ni estado del optimizador. La salida se construye concatenando los últimos cuatro tokens CLS de las capas intermedias, lo que da lugar a esa dimensionalidad de 1.536. Su función es servir de referencia reproducible para comparar métodos de representación visual en la era del deep learning, no como componente listo para producción.

Es relevante ahora por su carácter de artefacto de investigación con verificación de integridad explícita: el autor documenta hashes SHA-256 del código fuente y de los pesos, y comprueba que la exportación a safetensors produce diferencias de características nulas frente al checkpoint original en tres imágenes de validación. La precisión top-1 reportada en la evaluación original es del 77,702 % en ImageNet-1K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Small (ViT-S/16), teacher de iBOT |
| Parametros totales | no disponible (ViT-S/16, aproximadamente 22 millones, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder.safetensors) |
| Dimension de caracteristicas | 1.536 (concatenacion de los ultimos 4 tokens CLS) |
| Tamano de parche | 16x16 |
| Resolucion de entrada | 224x224 (preprocesado de referencia: lado corto a 256 px, recorte central) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un ViT-S/16, es decir, un transformer de vision con parches de 16x16 y la variante "small" de la familia ViT. Se entrena con iBOT, un método de aprendizaje autosupervisado que combina el enmascaramiento de tokens al estilo BEiT con la destilación autosupervisada al estilo DINO: el modelo predice tokens enmascarados y, en paralelo, alinea las distribuciones de salida entre vistas aumentadas del estudiante y del teacher. El checkpoint publicado es el teacher resultante de ese entrenamiento sobre ImageNet-1K.

La innovación práctica de esta ficha no está en el método, sino en el empaquetado reproducible: el autor publica el código fuente fijado a un commit concreto (hash 77fb5e0f), verifica el hash SHA-256 del fichero de definición del modelo y de los pesos, y valida que la exportación a safetensors reproduce las características originales con diferencia máxima absoluta de cero en tres imágenes de prueba. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1K, ni si hubo etapas de ajuste supervisado posteriores.

## Capacidades

- Extracción de características visuales: genera un vector de 1.536 dimensiones por imagen a partir de la concatenación de los últimos cuatro tokens CLS.
- Representaciones autosupervisadas reutilizables: las características pueden alimentar clasificadores lineales, tareas de recuperación o pipelines de visión que necesiten un backbone congelado.
- Evaluación de referencia: sirve como baseline reproducible para comparar métodos de aprendizaje autosupervisado en visión.
- Preprocesado documentado: normalización con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225] sobre RGB en [0,1], lado corto a 256 px y recorte central a 224x224.
- No incluye cabeza de clasificación: no produce etiquetas directamente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por ser un modelo puramente visual.
- No dispone de modo de razonamiento ni de procesamiento de audio o vídeo.

## Casos de uso

- Baseline en investigación de representación visual: usar el encoder como referencia fija para comparar nuevos métodos autosupervisados sobre ImageNet-1K, aprovechando la precisión top-1 documentada del 77,702 % y la verificación de integridad de los pesos.
- Clasificación lineal sobre características congeladas: extraer los vectores de 1.536 dimensiones y entrenar una regresión logística encima para tareas de clasificación de imágenes con datasets propios, sin reentrenar el backbone.
- Recuperación de imágenes por similitud: indexar características del encoder y usar búsqueda por vecino más cercano para sistemas de búsqueda visual o deduplicación de imágenes.
- Detección de duplicados y near-duplicates: comparar distancias entre embeddings para identificar imágenes repetidas o casi idénticas en catálogos y archivos.
- Preentrenamiento de pipelines de visión de bajo coste: emplear el encoder como extractor congelado en etapas iniciales de proyectos donde no se dispone de presupuesto para entrenar un backbone desde cero.
- Validación de exportaciones y conversiones: usar el ejemplo de verificación del autor (hash de código y pesos, comparación de características) como plantilla para auditar conversiones de checkpoints en otros proyectos.
- Docencia y reproducción de experimentos: servir como ejemplo didáctico de empaquetado reproducible de un checkpoint de investigación con licencia MIT.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 77,702 % | Evaluación original registrada (Figura 2, v45); no remedida durante la exportación |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, tareas de transferencia como CIFAR, Oxford Pets o recuperación de imágenes) ni comparaciones numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; un ViT-S/16 en FP32 ocupa del orden de 0,1 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomienda RTX 3090, RTX 4090, A100 o H100, aunque el modelo no las exige.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con soporte CUDA, incluidas GTX 1650 o superiores.
- Opciones de despliegue: no hay integración nativa con vLLM, llama.cpp, Ollama o TGI por tratarse de un modelo de visión. El autor proporciona un script de carga con PyTorch, torchvision y safetensors que requiere fijar la variable de entorno `VISION_BASELINES_ROOT` y ejecutar el código desde la carpeta que contiene `encoder.safetensors`.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| asis-ibot-imagenet1k | ViT-S/16 (iBOT teacher) | no disponible (ViT-S) | 224x224 px | 77,702 % top-1 en ImageNet-1K | MIT | Hugging Face |
| DINO ViT-S/16 | ViT-S/16 (DINO) | no disponible | 224x224 px | no disponible en esta ficha | no disponible | Ampliamente disponible |
| MAE ViT-S/16 | ViT-S/16 (MAE) | no disponible | 224x224 px | no disponible en esta ficha | no disponible | Ampliamente disponible |

No se dispone en la información proporcionada de cifras de rendimiento de los modelos alternativos para establecer una comparación numérica rigurosa; la comparativa se limita a la categoría (backbones ViT-S/16 autosupervisados) y a la licencia MIT del checkpoint publicado.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor indica que el rendimiento en otros datos y configuraciones de despliegue no ha sido evaluado.
- Sin cabeza de clasificación: no puede usarse directamente para predecir etiquetas; requiere un clasificador externo o una tarea aguas abajo.
- Verificación limitada: la comprobación de exportación se hizo sobre tres imágenes de validación, no sobre el conjunto completo, por lo que no garantiza la equivalencia de precisión global.
- Dependencia de código fijado: el uso requiere el repositorio en un commit concreto y la variable de entorno `VISION_BASELINES_ROOT`; no es un paquete instalable estándar.
- Sesgos: no documentados en la información disponible; al entrenarse sobre ImageNet-1K, hereda los sesgos de ese dataset en cuanto a distribución de clases y contextos visuales.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las características pueden no ser informativas para dominios muy alejados de ImageNet (imágenes médicas, satelitales, etc.).
- Idiomas: no aplica; el modelo no procesa texto.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías y lo describe explícitamente como artefacto de investigación.
- Sin cuantizaciones publicadas: no hay variantes GGUF, ONNX ni INT8 en el repositorio, lo que limita su uso en entornos de inferencia de bajo consumo sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-ibot-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada de iBOT en GitHub: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/ibot
- Configuración del encoder: https://huggingface.co/gatheluck/asis-ibot-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-ibot-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-ibot-imagenet1k/blob/main/NOTICE
