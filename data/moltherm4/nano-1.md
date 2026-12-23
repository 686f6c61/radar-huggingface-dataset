# moltherm4/nano-1

## Resumen

Zoo Nano-1 es un modelo de lenguaje causal de 4.000 millones de parametros derivado de la arquitectura Qwen3-4B y distribuido en formato MLX con cuantizacion de 4 bits. Lo publica la organizacion moltherm4 en Hugging Face bajo el identificador `moltherm4/nano-1`, con licencia Apache 2.0, y esta orientado a inferencia en dispositivos Apple Silicon y entornos de computacion en el borde con memoria muy limitada (el autor declara una huella de aproximadamente 700 MB).

El modelo hereda de Qwen3 la capacidad de alternar entre modo de razonamiento (etiquetas think) y modo directo mediante el parametro `enable_thinking`, asi como soporte declarado de mas de 100 idiomas, alineacion para conversacion multi-turno y capacidades de uso de herramientas. Su contexto nativo es de 32.768 tokens, ampliable a 131.072 mediante YaRN.

Es relevante ahora porque representa la tendencia de destilar y cuantizar modelos de 4B para ejecucion local en portatiles y equipos de borde, donde no hay GPU dedicada. Conviene senalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, que la model card reutiliza texto de Qwen3 sin adaptarlo del todo y que el enlace de licencia apunta a `zooai/nano-1`, no a `moltherm4/nano-1`, lo que sugiere un espejo o una publicacion derivada no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), derivada de Qwen3-4B, con atencion GQA |
| Parametros totales | 4,0 B (3,6 B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 4 bits (MLX 4-bit) |
| Idiomas soportados | mas de 100 idiomas y dialectos (segun el autor); no se detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

Datos adicionales de arquitectura declarados por el autor: 36 capas, 32 cabezas de atencion para consultas y 8 para claves/valores (GQA), etapa de entrenamiento de preentrenamiento mas postentrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo decoder-only con atencion por grupos de consultas (GQA, 32 cabezas Q frente a 8 KV), 36 capas y 4,0 B de parametros totales, de los cuales 3,6 B no pertenecen a los embeddings. La model card indica que la arquitectura base es Qwen3-4B y que el peso se distribuye cuantizado a 4 bits en formato MLX, lo que reduce el espacio en disco del repositorio a 2,1 GB y la memoria de trabajo a unos 700 MB segun el autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas concretas de RLHF, DPO o destilacion. Tampoco se documenta si el proceso de cuantizacion fue calibracion post-entrenamiento o cuantizacion consciente del entrenamiento. La unica innovacion tecnica reseñable documentada es la herencia del conmutador `enable_thinking` de Qwen3, que permite activar o desactivar el bloque de razonamiento (etiquetas think) dentro del mismo modelo, con ajustes de muestreo distintos recomendados para cada modo: temperatura 0,6, top-p 0,95 y top-k 20 en modo pensamiento; temperatura 0,7, top-p 0,8 y top-k 20 en modo directo. El autor advierte explicitamente contra la decodificacion voraz en modo pensamiento por riesgo de repeticiones infinitas.

## Capacidades

- Generacion de texto conversacional y multilingue (mas de 100 idiomas declarados).
- Razonamiento en modo pensamiento activable mediante `enable_thinking=True`, con bloque de etiquetas think previo a la respuesta final.
- Modo directo sin razonamiento mediante `enable_thinking=False`, orientado a latencia baja.
- Generacion de codigo y resolucion de problemas matematicos, segun las afirmaciones del autor sobre mejoras frente a QwQ y Qwen2.5-Instruct.
- Escritura creativa, role-playing, seguimiento de instrucciones y dialogos multi-turno.
- Integracion con herramientas externas y tareas de agente en varios pasos, tanto en modo pensamiento como en modo directo.
- Traduccion e instrucciones multilingues.
- No se declara soporte de vision, audio ni modalidades distintas del texto.

## Casos de uso

- Asistente local en portatiles Apple Silicon: el modelo se carga con `mlx_lm` en unos 700 MB de memoria, lo que permite mantener conversaciones de asistencia personal sin conexion a red y sin GPU dedicada.
- Atencion al cliente en el borde: con 32.768 tokens de contexto nativo puede gestionar hilos multi-turno y documentacion de producto en un dispositivo de bajo coste, usando el modo directo para respuestas rapidas.
- Generacion de codigo asistida en el IDE: el modo pensamiento con temperatura 0,6 y top-p 0,95 es adecuado para completar funciones y explicar errores, aunque el tamano de 4B limita tareas de refactorizacion extensa.
- Agentes con uso de herramientas: la model card declara soporte de integracion con herramientas externas en ambos modos, lo que permite construir flujos de llamada a funciones y encadenamiento de pasos en entornos con poca memoria.
- Traduccion y resumen multilingue en dispositivos moviles o embebidos: los mas de 100 idiomas declarados permiten procesar contenido en varios idiomas localmente sin enviar datos a la nube.
- Analisis de documentos largos: ampliando el contexto a 131.072 tokens con YaRN se pueden procesar contratos, informes o registros extensos en una sola pasada, siempre que la memoria disponible lo permita.
- Prototipado rapido de aplicaciones conversacionales: el repositorio incluye un ejemplo de uso con `mlx_lm` que permite levantar un chatbot funcional en pocas lineas de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma mejoras frente a QwQ en modo pensamiento y frente a Qwen2.5-Instruct en modo directo en matematicas, generacion de codigo y razonamiento logico, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 700 MB en cuantizacion 4 bits MLX segun el autor; el repositorio ocupa 2,1 GB en disco. Para contexto largo con YaRN (131.072 tokens) la memoria de la cache KV crecera de forma proporcional al numero de capas y cabezas KV (36 capas, 8 cabezas KV), por lo que conviene reservar varios GB adicionales.
- GPU recomendadas: no disponible. El formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4); no hay pesos GGUF ni safetensors estandar para CUDA en este repositorio.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada; no es directamente ejecutable en GPU NVIDIA o AMD sin reconvertir los pesos.
- Opciones de despliegue: `mlx_lm` (version 0.25.2 o superior) es la via documentada; la model card menciona tambien SGLang y vLLM para el conmutador `enable_thinking`, pero esos servidores requieren pesos en formato estandar, no MLX, por lo que habria que reconvertir.
- Latencia y throughput: no disponible. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoo Nano-1 (moltherm4/nano-1) | 4,0 B | 32.768 (131.072 con YaRN) | 4 bits MLX | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-4B | 4,0 B | 32.768 (131.072 con YaRN) | BF16 y cuantizaciones comunitarias | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | BF16, GGUF, AWQ | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3,2 B | 131.072 | BF16, GGUF | Llama 3.2 Community License | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos citados; no hay datos de rendimiento de Zoo Nano-1 que permitan comparar calidad. Zoo Nano-1 es esencialmente una redistribucion cuantizada de Qwen3-4B para MLX, por lo que su comportamiento esperado es el de la base, con la perdida de precision propia de la cuantizacion a 4 bits.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- La model card reutiliza texto de Qwen3 sin adaptarlo por completo (menciona QwQ, Qwen2.5-Instruct y enlaces a la documentacion de Qwen), lo que indica que la documentacion no fue revisada en profundidad.
- El enlace de licencia apunta a `zooai/nano-1` y no a `moltherm4/nano-1`; conviene verificar la procedencia real de los pesos antes de usarlos en produccion.
- La etiqueta `arxiv:2309.00071` no parece corresponder a un articulo tecnico de este modelo; no se aporta paper propio.
- La cuantizacion a 4 bits introduce degradacion en tareas de razonamiento y codigo respecto al modelo base en BF16, especialmente en cadenas de razonamiento largas.
- Riesgo de alucinacion propio de un modelo de 4B, agravado por la cuantizacion; no se han publicado evaluaciones de fidelidad.
- En modo pensamiento el autor advierte que la decodificacion voraz provoca repeticiones infinitas; hay que usar los parametros de muestreo recomendados.
- El formato MLX limita el despliegue a Apple Silicon; no hay versiones GGUF, AWQ ni safetensors estandar en el repositorio.
- No se detalla la lista concreta de idiomas ni el rendimiento por idioma, pese a la afirmacion de mas de 100 idiomas.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y la incertidumbre sobre la procedencia de los pesos recomiendan revision legal previa.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm4/nano-1
- Licencia referenciada en la model card: https://huggingface.co/zooai/nano-1/blob/main/LICENSE
- Sitio del autor declarado: https://zoo.ngo/
- Sitio alternativo declarado: https://zoo.ai
- GitHub declarado: https://github.com/zoo-ai
- Documentacion de modos thinking en SGLang: https://qwen.readthedocs.io/en/latest/deployment/sglang.html#thinking-non-thinking-modes
- Documentacion de modos thinking en vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html#thinking-non-thinking-modes
