# furiosa-ai/Meta-Llama-3.1-8B-Instruct-FP8-dynamic

## Resumen

Repositorio de inferencia publicado por FuriosaAI que empaqueta el modelo cuantizado RedHatAI/Meta-Llama-3.1-8B-Instruct-FP8-dynamic junto con un Furiosa Executable Bundle (FXB) para ejecutarlo en el acelerador FuriosaAI RNGD mediante la librería Furiosa-LLM. El modelo subyacente es Llama-3.1-8B-Instruct de Meta, un transformer denso autorregresivo de 8.030 millones de parámetros ajustado para diálogo multilingüe, seguimiento de instrucciones y uso de herramientas, del que RedHatAI publica una variante con pesos lineales cuantizados a FP8 estático y activaciones cuantizadas dinámicamente a FP8 en tiempo de inferencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en un acelerador no-GPU (RNGD) con un único dispositivo, usando un tensor-parallel de 8 PEs que se mapea a una sola tarjeta, y exponiendo una API compatible con OpenAI a través de `furiosa-llm serve`. El mismo artefacto cuantizado puede servirse también con vLLM, SGLang o Transformers siguiendo la model card del repositorio upstream de RedHatAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.1 (transformer denso autorregresivo) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero la ficha no lo confirma) |
| Tipos de cuantizacion | FP8 estatico en pesos lineales (bloques del transformer) y FP8 dinamico por token en activaciones |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors, con bundle FXB adicional para RNGD; libreria `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3.1, en su variante de 8B ajustada con instrucciones (Instruct). No se trata de un modelo MoE ni de una arquitectura híbrida: todos los parámetros se activan en cada token. La cuantización aplicada por RedHatAI mantiene los pesos de las capas lineales de los bloques del transformer en FP8 estático, mientras que las activaciones se cuantizan a FP8 de forma dinámica por token durante la inferencia, sin calibración offline. Esta combinación reduce el peso en memoria aproximadamente a la mitad respecto a BF16 y evita la necesidad de un conjunto de calibración.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el ajuste Instruct original de Meta. FuriosaAI añade sobre el artefacto cuantizado un Furiosa Executable Bundle (FXB) que compila el grafo para el acelerador RNGD, con una estrategia de paralelismo de tensor de 8 PEs que cabe en una sola tarjeta RNGD.

## Capacidades

- Generación de texto y conversación multi-turno en modo instructivo.
- Razonamiento y seguimiento de instrucciones complejas, heredado del ajuste Instruct de Llama 3.1.
- Generación de código y matemáticas básicas (capacidades estándar del modelo base; no hay benchmarks en la información disponible).
- Tool calling / function calling mediante el parser `llama3_json`, el usado por la serie Llama 3, activable con `--enable-auto-tool-choice --tool-call-parser llama3_json`.
- Soporte de agentes y razonamiento multi-paso a través del bucle de tool calling y la API compatible con OpenAI.
- Capacidades multilingües en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- API compatible con OpenAI expuesta por `furiosa-llm serve` en el puerto 8000 por defecto.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking) según la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en varios idiomas (en, de, fr, it, pt, hi, es, th) con una API compatible con OpenAI, lo que permite integrarlo en backends existentes sin reescribir clientes. La ventana de contexto exacta no está confirmada en la ficha, por lo que conviene validar el límite efectivo antes de desplegar.
- Asistentes con acceso a herramientas: gracias al parser `llama3_json` y a `--enable-auto-tool-choice`, el modelo decide cuándo invocar funciones externas (consultas a bases de datos, APIs de calendario, búsqueda), lo que lo hace adecuado para agentes de soporte interno.
- Generación de código asistida en IDE: el modelo puede completar y explicar fragmentos de código en un servidor local sobre RNGD, con latencia controlada y sin depender de servicios en la nube.
- Procesamiento de documentos multilingües: resumen, extracción de entidades y clasificación de textos en los ocho idiomas soportados, aprovechando la cuantización FP8 para reducir el coste por petición.
- Despliegue en entornos con aceleradores no-GPU: el bundle FXB permite ejecutar el modelo en una única tarjeta FuriosaAI RNGD con tensor-parallel de 8 PEs, útil en infraestructura donde no hay GPUs NVIDIA disponibles.
- Prototipado y evaluación de modelos cuantizados: al ser un artefacto FP8-dynamic derivado de RedHatAI, sirve para comparar calidad frente a BF16 en pipelines de vLLM, SGLang o Transformers antes de fijar una versión de producción.
- Chatbot interno con requisitos de privacidad: al servirse on-premise con `furiosa-llm serve`, los datos no salen de la infraestructura del cliente, lo que encaja en casos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos FP8 de 8.030 millones de parámetros el peso ronda los 8 GB, más overhead de activaciones y KV cache. El tamaño del repositorio en el Hub es de 15,7 GB, que incluye el bundle FXB además de los pesos.
- GPU recomendadas: el destino principal es el acelerador FuriosaAI RNGD, con un tensor-parallel de 8 PEs que se mapea a una sola tarjeta RNGD. Para GPUs NVIDIA no se especifican modelos concretos en la información disponible.
- Cabe en consumer GPU: no confirmado en la información proporcionada; por tamaño de pesos FP8 sería viable en GPUs de 16-24 GB, pero la ficha no lo valida.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`) sobre RNGD; también vLLM, SGLang y Transformers usando el artefacto upstream RedHatAI/Meta-Llama-3.1-8B-Instruct-FP8-dynamic.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/Meta-Llama-3.1-8B-Instruct-FP8-dynamic | 8,03B denso | no disponible | FP8 estatico (pesos) + FP8 dinamico (activaciones) | Llama 3.1 Community License | Hugging Face, bundle FXB para RNGD |
| RedHatAI/Meta-Llama-3.1-8B-Instruct-FP8-dynamic | 8,03B denso | no disponible | FP8 estatico + FP8 dinamico | Llama 3.1 Community License | Hugging Face, vLLM/SGLang/Transformers |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B denso | 128K (modelo base) | BF16 | Llama 3.1 Community License | Hugging Face |

La diferencia clave frente al repositorio de RedHatAI es la inclusión del Furiosa Executable Bundle y el soporte nativo de Furiosa-LLM sobre RNGD; el modelo cuantizado subyacente es el mismo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al heredar de Llama 3.1 Instruct, arrastra los sesgos del modelo base de Meta.
- Riesgo de alucinación: propio de un modelo de 8B; conviene validar salidas en dominios factuales y usar tool calling para datos verificables.
- Limitaciones de contexto o idioma: la longitud de contexto no está confirmada en la ficha; los idiomas soportados son ocho y no se garantiza calidad fuera de ellos.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial está permitido con condiciones (incluida la cláusula de licencia para productos con más de 700 millones de usuarios mensuales activos). Revisar el texto completo antes de producción.
- Caveat de hardware: el bundle FXB está compilado para RNGD; para GPUs NVIDIA hay que usar el artefacto upstream de RedHatAI y los frameworks indicados.
- La cuantización FP8 puede degradar ligeramente la calidad frente a BF16; no hay benchmarks publicados en esta ficha para cuantificarlo.
- El repositorio tiene 0 likes y 3737 descargas en el momento de la consulta, lo que indica una adopción limitada; conviene validar la versión fijada antes de depender de ella.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/Meta-Llama-3.1-8B-Instruct-FP8-dynamic
- Modelo upstream (RedHatAI): https://huggingface.co/RedHatAI/Meta-Llama-3.1-8B-Instruct-FP8-dynamic
- Modelo base (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Referencia de `furiosa-llm serve`: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
