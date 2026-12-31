# langrad/qwen3-1.7b-4bit

## Resumen

`langrad/qwen3-1.7b-4bit` es una copia cuantizada a 4 bits de `Qwen/Qwen3-1.7B`, el modelo de 1.720 millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud. La publica Langrad, un proyecto que ofrece "trabajadores de IA" ejecutables en local, y su unico cambio respecto al original es el almacenamiento de los pesos en precision reducida: el repositorio ocupa 2,3 GB (1,1 GB por artefacto de pesos) frente a los 4,1 GB del original.

El modelo resuelve el problema de ejecutar un LLM de calidad media en equipos con poca memoria, navegador o movil, manteniendo la licencia Apache-2.0 del original. Es relevante porque permite despliegues on-device sin GPU dedicada y porque el autor publica una evaluacion honesta del coste de la cuantizacion: en una prueba de 78 bugs de Rust con tests ocultos, el original resolvio 24, la copia en 8 bits 21 y esta de 4 bits 16.

La ficha se refiere a la copia publicada por Langrad; la arquitectura, el entrenamiento y las capacidades (incluido el modo de razonamiento con etiquetas think) provienen del modelo base Qwen3-1.7B y no fueron modificados por el cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B); no disponible el detalle de capas y cabezas en la informacion proporcionada |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (Q4_0 en GGUF: bloques de 32 pesos con una escala compartida; tabla de embeddings en 8 bits) |
| Idiomas soportados | no disponible en metadatos; la model card indica que rinde mejor en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen3-1.7b-4bit.gguf`, Q4_0) y safetensors en formato propio de Langrad (`langrad/model.safetensors`), no legible por Transformers |

## Arquitectura y entrenamiento

No se ha entrenado ningun modelo nuevo: se trata de una cuantizacion post-entrenamiento del checkpoint `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` de Qwen3-1.7B, generada con la herramienta `langrad models shrink --bits 4` del repositorio de codigo abierto de Langrad. El esquema agrupa cada 32 pesos contiguos de una fila bajo una unica escala de cuantizacion; cada peso se almacena como un entero de 4 bits multiplicado por dicha escala. La tabla de embeddings se mantiene en 8 bits por ser la parte mas sensible a la reduccion de precision. El fichero GGUF emplea exactamente el mismo layout, denominado Q4_0 en el ecosistema llama.cpp, por lo que contiene los mismos numeros que el fichero nativo de Langrad.

Los datos de entrenamiento, la composicion del dataset, el numero de tokens y las fases de post-entrenamiento (RLHF, DPO, RL) corresponden al modelo base Qwen3-1.7B y no se detallan en la informacion proporcionada. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio esquema de cuantizacion; el autor advierte explicitamente de que no es posible recuperar con fine-tuning la calidad perdida por la reduccion de bits y recomienda usar el original para entrenar.

## Capacidades

- Generacion de texto conversacional en ingles (idioma principal segun el autor) y otros idiomas no especificados.
- Escritura de codigo basica: en la verificacion del autor escribio una funcion Python correcta para calcular el cuadrado de un numero.
- Razonamiento de tipo "thinking" heredado de Qwen3, con etiquetas think en la plantilla de conversacion (incluida en el `Modelfile`).
- Resolucion de tareas de depuracion sencillas: 16 de 78 bugs de Rust con tests ocultos en la evaluacion del autor.
- Respuestas factuales simples verificadas: "The capital of France is Paris.".
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta copia.
- Capacidades de agente y razonamiento multi-paso: no disponible; el modelo base Qwen3 las contempla, pero no hay datos especificos de esta cuantizacion.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Asistente conversacional local en el navegador: la copia se ejecuta dentro de la propia pagina web (en langrad.com/try aparece como "Langrad Mini"), de modo que las conversaciones no salen del dispositivo del usuario. Adecuado por su tamano de 1,1 GB y su formato GGUF compatible con runtimes web.
- Integracion en aplicaciones de escritorio con Ollama: el repositorio incluye un `Modelfile` listo para `ollama create`, lo que permite levantar un endpoint conversacional en portatiles sin GPU dedicada.
- Autocompletado y generacion de fragmentos de codigo en editores: el modelo produce funciones sencillas correctas, por lo que sirve para sugerencias de bajo riesgo en entornos con RAM limitada donde no cabe el original de 4,1 GB.
- Clasificacion y resumen de texto corto en pipelines embebidos: al ocupar ~1,1 GB en disco y requerir poca memoria, puede cargarse en dispositivos edge o contenedores pequenos para tareas de extraccion y etiquetado.
- Prototipado rapido de agentes conversacionales antes de escalar a modelos mayores: permite validar prompts, plantillas de chat y flujos multi-turno en local con coste cero de inferencia.
- Educacion y pruebas de concepto de cuantizacion: el repositorio publica hashes SHA-256 de todos los ficheros y una comparativa original vs 8 bits vs 4 bits, lo que lo convierte en un caso de estudio reproducible para medir el impacto de la cuantizacion en tareas de codigo.
- Despliegue en movil o Raspberry Pi: el autor indica que el objetivo es ejecutarlo "en ordenadores pequenos y dentro de una pagina web"; conviene validar el rendimiento real en el hardware concreto antes de produccion.

## Benchmarks y rendimiento

Unica evaluacion publicada por el autor (78 bugs de Rust con tests ocultos, ejecutada el 31 de diciembre de 2026):

| Modelo | Bugs resueltos (de 78) |
|---|---|
| Qwen/Qwen3-1.7B original | 24 |
| Copia en 8 bits | 21 |
| `langrad/qwen3-1.7b-4bit` | 16 |

Verificacion cualitativa en Ollama 0.40.26 sobre un Mac con chip M4: respondio correctamente a la capital de Francia y genero una funcion Python correcta para el cuadrado de un numero. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 1,1 GB solo para los pesos en 4 bits; hay que anadir la memoria del contexto KV, no cuantificada segun la informacion disponible. En la practica, entre 2 y 2,5 GB de RAM total para contextos moderados.
- GPU recomendadas: no se especifican; al ser un modelo de 1,7 mil millones en 4 bits, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en teoria.
- Cabe en GPU consumer: si, incluidas tarjetas de gama de entrada con 4-6 GB; el autor lo valida en CPU/GPU integrada de un Apple M4.
- Opciones de despliegue: Ollama (verificado por el autor), llama.cpp y LM Studio para el fichero GGUF; la aplicacion de escritorio Langrad y su web para el formato safetensors propio. Transformers no puede leer los pesos de `langrad/`; para esa libreria hay que usar el modelo original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Licencia | Contexto | Rendimiento en la prueba de Rust |
|---|---|---|---|---|---|---|
| `langrad/qwen3-1.7b-4bit` | 1,72 B | GGUF Q4_0 / safetensors propio | 1,1 GB | Apache-2.0 | no disponible | 16/78 |
| Qwen/Qwen3-1.7B (original) | 1,72 B | safetensors BF16 | 4,1 GB | Apache-2.0 | no disponible | 24/78 |
| Copia en 8 bits (mencionada por el autor, sin repositorio identificado) | 1,72 B | no disponible | no disponible | Apache-2.0 (heredada) | no disponible | 21/78 |
| `langrad/langrad-tiny` (modelo propio de Langrad) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada de forma medible la calidad: 16/78 frente a 24/78 del original en la prueba de depuracion de Rust publicada por el propio autor.
- Los modelos pequenos afirman cosas incorrectas con seguridad, tambien sobre programacion; hay que verificar cualquier salida que importe.
- Rendimiento optimo en ingles; el comportamiento en castellano u otros idiomas no esta documentado en la informacion disponible.
- Los pesos de `langrad/` usan un layout propio dentro de safetensors que Transformers no puede leer; solo el GGUF es portable a Ollama, llama.cpp o LM Studio.
- Solo se ha probado el GGUF en Ollama 0.40.26; el soporte en otros runtimes (llama.cpp, LM Studio) es plausible por formato pero no esta verificado por el autor.
- El entrenamiento o fine-tuning sobre esta cuantizacion no recupera la precision perdida; para entrenar debe usarse Qwen/Qwen3-1.7B original.
- Se heredan las limitaciones, sesgos y la politica de uso del modelo base Qwen3-1.7B.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribucion a Qwen (Alibaba Cloud) y el aviso de modificacion de Langrad incluido en `LICENSE.txt`.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/langrad/qwen3-1.7b-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Web de Langrad: https://langrad.com
- Demo en navegador: https://langrad.com/try/
- Aplicacion de escritorio: https://uselangrad.github.io/langrad-app/
- Codigo fuente: https://github.com/useLangrad/langrad
- Modelo propio de Langrad: https://huggingface.co/langrad/langrad-tiny
