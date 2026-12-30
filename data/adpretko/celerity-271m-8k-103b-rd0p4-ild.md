# adpretko/celerity-271m-8k-103b-rd0p4-ild

## Resumen

Celerity 271M 8K es un modelo de lenguaje de 271 millones de parámetros desarrollado por el usuario adpretko y publicado en Hugging Face bajo el identificador `adpretko/celerity-271m-8k-103b-rd0p4-ild`. Se trata de un checkpoint experimental de la familia Celerity, entrenado sobre un dataset de 103B de tokens corregido, con una longitud máxima de secuencia de 8K (8.192 tokens según la nomenclatura `msl8k`). El identificador del experimento, `cp_271_msl8k_103b/rd_0.4_ild_cbcore2.6.0`, indica un tamaño de 271M, secuencia máxima de 8K, 103B de tokens de entrenamiento y una configuración de regularización con dropout máximo de 0,4 (`rd_0.4_ild`).

El modelo se distribuye en formato PyTorch con `custom_code`, lo que implica que requiere cargar módulos de código personalizados del repositorio mediante `trust_remote_code=True`. Los pesos están convertidos a bfloat16 para inferencia y el repositorio ocupa aproximadamente 0,5 GB. El checkpoint final publicado es `checkpoint_13773.mdl`, convertido con la revisión `0e3d5d375695293479df9d2a3717f05f71a345b4`.

Su relevancia radica en ser un modelo pequeño y experimental de contexto extendido (8K) entrenado sobre un volumen de tokens desproporcionadamente grande para su tamaño (103B), lo que lo convierte en un caso de estudio de sobreentrenamiento en modelos compactos. Al no haber sido publicado en el momento de redactar esta ficha (0 descargas, 0 likes), debe considerarse un artefacto de investigación sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder-only (familia Celerity, `custom_code`) |
| Parametros totales | 271M (según nomenclatura del identificador `cp_271`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K (secuencia máxima de entrenamiento `msl8k`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch con `custom_code`, bfloat16 |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura más allá de la etiqueta `celerity`, el sufijo `cbcore2.6.0` (probablemente la versión del núcleo de implementación) y el prefijo `cp_271`. No se especifican número de capas, dimensión de embedding, cabezas de atención ni tipo de atención (MHA, GQA, MQA ni si emplea atención lineal o algún mecanismo híbrido). Tampoco se detalla la composición del dataset ni si se aplicó RLHF, DPO u otro ajuste posterior al preentrenamiento.

Los datos de entrenamiento que sí aparecen son: 103B tokens (`103b` en el identificador), secuencia máxima de 8K (`msl8k`) y una configuración de regularización `rd_0.4_ild` donde, según la propia model card, "ILD values denote maximum dropout probabilities", es decir, valores de dropout máximo de 0,4. El entrenamiento alcanzó al menos el paso 13.773 (`checkpoint_13773.mdl`). Se recomienda consultar `training_provenance.json` en el repositorio para detalles adicionales de procedencia, aunque su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva en el estilo de un transformer decoder-only, según los tags del repositorio (`pytorch`, `celerity`).
- Procesamiento de secuencias de hasta 8K tokens, lo que permite tareas de contexto medio-largo (documentos, conversaciones multi-turno extensas).
- Capacidad multilingüe: no disponible; la model card no documenta idiomas de entrenamiento.
- Razonamiento, matemáticas, código, visión, tool calling, function calling, agentes o modo de razonamiento extendido: no disponible; no hay evidencia publicada en la información proporcionada.
- No se documentan capacidades especiales (visión, audio, etiquetas think ni decodificación especulativa).

## Casos de uso

- Clasificación y etiquetado de texto por lotes: con 271M de parámetros y una ventana de 8K tokens, el modelo puede procesar documentos largos completos en una sola pasada en hardware modesto, lo que resulta útil para pipelines de moderación o etiquetado automático.
- Resumen de documentos técnicos de entrada media: la ventana de 8K permite resumir artículos, informes o hilos de correo sin fragmentar; conviene validar la calidad antes de producción dado que no hay benchmarks publicados.
- Generación asistida de texto creativo o de relleno: su tamaño compacto lo hace adecuado para prototipos locales de generación de texto donde no se necesite un modelo frontera y se quiera experimentar con arquitecturas personalizadas.
- Investigación en sobreentrenamiento de modelos pequeños: con 103B de tokens entrenados por 271M de parámetros, es un candidato idóneo para estudiar el efecto de ratios de tokens elevados en el rendimiento y el olvido catastrófico.
- Experimentación con la librería Celerity (`cbcore2.6.0`): sirve como referencia práctica para probar el cargador `trust_remote_code=True`, la conversión a bfloat16 y el flujo de despliegue de la familia.
- Pruebas de estrés de contexto largo en entornos académicos: permite evaluar el comportamiento a 8K tokens en hardware consumer (p. ej. GPUs con 8-16 GB de VRAM) a coste reducido.
- Base para ajuste fino (fine-tuning) en dominio específico: 271M de parámetros se puede adaptar con LoRA o full fine-tuning en una sola GPU, lo que lo hace viable como punto de partida para datos propietarios, siempre que la licencia lo permita (ver limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, unos 271M de parámetros equivalen aproximadamente a 0,54 GB de pesos más overhead de activaciones y caché KV; con 8K de contexto se pueden añadir varios cientos de MB dependiendo de las dimensiones de atención (no especificadas). En la práctica, cabe holgadamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente y sobra; también cabe en GPUs de datacenter (A100, H100) aunque estarán infrautilizadas.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 4 GB o más en bfloat16; con cuantización adicional cabría incluso en entornos muy limitados, aunque no se documentan cuantizaciones GGUF oficiales.
- Opciones de despliegue: carga en PyTorch con `trust_remote_code=True` y `model.eval()` según la model card; no hay soporte confirmado para vLLM, llama.cpp, Ollama ni TGI porque requiere `custom_code` y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado comparativas publicadas en la información proporcionada para este checkpoint concreto; la familia Celerity no está documentada fuera del repositorio. Como referencia cualitativa de tamaño y contexto, se listan modelos de talla similar, pero sin datos de rendimiento del modelo evaluado:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 271M 8K (`adpretko`) | 271M | 8K | no disponible | Hugging Face (checkpoint experimental, 0 descargas) |
| Modelos de ~250-300M tipo GPT-2/Pythia/GPT-neo | ~124M-410M | 1K-2K | MIT/Apache-2.0 | Ampliamente disponibles |
| Modelos ~300M tipo SmolLM/Qwen2.5-0.5B | 360M-500M | 8K-32K | Apache-2.0 | Ampliamente disponibles |

La comparativa numérica de rendimiento no disponible; se recomienda evaluar empíricamente antes de elegir este checkpoint frente a alternativas consolidadas.

## Limitaciones y advertencias

- Riesgo de alucinación: no hay evaluaciones publicadas; en modelos de este tamaño con contexto extendido el riesgo de alucinación es alto en tareas factuales.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de idioma y contexto: no se especifica el reparto de idiomas; la ventana efectiva de 8K es la máxima de entrenamiento, sin garantías de uso óptimo más allá de `msl8k`.
- Licencia no disponible: al no especificarse licencia, la legalidad de uso comercial, redistribución o derivados no está garantizada; debe contactarse con el autor antes de un uso productivo.
- Requiere `trust_remote_code=True`: esto implica ejecutar código Python del repositorio del autor al cargar el modelo, con los riesgos de seguridad asociados; conviene auditar el código antes de usarlo.
- Repositorio experimental: 0 descargas y 0 likes, creado y actualizado en la misma fecha (30/12/2026), sin validación comunitaria ni papers asociados.
- Documentación mínima: la model card no especifica arquitectura, datos exactos, número de pasos ni procedimiento de evaluación; los usos en producción exigen validación externa.
- Sin soporte documentado de cuantización ni integración con frameworks estándar (vLLM, llama.cpp, TGI, Ollama), lo que dificulta el despliegue escalado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-rd0p4-ild
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
