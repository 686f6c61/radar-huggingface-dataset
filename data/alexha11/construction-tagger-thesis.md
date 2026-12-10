# alexha11/construction-tagger-thesis

## Resumen

Construction-site photograph tagger (soupR) es un adaptador LoRA para el modelo vision-lenguaje Qwen/Qwen2.5-VL-3B-Instruct, desarrollado por el usuario alexha11 en el contexto de un trabajo de fin de estudios (tesis). Su funcion es etiquetar fotografias de obras de construccion de fibra y servicios publicos con un conjunto cerrado de 29 etiquetas definidas por una empresa concreta. No es un modelo de proposito general, sino un ajuste fino especializado en una tarea de clasificacion multietiqueta sobre imagenes.

El adaptador es la media exacta de tres ejecuciones de entrenamiento con semillas 42, 1337 y 7, unidas por el eje de rango (rank 96) para obtener la media verdadera de los cambios de pesos, evitando los terminos cruzados que aparecen al promediar por separado los dos factores de bajo rango. Con `merge_and_unload()` el adaptador se fusiona con los pesos base, de modo que el coste de inferencia es identico al del modelo base de 3B parametros.

Su relevancia es acotada pero clara: demuestra que un ajuste LoRA sobre un VLM de 3B puede superar a un modelo de produccion previo en una tarea industrial concreta, con un Micro-F1 de 0,9018 frente a 0,8673. La licencia Apache 2.0 y el reducido tamano del adaptador (1,9 GB de repo) lo hacen facil de desplegar en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-3B-Instruct (transformer vision-lenguaje) |
| Parametros totales | 3B (modelo base) + adaptador LoRA de rango 96 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa imagenes y texto. La innovacion tecnica destacable no esta en la arquitectura base sino en la estrategia de agregacion: se entrenaron tres adaptadores LoRA identicos en receta con semillas 42, 1337 y 7, y se combinaron concatenando por el eje de rango, lo que eleva el rango de 32 a 96. Esto permite calcular la media aritmetica exacta de los tres conjuntos de pesos, en lugar de promediar los factores de bajo rango por separado, lo que introduciria terminos cruzados ajenos a cualquier ejecucion individual.

El entrenamiento uso imagenes de 560 px, el formato de prompt `definitions`, decodificacion greedy (`do_sample=False`) y etiquetas corregidas manualmente: una persona reviso las etiquetas de cada fotografia y realizo 445 correcciones entre los conjuntos de entrenamiento y test. Los limites de zanja corregidos son 0,3 y 0,6 m (no 0,5 y 1,0 m). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Etiquetado multietiqueta de fotografias de obras de construccion de fibra y servicios publicos con 29 etiquetas corporativas.
- Comprension visual de escenas de obra: identificacion de elementos, estados y condiciones reflejados en las etiquetas.
- Generacion de texto descriptivo asociado a la imagen, heredada del modelo base Qwen2.5-VL-3B-Instruct.
- Procesamiento de instrucciones en formato de prompt `definitions`, con definiciones de etiquetas incluidas en el prompt.
- Inferencia determinista mediante decodificacion greedy, adecuada para clasificacion reproducible.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Etiquetado automatico de archivos fotograficos de obra: el adaptador clasifica lotes de fotografias con las 29 etiquetas de la empresa, sustituyendo la revision manual y manteniendo coherencia con el esquema de etiquetas existente.
- Control de calidad documental: se compara la salida del modelo con las etiquetas historicas para detectar fotografias mal clasificadas o sin etiquetar en el repositorio corporativo.
- Auditoria de avance de obra: las etiquetas generadas permiten filtrar fotografias por tipo de elemento o estado de la zanja, facilitando informes de progreso a partir de grandes volumenes de imagenes.
- Verificacion de limites de zanja: el modelo distingue las categorias asociadas a los limites de 0,3 y 0,6 m, util para revisar el cumplimiento de especificaciones en campo.
- Preetiquetado asistido para anotadores humanos: el modelo propone etiquetas y un revisor las valida, reduciendo el tiempo de anotacion antes de reentrenar el adaptador.
- Despliegue en infraestructura modesta: al fusionarse con el base de 3B, puede ejecutarse en una unica GPU consumer para procesar flujos continuos de imagenes en una estacion de trabajo de obra.
- Integracion en pipelines de ingesta: el adaptador puede invocarse desde un servicio Python con transformers y peft para etiquetar imagenes a medida que se suben al sistema de gestion documental.

## Benchmarks y rendimiento

Micro-F1 sobre 283 fotografias de test no vistas en entrenamiento:

| Modelo | Micro-F1 |
|---|---|
| soupR (este modelo) | 0,9018 |
| Semilla 7 | 0,8833 |
| Semilla 1337 | 0,8819 |
| Semilla 42 | 0,8738 |
| Modelo de produccion anterior | 0,8673 |

El autor indica que cambiar el prompt de limites de zanja de 0,3/0,6 m a 0,5/1,0 m reduce la puntuacion en aproximadamente 0,035 de Micro-F1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en bfloat16 requiere aproximadamente 6-7 GB; el adaptador fusionado no anade coste significativo. En cuantizacion de 8 bits o 4 bits el requisito baja a rangos de 4-5 GB y 2-3 GB respectivamente (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue por lotes; RTX 4090, RTX 3090 o RTX 4080 para estaciones de trabajo individuales.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con peft (`PeftModel.from_pretrained` + `merge_and_unload()`), vLLM, TGI y llama.cpp para versiones cuantizadas del base fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| construction-tagger-thesis (soupR) | 3B + LoRA rango 96 | no disponible | Etiquetado de obras con 29 etiquetas | apache-2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | Vision-lenguaje general | apache-2.0 | Hugging Face |
| Modelo de produccion anterior | no disponible | no disponible | Etiquetado de obras | no disponible | no disponible |

La comparacion con alternativas especializadas en etiquetado de construccion no esta disponible en la informacion proporcionada. Frente al base Qwen2.5-VL-3B-Instruct, la diferencia es de especializacion: el adaptador mejora el Micro-F1 en la tarea concreta a costa de perder generalidad fuera del dominio de obra.

## Limitaciones y advertencias

- El adaptador esta disenado para un unico esquema de 29 etiquetas de una empresa concreta; no generaliza a otros esquemas sin reentrenamiento.
- Solo soporta ingles segun la model card, lo que limita su uso en entornos hispanohablantes sin traduccion del prompt.
- Cuatro ajustes son obligatorios y no deben modificarse: imagenes de 560 px, formato de prompt `definitions`, decodificacion greedy y limites de zanja de 0,3 y 0,6 m. Cambiar los limites degrada el Micro-F1 en aproximadamente 0,035.
- Riesgo de alucinacion inherente al modelo base: puede asignar etiquetas no presentes en la imagen o generar descripciones incorrectas, especialmente en imagenes con iluminacion o angulos atipicos.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del conjunto de test de 283 fotografias.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-3B-Instruct tiene sus propios terminos que deben verificarse por separado.
- El conjunto de test es pequeno (283 imagenes) y las etiquetas fueron corregidas manualmente por una sola persona, lo que limita la solidez estadistica de las metricas.
- No se documenta soporte de tool calling ni comportamiento agente; no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexha11/construction-tagger-thesis
- Demo en vivo: https://alexha11-construction-tagger.static.hf.space
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
