# inclusionAI/ArmorOCR

## Resumen

ArmorOCR es un modelo de vision-lenguaje especializado en OCR (reconocimiento optico de caracteres) resistente a perturbaciones adversariales, desarrollado por inclusionAI (Ant Research). Se construye mediante un ajuste fino de Qwen/Qwen3-VL-8B-Instruct y propone un marco de dos etapas para la percepcion OCR adversarial con localizacion (grounded adversarial OCR perception). El articulo ha sido aceptado en ICLR 2027.

Su principal aportacion es que permite inferencia en una sola pasada sobre la imagen original, sin transformaciones visuales en tiempo de inferencia ni asistencia de herramientas externas. Esto resulta relevante porque los sistemas OCR desplegados en produccion son vulnerables a ataques adversariales que alteran la lectura del texto; ArmorOCR aborda ese problema de forma integrada en el propio modelo.

El modelo tiene 8.767.123.696 parametros, se distribuye en formato safetensors bajo licencia Apache 2.0 y soporta ingles y chino. Esta disponible tambien una version cuantizada en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3-VL-8B-Instruct) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe version GGUF publicada |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (sujeta ademas a la licencia y politica de uso aceptable del modelo base Qwen/Qwen3-VL-8B-Instruct) |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

ArmorOCR se basa en Qwen3-VL-8B-Instruct, un modelo multimodal de tipo vision-lenguaje que procesa imagenes y texto conjuntamente. Sobre esa base, inclusionAI aplica un ajuste fino orientado a OCR adversarial con localizacion. Segun la citacion del articulo, la tecnica central es "Observation-Transferred Self-Distillation" (destilacion propia con transferencia de observaciones), integrada en un marco de dos etapas para la percepcion adversarial.

El modelo opera en una sola pasada sobre la imagen original, sin transformaciones visuales ni herramientas auxiliares en inferencia. La model card remite al repositorio de GitHub para los detalles de entrenamiento, el benchmark AdvSpot y los scripts de evaluacion; no se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imagenes (OCR) con localizacion (grounded OCR).
- Percepcion OCR robusta frente a perturbaciones adversariales.
- Inferencia en una sola pasada sobre la imagen original, sin preprocesado visual ni herramientas externas.
- Razonamiento estructurado mediante etiquetas think: el prompt de ejemplo solicita colocar el razonamiento en etiquetas analyze y la respuesta final en etiquetas answer.
- Procesamiento multimodal imagen-texto a texto (pipeline image-text-to-text).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con la libreria transformers (transformers 4.57.1) y con endpoints.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (no detalladas en la model card).

## Casos de uso

- Digitalizacion de documentos en entornos hostiles: el modelo lee texto en imagenes que han sufrido ruido, compresion agresiva o perturbaciones adversariales, manteniendo la precision gracias a su entrenamiento especifico en robustez adversarial.
- Verificacion de documentos financieros o legales: al localizar el texto (grounded OCR), permite extraer campos concretos de facturas o contratos y auditar su posicion en la imagen para detectar manipulaciones.
- Moderacion de contenido en imagenes: detecta texto insertado de forma maliciosa o adversarial en publicaciones, util en plataformas que reciben imagenes manipuladas para evadir filtros.
- Automatizacion de procesos de back-office: integrado via transformers en pipelines que extraen texto de formularios escaneados, con una unica pasada de inferencia que reduce la latencia frente a enfoques con preprocesado o herramientas.
- Sistemas de acceso o control documental: lectura de identificadores y etiquetas en imagenes degradadas, donde la robustez frente a perturbaciones evita fallos de reconocimiento.
- Investigacion en seguridad de modelos multimodales: el modelo y el benchmark AdvSpot sirven para evaluar y desarrollar defensas frente a ataques adversariales en tareas de OCR.
- Despliegue en entornos con recursos limitados: la version GGUF permite ejecutar el modelo con cuantizacion en hardware mas modesto para tareas de OCR en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark AdvSpot y remite al repositorio de GitHub y al articulo (arXiv:2608.20122) para los resultados de evaluacion, pero no incluye cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 8.767 millones de parametros, en precision completa (fp16/bf16) el peso ocupa aproximadamente 17,5 GB, lo que requiere al menos unos 20 GB de VRAM considerando margen para activaciones y cache; en cuantizaciones GGUF de 4-8 bits el requisito baja a rangos aproximados de 5-9 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, encajan GPUs de datacenter como A100 o H100 y GPUs de consumo de gama alta con suficiente VRAM (por ejemplo, RTX 4090 con 24 GB en fp16, o GPUs con 8-12 GB usando GGUF cuantizado).
- Cabe en GPU de consumo: si, en principio, con cuantizacion GGUF; la model card no detalla configuraciones concretas.
- Opciones de despliegue: transformers (version 4.57.1) con accelerate y device_map="auto"; existe version GGUF publicada en inclusionAI/ArmorOCR-GGUF, apta para llama.cpp u otros motores compatibles con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArmorOCR | 8.767 M | no disponible | OCR adversarial con localizacion sobre Qwen3-VL-8B-Instruct | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | 8B (clase) | no disponible en la informacion | Vision-lenguaje generalista | licencia del modelo base (no detallada aqui) | Hugging Face |
| Otros modelos OCR especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de alternativas concretas, por lo que la comparativa se limita al modelo base y queda incompleta en el resto de dimensiones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al heredar el modelo base Qwen3-VL-8B-Instruct, puede arrastrar los sesgos de este.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede producir texto reconocido que no aparece en la imagen; la model card no cuantifica este riesgo.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0, pero el uso queda ademas sujeto a la licencia y la politica de uso aceptable del modelo base Qwen3-VL-8B-Instruct, que deben revisarse antes de un despliegue comercial.
- Caveats para produccion: el modelo esta orientado a OCR adversarial y su comportamiento fuera de ese dominio (tareas generales de vision-lenguaje) no esta documentado; el prompt de ejemplo depende de etiquetas think especificas (analyze/answer) cuyo formato debe respetarse.
- El repositorio ocupa 17,5 GB, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/ArmorOCR
- Version GGUF: https://huggingface.co/inclusionAI/ArmorOCR-GGUF
- Repositorio de codigo: https://github.com/ant-research/ArmorOCR
- Articulo (arXiv): https://arxiv.org/abs/2608.20122
- Dataset AdvSpot: https://huggingface.co/datasets/inclusionAI/advspot-public
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
