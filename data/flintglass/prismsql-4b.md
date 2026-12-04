# flintglass/PrismSQL-4B

## Resumen

PrismSQL-4B es un modelo multimodal de tipo image-text-to-text publicado por el usuario flintglass en Hugging Face, construido como un fine-tuning del modelo base Qwen/Qwen3.5-4B-Base. El nombre sugiere una especializacion hacia tareas de generacion y razonamiento sobre SQL, presumiblemente a partir de entradas que combinan imagen y texto (por ejemplo, diagramas de esquemas de bases de datos, capturas de tablas o diagramas entidad-relacion). El repositorio tiene un tamano de 9,9 GB y cuenta con 26 descargas en el momento de la consulta.

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer causal con codificador de vision que combina Gated DeltaNet (atencion lineal) con atencion con compuertas, y que segun la model card del base soporta 262.144 tokens de contexto nativo, extensible hasta 1.010.000. Los pesos reales declarados en safetensors suman 4.659.865.088 parametros (aproximadamente 4,66 mil millones), lo que es coherente con el tamano "4B" del modelo base.

La relevancia de esta ficha es doble: por un lado documenta un fine-tuning comunitario de bajo perfil (0 likes, 26 descargas) sobre una familia de modelos reciente; por otro, la model card publicada en el repositorio es practicamente identica a la del Qwen3.5-4B original, por lo que no aporta informacion especifica sobre el proceso de fine-tuning, los datos de entrenamiento ni el rendimiento particular de PrismSQL-4B. Todo lo que se detalla a continuacion sobre arquitectura y capacidades proviene del modelo base y debe tratarse como herencia probable, no como caracteristica verificada del fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; layout hibrido Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; segun model card del base Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (dato real de safetensors) |
| Parametros activos | no disponible (la model card del base no declara configuracion MoE para la variante 4B) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 (segun model card del base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible para el fine-tuning; el base declara 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura heredada de Qwen3.5-4B es un transformer causal con codificador de vision y un layout hibrido: 32 capas organizadas como 8 bloques de 3 x (Gated DeltaNet -> FFN) seguidos de 1 x (Gated Attention -> FFN). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimension 256 y RoPE de 64 dimensiones. La dimension oculta es 2560, la dimension intermedia del FFN es 9216 y el embedding de tokens (con LM output atado) es de 248.320 entradas. El modelo base fue entrenado con multi-token prediction (MTP) en varios pasos.

Segun la model card del base, Qwen3.5 se entreno con fusion temprana de tokens multimodales, escalado de reinforcement learning sobre entornos multiagente y una infraestructura de entrenamiento asincrona. No hay informacion disponible sobre el dataset, el numero de tokens, ni si PrismSQL-4B uso RLHF, DPO o SFT especifico para SQL o para la modalidad imagen-texto. El autor no documenta el proceso de fine-tuning en el repositorio.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del base Qwen3.5-4B.
- Comprension de imagen y texto combinados (pipeline image-text-to-text), lo que permite procesar diagramas, capturas o tablas como entrada.
- Generacion de codigo, presumiblemente orientada a SQL por el nombre del modelo (no verificado en la model card).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible de forma explicita; el base menciona RL en entornos multiagente.
- Capacidades multilingues: el base declara 201 idiomas; el fine-tuning no documenta idiomas.
- Modo thinking: la model card del base no lo detalla para esta variante; no disponible.
- Vision: si, por herencia del codificador de vision del base.

## Casos de uso

- Generacion de consultas SQL a partir de diagramas de esquema: el modelo puede recibir una imagen de un diagrama entidad-relacion y texto con la pregunta del usuario, y producir la consulta correspondiente. Es adecuado por su pipeline image-text-to-text y su contexto largo.
- Documentacion automatica de bases de datos: dado un esquema visual y una descripcion textual, generar comentarios, vistas o migraciones SQL.
- Asistencia en herramientas de BI: interpretar capturas de tablas o dashboards y traducirlas a consultas analiticas sobre el almacen.
- Extraccion de estructura de datos desde imagenes: convertir tablas escaneadas o capturas en DDL o en sentencias INSERT, aprovechando la ventana de contexto para lotes grandes.
- Prototipado de pipelines de datos: generar y explicar transformaciones SQL en cuadernos o scripts, con contexto de hasta 262.144 tokens para incluir esquemas y muestras extensas.
- Educacion y formacion: explicar consultas SQL a partir de capturas de pantalla o diagramas, con razonamiento paso a paso.
- Integracion en asistentes de IDE o de base de datos: como modelo pequeno (4,66 B) puede desplegarse en entornos con recursos limitados para sugerencias de SQL en tiempo real.

## Benchmarks y rendimiento

La model card del repositorio reproduce la tabla de benchmarks del Qwen3.5-4B base, no del fine-tuning. Los datos disponibles para la variante 4B son los siguientes:

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | GPT-OSS-20B | GPT-OSS-120B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 |
|---|---|---|---|---|---|---|
| MMLU-Pro | 79,1 | 82,5 | 74,8 | 80,8 | 82,7 | 80,9 |
| MMLU-Redux | no disponible en el fragmento | no disponible | 87,8 | 91,0 | 92,5 | 91,4 |

No se han publicado resultados de benchmarks especificos de PrismSQL-4B en la informacion disponible. La tabla anterior corresponde al modelo base y no debe atribuirse al fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 4,7 GB de pesos; a 4 bits: alrededor de 2,4 GB, aunque no se documentan cuantizaciones oficiales en el repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para contextos largos (hasta 262.144 tokens) y despliegue en produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 con contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantizacion, y potencialmente en GPUs de 8-12 GB con cuantizacion a 4 bits.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers segun la model card del base; llama.cpp y Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-4B (este) | 4,66 B | 262.144 (heredado) | apache-2.0 | imagen-texto | Hugging Face, 26 descargas |
| Qwen3.5-4B (base) | ~4 B | 262.144 | apache-2.0 | imagen-texto | Hugging Face |
| Qwen3.5-9B | ~9 B | 262.144 | apache-2.0 | imagen-texto | Hugging Face |
| GPT-OSS-20B | 20 B | no disponible | no disponible | texto | no disponible |

La comparativa con alternativas especializadas en SQL o en generacion de codigo a partir de imagenes no esta disponible en la informacion proporcionada. El unico punto de referencia solido es el propio modelo base, del que PrismSQL-4B hereda arquitectura, contexto y licencia sin que se documenten mejoras medibles.

## Limitaciones y advertencias

- La model card del repositorio es la del Qwen3.5-4B original: no documenta datos de entrenamiento, proceso de fine-tuning ni evaluacion especifica de PrismSQL-4B.
- Riesgo de alucinacion en la generacion de SQL: sin benchmarks propios, no hay evidencia de que el fine-tuning reduzca errores sintacticos o semanticos frente al base.
- Sesgos: no documentados para el fine-tuning; los del base Qwen3.5-4B no se detallan en la informacion disponible.
- Idiomas: el base declara 201 idiomas, pero no se confirma que el fine-tuning los conserve ni que el soporte SQL sea multilingue.
- Licencia apache-2.0: permite uso comercial, pero el autor no aporta garantias ni condiciones adicionales; conviene revisar la licencia del base Qwen3.5-4B enlazada en el repositorio.
- Perfil de adopcion muy bajo (26 descargas, 0 likes): no hay validacion de la comunidad ni reportes de uso en produccion.
- La arquitectura hibrida con Gated DeltaNet puede no estar soportada por todos los motores de inferencia; verificar compatibilidad con llama.cpp u Ollama antes de desplegar.
- El nombre "PrismSQL" sugiere una especializacion que no esta verificada en la documentacion; no asumir calidad en tareas SQL sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismSQL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
