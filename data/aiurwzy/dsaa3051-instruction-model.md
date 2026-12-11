# Aiurwzy/DSAA3051-instruction-model

## Resumen

DSAA3051-instruction-model es un adaptador LoRA (PEFT) publicado por el usuario Aiurwzy sobre el modelo base meta-llama/Llama-2-7b-chat-hf. No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango (rank 8) aplicado sobre las proyecciones q y v del transformer de Llama 2 7B Chat. El adaptador se ha entrenado con QLoRA en cuantizacion NF4 sobre un conjunto de solo 81 pares instruccion-respuesta curados por el propio autor, durante 3 epocas y 60 pasos de optimizador, con semilla 3051.

El objetivo declarado es educativo: reproducir el procedimiento de instruction backtranslation descrito en el paper arXiv:2308.06259 dentro del contexto de la asignatura DSAA3051. El autor lo presenta explicitamente como un experimento pequeno y advierte de que las respuestas generadas pueden contener errores o repeticiones. No hay pipeline declarado, no consta informacion de idiomas y el repositorio ocupa 0.0 GB (solo pesos del adaptador).

Por su naturaleza, este modelo no esta pensado para produccion ni para uso general: es una pieza de investigacion docente que demuestra como aplicar PEFT y QLoRA sobre un LLM de 7B con un dataset minimo. Su relevancia practica es limitada, pero resulta util como referencia metodologica para quienes quieran replicar un pipeline de ajuste fino eficiente en recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA sobre proyecciones q y v |
| Parametros totales | 7B (modelo base); el adaptador LoRA anade un numero reducido de parametros (rank 8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B Chat, 4096 tokens segun el modelo base) |
| Tipos de cuantizacion | Entrenamiento en NF4 QLoRA; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2 7B Chat, un transformer decoder-only con atencion causal y 32 capas, entrenado originalmente por Meta. La intervencion consiste en un LoRA de rango 8 sobre las proyecciones de query y value de la atencion. El entrenamiento se realizo con QLoRA en cuantizacion NF4, lo que permite ajustar el modelo con un consumo de memoria reducido, aunque el autor no detalla el hardware utilizado.

Los datos de entrenamiento son 81 pares instruccion-respuesta obtenidos mediante un proceso de curacion propio (instruction backtranslation, segun arXiv:2308.06259) y publicados en el dataset Aiurwzy/DSAA3051-curated-dataset. Se realizaron 3 epocas con 60 pasos de optimizador y semilla 3051. No consta el uso de RLHF ni DPO, ni se especifica el numero de tokens de entrenamiento. La revision del checkpoint base es f5db02db724555f92da89c216ac04704f23d4590 y debe cargarse con Transformers y PEFT usando la plantilla de chat de Llama 2.

## Capacidades

- Generacion de texto e instrucciones basicas: el adaptador hereda las capacidades del modelo base, aunque el ajuste con 81 ejemplos apenas modifica el comportamiento.
- Seguimiento de instrucciones: el entrenamiento busca reforzar la respuesta a instrucciones, pero con un volumen de datos tan bajo el efecto es limitado y no garantizado.
- Conversacion multi-turno: disponible a traves de la plantilla de chat de Llama 2 Chat, aunque no se ha evaluado su calidad tras el ajuste.
- Tool calling / function calling: no disponible de forma nativa; Llama 2 7B Chat no lo soporta de serie.
- Razonamiento multi-paso y agentes: no disponible como capacidad especifica.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Replicacion academica de instruction backtranslation: el adaptador sirve como ejemplo practico para estudiantes que quieran reproducir el pipeline de curacion de datos y ajuste LoRA descrito en el paper de referencia.
- Demostracion de QLoRA en recursos limitados: permite mostrar como ajustar un modelo de 7B con cuantizacion NF4 y un adaptador de rango 8 en una sola GPU consumer, usando el dataset de 81 pares como caso de estudio.
- Base para experimentos de ablacion: investigadores pueden comparar el comportamiento del modelo base frente al ajustado para medir el efecto de un dataset minimo en el seguimiento de instrucciones.
- Prototipado de pipelines PEFT: util para validar la carga de adaptadores con Transformers y PEFT, la aplicacion de la plantilla de chat de Llama 2 y la integracion en scripts de evaluacion.
- Docencia en ajuste fino de LLM: como material de laboratorio para ilustrar el ciclo completo (curacion, entrenamiento, publicacion de adaptador y evaluacion cualitativa).
- Pruebas de robustez ante sobreajuste: con 60 pasos sobre 81 ejemplos, el modelo es un caso claro para estudiar repeticiones y sobreajuste en adaptadores de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 2 7B en FP16 requiere aproximadamente 14 GB; en cuantizacion 4-bit (NF4 o GGUF Q4) puede bajar a unos 4-6 GB, mas el pequeno overhead del adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para FP16 ajustado o 8-bit.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superiores usando cuantizacion 4-bit; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama fusionando el adaptador en el modelo base, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aiurwzy/DSAA3051-instruction-model | 7B (base) + LoRA rank 8 | no disponible (base 4096) | llama2 | Hugging Face, 0 descargas | Adaptador educativo sobre Llama 2 7B Chat |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin ajuste adicional |
| Mistral-7B-Instruct-v0.2 | 7B | 32768 | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7B | 32768 | MIT | Hugging Face | Ajuste DPO sobre Mistral, orientado a instrucciones |

## Limitaciones y advertencias

- Entrenado con solo 81 ejemplos y 60 pasos: riesgo alto de sobreajuste, repeticiones y respuestas incoherentes, tal como advierte el propio autor.
- Riesgo de alucinacion elevado, heredado del modelo base y no mitigado por el ajuste.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Licencia llama2: el uso comercial esta sujeto a la LLAMA 2 Community License de Meta, con restricciones de escala y atribucion.
- No es un modelo autonomo: requiere cargar el modelo base meta-llama/Llama-2-7b-chat-hf y el adaptador con PEFT; no funciona como checkpoint completo.
- Sin pipeline declarado ni evaluacion cuantitativa: no apto para produccion sin una evaluacion previa exhaustiva.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El autor lo define como experimento educativo; no debe usarse como sustituto de un modelo de instrucciones robusto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aiurwzy/DSAA3051-instruction-model
- Dataset de curacion: https://huggingface.co/datasets/Aiurwzy/DSAA3051-curated-dataset
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Paper de instruction backtranslation: https://arxiv.org/abs/2308.06259
