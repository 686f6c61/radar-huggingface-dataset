# firstoff/animalmind-cat-classifier

## Resumen

animalmind-cat-classifier es un modelo de clasificación de imágenes basado en la arquitectura Vision Transformer (ViT) y ajustado por el autor firstoff para identificar razas de gato dentro del ecosistema PeloNaRoupa. Con 85,8 millones de parámetros, se distribuye a través de Hugging Face con la librería transformers y pesos en formato safetensors, y está pensado para integrarse como un pipeline de image-classification de uso directo.

El modelo parte de un backbone ViT y se ha ajustado sobre el dataset Oxford-IIIT Pet, restringido a 12 razas felinas. Su relevancia actual es limitada: la propia model card advierte de que el modelo está en retreino y que la versión publicada corresponde a una única época de entrenamiento, con una precisión de validación medida del 17,08 % frente a un azar del 8,33 % en 12 clases. La precisión del 95,00 % que se había publicado anteriormente fue retirada por el autor al no estar respaldada por el registro de entrenamiento.

Por tanto, nos encontramos ante un modelo experimental y no fiable para producción, cuyo interés es principalmente documental: ilustra los riesgos de publicar métricas no trazables y la importancia de separar conjuntos de validación y test. El autor anuncia un retreino con 40 épocas y evaluación sobre un conjunto de test separado, cuyos resultados se publicarán cuando estén disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parámetros totales | 85.807.884 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | portugués (etiqueta de idioma del repositorio; las etiquetas de clase son razas de gato) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer (ViT) de 85,8 millones de parámetros, una arquitectura basada en atención sobre parches de imagen que sustituye las convoluciones por bloques de self-attention. Se ha ajustado (fine-tuning) sobre el dataset Oxford-IIIT Pet, limitado a 12 razas de gato, y se expone mediante la pipeline `image-classification` de transformers.

El entrenamiento documentado es muy limitado: la versión publicada corresponde a una sola época, con una precisión de validación del 17,08 % (azar en 12 clases: 8,33 %) y un ECE del 3,98 %. El autor reconoce inconsistencias en la calibración: la temperatura del fichero de métricas es 1,4852, mientras que la model card indica 1,5437 y el fichero usado por el Space asociado emplea 1,8345; las tres ejecuciones se unificarán en el retreino. No se documentan número de tokens de entrenamiento, composición del dataset más allá del nombre, ni fases de RLHF o DPO, que no aplican a un clasificador de imágenes. El siguiente paso anunciado es un retreino con 40 épocas y evaluación sobre un conjunto de test separado.

## Capacidades

- Clasificación de imágenes de gatos en 12 razas presentes en el dataset de entrenamiento.
- Integración directa con la pipeline `image-classification` de transformers.
- Inferencia sobre imágenes cargadas por URL o ruta local mediante la API de pipeline.
- Capacidad multilingüe: no aplica; el modelo no procesa texto.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso o comportamiento de agente: no soportado.
- Modo thinking, visión generativa, audio o vídeo: no disponible.
- Calibración de probabilidades documentada (ECE del 3,98 %), aunque con inconsistencias entre ficheros de temperatura.

## Casos de uso

- Prototipado de clasificadores de razas felinas: útil para validar la integración de un pipeline de image-classification en una aplicación antes de sustituir el modelo por una versión entrenada de verdad; el coste de integración es bajo gracias a la API estándar de transformers.
- Docencia y demostración de fine-tuning de ViT: sirve como ejemplo de ajuste sobre Oxford-IIIT Pet y de los problemas de publicar métricas sin trazabilidad, incluida la retirada de una precisión no respaldada.
- Etiquetado asistido con revisión humana: dado el 17,08 % de precisión, solo tendría sentido como generador de sugerencias en un flujo con validación manual obligatoria, nunca como clasificador autónomo.
- Pruebas de calibración y temperatura: el modelo permite experimentar con escalado de temperatura y medir ECE, aunque las tres temperaturas documentadas están desalineadas y deben unificarse.
- Integración en el ecosistema PeloNaRoupa: la aplicación de destino podría usar el modelo como componente de demostración, siempre que se etiquete claramente como no fiable.
- Investigación sobre evaluación de modelos: caso de estudio de cómo separar validación y test y de por qué una única época no es suficiente para un clasificador de 12 clases.

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---|---|
| Precisión de validación | 17,08 % | 1 época; azar en 12 clases: 8,33 % |
| ECE | 3,98 % | Calibración de probabilidades |
| Temperatura (fichero de métricas) | 1,4852 | Inconsistente con la model card (1,5437) y con el Space (1,8345) |
| Precisión de 95,00 % | retirada | No respaldada por el registro de entrenamiento |

No se han publicado resultados de benchmarks estándar (ImageNet, Oxford-IIIT Pet completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 M de parámetros), más el espacio de activaciones, que depende de la resolución de entrada; en la práctica, menos de 1 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de transformers, TorchServe, endpoints de Hugging Face (el repositorio está marcado como endpoints_compatible) y exportación a ONNX si se necesita optimización.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia debería ser de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firstoff/animalmind-cat-classifier | 85,8 M | no aplica | Clasificación de 12 razas de gato | MIT | Hugging Face |
| ViT-base (google/vit-base-patch16-224) | ~86 M | no aplica | Clasificación de imágenes genérica (ImageNet) | Apache 2.0 | Hugging Face |
| ResNet-50 | ~25 M | no aplica | Clasificación de imágenes genérica | BSD-3 | Hugging Face / torchvision |

No se dispone de resultados de benchmarks comparativos publicados para este modelo frente a las alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está en retreino y el autor indica explícitamente que no debe usarse como fiable; la versión publicada proviene de una sola época.
- Precisión de validación del 17,08 %, muy por debajo de lo necesario para uso real; la precisión del 95,00 % publicada anteriormente fue retirada.
- Solo reconoce las 12 razas presentes en el dataset de entrenamiento; cualquier otra raza o imagen fuera de distribución producirá predicciones poco fiables.
- Inconsistencias de calibración: tres valores de temperatura distintos en model card, fichero de métricas y Space.
- Riesgo de alucinación de clase: al ser un clasificador, siempre devuelve una de las 12 etiquetas, incluso ante imágenes que no son gatos.
- No sustituye la evaluación veterinaria profesional; los resultados son estimaciones, no diagnósticos médicos.
- Licencia MIT: permite uso comercial, pero la falta de fiabilidad del modelo desaconseja su uso en producción sin un retreino y una evaluación rigurosa.
- El tamaño del repositorio (8,6 GB) es desproporcionado para 85,8 M de parámetros, lo que sugiere artefactos de entrenamiento u otros ficheros incluidos; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firstoff/animalmind-cat-classifier
- Aplicación PeloNaRoupa: https://pelonaroupa.app
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
