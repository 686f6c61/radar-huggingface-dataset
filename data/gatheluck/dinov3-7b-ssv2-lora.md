# gatheluck/dinov3-7b-ssv2-lora

## Resumen

El modelo `gatheluck/dinov3-7b-ssv2-lora` es un adaptador LoRA publicado por el usuario gatheluck sobre el backbone de visión `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de aproximadamente 7.000 millones de parámetros. El adaptador está entrenado para la tarea de clasificación de vídeo, concretamente sobre el conjunto de datos Something-Something v2 (SSv2), que evalúa el reconocimiento de acciones humanas finas y dependientes de la interacción objeto-manipulación. Se enmarca dentro de la familia de "vision-model-baselines", es decir, checkpoints de referencia para comparar el rendimiento de arquitecturas de visión en tareas downstream.

La relevancia de esta ficha es acotada: no se trata de un modelo generativo ni de un LLM, sino de un adaptador de bajo rango que ajusta un ViT congelado para una tarea concreta de clasificación de vídeo. El repositorio es extremadamente pequeño (0,1 GB), lo que confirma que solo se distribuyen los pesos del adaptador y no el backbone completo. El acceso está restringido y requiere aceptar la licencia DINOv3 en Hugging Face.

La información pública disponible es escasa: no hay model card detallada, ni resultados de benchmarks publicados en el repositorio, ni datos sobre composición del dataset de entrenamiento más allá de la referencia a SSv2. Por tanto, varias secciones de esta ficha indican explícitamente "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con adaptador LoRA sobre DINOv3 ViT-7B/16 |
| Parametros totales | Aproximadamente 7.000 millones en el backbone base; el adaptador LoRA distribuido es de bajo rango (tamano del repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada por frames/patch tokens, no contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | DINOv3 License (acceso restringido, requiere aceptacion de condiciones) |
| Formato de pesos | No disponible (repo de 0,1 GB, presumiblemente safetensors del adaptador LoRA) |

## Arquitectura y entrenamiento

El backbone es DINOv3 ViT-7B/16, un Vision Transformer con parches de 16x16 y aproximadamente 7.000 millones de parámetros, preentrenado con el método DINOv3 (autodistilación auto-supervisada con profesor congelado y técnicas de escalado tipo Gram anchoring). Sobre este backbone se aplica un adaptador LoRA entrenado para clasificación de vídeo en SSv2, un dataset de 174 clases de acciones centradas en interacciones objeto-humano donde el modelo debe reconocer movimientos como "girar algo" o "empujar algo de izquierda a derecha". El adaptador ajusta un subconjunto de pesos de bajo rango, dejando el backbone congelado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros del LoRA (rango, alpha, capas objetivo), ni si hubo etapas de ajuste fino adicionales. Tampoco se documenta si el adaptador opera sobre features de vídeo agregadas por pooling temporal o mediante atención temporal añadida. La innovación técnica principal reside en el uso de un backbone DINOv3 de escala 7B, poco habitual en tareas de clasificación de vídeo, y en la eficiencia del ajuste LoRA para adaptar dicho backbone con un coste de almacenamiento mínimo.

## Capacidades

- Clasificación de vídeo en 174 clases de acciones de SSv2 (interacciones objeto-humano dependientes de la dirección y el movimiento).
- Extracción de representaciones visuales de alta calidad gracias al backbone DINOv3 ViT-7B/16.
- Ajuste eficiente mediante LoRA: solo se distribuyen los pesos del adaptador, no el backbone completo.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo puramente visual).
- Sin modo thinking, visión generativa, audio ni otras capacidades especiales.
- Aplicable a vídeo, presumiblemente mediante muestreo de frames y agregación temporal, aunque el mecanismo exacto no está documentado.

## Casos de uso

- Reconocimiento de acciones en vídeo para vigilancia inteligente: el adaptador puede clasificar secuencias de vídeo en las 174 categorías de SSv2, útil para detectar interacciones como "coger algo" o "empujar algo", aunque su entrenamiento específico en SSv2 limita la generalización a dominios de vigilancia reales sin ajuste adicional.
- Investigación en visión por computador: sirve como baseline para comparar el rendimiento de backbones DINOv3 de gran escala frente a alternativas más pequeñas en tareas de clasificación de vídeo.
- Análisis de interacción humano-objeto en robótica: el modelo puede emplearse para reconocer acciones de manipulación en secuencias de vídeo, aportando señal a pipelines de imitación o supervisión de tareas.
- Evaluación de técnicas LoRA en modelos de visión a gran escala: el checkpoint permite estudiar cómo se comporta un adaptador de bajo rango sobre un ViT de 7B en una tarea downstream concreta.
- Prototipado de clasificadores de vídeo con recursos limitados: al distribuirse solo el adaptador (0,1 GB), es viable experimentar con el backbone congelado en entornos con VRAM moderada, cargando el backbone por separado.
- Benchmarking de infraestructura de inferencia de vídeo: útil para medir latencia y throughput de un ViT-7B procesando secuencias de frames en GPUs de distinta gama.
- Docencia y reproducción de experimentos: como ejemplo de ajuste paramétricamente eficiente sobre un backbone auto-supervisado de última generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión top-1/top-5 en SSv2, ni comparaciones con otros adaptadores o backbones. No se deben inferir cifras a partir del nombre del modelo ni de la literatura general sobre DINOv3.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-7B/16 en precisión FP16 requiere aproximadamente 14 GB solo para pesos, más activaciones y memoria para frames; en FP32 ascendería a unos 28 GB. El adaptador LoRA añade una cantidad mínima (repo de 0,1 GB).
- GPU recomendadas: A100 40/80 GB, H100, o GPUs con al menos 24 GB para FP16 con batch pequeño. Para procesar múltiples frames por vídeo se recomienda 40 GB o más.
- GPU de consumo: una RTX 4090 (24 GB) podría alojar el backbone en FP16 con batch reducido y resolución moderada, aunque el procesamiento de secuencias de vídeo puede exceder la memoria. En GPUs de 16 GB o menos sería necesario cuantizar o usar técnicas de offloading, no documentadas en el repo.
- Opciones de despliegue: no se especifican en el repositorio. Por la naturaleza del modelo (ViT + LoRA) cabría esperar PyTorch/Hugging Face Transformers con PEFT, pero no está confirmado. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs, no aplicables directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-ssv2-lora | ~7B (backbone) + LoRA | Vídeo (frames) | Clasificación SSv2 | DINOv3 License (gated) | Hugging Face, acceso restringido |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | Imagen/vídeo (features) | Backbone auto-supervisado | DINOv3 License | Hugging Face |
| Adaptadores SSv2 sobre ViT-B/L (p. ej., VideoMAE, TimeSformer) | 80M–300M | Vídeo | Clasificación SSv2 | Varía (MIT, Apache) | Hugging Face / repos públicos |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado métricas en el repositorio. Frente a los adaptadores SSv2 clásicos basados en VideoMAE o TimeSformer, este checkpoint destaca por el tamaño del backbone (7B frente a 80–300M), lo que implica mayores requisitos de cómputo y memoria, pero también un potencial de representación superior que no puede verificarse sin datos.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan hiperparámetros, composición del dataset, ni procedimiento de entrenamiento, lo que dificulta la reproducibilidad.
- Sin métricas publicadas: no es posible evaluar su calidad frente a alternativas; el uso en producción sin validación propia es arriesgado.
- Sesgos desconocidos: al entrenarse sobre SSv2, hereda los sesgos de dicho dataset (acciones filmadas en condiciones controladas, posible desequilibrio de clases y dominios).
- Riesgo de sobreajuste al dominio de SSv2: la clasificación de acciones en vídeo real (vigilancia, robótica) puede degradarse notablemente fuera de la distribución de entrenamiento.
- Licencia DINOv3 restrictiva: el acceso es gated y requiere aceptar condiciones; es imprescindible revisar los términos para uso comercial antes de desplegar el modelo.
- Dependencia del backbone: el adaptador no funciona de forma autónoma; requiere descargar y cargar el modelo base `facebook/dinov3-vit7b16-pretrain-lvd1689m`, también sujeto a licencia.
- Sin soporte lingüístico ni generativo: no debe emplearse para tareas de texto, razonamiento o agentes.
- Requisitos de hardware elevados para un modelo de clasificación: un ViT-7B implica costes de inferencia muy superiores a los de clasificadores de vídeo convencionales.
- Fecha de creación futura (2026-12-14) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-ssv2-lora
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Dataset SSv2 (referencia): https://developer.qualcomm.com/software/ai-datasets/something-something
- Licencia DINOv3: consultar condiciones en la página del modelo base en Hugging Face
- No se han encontrado papers, blogs, repos de código ni demos adicionales en la información proporcionada.
