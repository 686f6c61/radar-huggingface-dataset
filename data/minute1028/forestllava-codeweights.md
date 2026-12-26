# minute1028/forestllava-codeweights

## Resumen

Forest-LLaVA es un sistema multimodal de visión por satélite orientado al reconocimiento de especies arbóreas en el benchmark US-50 (50 especies, subconjunto US de GlobalGeoTree). Lo desarrolla el autor de Hugging Face minute1028 y se publica como un repositorio de pesos y adaptadores de 7,8 GB que cubre las cuatro etapas del entrenamiento: codificadores por modalidad, fusión de características, alineamiento semántico con calibración geográfica y adaptación instruccional con LoRA.

El repositorio no contiene un modelo único autocontenido, sino los checkpoints propios del proyecto (`.pth` de PyTorch y un adaptador LoRA en safetensors) que deben combinarse con modelos preentrenados de terceros: DINOv3 ViT-L/16 SAT493M para óptico, CLIP ViT-B/16 para el espacio textual, DeCUR RN50-MS para MSI, NeuralChat 7B como modelo de lenguaje y el adaptador RS-LLaVA como inicialización de la etapa 4. La arquitectura es, por tanto, un LLaVA adaptado a teledetección multiespectral (óptico, MSI y SAR) con inyección de calibración geográfica.

Es relevante ahora porque publica un pipeline completo y reproducible de extremo a extremo para un problema específico de teledetección forestal, con código de entrenamiento, dataset e instrucciones de reconstrucción de cachés. Su alcance es de investigación: la licencia es "other", no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal LLaVA adaptada a teledetección: codificadores por modalidad (óptico, MSI, SAR), módulo de fusión ForestFusion, alineamiento semántico SemAlign con calibración geográfica, conector y LoRA sobre un LLM de 7B |
| Parametros totales | No disponible de forma agregada. Tamaño del repositorio: 7,8 GB. Componentes: adaptador LoRA de 513,0 MiB, conector de 36,1 MiB, encoders y módulos de fusión/alineamiento de 48,1 MiB a 1.651,5 MiB cada uno |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en precisión de entrenamiento PyTorch; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés y chino (según las etiquetas y la model card) |
| Licencia | other (licencia personalizada no detallada en la información disponible) |
| Formato de pesos | PyTorch `.pth` para las etapas 1 a 4 y safetensors para el adaptador LoRA (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro etapas documentadas en el repositorio. La etapa 1 entrena tres codificadores de modalidad: óptico (1.306,8 MiB), MSI (165,4 MiB) y SAR (48,1 MiB), inicializados a partir de DINOv3 ViT-L/16 SAT493M y DeCUR RN50-MS, con un baseline opcional de warm-start SAR de 16,2 MiB. La etapa 2 corresponde a ForestFusion, un módulo de clasificación sobre las modalidades combinadas (1.392,1 MiB).

La etapa 3 realiza alineamiento semántico (SemAlign) en versiones unimodales para óptico (1.567,5 MiB), MSI (423,0 MiB) y SAR (308,1 MiB), más una versión fusionada sin geodatos (1.651,5 MiB) y un pequeño checkpoint de calibración geográfica de 4,2 MiB que actúa como front-end por defecto en la etapa 4. La etapa 4 calienta el conector (36,1 MiB) y entrena un adaptador LoRA de instrucciones de 513,0 MiB sobre NeuralChat 7B, inicializado a partir del adaptador RS-LLaVA.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon RLHF o DPO. El proyecto utiliza un benchmark de 50 especies arbóreas con datos de GlobalGeoTree (subconjunto US) y requiere regenerar cachés de características semánticas, geodatos y evidencias semánticas mediante las utilidades del repositorio de código antes de ejecutar la etapa 4.

## Capacidades

- Reconocimiento multimodal de especies arbóreas a partir de imágenes de satélite en tres modalidades: óptico, multiespectral (MSI) y radar (SAR).
- Clasificación de especies con fusión de modalidades mediante ForestFusion.
- Alineamiento semántico entre representaciones visuales y espacios textuales (CLIP ViT-B/16, GGTClip/GlobalGeoTree).
- Calibración geográfica de las predicciones mediante un módulo específico.
- Respuesta a instrucciones en formato LLaVA tras el entrenamiento de la etapa 4 con LoRA sobre un LLM de 7B.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Inventario forestal automatizado: clasificación de 50 especies arbóreas sobre teselas de satélite del territorio de EE. UU. usando el pipeline completo de etapas 1 a 2, útil para actualizar mapas de composición forestal sin trabajo de campo.
- Monitorización multiespectral de masas forestales: combinación de óptico y MSI con ForestFusion para discriminar especies en zonas con nubosidad parcial o cambios fenológicos estacionales.
- Análisis en áreas con cobertura nubosa persistente: el codificador SAR permite obtener clasificación cuando las imágenes ópticas no están disponibles, aprovechando el warm-start SAR incluido.
- Investigación reproducible en teledetección: base para experimentos comparativos sobre fusión multimodal, alineamiento semántico y calibración geográfica, con código, dataset y checkpoints publicados.
- Asistente instruccional especializado en teledetección forestal: la etapa 4, con LoRA sobre NeuralChat 7B, permite consultas en lenguaje natural sobre las características extraídas de las imágenes.
- Generación de informes semánticos: exportación de características semánticas de la etapa 3 como evidencia para sistemas de reporte o herramientas de análisis posteriores.
- Validación de pipelines de fusión multimodal: los checkpoints intermedios por etapa permiten aislar el efecto de cada componente (encoders, fusión, alineamiento, calibración) en estudios de ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. El repositorio ocupa 7,8 GB en disco entre todos los checkpoints; el adaptador LoRA (513 MiB) y el conector (36,1 MiB) son los componentes que se cargan junto al LLM de 7B en la etapa 4.
- GPU recomendadas: no disponibles. La etapa 4 requiere ejecutar NeuralChat 7B, lo que implica al menos una GPU con capacidad para inferencia de un modelo de 7B; el resto de etapas procesan imágenes de satélite con encoders tipo ViT-L/16, también exigentes en memoria.
- Viabilidad en GPU de consumo: no documentada. Un modelo de 7B en cuantización de 4 bits suele caber en GPUs de consumo con 16 GB o más, pero no se confirma para este pipeline.
- Opciones de despliegue: no documentadas (no hay integración con vLLM, llama.cpp, Ollama ni TGI). El uso previsto es mediante el repositorio de código propio con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forest-LLaVA | Multimodal de teledetección (óptico, MSI, SAR) para especies arbóreas | Repositorio de 7,8 GB con pesos por etapa y LoRA | No disponible | other | Hugging Face, código y dataset en GitHub |
| RS-LLaVA | LLaVA para teledetección remota | No disponible (solo se referencia su adaptador LoRA como inicialización) | No disponible | No disponible | Release del proyecto RS-LLaVA |
| NeuralChat 7B | LLM de propósito general | 7B | No disponible | No disponible | Hugging Face (Intel) |
| GlobalGeoTree (GGTClip 6M) | Modelo de representación geográfico con texto | No disponible | No disponible | No disponible | GitHub (MUYang99) |

No hay cifras comparativas de rendimiento disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un repositorio de pesos parciales: no funciona de forma autónoma sin descargar DINOv3 ViT-L/16 SAT493M, GGTClip/GlobalGeoTree, CLIP ViT-B/16, DeCUR RN50-MS, NeuralChat 7B y el adaptador RS-LLaVA, cada uno con su propia licencia y condiciones de uso.
- La licencia "other" no detalla en la información disponible los términos de uso comercial; debe revisarse antes de cualquier despliegue productivo.
- El propósito y los datos son específicos del benchmark US-50 de especies arbóreas en EE. UU.; no hay evidencia de generalización a otras regiones o especies.
- Los idiomas soportados son inglés y chino; no se documenta castellano.
- Requiere regenerar cachés intermedios (características semánticas, geodatos, evidencias de la etapa 4) con las utilidades del repositorio de código, lo que añade complejidad operativa y posibles diferencias de reproducibilidad.
- Los checkpoints `.pth` guardan metadatos con rutas de entrenamiento originales; pueden aparecer referencias a rutas locales inexistentes al cargarlos.
- Riesgo de alucinación no evaluado: no hay benchmarks ni informes de calidad de las respuestas instruccionales.
- Sin pipeline declarado y con cero descargas ni likes, el modelo está sin validación comunitaria aparente.

## Enlaces

- Hugging Face: https://huggingface.co/minute1028/forestllava-codeweights
- Código de entrenamiento: https://github.com/minute1028/forestllava-code
- Dataset (GitHub): https://github.com/minute1028/forestllava-dataset
- Dataset (Hugging Face): https://huggingface.co/datasets/minute1028/forestllava-dataset
- DINOv3: https://github.com/facebookresearch/dinov3
- GlobalGeoTree: https://github.com/MUYang99/GlobalGeoTree
- CLIP ViT-B/16: https://huggingface.co/openai/clip-vit-base-patch16
- NeuralChat 7B: https://huggingface.co/Intel/neural-chat-7b-v3-3
