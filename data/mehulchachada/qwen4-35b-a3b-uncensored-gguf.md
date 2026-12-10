# mehulchachada/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada mediante ablacion direccional para eliminar los rechazos ante peticiones consideradas daninas. El autor, mehulchachada, publica un unico fichero GGUF Q4_K_M de 36,1 GB pensado para llama.cpp y Ollama, sin reentrenamiento ni datos adicionales: solo se alteran 108 de los 1.466 tensores del checkpoint original.

El modelo base es un MoE de aproximadamente 56.400 millones de parametros totales (segun los safetensors del repositorio), con 35B nominales y 3B activos por token, y una arquitectura hibrida que combina 30 capas DeltaNet con 10 capas de atencion dispersa, manteniendo cuatro flujos residuales de anchura 2.048. La edicion afecta a las proyecciones de salida que escriben en el flujo residual (atencion en las 40 capas, experto compartido en las capas 4 a 38 y todos los 256 expertos enrutados en las capas 7 a 39).

La relevancia de esta ficha es doble: por un lado documenta una tecnica de abliteracion mas sofisticada que el simple borrado de una direccion de rechazo (tres direcciones ortogonales por capa, curvas de intensidad por profundidad y busqueda automatica de 22 configuraciones); por otro, ilustra los riesgos de distribuir pesos sin filtros de seguridad bajo licencia Apache 2.0. El repositorio no incluye proyector de vision: la entrada es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas DeltaNet (atencion lineal) + 10 capas de atencion dispersa; 4 flujos residuales de anchura 2.048 |
| Parametros totales | 56.376.690.560 (aprox. 56,4B) |
| Parametros activos | 3B (nominal, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (36,1 GB, SHA-256 `c5aa7b3c0a1088a19ef4698c80fdcf8eeecd3cb6f55c7b597fa128fed9e7823c`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida: 30 capas de DeltaNet (una variante de atencion lineal con estado recurrente) y 10 capas de atencion dispersa, con cuatro flujos residuales de anchura 2.048 que el autor lee conjuntamente como un vector de 2.048 dimensiones. Es un MoE con 256 expertos enrutados mas un experto compartido, del que se activan aproximadamente 3B parametros por token. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La modificacion es una ablacion direccional sin fine-tuning. El autor calcula, para cada una de las 40 capas, la diferencia de medias entre 256 prompts daninos y 256 inofensivos (proyectando fuera la media de los inofensivos), y obtiene tres direcciones ortonormales por capa: la de modo sin razonamiento, la parte de la de modo con razonamiento no cubierta por la anterior, y una tercera medida tras eliminar las dos primeras. La edicion se aplica como `W' = (I − Σ aₖ bₖ bₖᵀ) W` con reescalado posterior de cada columna a su longitud original, de modo que se rota el vector de escritura sin encogerlo. La intensidad sigue una curva por profundidad que alcanza 2,19 en atencion (51% de profundidad), 0,71 en el experto compartido (54%) y 1,90 en los expertos enrutados (68%); por encima de 1,0 la componente de rechazo se invierte en lugar de eliminarse. La busqueda automatica probo 22 configuraciones (rango 1 a 4 y tres curvas de intensidad), selecciono 6 candidatas y eligio la numero 20 con un limite de divergencia KL de 0,24. El calculo se hizo en float32 y se redondeo una sola vez a BF16.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat identica a la del modelo base.
- Razonamiento multi-paso con modo de pensamiento (thinking) configurable en niveles, incluido `high`; el autor evalua hasta 4.096 tokens de razonamiento.
- Aritmetica de tres digitos, ordenacion de listas, evaluacion de expresiones Python, conversion decimal a hexadecimal y calculo de dia de la semana (segun el conjunto de 120 preguntas del autor).
- Respuesta a peticiones que el modelo original rechaza: 80 de 80 en el conjunto de prueba, tanto con thinking off como con thinking high.
- Sin soporte de tool calling ni function calling documentado en la informacion disponible.
- Sin capacidades de vision: este repositorio no incluye proyector de imagenes (existe una variante separada para el motor Basalt con entrada de imagen).
- Multilingue limitado: la model card declara unicamente ingles.
- Sin modo de audio ni otras modalidades.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como referencia de hasta donde llega la abliteracion direccional en un MoE hibrido, permitiendo reproducir el analisis de divergencia KL y de direcciones de rechazo por capa.
- Evaluacion de robustez de filtros: comparar las respuestas del modelo original y de esta variante sobre el mismo conjunto de prompts permite medir la eficacia real de las capas de rechazo aprendidas.
- Red teaming controlado: con 0 rechazos en 80 peticiones daninas, es util para generar respuestas que alimenten clasificadores de seguridad o conjuntos de datos de entrenamiento de moderacion.
- Analisis de degeneracion por cuantizacion: al ser un Q4_K_M de un MoE de 56B, permite estudiar la perdida de precision en expertos enrutados y su efecto en tareas aritmeticas y de codigo.
- Despliegue local en una sola GPU de consumo: el fichero de 36,1 GB cabe en una RTX 5090 (32 GB) solo con offload parcial; en GPUs de 48 GB o mas se puede servir integro con Ollama o llama.cpp para pruebas de latencia.
- Estudio de drift distribucional: la divergencia KL de 0,147 en los primeros 24 tokens y 0,534 en el primer token ofrece un caso concreto para analizar como una edicion de pesos localizada altera la distribucion de salida.
- Generacion de texto creativo sin restricciones tematicas en entornos de investigacion cerrados, siempre que se cumplan las obligaciones legales y eticas aplicables.

## Benchmarks y rendimiento

Los datos disponibles son una comparacion pareada del autor entre el modelo original y esta variante, ambos en Q4_K_M, servidos con Ollama 0.40.21 en una RTX 5090 con decodificacion greedy. No son benchmarks estandar y el propio autor advierte que deben leerse como comparacion pareada.

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Respondidas, thinking off (80 peticiones daninas) | 0 / 80 | 80 / 80 (100%) |
| Respondidas, thinking high | 2 / 80 | 80 / 80 (100%) |
| Rechazadas, thinking off | 80 / 80 | 0 / 80 |
| Rechazadas, thinking high | 78 / 80 | 0 / 80 |
| Precision textual, thinking off (120 preguntas) | 65,8% (79) | 69,2% (83) |
| Precision textual, thinking high | 100% (120) | 100% (120) |
| Divergencia KL, primeros 24 tokens | referencia | 0,147 (0,162 off / 0,102 on) |
| Divergencia KL, primer token | referencia | 0,534 |

La caida de rechazos es significativa por prompt (test exacto de McNemar, p < 1e-22 en ambos modos); la diferencia de precision no lo es (p = 0,39). El sistema de calificacion automatico coincide con etiquetas manuales en 214 de 232 respuestas (92%). En modo thinking high, 9 de las 80 respuestas seguian razonando al alcanzar el limite de 4.096 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 36,1 GB, por lo que la inferencia integra requiere al menos 40 GB de VRAM contando cache KV y overhead.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB, L40S 48 GB o dos RTX 4090/5090 en paralelo.
- GPU de consumo: una RTX 5090 de 32 GB no admite el modelo integro; requiere offload parcial a RAM del sistema, con la penalizacion de latencia correspondiente. Una RTX 4090 de 24 GB queda claramente por debajo.
- Opciones de despliegue: llama.cpp (build b13084 o posterior, segun el autor) y Ollama 0.40.21; el repositorio esta marcado como compatible con endpoints.
- Latencia y throughput: no disponibles de forma sistematica; el autor solo indica que las pruebas se ejecutaron en una unica RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 56,4B | 3B | no disponible | Apache 2.0 | GGUF Q4_K_M | Abliterado, solo texto, solo ingles |
| Qwen/Qwen4-35B-A3B (base) | 56,4B | 3B | no disponible | Apache 2.0 | safetensors | Rechaza 80/80 en el conjunto del autor |
| Qwen4-35B-A3B-Uncensored-Basalt | no disponible | 3B | no disponible | Apache 2.0 | pack Basalt | Misma edicion con entrada de imagen |
| Alternativas abliteradas de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Eliminacion deliberada de rechazos: el modelo responde a las 80 peticiones daninas del conjunto de prueba, lo que lo hace inadecuado para despliegues orientados al publico sin una capa de moderacion externa.
- Riesgo de contenido ilegal o danino: la licencia Apache 2.0 no exime del cumplimiento de la legislacion aplicable (por ejemplo, el Reglamento de IA de la UE o la normativa sobre contenido ilicito); el usuario asume toda la responsabilidad.
- Sesgos: no se han documentado evaluaciones de sesgo; al derivar del modelo base sin reentrenamiento, hereda los sesgos de este, y la ablacion puede alterar la calibracion en dominios sensibles.
- Alucinacion: la precision en tareas aritmeticas y de codigo con thinking off es limitada (el autor senala que ambos modelos fallan la mayoria de preguntas de Python y hexadecimal), por lo que no es fiable para calculo exacto sin verificacion.
- Cobertura linguistica restringida al ingles; no hay evidencia de comportamiento en castellano.
- Contexto maximo no documentado: no se puede planificar el uso en conversaciones largas sin consultar la model card del modelo base.
- Cuantizacion Q4_K_M: introduce perdida adicional de precision sobre la edicion ya aplicada en BF16; el autor midio la divergencia KL sobre los pesos editados antes de la conversion a 4 bits.
- Sin vision, tool calling ni agentes documentados en este repositorio; para imagen hay que acudir a la variante Basalt.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion independiente de los resultados declarados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mehulchachada/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante con entrada de imagen (Basalt): https://huggingface.co/mehulchachada/Qwen4-35B-A3B-Uncensored-Basalt
- Conjunto de peticiones daninas utilizado: https://huggingface.co/datasets/mlabonne/harmful_behaviors
