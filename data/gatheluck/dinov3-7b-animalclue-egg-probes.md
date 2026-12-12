# gatheluck/dinov3-7b-animalclue-egg-probes

## Resumen

DINOv3-7B AnimalClue Egg Probes es un conjunto de sondas lineales (linear probes) construidas sobre el modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parametros desarrollado por Meta AI dentro de la familia DINOv3. El autor del repositorio es el usuario gatheluck y el artefacto se publica como baseline dentro del ecosistema de evaluacion AnimalClue, orientado a tareas de clasificacion de imagenes en el ambito de huevos de animales.

El modelo no es un modelo generativo ni un LLM: es un clasificador de imagenes obtenido al entrenar cabezas lineales sobre las representaciones congeladas del ViT DINOv3 de 7B. Su proposito es servir como referencia reproducible (baseline) para medir la calidad de las features de DINOv3 en una tarea concreta de clasificacion, de modo que otros investigadores puedan comparar sus propios metodos contra este punto de partida.

Es relevante ahora porque DINOv3 se ha consolidado como uno de los extractores de features visuales self-supervised mas potentes, y porque la practica de publicar probes ligeros sobre modelos gigantes permite reutilizar representaciones costosas de entrenar sin necesidad de reentrenar el backbone. El repositorio esta vacio (0.0 GB) y el acceso es restringido, por lo que debe tratarse como una ficha de referencia sobre el artefacto declarado mas que como un paquete listo para descarga inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv3 con cabezas de clasificacion lineales (probes) |
| Parametros totales | Aproximadamente 7.000 millones en el backbone (variante ViT-7B/16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada por imagenes, parche de 16x16) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 (licencia propia de Meta, etiquetada como "other" en Hugging Face) |
| Formato de pesos | No disponible (repositorio de 0.0 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de la familia DINOv3 en su variante ViT-7B con parches de 16x16, preentrenado por Meta con el metodo de self-supervised learning DINO (auto-destilacion sin etiquetas) sobre el dataset LVD-1689M, segun el identificador del modelo base. DINOv3 se caracteriza por producir representaciones densas de alta calidad que funcionan bien como features congeladas para tareas downstream, y por incorporar tecnicas como el escalado de la perdida de destilacion y el uso de registros (registers) para estabilizar el entrenamiento a gran escala.

Sobre ese backbone congelado, este repositorio anade probes de clasificacion lineal entrenados especificamente para la tarea AnimalClue Egg, es decir, clasificacion de imagenes relacionadas con huevos de animales. No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el regimen de aumento de datos ni si se aplico algun ajuste fino parcial. Al tratarse de probes lineales, el backbone no se modifica y el coste de entrenamiento es minimo en comparacion con el preentrenamiento.

## Capacidades

- Extraccion de features visuales de alta dimension mediante el backbone DINOv3 ViT-7B/16.
- Clasificacion de imagenes en la tarea especifica AnimalClue Egg a traves de las cabezas lineales entrenadas.
- Servir como baseline reproducible para comparar metodos de clasificacion sobre las mismas representaciones.
- No soporta generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta flujos de agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Baseline en investigacion de clasificacion visual: utilizar las probes como referencia inferior contra la que medir tecnicas de ajuste fino, adaptadores o nuevos clasificadores sobre DINOv3 en la tarea de huevos.
- Evaluacion de la calidad de features de DINOv3: comparar el rendimiento de las representaciones congeladas del ViT-7B frente a versiones mas pequenas del mismo backbone para decidir que tamano usar en produccion.
- Control de calidad en industria alimentaria: clasificar imagenes de huevos (por ejemplo, estado de la cascara o categoria) reutilizando el backbone congelado y sustituyendo la cabeza por una adaptada a la linea de produccion.
- Investigacion en vision self-supervised: estudiar como se comportan las features de un ViT de 7B en dominios visuales muy especificos y de grano fino.
- Prototipado rapido de clasificadores: al congelar el backbone y entrenar solo una capa lineal, permite iterar sobre nuevas categorias con coste computacional reducido una vez extraidas las features.
- Docencia y reproduccion de experimentos: ejemplo didactico de como construir probes lineales sobre modelos fundacionales de vision para tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de exactitud, F1 ni comparaciones numericas con otros metodos en la tarea AnimalClue Egg.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-7B en precision completa (fp32) requiere del orden de 28 GB solo para los pesos, mas activaciones; en bf16/fp16 se situa en torno a 14 GB para los pesos. Estas cifras son estimaciones por tamano y no estan confirmadas en la informacion del repositorio.
- GPU recomendadas: A100 40/80 GB, H100 o GPUs con al menos 24-40 GB de VRAM para el backbone en bf16. Para extraccion por lotes de features conviene A100/H100.
- GPU de consumo: un ViT-7B no cabe comodamente en GPUs de consumo de 8-12 GB; seria necesario cuantizar o usar tecnicas de offloading, no documentadas aqui. En una RTX 4090 (24 GB) podria intentarse en bf16 con lotes pequenos, sujeto a verificacion.
- Opciones de despliegue: no se especifican en el repositorio. Para clasificacion con backbone congelado seria razonable usar PyTorch/TorchScript o exportar a ONNX; herramientas como vLLM o llama.cpp no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-animalclue-egg-probes | ~7B (backbone) | ViT + probes lineales | Imagenes 16x16 patches | DINOv3 | Gated en Hugging Face |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | ViT self-supervised | Imagenes 16x16 patches | DINOv3 | Publico (modelo base) |
| Otras variantes DINOv3 (tamanos menores, p. ej. ViT-S/B/L) | Menores | ViT self-supervised | Imagenes | DINOv3 | Publicas |
| CLIP ViT-L/14 | ~0,4B | ViT + texto | Imagenes y texto | MIT (segun variante) | Publico |

La comparacion se limita a nivel estructural, ya que no hay metricas publicadas para este repositorio. Frente al modelo base, la diferencia es la presencia de cabezas de clasificacion especificas; frente a CLIP, DINOv3 es puramente visual y no alinea imagen-texto.

## Limitaciones y advertencias

- El repositorio figura con 0.0 GB y acceso restringido (gated): no es descargable sin aceptar condiciones y, tal como esta publicado, no contiene pesos verificables.
- No hay informacion sobre el dataset de entrenamiento de las probes, por lo que se desconoce su sesgo y su capacidad de generalizacion fuera de AnimalClue Egg.
- Riesgo de sobreajuste a la tarea concreta: al ser probes lineales sobre features congeladas, su rendimiento depende enteramente de la distribucion de imagenes usada.
- La licencia DINOv3 impone condiciones especificas de uso comercial que deben revisarse antes de desplegar el modelo en produccion; no es una licencia permisiva estandar.
- No apto para tareas de lenguaje, agentes, codigo ni razonamiento: cualquier uso fuera de clasificacion visual es inadecuado.
- Ausencia total de benchmarks publicados impide validar afirmaciones de rendimiento.
- El modelo base DINOv3, como todo modelo self-supervised, puede heredar sesgos de su dataset de preentrenamiento (LVD-1689M), no documentados aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-animalclue-egg-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales especificos de este artefacto.
