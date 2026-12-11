# harveypitt/relabel-nemotron-3.5-lightning-30b-a3b-grpo

## Resumen

Relabel Nemotron 3.5 Lightning 30B-A3B es un modelo vision-lenguaje (VLM) obtenido a partir del modelo de texto `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, al que se le ha injertado la torre de visión `nvidia/C-RADIOv4-H`. Lo desarrolla harveypitt (Alive Intelligence, relabel.dev) en el marco de la competición White Circle Halo, pista `ft-nemotron`, y está especializado en revisión y reetiquetado de detecciones en vídeo de videovigilancia (CCTV).

El modelo resuelve un problema muy concreto: reducir los falsos positivos de un detector de objetos (RT-DETR) en imágenes de cámaras de seguridad, revisando cada recorte y emitiendo un veredicto en JSON. Sobre el conjunto de test `TEST_116` (116 fotogramas, 6 cámaras no vistas, 1.427 objetos) pasa de un F1 del 63,4% del detector base a un 69,5%, y reduce los falsos positivos por fotograma de 8,22 a 3,76, eliminando por completo los falsos positivos en fotogramas vacíos.

Es relevante ahora porque demuestra que un post-entrenamiento multimodal en cuatro etapas (alineación de proyector, SFT aéreo, SFT CCTV y GRPO offline multimodal) sobre un modelo de texto de 30B con arquitectura MoE puede especializarse en una tarea de producción concreta con un presupuesto de cómputo modesto (4x H200 en Modal). El checkpoint tiene 32.273.614.272 parámetros reales según safetensors y ocupa 64,6 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Nemotron H) con torre de visión C-RADIOv4-H injertada y proyector multimodal |
| Parametros totales | 32.273.614.272 |
| Parametros activos | no disponible (el nombre del modelo indica 30B-A3B, es decir, 3B activos, pero la model card no lo confirma de forma explícita) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (existe una variante GGUF de un modelo similar de engram-ae, no de este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

La base es un transformer con mezcla de expertos (MoE) de la familia Nemotron 3.5 Lightning, en variante de 30B totales con 3B activos según la nomenclatura A3B. Sobre el modelo de texto se injerta la torre de visión `nvidia/C-RADIOv4-H` mediante un proyector multimodal, siguiendo el enfoque descrito por TNG Technology Consulting y por el checkpoint de engram-ae. El resultado es un VLM que procesa imagen y texto y genera respuestas estructuradas en JSON.

El post-entrenamiento se realizó en cuatro etapas con la herramienta White Circle Halo 1.3.1 sobre 4x H200 en Modal: (1) alineación del proyector, (2) SFT con VisDrone en perspectiva aérea, (3) SFT con un conjunto CCTV MEVA etiquetado manualmente de forma exhaustiva y (4) GRPO offline multimodal. Los datos de entrenamiento y evaluación están publicados en `harveypitt/relabel-cctv-datasets`. La innovación principal no es arquitectónica sino de pipeline: el uso de GRPO offline sobre recompensas derivadas del arnés de evaluación de detección (confianza RT-DETR, revisión JSON con zoom de recorte y NMS por clase) para optimizar directamente la métrica de producción.

## Capacidades

- Revisión de detecciones de objetos en imágenes CCTV: recibe un recorte y un contexto y emite un veredicto estructurado en JSON (clase, confianza, justificación).
- Comprensión de imágenes con torre de visión C-RADIOv4-H, incluyendo escenas en perspectiva aérea (VisDrone) y vigilancia fija (MEVA).
- Generación de texto y razonamiento multi-paso heredados del modelo base Nemotron 3.5 Lightning.
- Salida estructurada en JSON apta para integrarse en pipelines automatizados.
- Reetiquetado y refinamiento de anotaciones (la tarea de "relabel" que da nombre al modelo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Modo thinking explícito: no documentado en la model card.

## Casos de uso

- Reducción de falsos positivos en videovigilancia: el modelo revisa los recortes propuestos por un detector RT-DETR y descarta los que no corresponden a la clase declarada, bajando los FP por fotograma de 8,22 a 3,76 en el test publicado.
- Limpieza de datasets de CCTV: reetiquetar de forma automática anotaciones existentes de MEVA u otros corpus de vigilancia, usando la salida JSON para corregir clases y eliminar cajas espurias.
- Control de calidad en pipelines de anotación: actuar como segundo revisor sobre las etiquetas de anotadores humanos, señalando discrepancias antes de publicar el dataset.
- Vigilancia aérea con drones: la etapa de SFT con VisDrone le permite revisar detecciones en perspectiva cenital, útil en inspección de infraestructuras o agricultura de precisión.
- Filtrado de fotogramas vacíos: el modelo elimina por completo los falsos positivos en fotogramas sin objetos (0 en el test), lo que reduce coste de almacenamiento y alertas en sistemas de monitorización 24/7.
- Integración en arnés de detección en producción: combinado con RT-DETR y NMS por clase, forma un pipeline de tres etapas (detección, revisión VLM, fusión) reproducible con el harness publicado por el autor.
- Investigación en post-entrenamiento multimodal: sirve como referencia reproducible de un pipeline GRPO offline multimodal sobre un MoE de 30B con presupuesto de 4 GPU H200.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto held-out `TEST_116` (116 fotogramas, 6 cámaras no vistas, 1.427 objetos), con el arnés estándar de Relabel (RT-DETR conf >= 0,45 + revisión JSON con zoom de recorte + NMS por clase @ 0,70):

| Modelo | F1 | Precision | Recall | mAP50 | Person AP50 | Vehicle AP50 | FP/frame | FP en fotogramas vacíos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RT-DETR crudo @ 0,45 | 63,4% | 53,7% | 77,4% | 63,2% | 39,3% | 87,2% | 8,22 | 4 |
| Nemotron 3.5 base (visión etapa 1) | 63,4% | 53,7% | 77,4% | 63,2% | 39,3% | 87,2% | 8,22 | 4 |
| Relabel Nemotron 3.5 (etapa 4 GRPO) | 69,5% | 69,5% | 69,6% | 60,0% | 39,9% | 80,0% | 3,76 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 64 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB por GPU.
- GPU recomendadas: H100 80 GB, H200 141 GB o A100 80 GB para BF16. El entrenamiento se realizó en 4x H200.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16; requeriría cuantización a 4 bits (no publicada para este checkpoint) para acercarse.
- Opciones de despliegue: al usar `custom_code`, requiere `transformers` con `trust_remote_code=True`; no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El arnés de evaluación implica una llamada VLM por recorte, lo que condiciona el coste por fotograma según el número de detecciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relabel Nemotron 3.5 (este) | 32,3B totales (3B activos según nombre) | no disponible | Revisión CCTV con salida JSON | NVIDIA Open Model License | Hugging Face, 16 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | ~30B | no disponible | Texto, base sin visión | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| engram-ae/Nemotron-3.5-Lightning-Omni-30B-A3B-GGUF | ~30B | no disponible | VLM con torre C-RADIOv4-H, formato GGUF | no disponible | Hugging Face (engram-ae) |

No se dispone de datos de benchmarks comparativos frente a otros VLM de propósito general (Qwen2.5-VL, InternVL, Llama 3.2 Vision) en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para revisión de detecciones CCTV; su rendimiento en tareas generales de visión o texto puede degradarse respecto al base.
- El mAP50 baja de 63,2% a 60,0% y el Vehicle AP50 de 87,2% a 80,0% tras el GRPO, lo que indica un compromiso entre precisión y exhaustividad: mejora la precisión pero pierde algo de localización fina.
- El test es pequeño (116 fotogramas, 6 cámaras) y de un único dominio; no hay validación en otros corpus de vigilancia.
- Riesgo de alucinación inherente a los VLM: puede inventar objetos o justificaciones en recortes ambiguos o de baja resolución.
- Sesgos conocidos: no documentados en la model card; los datasets de entrenamiento (VisDrone, MEVA) condicionan el dominio y la demografía de las escenas.
- Restricciones de licencia: NVIDIA Open Model License sobre el base y la torre de visión; VisDrone es CC BY-NC-SA 3.0 (no comercial), lo que puede afectar a un uso comercial derivado del entrenamiento. Revisar los términos antes de desplegar en producción.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del autor.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe fiable.
- Contexto máximo no documentado; no apto para tareas de contexto muy largo sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harveypitt/relabel-nemotron-3.5-lightning-30b-a3b-grpo
- Writeup público: https://huggingface.co/spaces/harveypitt/relabel-nemotron-writeup
- Demo interactiva: https://relabel.dev
- Datasets de entrenamiento y evaluación: https://huggingface.co/datasets/harveypitt/relabel-cctv-datasets
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Modelo base de texto: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Torre de visión: https://huggingface.co/nvidia/C-RADIOv4-H
- Blog de TNG Technology Consulting sobre dotar de visión a Nemotron 3.5 Lightning: https://huggingface.co/blog/tngtech/making-nvidia-nemotron-35-lightning-see
- Checkpoint similar de engram-ae: https://huggingface.co/engram-ae/Nemotron-3.5-Lightning-Omni-30B-A3B-GGUF
- Dataset MEVA: https://mevadata.org
- Dataset VisDrone: https://github.com/VisDrone/VisDrone-Dataset
