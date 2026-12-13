# abhing/lce-v12

## Resumen

lce-v12 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario abhing en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta tanto texto como imagenes como entrada y genera texto. El repositorio contiene unicamente los pesos y la configuracion en formato Transformers, con un total de 9.409.813.744 parametros segun los datos reales de safetensors, lo que lo situa en la categoria de 9B.

El modelo hereda la arquitectura de Qwen3.5, que combina Gated Delta Networks (atencion lineal) con atencion con compuerta tradicional en un esquema hibrido, junto con una red feed-forward densa. Incorpora un modulo MTP (multi-token prediction) y un contexto nativo de 262.144 tokens, extensible hasta 1.010.000. La model card del repositorio es practicamente identica a la del modelo base Qwen3.5-9B, sin que se documenten los datos especificos del ajuste fino realizado por abhing.

Es relevante ahora porque Qwen3.5 representa la generacion mas reciente de la familia Qwen, con fusion temprana vision-lenguaje y cobertura de 201 idiomas y dialectos. Sin embargo, al tratarse de un fine-tuning sin documentacion propia y con cero descargas, debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: Gated DeltaNet (atencion lineal) + Gated Attention, FFN densa, MTP |
| Parametros totales | 9.409.813.744 (9B) |
| Parametros activos | no disponible (no se documenta como MoE en los datos del repositorio) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision completa; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de Qwen3.5: 32 capas organizadas en 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. La dimension oculta es 4096, la dimension intermedia de la FFN es 12288 y el embedding de tokens es 248320 (con padding). El modulo MTP se entrena con multiples pasos.

El modelo base Qwen3.5-9B-Base fue preentrenado y postentrenado por el equipo Qwen, con fusion temprana sobre tokens multimodales, entrenamiento de RL a escala en entornos multi-agente y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se dispone de informacion sobre el dataset, el numero de tokens ni el procedimiento (SFT, RLHF, DPO) empleados especificamente por abhing para producir lce-v12; la model card del repositorio replica la del modelo base sin anadir detalles del ajuste.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto y genera respuestas textuales.
- Comprension visual: hereda el vision encoder de Qwen3.5, con paridad declarada frente a Qwen3-VL en razonamiento, codigo, agentes y comprension visual.
- Razonamiento y conocimiento STEM: segun los benchmarks del modelo base (MMLU-Pro 82,5, MMLU-Redux 91,4 en Qwen3.5-9B).
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, sin datos especificos del fine-tuning.
- Soporte multilingue amplio: hasta 201 idiomas y dialectos segun la model card del base.
- Prediccion multi-token (MTP): puede generar varios tokens por paso, lo que acelera la decodificacion.
- Contexto largo: ventana nativa de 262.144 tokens, extensible a 1.010.000.
- Tool calling y function calling: no documentado explicitamente en la informacion disponible.
- Modo thinking: no documentado en la informacion disponible para este repositorio.
- Soporte de agentes y razonamiento multi-paso: el modelo base declara entrenamiento RL en entornos multi-agente; la transferencia al fine-tuning no esta verificada.

## Casos de uso

- Analisis de documentos con imagenes: extraccion y resumen de informacion de facturas, formularios o capturas, aprovechando la entrada image-text-to-text y el contexto de 262.144 tokens para procesar lotes de documentos en una sola llamada.
- Asistencia tecnica sobre capturas de pantalla: el modelo puede recibir una imagen de una interfaz o un error y generar una explicacion o pasos de resolucion, util en mesas de ayuda.
- Descripcion y etiquetado de imagenes a escala: generacion de alt-text, metadatos y descripciones estructuradas para catalogos o repositorios de imagenes.
- Prototipado de asistentes multimodales: al ser un fine-tuning sobre Qwen3.5-9B con licencia Apache 2.0, sirve para experimentar con adaptaciones propias antes de invertir en modelos mayores.
- Analisis de graficos y tablas en imagen: interpretacion de diagramas o tablas escaneadas y conversion a texto estructurado o CSV.
- Investigacion sobre fine-tuning multimodal: util como punto de partida para estudiar como se comporta un ajuste sobre Qwen3.5-9B-Base en tareas de vision-lenguaje.
- Procesamiento de conversaciones largas con soporte visual: atencion al cliente donde el usuario adjunta imagenes y el historial se extiende durante muchos turnos gracias al contexto extensible.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden al modelo base Qwen3.5-9B segun la model card. No hay resultados publicados especificos de lce-v12.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | 91,4 | no disponible |

No se han publicado resultados de benchmarks especificos del fine-tuning lce-v12 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18,8 GB solo para pesos (9,41B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para contexto corto.
- VRAM en cuantizacion de 8 bits: alrededor de 9,5-10 GB para pesos, mas overhead; viable en GPUs de 16-24 GB.
- VRAM en cuantizacion de 4 bits: alrededor de 5-6 GB para pesos; puede caber en GPUs consumer de 8-12 GB con contexto moderado.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para contexto largo sin cuantizar; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 con BF16 y contexto moderado, o en GPUs de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers segun la model card; llama.cpp y Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles. La arquitectura con Gated DeltaNet y MTP esta disenada para inferencia de alto rendimiento, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lce-v12 (Qwen3.5-9B fine-tune) | 9,41B | 262.144 (ext. 1,01M) | no disponible (base: 82,5) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.5-9B (base) | 9B | 262.144 (ext. 1,01M) | 82,5 | apache-2.0 | Hugging Face, oficial |
| Qwen3.5-4B | 4B | no disponible | 79,1 | apache-2.0 | Hugging Face, oficial |
| Qwen3-30BA3B-Thinking-2507 | 30B (3B activos) | no disponible | 80,9 | no disponible | Hugging Face, oficial |

El fine-tuning no aporta mejoras documentadas frente al base; para uso en produccion, el modelo oficial Qwen3.5-9B ofrece garantias de mantenimiento y documentacion que lce-v12 no tiene.

## Limitaciones y advertencias

- Ausencia total de documentacion del fine-tuning: no se especifican datos de entrenamiento, hiperparametros ni objetivos, lo que impide evaluar que comportamientos se han modificado respecto al base.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo de degradacion o sobreajuste: al ser un ajuste no documentado, puede haber perdido capacidades del base (olvido catastrofico) en tareas no relacionadas con el fine-tuning.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluacion especifica no puede acotarse.
- Sesgos: no documentados para este fine-tuning; el base puede heredar sesgos de sus datos de preentrenamiento.
- Idiomas: aunque el base declara 201 idiomas, no se ha verificado el soporte multilingue tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base enlazada en la model card.
- Tool calling y modo thinking: no confirmados para este repositorio.
- Contexto extensible a 1.010.000 tokens: la extension requiere tecnicas adicionales y no esta garantizada su calidad mas alla del contexto nativo.
- Para produccion: no recomendado sin una evaluacion propia previa frente al modelo base oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abhing/lce-v12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
