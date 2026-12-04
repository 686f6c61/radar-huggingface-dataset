# KRxEspork-JiWu/JiWu-SysAgent-1.1-80.5b-1.3-distilled

## Resumen

JiWu-SysAgent-1.1-80.5b-1.3-distilled es un modelo de lenguaje de la familia JiWu, publicado por el colectivo KRxEspork-JiWu. Se trata de un modelo destilado a partir del checkpoint JiWu-SysAgent-1.1-Ultra-150.5b, un modelo base de 150.500 millones de parametros, y reducido a 80.500 millones de parametros. El modelo esta orientado a tareas de agente de sistemas y conversacion en chino tradicional, con enfasis declarado en Taiwan.

La relevancia del modelo radica en su enfoque de destilacion sobre un modelo mayor de tipo agente, lo que en teoria permite conservar parte de las capacidades de razonamiento y ejecucion de acciones del modelo original con un coste de inferencia menor. Sin embargo, la informacion publica disponible es muy limitada: no se han publicado detalles sobre arquitectura interna, composicion del dataset de entrenamiento, numero de tokens ni resultados de benchmarks.

El acceso al modelo esta restringido en Hugging Face (gated), requiere aceptar condiciones y la licencia declarada es Apache 2.0. El modelo se distribuye en formato transformers y esta etiquetado como compatible con endpoints. La fecha de creacion del repositorio es el 27 de noviembre de 2026 y la ultima actualizacion el 2 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta transformers; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 80.500 millones (80.5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), con enfasis en chino tradicional de Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria transformers; safetensors presumible, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. La etiqueta de la libreria es transformers y el modelo deriva de JiWu-SysAgent-1.1-Ultra-150.5b mediante un proceso de destilacion indicado en el propio nombre del checkpoint (sufijo "1.3-distilled"). No se especifica si la arquitectura es un transformer denso, un modelo de mezcla de expertos (MoE) u otra variante, ni se detalla el numero de capas, dimensiones ocultas o mecanismos de atencion.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El nombre "SysAgent" sugiere un entrenamiento orientado a tareas de agente y manejo de sistemas, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto en chino, con especial atencion al chino tradicional usado en Taiwan.
- Orientacion declarada a tareas de agente de sistemas (SysAgent), aunque no se detallan las capacidades concretas.
- No se ha confirmado soporte de tool calling ni function calling.
- No se ha confirmado soporte de razonamiento multi-paso explicito ni modo de pensamiento.
- No se ha confirmado soporte de vision, audio ni otras modalidades.
- Capacidades multilingues no confirmadas mas alla del chino.
- No se dispone de informacion sobre capacidades de codigo o matematicas.

## Casos de uso

- Asistencia conversacional en chino tradicional: el modelo puede emplearse en interfaces de chat para usuarios de Taiwan, dado su enfoque idiomatico declarado, aunque la calidad real no esta documentada.
- Automatizacion de tareas de sistema en entornos controlados: por su orientacion "SysAgent", podria integrarse en flujos de gestion de sistemas, si bien la ausencia de documentacion sobre tool calling obliga a validar esta capacidad empiricamente.
- Experimentacion en destilacion de modelos de gran tamano: util para investigadores que estudien la transferencia de capacidades desde un modelo de 150.5B a uno de 80.5B.
- Despliegue en infraestructura propia con licencia permisiva: la licencia Apache 2.0 facilita su uso comercial, sujeto a la validacion previa de capacidades.
- Generacion de texto en chino para contenidos editoriales o documentacion tecnica, previa evaluacion de calidad.
- Base para fine-tuning especifico: al ser un modelo abierto con licencia permisiva, puede servir como punto de partida para ajustes en dominios concretos en chino.
- Investigacion sobre sesgos y comportamiento de modelos entrenados para el contexto de Taiwan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 161 GB solo para los pesos, mas memoria para el contexto y el estado de activaciones; se requiere un nodo multi-GPU.
- Cuantizacion a 8 bits: en torno a 80-90 GB de VRAM, viable en una unica GPU de 80 GB (A100/H100) con margen limitado.
- Cuantizacion a 4 bits: en torno a 40-50 GB de VRAM, posible en una A100 80 GB o en configuraciones multi-GPU consumer.
- No cabe en GPU consumer individuales (RTX 4090 de 24 GB) ni siquiera en 4 bits sin tecnicas de offloading a CPU o disco.
- Opciones de despliegue: al estar etiquetado como compatible con endpoints y usar la libreria transformers, es desplegable mediante TGI o vLLM, aunque no se confirma soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre modelos comparables de la misma familia o categoria con datos verificables de rendimiento, contexto o licencia para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card detallada, benchmarks ni descripcion de arquitectura, lo que impide evaluar su calidad antes del despliegue.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Riesgo de alucinacion no evaluado: sin benchmarks ni evaluaciones publicadas, no puede estimarse la fiabilidad factual.
- Sesgos desconocidos: no se documenta la composicion del dataset ni los procesos de alineacion, por lo que los sesgos son impredecibles.
- Cobertura idiomatica limitada al chino: el modelo esta etiquetado unicamente como zh, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto desconocida: no puede planificarse su uso en tareas que requieran ventanas largas sin pruebas previas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no existe evidencia de uso comunitario ni validacion externa.
- Fechas de creacion y actualizacion en 2026: conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-80.5b-1.3-distilled
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-Ultra-150.5b
