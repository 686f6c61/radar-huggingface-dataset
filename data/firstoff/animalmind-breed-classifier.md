# firstoff/animalmind-breed-classifier

## Resumen

Animalmind-breed-classifier es un modelo de clasificación de imágenes desarrollado por el usuario firstoff dentro del ecosistema PeloNaRoupa, una aplicación orientada a la identificación de razas de perro. Se trata de un Vision Transformer (ViT) ajustado mediante fine-tuning sobre el dataset Stanford Dogs, que contiene 120 razas caninas, y está pensado para integrarse como componente de clasificación visual en dicha aplicación. El modelo se distribuye en formato safetensors y es compatible con la librería transformers a través del pipeline de image-classification.

El dato más relevante para cualquier evaluador es que la versión publicada actualmente no es funcional. Según la propia model card del autor, fechada en diciembre de 2026, el modelo se encuentra en proceso de reentrenamiento y la versión disponible corresponde a una única época de entrenamiento. Las métricas medidas confirman que el modelo no ha aprendido: la precisión de validación es del 0,0 % y la precisión de entrenamiento del 0,78 %, cifra inferior al azar esperado para 120 clases (0,83 %). La pérdida de entrenamiento (5,13) es incluso superior a la de una inicialización aleatoria (aproximadamente 4,79).

Por tanto, esta ficha describe un modelo en estado experimental y no apto para producción. Resulta útil únicamente como referencia de un pipeline de fine-tuning en curso, no como herramienta de clasificación real. Cualquier evaluación práctica debe posponerse hasta que el autor publique los resultados del reentrenamiento previsto con 50 épocas y evaluación sobre un conjunto de test separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | 85.890.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (etiqueta de idioma del repo; el modelo es de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Vision Transformer (ViT), la familia de modelos de vision que divide la imagen en parches y los procesa con mecanismos de autoatencion propios de un transformer. Cuenta con 85.890.936 parametros, un tamano coherente con variantes ViT de escala base. El fine-tuning se realizo sobre el dataset Stanford Dogs, compuesto por imagenes de 120 razas caninas, con el objetivo de clasificacion en esas 120 clases.

El estado de entrenamiento publicado es muy limitado. La version disponible corresponde a una sola epoca, con una perdida de entrenamiento de 5,13 frente a los aproximadamente 4,79 esperados en una inicializacion aleatoria, y una precision de validacion del 0,0 %. El autor reporta ademas una calibracion con temperatura de 1,7221 y un ECE (expected calibration error) del 2,69 %, mediciones que en este contexto reflejan un modelo practicamente no entrenado. El plan declarado es reentrenar durante 50 epocas y evaluar sobre un conjunto de test independiente, publicando entonces las nuevas metricas. No se dispone de informacion sobre composicion exacta del dataset, numero de tokens o imagenes procesadas, ni sobre uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Clasificacion de imagenes de perros en 120 razas, segun el conjunto de clases de Stanford Dogs (capacidad objetivo, no efectiva en la version actual).
- Integracion con el pipeline `image-classification` de transformers.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No dispone de generacion de texto, razonamiento, codigo ni matematicas: es un modelo exclusivamente de vision y clasificacion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingues en sentido estricto; la etiqueta de idioma portugues es administrativa.
- No dispone de modo de razonamiento (thinking), vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Identificacion de raza en la aplicacion PeloNaRoupa: uso previsto por el autor para etiquetar imagenes de perros subidas por usuarios; no obstante, la version actual no produce predicciones fiables y no deberia desplegarse.
- Prototipado de pipelines de clasificacion visual: sirve como ejemplo de integracion de un ViT con transformers y safetensors para equipos que construyan flujos similares.
- Referencia de fine-tuning sobre Stanford Dogs: util como punto de partida documentado para quien planifique reentrenar un clasificador de razas con 120 clases.
- Evaluacion de calibracion: el reporte de temperatura y ECE puede servir de ejemplo metodologico para medir calibracion en clasificadores de imagen.
- Pruebas de integracion de infraestructura: permite validar el despliegue de un modelo de vision de unos 86 millones de parametros en entornos de test.
- Docencia y experimentacion: adecuado para demostrar por que una sola epoca es insuficiente y como interpretar metricas cercanas al azar.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de entrenamiento del autor, que evidencian un modelo no funcional:

| Metrica | Valor |
|---|---|
| Precision de validacion | 0,0 % (1 epoca) |
| Precision de entrenamiento | 0,78 % |
| Azar esperado (120 clases) | 0,83 % |
| Perdida de entrenamiento | 5,13 |
| Perdida esperada aleatoria | ~4,79 |
| ECE | 2,69 % |
| Temperatura calibrada | 1,7221 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de vision como ImageNet) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 para los 85,9 millones de parametros, mas el coste de activaciones de un ViT base (del orden de 0,5 a 1 GB en total para lotes pequenos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeno que no aprovechara hardware de gama alta.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers con pipeline de image-classification, TorchServe, o exportacion a ONNX; no se documenta soporte especifico para vLLM, llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no hay medicion publicada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion significativa. A modo orientativo de categoria:

| Modelo | Parametros | Tarea | Licencia | Estado |
|---|---|---|---|---|
| animalmind-breed-classifier | 85,9 M | Clasificacion de 120 razas | MIT | No funcional (1 epoca) |
| ViT base generico (ImageNet) | ~86 M | Clasificacion de 1000 clases | Variable | Funcional, referencia habitual |
| Clasificadores de razas sobre Stanford Dogs | Variable | 120 razas | Variable | Depende del entrenamiento |

No se han publicado resultados de benchmarks que permitan comparar este modelo con alternativas concretas en la informacion disponible.

## Limitaciones y advertencias

- El modelo no es fiable: la version publicada resulta de una sola epoca y su precision de validacion es del 0,0 %, por debajo del azar.
- Solo reconoce las razas presentes en Stanford Dogs (120 clases); no generaliza a otras razas ni a especies distintas.
- No sustituye la evaluacion veterinaria profesional, tal como advierte el autor.
- Los resultados son estimaciones, no diagnosticos medicos.
- Riesgo elevado de predicciones aleatorias y de calibracion enganosa pese al ECE reportado, dado el estado del entrenamiento.
- La licencia MIT permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue en produccion.
- El autor advierte explicitamente de que no debe usarse como fiable hasta completar el reentrenamiento.
- No hay informacion sobre sesgos del dataset ni sobre la diversidad de las imagenes de Stanford Dogs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firstoff/animalmind-breed-classifier
- Aplicacion PeloNaRoupa: https://pelonaroupa.app
- Dataset Stanford Dogs (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada.
