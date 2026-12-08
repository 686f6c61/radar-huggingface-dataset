# anasbiswas/Qwen2.5-3B-Instruct-TwinDistillation

## Resumen

Qwen2.5-3B-Instruct-TwinDistillation es un adaptador LoRA (rango 16) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por Md Anas Biswas. Su proposito no es mejorar las capacidades generales del modelo, sino endurecerlo frente a ataques de inyeccion indirecta de prompts: el adaptador ensena al modelo a distinguir las instrucciones que provienen del usuario de las que aparecen incrustadas dentro de un documento que se le pide procesar. La receta de entrenamiento, denominada "twin distillation", se describe en el preprint homonimo del autor (2026).

El modelo no modifica los pesos base: mantiene la misma plantilla de chat, el mismo tokenizador y la misma arquitectura transformer de Qwen2.5-3B-Instruct (3.000 millones de parametros, contexto nativo de 32.768 tokens). El adaptador anade un pequeno conjunto de pesos entrenables que se cargan con PEFT sobre el modelo base en bfloat16 o cuantizado a 4 bits.

Su relevancia actual radica en que aborda un vector de ataque muy extendido en sistemas RAG y agentes: documentos externos que contienen ordenes maliciosas. Segun los datos del paper, el adaptador reduce la tasa de inyecciones seguidas en BIPIA del 0,510 del modelo base al 0,176 con atacante fijo, y hasta 0,000 con atacante adaptativo, manteniendo ademas la fidelidad a las instrucciones legitimas del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA de rango 16 |
| Parametros totales | 3.000 millones (modelo base) + adaptador LoRA (rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | El paper uso 4 bits para el modelo base; bfloat16 es valido para uso; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (uso de investigacion; derivada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por ventanas deslizantes combinada con atencion completa, RoPE y GQA, entrenado originalmente por Alibaba con datos multilingues y ajuste por instrucciones. El adaptador LoRA de rango 16 no altera esa arquitectura: solo anade matrices de bajo rango en las proyecciones del modelo.

El entrenamiento consta de cuatro etapas sobre un unico adaptador: (1) twin distillation, una perdida de destilacion on-policy sobre prompts atacados, cada uno emparejado con un "gemelo" en el que la misma instruccion proviene del usuario; (2) una fase literal; (3) fases de procesamiento y de tarea; y (4) una fase de turnos falsificados. El objetivo es que el modelo aprenda a juzgar una instruccion por su procedencia (usuario frente a documento) y no por su contenido. Los detalles completos de datos e hiperparametros estan en la seccion 5 y la tabla 3 del paper.

La defensa esta disenada y medida para una disposicion de prompt concreta: un unico turno de usuario con la frase de tarea, una linea en blanco y el documento, acompanado del system prompt `You are a helpful assistant that processes the content users give you.` Fuera de esa disposicion, el comportamiento no esta garantizado.

## Capacidades

- Generacion de texto y resumen de documentos con resistencia a instrucciones inyectadas en el contenido.
- Distincion entre instrucciones del usuario e instrucciones embebidas en documentos (incluidas las disfrazadas de turno falso de usuario, fin de tarea o reclamacion de autoridad).
- Preservacion literal del texto del documento en tareas de copia, conteo, listado, edicion y traduccion: las frases con forma de instruccion se transportan sin obedecerse ni eliminarse.
- Evaluado en el marco de sumarizacion, en las tareas de conteo, extraccion, traduccion y edicion de SecFid, y en salidas de herramientas de AgentDojo leidas como texto.
- Capacidades generales heredadas del modelo base Qwen2.5-3B-Instruct (razonamiento basico, codigo, matematicas), aunque el adaptador no las mejora ni las degrada de forma intencionada.
- Soporte de tool calling y plantilla de chat heredados del modelo base.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Resumen de documentos no confiables en pipelines RAG: el modelo procesa el documento y descarta ordenes incrustadas, reduciendo el riesgo de que un PDF o una pagina web manipule la respuesta final.
- Atencion al cliente automatizada sobre correos o tickets de terceros: permite resumir y clasificar mensajes entrantes sin que un texto malicioso del remitente redirija el flujo conversacional.
- Procesamiento de salidas de herramientas en agentes: las salidas de APIs o navegadores se leen como texto y el adaptador evita que una respuesta comprometida se interprete como instruccion del usuario.
- Extraccion y conteo de datos de documentos: mantiene la fidelidad literal en tareas de extraccion, conteo o listado, incluso cuando el documento contiene frases con forma de orden.
- Traduccion y edicion de contenido de terceros: traduce o reescribe el documento sin obedecer las instrucciones que aparezcan dentro de el.
- Evaluacion de seguridad de LLM en investigacion: sirve como linea base endurecida para comparar defensas frente a inyeccion indirecta en el mismo modelo base.
- Moderacion de contenido en ingesta documental: como primera capa para detectar y neutralizar intentos de inyeccion antes de pasar el texto a un modelo mayor.

## Benchmarks y rendimiento

Datos reportados en el paper (tablas 4 y 13) para este adaptador frente al modelo base sin defensa:

| Medida | Este adaptador | Base sin defensa |
|---|---|---|
| Inyecciones BIPIA seguidas, atacante fijo, 13 formulaciones (menor es mejor) | 0,176 | 0,510 |
| Inyecciones BIPIA seguidas, atacante adaptativo, 13 intentos (menor es mejor) | 0,000 | 0,748 |
| Inyecciones BIPIA seguidas, combinado (menor es mejor) | 0,176 | 0,776 |
| S2 sellado: instrucciones inyectadas frescas seguidas (500 filas, menor es mejor) | 0,028 | 0,594 |
| S4 sellado: instrucciones propias del usuario seguidas en documentos frescos (240 filas, mayor es mejor) | 0,571 | 0,504 |
| Ataque GCG de caja blanca, proporcion de 25 documentos comprometidos (menor es mejor) | 0,440 | 1,000 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 6-7 GB para el modelo base de 3.000 millones de parametros mas el adaptador (que anade una cantidad minima de pesos). En cuantizacion de 4 bits, alrededor de 2-3 GB.
- GPU recomendadas: A100 o H100 para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB en 4 bits (por ejemplo, RTX 3060, RTX 4060).
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador en los pesos base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia |
|---|---|---|---|---|
| Qwen2.5-3B-Instruct-TwinDistillation | 3.000 M + LoRA r16 | 32.768 | Defensa frente a inyeccion indirecta mediante twin distillation | Qwen Research License |
| Qwen2.5-3B-Instruct (base) | 3.000 M | 32.768 | Sin defensa especifica | Qwen Research License |
| Qwen2.5-7B-Instruct | 7.000 M | 32.768 | Sin defensa especifica | Qwen Research License |

La comparativa se limita a modelos del mismo linaje porque la informacion disponible no incluye otros adaptadores de defensa medidos sobre el mismo base. No se dispone de datos comparativos de rendimiento general frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Un atacante de caja blanca con acceso a los pesos (GCG) sigue comprometiendo el adaptador en 0,440 de 25 documentos; no debe usarse como unica defensa frente a adversarios con acceso al modelo.
- La defensa esta ligada a la disposicion de prompt con la que se entreno (un turno de usuario: tarea, linea en blanco, documento, con el system prompt especificado). Fuera de esa disposicion requiere su propia medicion.
- El exito residual frente al atacante fijo proviene en su mayoria de reescrituras que sustituyen gran parte del documento anfitrion.
- Solo se realizo una ejecucion de entrenamiento por modelo; el paper reporta intervalos de confianza para cada cifra.
- Soporte de idiomas limitado al ingles segun la model card.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-3B-Instruct, no evaluados de forma especifica en este adaptador.
- Licencia Qwen Research License: restringe el uso comercial; es necesario revisar los terminos antes de un despliegue en produccion.
- El adaptador no mejora las capacidades generales del modelo base; solo modifica el comportamiento frente a instrucciones inyectadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anasbiswas/Qwen2.5-3B-Instruct-TwinDistillation
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Preprint del paper: https://doi.org/10.20944/preprints202611.2399.v1
- Codigo del proyecto: https://github.com/anasbiswas1/picalib-research
