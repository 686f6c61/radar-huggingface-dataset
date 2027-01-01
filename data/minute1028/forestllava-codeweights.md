# minute1028/forestllava-codeweights

## Resumen

Forest-LLaVA es un modelo multimodal de teledetección orientado al reconocimiento de especies arbóreas, desarrollado por el usuario minute1028. El modelo integra codificadores visuales específicos para distintas modalidades de observación de la Tierra (óptica, MSI y SAR) con un modelo de lenguaje NeuralChat 7B, mediante un pipeline de entrenamiento en cuatro etapas que combina ForestCLIP, ForestFusion, SemAlign y un adaptador LoRA de instrucciones.

El repositorio publicado contiene los checkpoints y adaptadores entrenados para el benchmark US-50 de especies forestales (50 especies, subconjunto estadounidense de GlobalGeoTree). El modelo resuelve la tarea de clasificación e identificación de especies arbóreas a partir de imágenes de satélite, combinando evidencia visual multimodal con razonamiento en lenguaje natural.

Es relevante porque aborda un caso de uso especializado (inventario forestal y monitorización de biodiversidad mediante teledetección) con una arquitectura que fusiona múltiples fuentes de imagen y un LLM para generar respuestas interpretables. El repo ocupa 7,8 GB e incluye pesos en formato PyTorch (.pth) y safetensors para el adaptador LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (codificadores visuales ForestCLIP + ForestFusion + SemAlign + LLM NeuralChat 7B con adaptador LoRA) |
| Parametros totales | No disponible (el repo contiene checkpoints por etapa; el adaptador LoRA es de r=8 y 513 MiB; el LLM base es NeuralChat 7B) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos PyTorch y safetensors sin cuantizar) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (licencia personalizada; consultar terminos en el repo) |
| Formato de pesos | PyTorch (.pth) para las etapas 1-4 y safetensors para el adaptador LoRA |

## Arquitectura y entrenamiento

Forest-LLaVA se construye mediante un pipeline de cuatro etapas. La etapa 1 entrena encoders ForestCLIP específicos por modalidad: óptico (basado en DINOv3 ViT-L/16 SAT493M), MSI (basado en DeCUR RN50-MS) y SAR. La etapa 2 entrena ForestFusion para clasificación con observaciones multiespectrales (OMS). La etapa 3 combina SemAlign (alineamiento semántico fusionado sin información geográfica) con una calibración geográfica (Geo Calibration) para recuperación. La etapa 4 conecta la evidencia visual con el LLM NeuralChat 7B mediante un conector y un adaptador PEFT LoRA (r=8, lora_alpha=16, lora_dropout=0.05, target_modules=["q_proj","v_proj"]).

El entrenamiento se realizó sobre el benchmark US-50 de GlobalGeoTree (50 especies arbóreas) y la etapa 4 consume ficheros JSONL de instrucciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO. Los backbones pretrained (DINOv3, DeCUR, CLIP ViT-B/16, GGTClip, NeuralChat 7B, RS-LLaVA LoRA) no se incluyen en el repositorio y deben obtenerse de sus fuentes originales.

## Capacidades

- Reconocimiento de especies arbóreas (50 especies del benchmark US-50).
- Clasificación multimodal a partir de imágenes ópticas, multiespectrales (MSI) y radar (SAR).
- Generación de respuestas en lenguaje natural sobre imágenes de teledetección (capacidad conversacional heredada del LLM base, condicionada a la evidencia visual).
- Alineamiento semántico entre modalidades visuales y espacio de texto (SemAlign).
- Recuperación con calibración geográfica (Geo Calibration) como front-end de la etapa 4.
- Razonamiento multimodal de un solo turno orientado a clasificación; no se documenta soporte explícito de tool calling ni de agentes multi-paso.
- Soporte multilingüe limitado a inglés y chino.
- No se documentan capacidades de visión general fuera del dominio de teledetección forestal, ni audio, ni modo "thinking" explícito.

## Casos de uso

- Inventario forestal automatizado: clasificación de especies arbóreas en parcelas a partir de imágenes satelitales ópticas, usando el encoder ForestCLIP óptico y la cabeza ForestFusion.
- Monitorización de biodiversidad: seguimiento de la composición de especies en áreas protegidas combinando observación óptica y multiespectral (MSI) para discriminar especies con firmas espectrales similares.
- Evaluación de daños y salud forestal: uso de la modalidad SAR para detectar cambios estructurales en cubierta forestal en zonas con nubosidad persistente, donde la observación óptica no es viable.
- Asistente de consulta sobre imágenes de satélite: interacción en lenguaje natural (inglés o chino) para que un analista pregunte por la especie identificada y reciba una respuesta textual basada en la evidencia visual.
- Recuperación de parcelas similares: uso de la calibración geográfica de la etapa 3 para recuperar registros visualmente y geográficamente próximos en bases de datos de teledetección forestal.
- Apoyo a la certificación y auditoría de masa forestal: generación de informes textuales reproducibles a partir de la clasificación del modelo, integrables en flujos de trabajo de verificación.
- Investigación en teledetección multimodal: comparación de las etapas SemAlign y Geo Calibration para estudiar la contribución de la información geográfica al rendimiento de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 7,8 GB de pesos; el conjunto de checkpoints cargados simultáneamente (óptico 1.306,8 MiB, MSI 165,4 MiB, SAR 48,1 MiB, ForestFusion 1.392,1 MiB, SemAlign 1.651,5 MiB, calibración 4,2 MiB, conector 36,1 MiB, LoRA 513 MiB) supera ampliamente los 4 GB solo en pesos de las etapas 1-3.
- VRAM estimada: no disponible de forma oficial; por el tamaño de los checkpoints (varios modelos de más de 1 GiB) y el LLM base NeuralChat 7B, se requiere una GPU con al menos 16 GB para inferencia en precisión reducida, y 24 GB o más para mayor comodidad.
- GPUs recomendadas: A100, H100 o RTX 4090 para ejecución completa; GPUs de 16-24 GB pueden bastar con cuantización del LLM base, aunque el repo no publica versiones cuantizadas.
- Consumer GPU: puede caber en RTX 3090/4090 (24 GB) si se cuantiza el LLM base; en GPUs de 8-12 GB el pipeline completo no es viable sin redistribuir etapas.
- Opciones de despliegue: el repo está pensado para ejecutarse desde el código de entrenamiento (`monthly forestllava-code`) con checkpoints `.pth` de PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forest-LLaVA (este) | No disponible (LLM base 7B + encoders) | No disponible | No publicado | other | Hugging Face (minute1028/forestllava-codeweights) |
| RS-LLaVA | No disponible | No disponible | No disponible en esta ficha | No disponible | Usado como inicialización de la etapa 4 |
| GlobalGeoTree / GGTClip | No disponible | No disponible | No disponible en esta ficha | No disponible | GitHub (MUYang99/GlobalGeoTree) |
| NeuralChat 7B (LLM base) | 7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Intel/neural-chat-7b-v3-3) |

No se dispone de datos comparativos de rendimiento ni de los demás parámetros en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado para clasificación de especies arbóreas del benchmark US-50; su uso fuera de teledetección forestal no está validado.
- Licencia "other": las condiciones de uso comercial no están claras y deben revisarse en el repositorio antes de desplegar en producción.
- Dependencia de activos externos no incluidos: DINOv3, DeCUR, CLIP ViT-B/16, GGTClip, NeuralChat 7B y RS-LLaVA LoRA deben descargarse por separado; sin ellos el modelo no es funcional.
- Los caches semánticos y geográficos de las etapas 3 y 4 no se incluyen y deben regenerarse con los comandos del repositorio de código.
- Riesgo de alucinación: al ser un modelo basado en LLM, puede generar respuestas textuales plausibles no sustentadas en la evidencia visual; se recomienda validar las salidas contra la clasificación de las etapas 1-3.
- Soporte limitado a inglés y chino; no se documenta rendimiento en castellano.
- La carga de los checkpoints requiere el código de entrenamiento específico (rutas por etapa, configuraciones de etapa); no es un modelo directamente desplegable con libs estándar de inferencia.
- El adapter LoRA apunta a `Intel/neural-chat-7b-v3-3` como modelo base; usar una versión local diferente requiere reajustar la configuración.
- Sin datos publicados de benchmarks ni de sesgos, no es posible evaluar su fiabilidad comparada frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minute1028/forestllava-codeweights
- Código de entrenamiento: https://github.com/minute1028/forestllava-code
- Dataset (GitHub): https://github.com/minute1028/forestllava-dataset
- Dataset (Hugging Face): https://huggingface.co/datasets/minute1028/forestllava-dataset
- DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- GlobalGeoTree / GGTClip: https://github.com/MUYang99/GlobalGeoTree
- CLIP ViT-B/16: https://huggingface.co/openai/clip-vit-base-patch16
- NeuralChat 7B: https://huggingface.co/Intel/neural-chat-7b-v3-3
- README en chino: README.zh-CN.md (incluido en el repositorio)
