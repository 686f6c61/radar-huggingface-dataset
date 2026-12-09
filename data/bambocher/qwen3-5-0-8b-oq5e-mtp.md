# bambocher/Qwen3.5-0.8B-oQ5e-mtp

## Resumen

Qwen3.5-0.8B-oQ5e-mtp es una cuantizacion mixta de precision del modelo base Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado: toma los pesos del modelo original de Qwen (familia Qwen3.5) y los comprime mediante la herramienta oQ de oMLX v0.7.3, que aplica cuantizacion por grupos con precisiones distintas segun la sensibilidad de cada tensor. El resultado ocupa 0,703 GiB en disco para 873 millones de parametros logicos, con un promedio efectivo de 6,909 bits por peso.

El checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (752 millones de parametros), una torre de vision (101 millones) y una cabeza MTP (multi-token prediction, 20 millones). Esto indica que el modelo base es multimodal y que incorpora decodificacion especulativa nativa mediante prediccion de multiples tokens. La cuantizacion es agresiva en la mayor parte de los pesos (5 bits en el 77 % de los parametros) pero preserva en BF16 el 11,8 % de los tensores, presumiblemente los mas sensibles a la perdida de precision.

El interes practico del modelo reside en su huella: menos de 1 GB en disco y un formato MLX optimizado para Apple Silicon. Permite ejecutar un modelo multimodal de ~0,9B parametros en Macs con memoria unificada modesta, algo relevante para prototipado local, pruebas de pipelines de agentes y evaluacion de tecnicas de cuantizacion mixta. La contrapartida es que se trata de un artefacto de comunidad, con solo 20 descargas, sin model card detallada del modelo base y sin datos publicados de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cabeza MTP; pesos cuantizados con oQ (oMLX v0.7.3) |
| Parametros totales | 873.438.784 (0,873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit grupo 64 (77,19 %), affine 6-bit grupo 64 (8,05 %), affine 8-bit grupo 64 (2,95 %), BF16 (11,82 %); promedio efectivo 6,909 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX); libreria mlx |

Desglose de almacenamiento declarado por el autor:

| Componente | Parametros logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 0,752B | 0,536 GB / 0,499 GiB |
| Vision | 0,101B | 0,201 GB / 0,187 GiB |
| Cabeza MTP | 0,020B | 0,017 GB / 0,016 GiB |
| Total | 0,873B | 0,754 GB / 0,703 GiB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento; solo documenta la cuantizacion. Por la composicion de parametros se deduce que Qwen3.5-0.8B es un transformer multimodal con torre de vision y una cabeza MTP (multi-token prediction) de 20 millones de parametros. La cabeza MTP es una innovacion relevante: entrena al modelo para predecir varios tokens futuros en paralelo, lo que habilita decodificacion especulativa sin un modelo borrador externo y, en teoria, reduce la latencia de generacion.

La cuantizacion aplicada es de tipo mixed-precision por grupos de 64 pesos. El autor distribuye la precision en funcion del rol del tensor: el 77 % de los pesos (0,674B) queda en affine 5-bit, un 8 % en 6-bit, un 3 % en 8-bit y un 11,8 % (0,103B) se mantiene en BF16. Esta estratificacion sugiere que los tensores mantenidos en BF16 son los mas sensibles (posiblemente embeddings, capas de normalizacion o proyecciones de la torre de vision). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-0.8B, sin datos especificos publicados.
- Vision: el checkpoint incluye una torre de vision de 101 millones de parametros, por lo que se espera soporte de entrada de imagenes, aunque no se documenta el formato ni la resolucion.
- Prediccion multi-token (MTP): cabeza dedicada que permite decodificacion especulativa nativa para acelerar la inferencia.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Prototipado local en Apple Silicon: el checkpoint ocupa 0,703 GiB y usa MLX, por lo que se puede cargar en un Mac con 8-16 GB de memoria unificada para experimentar con un modelo multimodal sin depender de la nube.
- Evaluacion de cuantizacion mixta: util para investigadores que quieran medir la perdida de calidad de oQ frente al modelo base en tareas de texto y vision, comparando el promedio de 6,909 bits/peso con alternativas de 4 y 8 bits.
- Pruebas de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput de la prediccion multi-token en MLX frente a decodificacion autoregresiva clasica.
- Pipelines de agentes en local: un modelo de menos de 1 GB puede actuar como planificador o clasificador ligero dentro de un sistema multiagente, donde el modelo grande reside en servidor y este se encarga de tareas de enrutado.
- Educacion y demos: el tamano reducido facilita ejecutar ejemplos de IA multimodal en portatiles durante talleres o clases, sin infraestructura GPU.
- Filtrado y clasificacion de imagenes con texto: la torre de vision permite tareas de captioning o verificacion imagen-texto en entornos con recursos limitados, siempre que se valide la calidad tras la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el almacenamiento; no incluye MMLU, HumanEval, GSM8K ni metricas de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: 0,703 GiB de pesos en disco; en ejecucion, sumar overhead de activaciones y cache KV, estimado en 1-2 GB adicionales para contextos cortos.
- GPU recomendadas: no aplica de forma nativa; el formato es MLX, orientado a Apple Silicon (series M1, M2, M3, M4).
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; en GPUs NVIDIA/AMD no es directamente compatible sin conversion a otro formato.
- Opciones de despliegue: libreria MLX (mlx-lm / mlx-vlm segun soporte de vision); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la presencia de MTP sugiere mejoras de latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ5e-mtp (este) | 0,873B | no disponible | MLX safetensors (mixto 5-8 bit + BF16) | no disponible | Cuantizacion de comunidad, 20 descargas |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | safetensors | no disponible | Modelo original de Qwen; referencia de calidad |
| Alternativas de ~1B en MLX | no disponible | no disponible | MLX | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas; los datos del modelo base Qwen3.5-0.8B no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de comunidad: publicado por un usuario individual (bambocher), no por Qwen; no hay garantia de mantenimiento ni de fidelidad al modelo original.
- Sin licencia declarada: la ausencia de licencia impide determinar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen3.5-0.8B antes de cualquier despliegue en produccion.
- Riesgo de degradacion por cuantizacion: el 77 % de los pesos esta en 5 bits; tareas sensibles (matematicas, codigo, vision fina) pueden degradarse respecto al modelo base. No hay evaluaciones publicadas que cuantifiquen esta perdida.
- Alucinacion: al ser un modelo de ~0,9B parametros, la tasa de alucinacion esperada es alta en tareas de conocimiento factual; no se han publicado evaluaciones.
- Sesgos: no documentados; se heredan los del dataset de entrenamiento del modelo base, desconocido.
- Compatibilidad limitada: el formato MLX solo se ejecuta en Apple Silicon; no hay versiones GGUF ni safetensors estandar para otras plataformas.
- Actualizacion reciente: el autor indica que el checkpoint se recuantizo el 2026-11-01 con oMLX v0.7.3; copias anteriores pueden diferir en calidad.
- Idiomas y contexto: sin datos; no se puede asumir soporte multilingue amplio ni ventanas de contexto largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ5e-mtp
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx
