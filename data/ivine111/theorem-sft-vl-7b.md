# Ivine111/Theorem-SFT-VL-7B

## Resumen

Theorem-SFT-VL-7B es un modelo multimodal de tipo image-text-to-text derivado por ajuste fino supervisado (SFT) a partir de Qwen2.5-VL-7B-Instruct, el modelo vision-language de Alibaba Qwen. Lo publica el usuario Ivine111 en Hugging Face bajo licencia Apache 2.0 y está asociado a un repositorio de GitHub llamado Theorem-SFT, aunque el paper y la documentación sobre el dataset de ajuste no están disponibles en el momento de redactar esta ficha.

El modelo conserva la arquitectura transformer multimodal de Qwen2.5-VL, con 8.292.166.656 parámetros totales según los pesos en safetensors (el nombre comercial "7B" hace referencia a la escala del modelo base). Al estar construido sobre Qwen2.5-VL-7B-Instruct, hereda su ventana de contexto nativa de 128.000 tokens, su soporte para imágenes, vídeo y documentos, y su capacidad de razonamiento multi-step, aunque el ajuste fino específico puede haber alterado el comportamiento en algunas tareas.

Su relevancia es limitada pero concreta: se trata de un modelo pequeño (8,3 mil millones de parámetros) que cabe en GPUs de consumo con cuantización, y que ha sido especializado mediante SFT sobre un dataset no documentado. Es útil para quien quiera evaluar el efecto de un ajuste fino sobre Qwen2.5-VL-7B, pero no debe considerarse un modelo de producción sin validación previa, dado el escaso material publicado (43 descargas, 0 likes, sin paper).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), basada en Qwen2.5-VL |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Qwen2.5-VL-7B-Instruct; no confirmada explícitamente en la model card) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantización estándar de transformers (bf16, fp16, int8, int4 vía bitsandbytes/GGUF no publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,6 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-VL-7B-Instruct: un transformer decoder-only con un codificador visual (ViT) acoplado mediante un proyector, entrenado para procesar imágenes, vídeo y texto en una única secuencia de tokens. El modelo base emplea atención con RoPE y soporta ventanas de contexto de hasta 128.000 tokens, además de un modo de razonamiento visual con coordenadas absolutas para grounding. Theorem-SFT-VL-7B mantiene esta arquitectura sin cambios estructurales; el autor solo indica que se trata de un ajuste fino supervisado (SFT) sobre el modelo base.

No hay información pública sobre el dataset de SFT: no se especifica el número de tokens, la composición (imágenes, pares pregunta-respuesta, tareas de razonamiento matemático o visual), ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. El nombre "Theorem" sugiere un posible enfoque en razonamiento matemático o demostraciones formales, pero esto es una inferencia a partir del nombre y no está confirmado en la model card. Tampoco se documentan hiperparámetros de entrenamiento, número de épocas ni estrategia de congelación de capas.

## Capacidades

- Generación de texto e image-text-to-text: el pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada y produce texto.
- Razonamiento visual: hereda de Qwen2.5-VL la capacidad de describir, analizar y razonar sobre imágenes, incluyendo detección de objetos y grounding con coordenadas.
- Procesamiento de documentos: al estar basado en Qwen2.5-VL, puede leer documentos escaneados, tablas y gráficos.
- Soporte de vídeo: el modelo base Qwen2.5-VL admite entrada de vídeo; se desconoce si el ajuste fino preserva esta capacidad sin degradación.
- Tool calling / function calling: el modelo base Qwen2.5-VL-7B-Instruct lo soporta; no se confirma en la model card si el ajuste fino lo mantiene.
- Razonamiento multi-step y agentes: capacidad heredada del modelo base, no verificada tras el SFT.
- Capacidades multilingües: no documentadas; el modelo base Qwen2.5-VL soporta múltiples idiomas, pero no hay confirmación para este ajuste.
- Modo thinking: no documentado en la model card.

## Casos de uso

- Evaluación de ajustes finos sobre Qwen2.5-VL: investigadores que quieran comparar el efecto de un SFT sobre el modelo base pueden usar este checkpoint como referencia, cargándolo con transformers y comparando respuestas frente a Qwen2.5-VL-7B-Instruct en el mismo conjunto de prompts.
- Prototipado de asistentes visuales en local: al tener 8,3 mil millones de parámetros, puede ejecutarse en una RTX 4090 con cuantización int4 o en bf16 en una A100 40 GB, lo que permite montar demos de descripción de imágenes o respuesta a preguntas visuales sin depender de APIs.
- Extracción de información de documentos: con la ventana de contexto de 128.000 tokens heredada, puede procesar documentos largos con múltiples páginas e imágenes y responder preguntas sobre su contenido, siempre que se valide la calidad tras el SFT.
- Análisis de capturas de pantalla o interfaces: útil para tareas de comprensión de UI, ya que Qwen2.5-VL tiene capacidades de grounding y detección de elementos; el ajuste podría haber reforzado o degradado esta habilidad, por lo que conviene evaluarlo.
- Investigación en razonamiento matemático multimodal: si el nombre "Theorem" refleja el dataset de entrenamiento, el modelo podría ser útil para experimentos con problemas matemáticos que incluyan figuras o diagramas, aunque no hay evidencia publicada que lo confirme.
- Generación de descripciones accesibles: para pipelines de alt-text automático en catálogos de imágenes, con la advertencia de que la calidad debe medirse empíricamente antes de desplegarlo.
- Base para nuevos ajustes: al ser Apache 2.0 y estar en safetensors, puede servir como punto de partida para fine-tuning adicional en dominios específicos (médico, industrial, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,6 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 24 GB o más para contexto corto y 40 GB o más para contexto largo.
- VRAM estimada en int8: alrededor de 8-9 GB para pesos, con overhead adicional; cabe en GPUs de 16 GB.
- VRAM estimada en int4: alrededor de 4-5 GB para pesos; cabe en GPUs de 8-12 GB, aunque la calidad puede degradarse.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado o int8; RTX 3090, RTX 4080 y RTX 4070 Ti para cuantización int4/int8.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 y contexto moderado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (con `Qwen2_5_VLForConditionalGeneration` y `AutoProcessor`), vLLM (soporte de Qwen2.5-VL), TGI (si la versión soporta la arquitectura), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto. Como referencia cualitativa, un modelo de 8B en bf16 sobre una RTX 4090 suele generar del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Theorem-SFT-VL-7B | 8,29 B | 128k (heredado, no confirmado) | Apache 2.0 | Hugging Face, 43 descargas | SFT sin paper ni dataset documentado |
| Qwen2.5-VL-7B-Instruct | ~8,3 B | 128k | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base; benchmarks publicados por Qwen |
| Qwen2-VL-7B-Instruct | ~8,3 B | 32k (extensible) | Apache 2.0 | Hugging Face | Generación anterior, menos capacidades de vídeo |
| InternVL2-8B | ~8 B | 8k-32k según configuración | MIT (varía) | Hugging Face | Alternativa multimodal de tamaño similar |
| LLaVA-OneVision-7B | ~7 B | 32k | Apache 2.0 | Hugging Face | Enfoque en imágenes y vídeo |

La comparación directa de rendimiento no es posible porque Theorem-SFT-VL-7B no publica benchmarks. Frente a su modelo base, la única diferencia documentada es el ajuste fino supervisado, cuyo efecto cuantitativo se desconoce.

## Limitaciones y advertencias

- Ausencia de documentación: no hay paper, no se describe el dataset de SFT, no se publican métricas ni se indica qué se ha modificado respecto al modelo base. Esto impide evaluar su calidad de forma rigurosa.
- Riesgo de degradación por SFT: el ajuste fino supervisado sobre un dataset no documentado puede haber reducido capacidades del modelo base (tool calling, multilingüismo, grounding) o introducido sesgos específicos del dataset.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede inventar contenido sobre imágenes o documentos; sin benchmarks no se puede acotar este riesgo.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5-VL, que no están cuantificados en esta ficha.
- Idiomas: no se especifican los idiomas soportados tras el ajuste; el modelo base es multilingüe, pero el SFT podría haberlo especializado en uno o pocos idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo se distribuye "tal cual"; conviene revisar también la licencia del modelo base Qwen2.5-VL (Apache 2.0) y de los datos de entrenamiento, que no se detallan.
- Contexto: la ventana de 128.000 tokens es una herencia del modelo base; no se confirma que el ajuste fino la preserve ni que el modelo la utilice bien.
- Madurez: 43 descargas y 0 likes indican un modelo muy reciente y sin validación comunitaria; no es recomendable para producción sin una evaluación propia.
- Fecha de creación: el repositorio figura creado el 2026-12-02, lo que sugiere que es un modelo muy nuevo o que la fecha es incorrecta; en cualquier caso, no hay historial de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Ivine111/Theorem-SFT-VL-7B
- Repositorio GitHub: https://github.com/Ivine11/Theorem-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: no disponible (indicado como "To be added" en la model card)
