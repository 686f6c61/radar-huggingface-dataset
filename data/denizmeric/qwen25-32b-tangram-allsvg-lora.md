# denizmeric/qwen25-32b-tangram-allsvg-lora

## Resumen

denizmeric/qwen25-32b-tangram-allsvg-lora es un adaptador LoRA (PEFT) publicado por el usuario denizmeric sobre el modelo base Qwen/Qwen2.5-32B. El nombre del repositorio sugiere un ajuste fino orientado a la generacion de SVG (graficos vectoriales) y posiblemente a la tarea Tangram, aunque la model card no documenta ni el objetivo, ni los datos de entrenamiento, ni la metodologia empleada. El repositorio contiene unicamente los pesos del adaptador (2,2 GB en safetensors), no el modelo completo, por lo que requiere descargar el modelo base de 32 mil millones de parametros para su uso.

El modelo hereda las capacidades del Qwen2.5-32B original: arquitectura transformer decoder-only, contexto largo, soporte multilingue (incluido el castellano) y buen rendimiento en codigo y matematicas. Sin embargo, el ajuste LoRA puede haber alterado el comportamiento del modelo base en direcciones no documentadas, y no existe informacion publica sobre la calidad o el alcance de dicho ajuste. El repositorio no registra descargas ni interacciones, lo que indica que es un experimento personal sin validacion externa.

La relevancia de esta ficha es principalmente como advertencia: se trata de un adaptador sin documentacion tecnica, sin licencia declarada y sin benchmarks, lo que lo hace inadecuado para uso en produccion sin una evaluacion exhaustiva previa. A continuacion se detallan las especificaciones conocidas y las lagunas de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-32B) con adaptador LoRA (PEFT) |
| Parametros totales | 32 mil millones (modelo base); el adaptador LoRA no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131 072 tokens (heredada del Qwen2.5-32B base; no confirmada para el adaptador) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base soporta GPTQ, AWQ, GGUF, bitsandbytes |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta 29 idiomas, incluido el castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors/GGUF |
| Tamano del repositorio | 2,2 GB |
| Libreria | peft 0.15.2 |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B, un transformer decoder-only con atencion por ventanas deslizantes combinada con atencion completa, normalizacion RMSNorm y activacion SwiGLU. El modelo base fue entrenado con 18 billones de tokens y posteriormente alineado mediante RLHF y DPO. El adaptador LoRA congela los pesos originales e inserta matrices de baja dimension en las capas de atencion y feed-forward, lo que reduce el coste de entrenamiento y el tamano del artefacto (2,2 GB).

No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, la configuracion de hiperparametros (rank, alpha, dropout), la duracion del entrenamiento ni si se emplearon tecnicas de RLHF o DPO adicionales. El nombre "tangram-allsvg" sugiere un corpus de figuras Tangram y SVG, pero no hay confirmacion documental. Tampoco se especifica si el adaptador modifica solo las capas de atencion o tambien las proyecciones MLP, ni si se aplico a todas las capas o solo a un subconjunto.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen2.5-32B base, incluyendo razonamiento multi-paso y comprension lectora.
- Generacion de codigo: el modelo base destaca en Python, JavaScript, TypeScript y otros lenguajes; el adaptador podria estar especializado en generacion de SVG.
- Matematicas: el modelo base obtiene buenos resultados en GSM8K y MATH; el adaptador no documenta cambios en esta area.
- Tool calling / function calling: el Qwen2.5-32B base soporta function calling estructurado; no se confirma que el adaptador lo preserve.
- Capacidades de agente: el modelo base soporta razonamiento multi-paso y uso de herramientas; no hay evidencia de que el adaptador mantenga estas capacidades.
- Multilingue: el modelo base soporta 29 idiomas, incluido el castellano; el adaptador no documenta cambios en cobertura linguistica.
- Generacion de SVG: posible capacidad objetivo del adaptador segun el nombre del repositorio, pero no verificada ni documentada.
- Modo thinking: no disponible (Qwen2.5 no incluye etiquetas think nativas; QwQ y Qwen3 si las incorporan).

## Casos de uso

- Generacion de graficos vectoriales SVG: el adaptador podria emplearse para convertir descripciones textuales en codigo SVG, aunque no hay evidencia publica de su calidad ni de su fidelidad al modelo base en esta tarea. Requiere validacion manual antes de cualquier uso.
- Prototipado de figuras Tangram: si el adaptador fue entrenado con un corpus Tangram, podria generar composiciones geometricas a partir de instrucciones; sin documentacion, es una hipotesis no confirmada.
- Experimentacion academica con LoRA: util como caso de estudio para investigar como un adaptador de bajo rango afecta a las capacidades de un modelo de 32B en tareas de generacion estructurada.
- Evaluacion de olvido catastrofico: permite comparar el rendimiento del modelo base frente al adaptador en benchmarks estandar (MMLU, HumanEval) para medir la degradacion o mejora introducida por el ajuste.
- Generacion de codigo asistida en entornos controlados: si el adaptador preserva las capacidades del base, podria integrarse en pipelines de generacion de codigo, pero la falta de licencia y benchmarks lo desaconseja para produccion.
- Investigacion sobre sesgos en modelos ajustados: permite estudiar como un ajuste LoRA con datos no documentados puede introducir o amplificar sesgos en la generacion de contenido visual o textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion, y el repositorio no registra descargas ni validacion externa. No se dispone de datos sobre MMLU, HumanEval, GSM8K ni metricas especificas de generacion SVG.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 64 GB (32B parametros x 2 bytes). El adaptador anade un overhead minimo (2,2 GB en disco, menos en VRAM tras la fusion).
- Cuantizacion en 8 bits: aproximadamente 32-36 GB de VRAM; requiere GPU como A100 40GB, A6000 48GB o H100 80GB.
- Cuantizacion en 4 bits (GPTQ/AWQ/GGUF): aproximadamente 18-22 GB de VRAM; cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen ajustado.
- GPU recomendadas: A100 80GB, H100 80GB para FP16; A100 40GB o A6000 48GB para 8 bits; RTX 4090/3090 para 4 bits.
- Despliegue: vLLM, TGI o SGLang para FP16/8 bits; llama.cpp u Ollama para GGUF cuantizado (requiere fusionar el adaptador con el modelo base previamente).
- Latencia y throughput: no disponible. Depende en gran medida de la GPU, la cuantizacion y el backend; no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| denizmeric/qwen25-32b-tangram-allsvg-lora | 32B (base) + LoRA | 131 072 (base) | no disponible | Hugging Face (0 descargas) | Adaptador sin documentacion ni benchmarks |
| Qwen/Qwen2.5-32B | 32B | 131 072 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen/Qwen2.5-Coder-32B | 32B | 131 072 | Apache 2.0 | Hugging Face | Especializado en codigo, con evaluacion publica |
| meta-llama/Llama-3.1-70B | 70B | 131 072 | Llama 3.1 Community License | Hugging Face | Mayor tamano, requiere mas VRAM; no comparable en coste |

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla sin rellenar; no se especifican datos de entrenamiento, hiperparametros, objetivo ni evaluacion.
- Licencia no declarada: no se puede determinar si el uso comercial esta permitido; el modelo base Qwen2.5-32B es Apache 2.0, pero el adaptador no hereda automaticamente esa licencia sin declaracion explicita.
- Riesgo de alucinacion: al no haber benchmarks, se desconoce si el ajuste LoRA degrada la fidelidad factual del modelo base.
- Posible olvido catastrofico: el ajuste en tareas especificas (SVG/Tangram) puede reducir el rendimiento en otras areas (razonamiento, codigo general, matematicas) sin que exista evaluacion que lo cuantifique.
- Sesgos desconocidos: los datos de entrenamiento no estan documentados, por lo que no se pueden evaluar sesgos introducidos por el adaptador.
- Sin validacion externa: 0 descargas y 0 likes indican que el adaptador no ha sido probado por la comunidad; no hay evidencia de calidad.
- Requisitos de hardware elevados: el modelo base de 32B exige al menos 18-22 GB de VRAM en 4 bits, lo que limita su uso a GPU de gama alta.
- Fecha de creacion futura (2026-12-13): el repositorio podria ser un artefacto de prueba o un error de metadatos; conviene verificar su integridad antes de usarlo.
- No apto para produccion sin evaluacion previa: la combinacion de licencia ausente, documentacion vacia y falta de benchmarks lo desaconseja para cualquier despliegue real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/denizmeric/qwen25-32b-tangram-allsvg-lora
- Modelo base Qwen2.5-32B: https://huggingface.co/Qwen/Qwen2.5-32B
- Paper de referencia sobre PEFT/LoRA citado en los tags: https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Calculadora de impacto medioambiental (citada en la model card): https://mlco2.github.io/impact
