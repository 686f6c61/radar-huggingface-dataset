# Distilledoreo/qwen4-p100-student-init

## Resumen

`qwen4-p100-student-init` es un checkpoint intermedio de tipo "model surgery" derivado de `Qwen/Qwen4-35B-A3B`, publicado por el usuario Distilledoreo. No es un modelo entrenado para inferencia, sino la inicialización quirúrgica del estudiante antes de la fase de destilación de conocimiento. El autor lo archiva explícitamente por motivos de reproducibilidad y como punto de partida para ejecuciones de destilación personalizadas, y remite al checkpoint final (`Distilledoreo/qwen4-p100-final`) para uso real.

La intervención consiste en dos modificaciones estructurales sobre el modelo base: el colapso de las Hyper-Connections de 4 ramas a 1 (promediando 83 normas HC y eliminando 250 matrices `down/up/inject`) y la compresión SVD de las cabezas de atención completa, reduciendo `head_dim` de 256 a 128 en las 10 capas de atención completa mediante una SVD conjunta que preserva RoPE. El resultado es un modelo de 56.318.800.019 parámetros totales (frente a los 35B activos del MoE original) empaquetado en safetensors, con un repositorio de 189,4 GB.

El interés de esta ficha es fundamentalmente técnico: documenta una técnica de reducción de arquitectura MoE con atención híbrida orientada a hardware antiguo (Tesla P100), y sirve como referencia para quien quiera replicar o adaptar ese pipeline de compresión. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (capas de atención completa y presumiblemente lineales), modificada mediante colapso de Hyper-Connections y compresión SVD de cabezas |
| Parametros totales | 56.318.800.019 |
| Parametros activos | no disponible (el base es `Qwen4-35B-A3B`, pero el checkpoint no documenta el recuento activo tras la cirugía) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un MoE con atención híbrida: combina capas de atención completa con otras de atención presumiblemente lineal o eficiente, e incorpora Hyper-Connections de 4 ramas (`hc_count: 4`). Sobre esa estructura, el autor aplica dos cirugías. Primero, colapsa las 4 ramas HC en una sola: promedia 83 normas HC a un vector `[D]`, colapsa 5 tensores PLE de forma `hc*D` y elimina 250 matrices `down/up/inject`. Segundo, comprime las cabezas de atención completa de las 10 capas afectadas mediante una SVD conjunta que preserva la rotación posicional, reduciendo `head_dim` de 256 a 128 y ajustando `partial_rotary_factor` de 0,25 a 0,5 para mantener `rope_dim=64` exacto.

No se documenta en la información disponible ningún proceso de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO. El checkpoint es precisamente el estado *previo* a la destilación: la model card indica que los pesos no han sido destilados todavía y que el modelo utilizable es el checkpoint final. Tampoco se detalla si hubo calibración o ajuste fino tras la cirugía, ni qué criterio se siguió para la SVD conjunta más allá de la preservación de RoPE.

## Capacidades

- No es un modelo para inferencia: el autor indica explícitamente que debe usarse el checkpoint final `qwen4-p100-final` para generar texto o imágenes.
- Al derivar de un modelo `image-text-to-text`, la arquitectura subyacente contempla entrada multimodal de imagen y texto, aunque la cirugía y la falta de destilación impiden asumir que esas capacidades se conserven funcionalmente.
- No hay información sobre tool calling, function calling ni soporte de agentes en este checkpoint.
- No hay información sobre capacidades multilingües ni modos de razonamiento extendido.
- El propósito declarado es servir como inicialización para destilación y como archivo reproducible de la cirugía.

## Casos de uso

- Reproducción de la cirugía: partir de este checkpoint para verificar que el pipeline de colapso HC y SVD reproduce exactamente los tensores descritos en la model card.
- Punto de partida para destilación propia: usar estos pesos como estudiante inicial y aplicar la fase de destilación con el profesor `Qwen4-35B-A3B` u otro, ajustando hiperparámetros según el hardware disponible.
- Investigación en compresión de MoE: analizar el impacto del colapso de 4 ramas Hyper-Connections a 1 sobre la calidad, comparando con el modelo base en tareas controladas.
- Estudio de compresión de cabezas de atención: evaluar la pérdida de calidad al reducir `head_dim` de 256 a 128 con SVD que preserva RoPE en las 10 capas de atención completa.
- Adaptación a hardware legacy: servir de base para experimentos de despliegue en Tesla P100, el hardware que da nombre al proyecto, midiendo viabilidad y latencia antes de invertir en la destilación completa.
- Docencia y divulgación: ilustrar en un curso o artículo cómo se realiza model surgery sobre un transformer MoE real, con tensores y dimensiones concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 112 GB solo para pesos (56,3B parámetros × 2 bytes), más activaciones y caché KV; no cabe en ninguna GPU consumer.
- En cuantización de 8 bits serían unos 56 GB y en 4 bits unos 28 GB, pero el repositorio no distribuye versiones cuantizadas y el autor no las menciona.
- GPU recomendadas para manejo del checkpoint completo: A100 80 GB, H100 80 GB o configuraciones multi-GPU; el tamaño del repo (189,4 GB) sugiere que la carga requiere al menos ese espacio en disco.
- En consumer GPU: no viable en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin cuantización agresiva y, aun así, el checkpoint no está pensado para inferencia.
- Opciones de despliegue: transformers es la librería declarada; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura modificada (HC colapsadas, `head_dim` alterado) probablemente requiera código personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `Distilledoreo/qwen4-p100-student-init` | 56,3B totales | no disponible | Apache 2.0 | Checkpoint intermedio, no apto para inferencia |
| `Qwen/Qwen4-35B-A3B` (base) | 35B activos (MoE) | no disponible | no disponible en la información | Modelo original completo |
| `Distilledoreo/qwen4-p100-final` | no disponible | no disponible | Apache 2.0 (presumible) | Modelo destilado final, recomendado por el autor |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No es un modelo utilizable: el propio autor advierte que es un checkpoint intermedio sin destilar y remite al modelo final para inferencia.
- La cirugía elimina 250 matrices y promedia 83 normas HC; sin la fase de destilación, la calidad esperada es muy inferior a la del modelo base.
- La compresión SVD de cabezas de atención puede degradar la capacidad de modelar dependencias de largo alcance, especialmente en las 10 capas de atención completa afectadas.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe de este checkpoint concreto.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto de investigación sin garantías de calidad, no es recomendable para producción.
- El repositorio ocupa 189,4 GB, lo que impone requisitos de almacenamiento y ancho de banda considerables para descargarlo.
- La arquitectura modificada puede no ser compatible con herramientas estándar de serving; verificar el código de carga antes de integrarlo en pipelines.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Distilledoreo/qwen4-p100-student-init
- Modelo destilado final: https://huggingface.co/Distilledoreo/qwen4-p100-final
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
