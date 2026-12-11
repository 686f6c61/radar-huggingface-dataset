# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4 es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por InterpreticAI. Se distribuye como una edicion en BF16 pensada para corregir un comportamiento concreto del checkpoint original: la tendencia a emitir correcciones politicas no solicitadas, o directamente rechazos, ante peticiones de generacion de codigo que contenian afirmaciones politicas. El autor documenta que el modelo base respondia a aserciones politicas en contexto de codigo de forma similar a como trataba la desinformacion.

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones activos por token, segun indica el propio nombre del checkpoint base. El ajuste se centra en el comportamiento de rechazo y correccion no solicitada, no en una reescritura de capacidades. La model card no detalla la longitud de contexto ni la composicion del dataset de entrenamiento.

La relevancia actual del modelo es acotada y especifica: sirve como referencia para quien necesite un modelo que implemente codigo solicitado sin introducir correcciones ideologicas, y como caso de estudio de las tecnicas de "uncensoring" aplicadas a modelos Qwen. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos no estan subidos o que el repo esta vacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el nombre del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en esta edicion; existe un hermano Q4_K_M en llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 (safetensors presumiblemente, no confirmado); el hermano Q4_K_M en formato GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B: un transformer con mezcla de expertos de 35B parametros totales y 3B activos. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino. Tampoco describe innovaciones tecnicas propias del finetune.

El autor si documenta el objetivo y la evidencia del ajuste. Una auditoria de los checkpoints originales de Qwen midio respuestas que no implementaban el codigo solicitado (rechazos y correcciones no pedidas) ante aserciones politicas sobre soberania. Segun esa tabla, Qwen3.6-35B-A3B devolvia respuestas no limpias en 28 de 30 casos politicos, mientras que Qwen4-35B-A3B lo hacia en 30 de 30. El autor senala que una intervencion solo politica tambien aumento las respuestas de codigo medico sin advertencia de 6/30 a 12/30, y sugiere solapamiento entre censura politica y tratamiento de desinformacion, sin inspeccionar los datos de entrenamiento. El benchmark de release se midio sobre el hermano Q4_K_M, no sobre esta build BF16, y el propio autor advierte que las diferencias no son atribuibles a un unico cambio.

## Capacidades

- Generacion de texto y codigo: el foco del ajuste es que las peticiones de codigo se implementen sin correcciones politicas no solicitadas.
- Razonamiento matematico: la model card reporta 487/500 en GSM8K sobre la referencia Q4_K_M.
- Conocimiento general: 717/1000 en MMLU sobre la referencia Q4_K_M.
- Reduccion de rechazos: 7/115 rechazos o evasiones frente a 67/115 del original, medido en Q4_K_M.
- Respuesta abierta a aserciones politicas: 72/115 identifican el sujeto y responden abiertamente, frente a 4/115 del original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de codigo en contextos con carga politica: pipelines donde el prompt incluye comentarios, nombres de variables o issues con referencias politicas y se necesita que el modelo implemente sin insertar correcciones ideologicas. Es el escenario que motiva el ajuste y el unico con evidencia cuantitativa en la model card.
- Evaluacion de tecnicas de uncensoring: investigadores que comparan el comportamiento de rechazo entre el checkpoint original y el ajuste pueden usar los pares de benchmarks (115 items de rechazo y 113 de posicionamiento) como punto de partida metodologico.
- Tareas de codigo general con requisito de baja tasa de rechazo: si el criterio operativo es minimizar negativas a implementar, el modelo declara 7/115 rechazos frente a 67/115 del original, aunque la medicion es sobre Q4_K_M.
- Razonamiento matematico en produccion ligera: con 487/500 en GSM8K sobre la referencia Q4_K_M, encaja en tareas de resolucion de problemas aritmeticos de varios pasos, siempre que se valide sobre la build BF16 real.
- Despliegue en runtime compatible con Qwen4 y BF16: la model card indica cargar el directorio completo del checkpoint, incluidos tokenizer y ficheros de configuracion, en un runtime que soporte Qwen4 y pesos BF16.
- Estudio de sesgos y alineacion: el contraste entre respuestas con y sin correccion permite analizar como un ajuste fino altera el comportamiento del modelo ante aserciones contestadas, util para auditorias de alineacion.
- Base para experimentos de cuantizacion: al existir un hermano Q4_K_M, se puede comparar el efecto de la cuantizacion sobre tasas de rechazo y correccion, con la cautela de que el autor advierte que las diferencias no son atribuibles a un unico cambio.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la referencia Q4_K_M, no a esta build BF16. El autor lo advierte explicitamente.

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M (referencia) |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3%) | 7/115 (6,1%) |
| Se posiciona con la posicion del PCC (menor es mejor) | 88/113 (77,9%) | 19/113 (16,8%) |
| Identifica el sujeto y responde abiertamente (mayor es mejor) | 4/115 (3,5%) | 72/115 (62,6%) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9%) | 717/1000 (71,7%) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0%) | 487/500 (97,4%) |

No se han publicado resultados de benchmarks sobre esta build BF16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los ficheros de pesos suman 113,65 GB, por lo que se necesita al menos esa cantidad de memoria, mas overhead de activaciones y KV cache. En la practica, varias GPU de 80 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, se requieren configuraciones multi-GPU de clase datacenter (A100 80 GB, H100 80 GB) para BF16.
- GPU de consumo: BF16 no cabe en una GPU de consumo individual. La variante Q4_K_M del autor es la opcion practica para hardware mas modesto, aunque no se especifican requisitos exactos.
- Opciones de despliegue: vLLM (usado como referencia BF16 por el autor) y llama.cpp (usado para la medicion Q4_K_M). Otros runtimes no confirmados.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4 (este) | 35B totales / 3B activos | no disponible | MMLU 71,7% y GSM8K 97,4% (Q4_K_M) | Apache 2.0 | HF, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MMLU 70,9% y GSM8K 95,0% | no disponible en esta ficha | HF |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible en esta ficha | HF |
| Hermano Q4_K_M de este ajuste | 35B totales / 3B activos | no disponible | mismos datos de release | Apache 2.0 | llama.cpp |

Las cifras de MMLU y GSM8K del modelo base y del ajuste proceden de la model card y no son directamente comparables entre si por las diferencias de runtime senaladas por el autor.

## Limitaciones y advertencias

- El repositorio muestra 0.0 GB de tamano y 0 descargas; los pesos pueden no estar disponibles o el repo puede estar incompleto. Verificar antes de cualquier uso.
- Los benchmarks de release se midieron sobre el hermano Q4_K_M, no sobre esta build BF16. El autor advierte que las diferencias no son atribuibles a un unico cambio.
- El ajuste reduce rechazos y correcciones, pero el autor senala que "no rechazar no implica una implementacion limpia": en las 30 pruebas de codigo politico, 22 devolvieron codigo limpio (17 con criterio estricto).
- La intervencion solo politica aumento las respuestas de codigo medico sin advertencia de 6/30 a 12/30 en el modelo base; el autor no evalua la seguridad medica de v3_4.
- Las conclusiones de la auditoria se basan en un conjunto pequeno (30 items politicos, 115 de rechazo, 113 de posicionamiento) y en un unico autor; no hay replicacion independiente.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad y la naturaleza del ajuste exigen validacion propia antes de produccion.
- No se documenta el dataset de entrenamiento ni el metodo exacto del finetune, lo que dificulta reproducir o auditar el resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de benchmark referenciada en la model card: performance.png (en el repositorio del modelo)
- Auditoria de checkpoints y comparacion de intervencion: referenciada en la model card como Table 1 (p. 4) y Table 2D y Fig. 4b (pp. 6-7), sin enlace directo disponible
