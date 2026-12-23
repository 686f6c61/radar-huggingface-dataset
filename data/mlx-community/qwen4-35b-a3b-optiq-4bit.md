# mlx-community/Qwen4-35B-A3B-OptiQ-4bit

## Resumen

Qwen4-35B-A3B-OptiQ-4bit es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con vision e interfaz de texto-imagen-a-texto desarrollado por Qwen. La publica mlx-community utilizando la herramienta mlx-optiq, un kit nativo de MLX para cuantizar, ajustar y servir modelos localmente en Apple Silicon sin PyTorch ni nube. El modelo base cuenta con 256 expertos, de los cuales 8 estan activos por token.

El problema que resuelve esta variante es el despliegue local del modelo original, cuyos pesos en precision completa ocupan 106 GB, reduciendolos a 31,0 GB en disco para la torre de lenguaje mas 0,89 GB para la torre de vision, manteniendo una calidad medida superior a una cuantizacion uniforme de 4 bits. Segun su model card, obtiene una puntuacion de capacidad OptiQ de 81,73 frente a 64,50 de la version uniforme de 4 bits, con mejoras especialmente marcadas en llamada a herramientas y recuperacion en contexto largo.

Es relevante para desarrolladores que quieren ejecutar un modelo MoE multimodal de gran tamano en un Mac con memoria limitada, ya que OptiQ permite transmitir los pesos de los expertos desde SSD cuando la memoria es insuficiente, y la cuantizacion preserva en precision completa el router y en 8 bits las hyper-connections y el indexador de atencion dispersa, que el modelo exige.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con 256 expertos y 8 activos por token; torre de lenguaje y torre de vision; atencion dispersa con indexador |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado y no debe inferirse) |
| Parametros activos | 8 expertos activos por token (la etiqueta "A3B" del nombre sugiere 3B activos, no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (se menciona una prueba de recuperacion con ~8,8k tokens de contexto, sin especificar la ventana maxima) |
| Tipos de cuantizacion | Precision mixta por capa: 3 a 8 bits en la torre de lenguaje con tamano de grupo 32, 64 o 128 por capa; router en precision completa; hyper-connections e indexador de atencion dispersa en 8 bits; torre de vision en bf16; cache KV de precision mixta (kv_config.json) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); vision en optiq_vision.safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y 8 activos por token, con atencion dispersa y un indexador dedicado, ademas de hyper-connections. Incorpora una torre de vision que procesa imagenes junto al texto, lo que lo situa en la categoria de modelos de vision-lenguaje con tarea image-text-to-text. La model card indica que el router debe mantenerse en precision completa y que las hyper-connections y el indexador de atencion dispersa se fijan en 8 bits, lo que sugiere que son componentes sensibles a la cuantizacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion se realizo midiendo cada capa individualmente: se cuantizo una capa a cada anchura candidata y se registro cuanto se desplazaba la salida del modelo, usando una mezcla de calibracion de seis dominios (prosa, razonamiento, codigo, trazas de agente, llamadas a herramientas e instrucciones). Como el modelo completo no cabia en precision completa en la maquina de construccion, el barrido comparo contra una copia uniforme de 4 bits y transmitio los pesos en precision completa desde disco capa a capa. Un problema de mochila (knapsack) asigno el presupuesto de tamano donde mas reducia el error, y las capas lineales se codificaron con GPTQ. La etiqueta "4bit" denota la precision predominante, no la media ponderada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes junto a texto (image-text-to-text): la model card muestra que describe la posicion de formas en una imagen.
- Modo de pensamiento (thinking) activado por defecto, desactivable mediante `enable_thinking=False` en `apply_chat_template` o con `chat_template_kwargs` en `optiq serve`.
- Llamada a herramientas (tool calling), con un rendimiento medido de 72,5 en BFCL-V3 simple frente a 34,0 de la cuantizacion uniforme de 4 bits.
- Recuperacion en contexto largo, con 77,0 en HashHop a ~8,8k tokens de contexto frente a 38,0 de la version uniforme.
- Generacion de codigo, con 93,9 en HumanEval pass@1.
- Matematicas, con 92,9 en GSM8K.
- Seguimiento de instrucciones, con 74,3 en IFEval estricto.
- Capacidades multilingues: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con imagenes: el modelo acepta entradas de imagen y texto, por lo que puede gestionar conversaciones donde el usuario adjunta capturas, facturas o fotos de producto, manteniendo el contexto multi-turno.
- Agentes con llamada a herramientas: su puntuacion de 72,5 en BFCL-V3 simple lo hace adecuado para pipelines donde el modelo debe invocar APIs o funciones, aunque conviene validar el esquema de herramientas en produccion.
- Asistente de programacion local en Mac: con 93,9 en HumanEval pass@1 y ejecucion mediante `optiq serve`, puede integrarse en editores o flujos de desarrollo sin salida a la nube.
- Analisis de documentos largos con recuperacion: la puntuacion de 77,0 en HashHop a ~8,8k tokens indica capacidad para localizar informacion en contextos extensos, util en resumenes de contratos o informes.
- Razonamiento matematico asistido: con 92,9 en GSM8K, sirve para resolver problemas aritmeticos paso a paso en entornos educativos o de validacion.
- Despliegue en Apple Silicon con memoria limitada: OptiQ transmite los pesos de los expertos desde SSD cuando el modelo no cabe en memoria, lo que permite ejecutar el modelo en Macs con menos RAM que el tamano completo.
- Clasificacion y descripcion de imagenes en flujos internos: la torre de vision en bf16 permite tareas de descripcion y localizacion de objetos sin depender de servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple Silicon con el modo thinking desactivado y el mismo arnes para ambas cuantizaciones (la linea base uniforme es 4 bits con tamano de grupo 64 en todas las capas, con el router en precision completa):

| Benchmark | Esta cuantizacion | 4 bits uniforme |
|---|---|---|
| MMLU (5-shot) | 79,8 | 75,1 |
| GSM8K | 92,9 | 92,3 |
| IFEval (strict) | 74,3 | 67,1 |
| BFCL-V3 simple (llamadas a herramientas) | 72,5 | 34,0 |
| HumanEval (pass@1) | 93,9 | 80,5 |
| HashHop (~8,8k tokens de contexto) | 77,0 | 38,0 |
| Capability Score | 81,73 | 64,50 |
| Tamano en disco | 31,0 GB | 29,1 GB |

La model card advierte de que las puntuaciones se midieron en la primera compilacion de esta cuantizacion; la subida es una recompilacion que almacena la memoria de n-gramas una tabla por cabeza y la hashea con la semilla de referencia de Qwen, y las comprobaciones cualitativas se ejecutaron sobre esta compilacion. No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 31,0 GB de pesos de lenguaje mas 0,89 GB de vision en disco; la memoria necesaria en ejecucion es mayor que el tamano de los pesos, pero no se proporciona una cifra concreta.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple Silicon con MLX.
- Cabe en GPU de consumo: no disponible; el formato MLX esta pensado para chips de Apple, no para GPU NVIDIA.
- Opciones de despliegue: mlx-optiq 0.9.1 o superior (`optiq serve`, `optiq lab`); mlx-lm con la rama del PR mlx-lm#2140, ya que la clase Qwen4 de mlx-lm todavia esta en revision.
- Transmision desde SSD: en un Mac con menos memoria que el modelo, OptiQ transmite los pesos de los expertos desde SSD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OptiQ-4bit | MoE 256 expertos, 8 activos; total no disponible | no disponible | Capability Score 81,73; HumanEval 93,9; MMLU 79,8 | apache-2.0 | Hugging Face (mlx-community) |
| Qwen4-35B-A3B (base, precision completa) | MoE 256 expertos, 8 activos; total no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (Qwen) |
| Cuantizacion uniforme de 4 bits del mismo modelo | MoE 256 expertos, 8 activos; total no disponible | no disponible | Capability Score 64,50; HumanEval 80,5; MMLU 75,1 | apache-2.0 | no disponible como artefacto concreto |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad respecto al modelo base en precision completa; las puntuaciones de la model card corresponden a la primera compilacion y la subida es una recompilacion, por lo que conviene reevaluar en el caso de uso concreto.
- El router debe permanecer en precision completa y las hyper-connections y el indexador de atencion dispersa en 8 bits; modificar estos ajustes puede degradar el modelo.
- Stock mlx-lm no soporta Qwen4 todavia: la clase Qwen4 esta en revision en el PR mlx-lm#2140, lo que limita las opciones de despliegue fuera de mlx-optiq.
- El modo thinking esta activado por defecto y consume mas tokens; hay que desactivarlo explicitamente para reducir latencia.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, por lo que no se puede garantizar un rendimiento multilingue.
- Longitud de contexto maxima: no disponible; la unica referencia es una prueba de ~8,8k tokens.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-OptiQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta mlx-optiq: https://mlx-optiq.com
- Documentacion: https://mlx-optiq.com/docs/
- Laboratorio: https://mlx-optiq.com/docs/lab/
- Todos los cuantizados OptiQ: https://mlx-optiq.com/models
- Blog de mezcla de calibracion: https://mlx-optiq.com/blog/calibration-mix
- Guia de la familia Qwen: https://mlx-optiq.com/docs/qwen
- PR mlx-lm#2140: https://github.com/ml-explore/mlx-lm/pull/2140
