# elrashid/Qwen3-4B-Instruct-2507-BNB-NF4-4bit

## Resumen

Qwen3-4B-Instruct-2507-BNB-NF4-4bit es una cuantizacion de 4 bits en formato NF4 (NormalFloat4) del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario elrashid. No se trata de un modelo entrenado desde cero, sino de una copia serializada de los pesos del modelo base una vez cuantizados en memoria mediante bitsandbytes 0.50.2, con aritmetica en bfloat16 y soporte de torch 2.13.0 y transformers 5.20.2. El objetivo es reducir el espacio en disco y la huella de VRAM del modelo original para facilitar su despliegue en hardware mas modesto.

El modelo base pertenece a la familia Qwen3 de Alibaba, en su variante Instruct-2507, con 4.022.468.096 parametros totales (aproximadamente 4 mil millones). Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion habituales. El repositorio ocupa 2,8 GB en safetensors, coherente con una cuantizacion de 4 bits de un modelo de 4B.

La relevancia de esta ficha radica en que permite a desarrolladores evaluar rapidamente si una cuantizacion NF4 de un modelo Qwen3 de 4B encaja en su infraestructura, sin necesidad de ejecutar el proceso de cuantizacion por su cuenta. Al mantener la licencia Apache 2.0 del modelo fuente, es apta para integracion en productos comerciales, aunque conviene verificar la calidad de la cuantizacion frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 de 4 bits (bitsandbytes), aritmetica en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados con bitsandbytes NF4) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui. Lo que si se especifica es el proceso de cuantizacion: bitsandbytes 0.50.2 cuantiza el modelo en memoria en cada carga y los archivos publicados son una copia serializada de esos pesos cuantizados, regenerables con la misma herramienta y configuracion.

La innovacion tecnica de esta publicacion es precisamente el metodo de cuantizacion: NF4 (NormalFloat4) es un tipo de dato de 4 bits disenado para distribuciones de pesos aproximadamente normales, que suele preservar mejor la calidad que una cuantizacion uniforme de 4 bits. La aritmetica de las capas se mantiene en bfloat16, de modo que solo los pesos estan comprimidos. No se documentan en la model card innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-4B-Instruct-2507, orientado a instrucciones y conversacion.
- Generacion de codigo y matematicas: el modelo base esta disenado para tareas de codigo y razonamiento matematico, aunque la cuantizacion puede degradar ligeramente el rendimiento en tareas sensibles a la precision.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta cuantizacion concreta.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: al ocupar aproximadamente 2,8 GB en disco y una huella de VRAM reducida gracias a NF4, el modelo puede ejecutarse en tarjetas como RTX 3060 de 12 GB o superiores, dejando margen para el contexto y el resto del pipeline.
- Prototipado rapido de asistentes conversacionales: un modelo de 4B cuantizado permite iterar sobre prompts y flujos de atencion al cliente en local sin coste de API, con la ventaja de mantener la licencia Apache 2.0.
- Generacion de codigo en entornos con recursos limitados: util para autocompletado o generacion de fragmentos en estaciones de trabajo sin GPU de datacenter, siempre validando la salida por la degradacion potencial de la cuantizacion.
- Fine-tuning o evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad frente al modelo base en tareas concretas antes de adoptar NF4 en produccion.
- Educacion e investigacion: permite a estudiantes y researchers experimentar con un modelo de la familia Qwen3 en hardware asequible, sin necesidad de descargar los pesos completos en bfloat16.
- Servicio de inferencia de bajo coste: integrable con vLLM o TGI si estos soportan los pesos bitsandbytes NF4, o con transformers directamente, para endpoints internos con poca carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB solo para los pesos cuantizados; anadir espacio para KV cache y activaciones segun la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100; cualquier GPU con al menos 6-8 GB de VRAM deberia poder cargar el modelo con contexto moderado.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers con bitsandbytes (metodo nativo de esta cuantizacion); compatibilidad con vLLM, llama.cpp u Ollama no confirmada para este formato NF4 concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Qwen3-4B-Instruct-2507-BNB-NF4-4bit | 4,02 B | no disponible | Apache 2.0 | safetensors NF4 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Apache 2.0 | safetensors bf16 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-4B | 4,02 B | no disponible | Apache 2.0 | GGUF | Hugging Face |

La comparativa se limita al modelo base y a formatos alternativos de cuantizacion, ya que la informacion proporcionada no incluye datos de rendimiento que permitan comparar con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion NF4 de 4 bits puede introducir degradacion en tareas que requieren alta precision numerica, como matematicas o generacion de codigo complejo; conviene evaluar contra el modelo base.
- No se documentan sesgos conocidos especificos de esta cuantizacion; los sesgos del modelo base Qwen3-4B-Instruct-2507 no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B, potencialmente agravado por la cuantizacion.
- La model card no especifica los idiomas soportados ni la longitud de contexto, por lo que no se puede confirmar su comportamiento multilingue ni en contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion y cumplir las condiciones de la licencia del modelo fuente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de la calidad de la cuantizacion.
- El proceso de cuantizacion se realiza en memoria en cada carga; los pesos publicados son una copia, y su reproducibilidad depende de las versiones exactas de bitsandbytes, torch y transformers indicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Qwen3-4B-Instruct-2507-BNB-NF4-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentacion de bitsandbytes: https://huggingface.co/docs/bitsandbytes
- Repositorio de transformers: https://github.com/huggingface/transformers
