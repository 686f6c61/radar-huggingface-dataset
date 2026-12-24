# colt2822/nova-science-4b-lora-preview

## Resumen

Nova Science 4B LoRA Preview es un adaptador LoRA de dominio cientifico publicado por el usuario colt2822 bajo el paraguas de ELYRAON, entrenado sobre el modelo base Qwen/Qwen3.5-4B. Se distribuye como un repositorio PEFT de aproximadamente 0,1 GB con pesos en safetensors, lo que implica que no es un modelo autonomo sino un delta de bajo rango que debe combinarse con el modelo base para su uso.

El adaptador se entrena con 40.651 pares de datos industriales y cientificos de dominio publico del Gobierno de Estados Unidos (ELYRAON/usgov-industrial-science-40k), con el objetivo de mejorar respuestas tecnicas verificadas en 18 categorias cientificas. El autor reporta una reduccion de la perdida de holdout de 2,4755 a 1,6846 y una mejora en respuestas exactas de 4/10 a 6/10, con reproducibilidad bit a bit tras recarga en proceso limpio.

Su relevancia es limitada pero concreta: es un ejemplo de adaptacion eficiente mediante LoRA (rank 8, 16,2 millones de parametros entrenables) entrenada en una unica GPU de consumo profesional antigua, la NVIDIA Tesla P40 de 24 GB, y publicada con licencia Apache 2.0, lo que facilita su inspeccion y reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 16.232.448 parametros entrenables en el adaptador (rank 8); el modelo base Qwen3.5-4B no se distribuye en este repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena con base fp16 y LoRA fp32; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 acoplado a Qwen/Qwen3.5-4B. El entrenamiento se realizo con la base en fp16 y los pesos LoRA en fp32, sobre 40.651 pares de dominio publico procedentes del dataset ELYRAON/usgov-industrial-science-40k, cubriendo 18 categorias industriales y cientificas. El hardware empleado fue una NVIDIA Tesla P40 de 24 GB, lo que confirma que el ajuste es viable en una GPU de gama profesional con memoria moderada.

No se documenta en la informacion disponible si hubo RLHF, DPO, SFT puro u otras fases de alineamiento, ni el numero total de tokens vistos durante el entrenamiento. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor unicamente reporta metricas de evaluacion: perdida de holdout de 2,4755 a 1,6846 (con mejora en las 18 categorias) y exactitud de respuestas exactas de 4/10 a 6/10, ademas de una verificacion de reproducibilidad bit a bit de la perdida (1,6846) al recargar el adaptador en un proceso nuevo.

## Capacidades

- Generacion de texto tecnico y cientifico en el dominio de los pares industriales y cientificos usados en el entrenamiento.
- Razonamiento y respuesta a preguntas de caracter cientifico dentro de las 18 categorias cubiertas por el dataset.
- Hereda las capacidades del modelo base Qwen/Qwen3.5-4B (generacion, codigo, matematicas, multilingue), aunque no se documentan explicitamente en la ficha del adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (dependera del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia en consultas tecnicas industriales: el adaptador puede responder preguntas sobre procesos, materiales o normativa de dominio publico estadounidense, aprovechando los 40.651 pares verificados de entrenamiento para reducir respuestas genericas del modelo base.
- Generacion de documentacion tecnica de dominio publico: util para redactar fichas, procedimientos o resumenes de contenido cientifico-industrial de fuentes gubernamentales de EE. UU., donde el adaptador ha sido ajustado.
- Prototipado de asistentes cientificos de bajo coste: al ser un LoRA de 0,1 GB sobre un modelo de 4B, puede desplegarse en entornos con recursos limitados combinando el adaptador con el base en una unica GPU de 24 GB o inferior.
- Evaluacion de pipelines de ajuste fino: sirve como referencia reproducible para validar flujos PEFT (carga, fusion, recarga bit a bit) en proyectos de investigacion aplicada.
- Filtrado y clasificacion de pares pregunta-respuesta cientificos: el ajuste sobre pares verificados permite usar el modelo como generador o re-ranker en tareas de curacion de datasets de dominio publico.
- Base para adaptaciones sectoriales adicionales: al ser un adaptador Apache 2.0 sobre Qwen3.5-4B, puede servir de punto de partida para LoRA adicionales en nichos industriales concretos sin reentrenar desde cero.

## Benchmarks y rendimiento

| Metrica | Antes del adaptador | Despues del adaptador |
|---|---|---|
| Perdida de holdout (18 categorias) | 2,4755 | 1,6846 |
| Respuestas exactas en holdout | 4/10 | 6/10 |
| Reproducibilidad de perdida tras recarga | No aplica | 1,6846 (bit a bit) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB en disco; el modelo base Qwen/Qwen3.5-4B debe cargarse aparte.
- VRAM estimada para inferencia: depende del modelo base de 4B; en fp16 se situa en el entorno de 8-10 GB, y en cuantizacion de 4 bits puede bajar a 3-4 GB (estimacion orientativa, no confirmada en la ficha).
- GPU recomendadas: el adaptador se entreno en una NVIDIA Tesla P40 de 24 GB; para inferencia son adecuadas GPUs consumer como RTX 3090, RTX 4090 o RTX 4070 Ti, y GPUs de datacenter como A100 o H100 si se sirve el modelo base a mayor escala.
- Cabe en GPU consumer: si, siempre que se cuantice el modelo base a 4 u 8 bits en GPUs con 8-16 GB de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT/LoRA, puede cargarse con la libreria peft y servirse con vLLM (soporte LoRA), TGI o llama.cpp tras fusionar el adaptador con el base y convertir a GGUF; Ollama es posible tras la fusion y cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova Science 4B LoRA Preview | 16,2 M entrenables (LoRA r=8) sobre Qwen3.5-4B | No disponible | Perdida holdout 1,6846; 6/10 exactas | Apache 2.0 | Hugging Face (preview) |
| Qwen/Qwen3.5-4B (base) | ~4 B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA cientificos genericos | No disponible | No disponible | No disponible | Variable | Variable |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador de vista previa publica; los pesos propietarios de NOVA Shop Box (entornos CNC/ITAR aislados) no estan incluidos.
- El dominio de entrenamiento se limita a 40.651 pares de fuentes gubernamentales de EE. UU.; fuera de ese dominio el adaptador puede degradar el comportamiento del modelo base.
- No se documentan sesgos conocidos, pero el dataset de origen (fuentes gubernamentales estadounidenses) puede introducir sesgos geograficos y regulatorios.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como cualquier modelo generativo de 4B, es esperable en preguntas fuera de dominio.
- No se especifican idiomas soportados; el entrenamiento se realizo presumiblemente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso comercial combinado depende tambien de la licencia del modelo base Qwen/Qwen3.5-4B, que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en 2026-12-24, por lo que no hay validacion independiente de las metricas reportadas.
- La metrica de "respuestas exactas" se basa en una muestra muy pequena (10 elementos), con una mejora de 2 puntos, lo que limita la significacion estadistica.

## Enlaces

- Hugging Face: https://huggingface.co/colt2822/nova-science-4b-lora-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/ELYRAON/usgov-industrial-science-40k
- Sitio del autor: https://elyraon.com.co
