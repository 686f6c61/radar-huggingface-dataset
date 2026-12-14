# gatheluck/raev2-k7-mit-indoor67-probes

## Resumen

`gatheluck/raev2-k7-mit-indoor67-probes` es un conjunto de sondas (probes) de clasificacion de imagenes publicado en Hugging Face por el usuario gatheluck, derivado del modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m` (DINOv3 ViT-L/16). No se trata de un modelo generativo ni de un LLM, sino de un artefacto de evaluacion orientado a la linea base de clasificacion sobre el dataset MIT Indoor 67, un benchmark clasico de reconocimiento de escenas de interior con 67 categorias.

El nombre del repositorio sugiere una relacion con "raev2" (posiblemente una variante o iteracion de un metodo de representacion) y "k7" (quiza un hiperparametro de configuracion), aunque la informacion disponible no detalla el significado exacto de estas etiquetas. El pipeline declarado es `image-classification` y el modelo base es un Vision Transformer de DINOv3, por lo que el artefacto esta pensado para extraer caracteristicas y evaluar la calidad de las representaciones aprendidas mediante sondas lineales o similares.

La relevancia de esta ficha es limitada en terminos de uso productivo: se trata de un repositorio de investigacion con 0 descargas y 0 likes, acceso restringido (gated) y un tamano de repo practicamente nulo (0.0 GB), lo que indica que probablemente contiene solo configuraciones, pesos de sonda ligeros o metadatos, no los pesos completos del modelo base. Es util para investigadores que quieran reproducir evaluaciones de DINOv3 sobre MIT Indoor 67.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) como modelo base; sondas de clasificacion sobre representaciones |
| Parametros totales | no disponible (el repo pesa 0.0 GB; los pesos del backbone no estan incluidos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas declaradas) |
| Licencia | dinov3 (licencia especifica de DINOv3; acceso gated con condiciones) |
| Formato de pesos | no disponible (repo de 0.0 GB, probablemente solo configuracion o sondas ligeras) |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer Large con patch size 16 entrenado por Meta con el metodo DINOv3 sobre el dataset LVD-1689M. DINOv3 es una familia de modelos de vision auto-supervisados que aprenden representaciones densas de alta calidad sin etiquetas, y que se utilizan habitualmente como extractores de caracteristicas congelados para tareas downstream. El sufijo "lvd1689m" indica el corpus de preentrenamiento de aproximadamente 1.689 millones de imagenes.

Sobre ese backbone, este repositorio contiene sondas (probes) entrenadas especificamente para MIT Indoor 67. Las sondas son tipicamente clasificadores lineales o cabezas ligeras entrenadas sobre las representaciones congeladas del backbone, y su proposito es medir la calidad de las features aprendidas por DINOv3 en la tarea de clasificacion de escenas de interior. No hay informacion disponible sobre el numero de tokens de entrenamiento de las sondas, la composicion exacta del dataset, ni si se aplico algun tipo de regularizacion o aumento de datos. Tampoco se detalla si "raev2" o "k7" corresponden a variantes de un metodo de evaluacion concreto.

## Capacidades

- Extraccion de caracteristicas visuales mediante el backbone DINOv3 ViT-L/16 (representaciones densas auto-supervisadas).
- Clasificacion de imagenes en 67 categorias de escenas de interior (MIT Indoor 67) mediante sondas entrenadas.
- Evaluacion de la calidad de representaciones: util como linea base para comparar metodos de probing o fine-tuning.
- No soporta generacion de texto, razonamiento linguistico, codigo ni matematicas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingues declaradas (es un modelo puramente visual).
- No incluye modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la vision de entrada.

## Casos de uso

- Evaluacion de representaciones DINOv3: usar las sondas como linea base para medir cuanto aporta DINOv3 ViT-L/16 en clasificacion de escenas de interior frente a otros backbones (CLIP, SigLIP, ViT clasico).
- Reproduccion de experimentos academicos: investigadores que trabajen en reconocimiento de escenas pueden replicar la evaluacion sobre MIT Indoor 67 con estas sondas y comparar con sus propios metodos.
- Seleccion de backbone para vision: comparar el rendimiento de las features congeladas de DINOv3 frente a alternativas antes de invertir en fine-tuning completo.
- Benchmarking de probing: servir de referencia para estudiar el efecto de distintos tipos de sonda (lineal, MLP, atencion) sobre el mismo backbone.
- Analisis de robustez: evaluar como se comportan las representaciones en un dataset con clases visualmente solapadas (cocinas, dormitorios, oficinas) y estudiar confusiones entre categorias.
- Docencia y formacion: ejemplo practico de evaluacion lineal sobre features auto-supervisadas para cursos de vision por computador.
- Punto de partida para fine-tuning: aunque el repo no incluye el backbone, sirve como referencia de configuracion para entrenar clasificadores sobre DINOv3 en tareas de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de accuracy, F1 ni comparaciones numericas con otros metodos sobre MIT Indoor 67 en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para las sondas (repo de 0.0 GB). Para el backbone DINOv3 ViT-L/16 completo, la inferencia en fp16 requiere aproximadamente 1,2-1,5 GB de VRAM para los pesos, mas memoria para activaciones segun el tamano de lote y resolucion de imagen.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para el backbone ViT-L/16 en fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para lotes grandes o resoluciones altas, se recomienda A100 o H100.
- Cabe en GPU de consumo: si, el backbone ViT-L/16 cabe en GPUs de consumo como RTX 3060 (12 GB) o superiores, siempre que se use fp16 o bf16 y lotes moderados.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers (`AutoModel`), timm, ONNX Runtime. No aplica vLLM, llama.cpp ni Ollama (no es un LLM).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-mit-indoor67-probes | no disponible (sondas sobre ViT-L/16) | no aplica | Clasificacion MIT Indoor 67 | dinov3 (gated) | Restringida |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ~300M (ViT-L) | no aplica | Vision auto-supervisada | dinov3 | Publica en HF |
| openai/clip-vit-large-patch14 | ~428M | 77 tokens de texto | Vision-lenguaje | MIT | Publica en HF |
| google/siglip-so400m-patch14-384 | ~878M | 64 tokens de texto | Vision-lenguaje | Apache 2.0 | Publica en HF |

La comparativa es aproximada: DINOv3 y CLIP/SigLIP pertenecen a familias distintas (auto-supervision pura vs. vision-lenguaje), por lo que la comparacion directa en clasificacion de escenas requiere ejecutar las sondas correspondientes. No se dispone de datos numericos para comparar rendimiento en MIT Indoor 67.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su integracion en pipelines de CI/CD sin gestion de tokens.
- Tamano de repo de 0.0 GB: no contiene los pesos del backbone DINOv3, solo sondas o metadatos; no es un modelo autonomo.
- Sin informacion sobre sesgos: al ser un artefacto de evaluacion sobre un dataset academico (MIT Indoor 67), no se han documentado sesgos especificos, pero el dataset original tiene limitaciones de diversidad geografica y cultural.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las sondas pueden producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de idioma: no aplica (modelo de vision sin capacidades linguisticas).
- Restricciones de licencia: la licencia "dinov3" y el caracter gated implican condiciones especificas para uso comercial; es necesario revisar los terminos de Meta antes de cualquier uso productivo.
- Caveat para produccion: no es un modelo listo para produccion; es un artefacto de investigacion con 0 descargas y sin documentacion detallada.
- Ambiguedad en el nombre: "raev2" y "k7" no estan explicados en la informacion disponible, lo que dificulta interpretar la metodologia exacta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-mit-indoor67-probes
- Modelo base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Paper DINOv3 (Meta AI): no disponible en la informacion proporcionada
- Dataset MIT Indoor 67: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
