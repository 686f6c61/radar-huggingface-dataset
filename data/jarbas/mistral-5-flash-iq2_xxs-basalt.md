# Jarbas/Mistral-5-Flash-IQ2_XXS-Basalt

## Resumen

Mistral-5-Flash-IQ2_XXS-Basalt es una cuantizacion de un solo archivo, en formato Basalt, del modelo Mistral 5 Flash 422B-A24B (referenciado en la model card como NemoChonk-Flash-422B-A24B-Preview), un modelo de mezcla de expertos (MoE) de Mistral AI. El paquete lo publica el usuario Jarbas y esta pensado para el motor de inferencia Basalt, orientado a GPUs NVIDIA Blackwell (en concreto, una tarjeta de 32 GB con 96 GB de RAM y lectura del resto de pesos desde SSD).

La relevancia de esta version es practica: reduce un MoE de 422B parametros totales y 24B activos a una mezcla de expertos en 2 bits (IQ2_XXS) mas matrices densas en Q5_K, todo en un unico archivo de 133.1 GB. El objetivo es ejecutar un modelo de esa escala en una unica GPU de consumo high-end (RTX 5090) con desbordamiento a disco y RAM del sistema.

La model card advierte de dos condiciones importantes: ninguna release publica de Basalt ejecuta el archivo (requiere el codigo de un pull request concreto del repositorio TecnicoTigre/my-basalt) y no hay todavia comparacion de calidad frente al modelo original. La licencia es la Mistral 5 Ecosystem Open-Weight License, que exige licencia separada a某些 empresas, por lo que hay que revisarla antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer (heredada del modelo base; no se detalla en la model card) |
| Parametros totales | 422B (segun el nombre del modelo base: NemoChonk-Flash-422B-A24B) |
| Parametros activos | 24B (segun el nombre del modelo base) |
| Longitud de contexto | 131.072 tokens (parametro `--max-context 131072` en el ejemplo de arranque) |
| Tipos de cuantizacion | Expertos enrutados en IQ2_XXS (2 bits); matrices densas grandes en Q5_K; KV cache en FP8 |
| Idiomas soportados | No disponible (la model card muestra pruebas de generacion en ingles y portugues, sin listado oficial) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt (archivo unico `Mistral-5-Flash-IQ2_XXS-Q5K.basalt`) |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Tamano del archivo | 133.1 GB (123.9 GiB) |
| SHA-256 | `f37542d9225e08716955836c4316711ac1d6431550425e756d224344e715b344` |
| Libreria | basalt |
| Pipeline | text-generation |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Relacion con el base | quantized |
| Descargas | 0 |
| Likes | 0 |
| Creado | 2026-12-28T21:35:54Z |
| Actualizado | 2026-12-28T22:05:28Z |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 422B parametros totales y 24B activos por token, segun la nomenclatura del repositorio base. Esta ficha no documenta la arquitectura interna (atencion, capas, numero de expertos, dimensiones) ni los datos de entrenamiento: numero de tokens, composicion del dataset o uso de RLHF/DPO son no disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion y empaquetado. Los expertos enrutados provienen del archivo IQ2_XXS de Xylolabs (NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF); esta version conserva esos valores de 2 bits refinados y solo reordena los tensores. El resto de pesos se toman de la release de Mistral como BF16 y las matrices densas grandes se cuantizan a Q5_K sin matriz de importancia. Todo se empaqueta en un unico archivo Basalt, un motor de inferencia para GPUs NVIDIA Blackwell que admite desbordamiento a RAM y lectura de pesos desde SSD para las partes que no caben en la VRAM. Para ejecutar el archivo hace falta el codigo del pull request 2 de TigreGotico/my-basalt, que no esta en ninguna release publica de Basalt. La model card declara que la pagina y el codigo que genera y ejecuta el archivo fueron escritos por un modelo de IA sin revision humana.

## Capacidades

- Generacion de texto en el contexto de un modelo de chat/instrucciones de Mistral AI (no se documentan detalles de la variante base mas alla del nombre).
- Razonamiento y generacion de codigo: la model card incluye pruebas de "escribir codigo", "escribir prosa en ingles" y "escribir en portugues".
- Llamada a herramientas y uso en agentes: la evaluacion incluida se hizo con un test de agente con llamadas reales a herramientas y scripts de verificacion, asi que la variante base admite function calling en ese escenario.
- Manejo de prompts largos: el ejemplo de arranque fija 131.072 tokens de contexto y la model card mide la lectura de un prompt de 15.062 tokens.
- Multilingue parcial demostrado: generacion en ingles y portugues; no hay lista oficial de idiomas.
- Servidor con API compatible con OpenAI y con API compatible con Anthropic.

## Casos de uso

- Autoalojamiento de un MoE de gran escala en una unica RTX 5090: el modelo esta disenado para correr en una tarjeta de 32 GB con 96 GB de RAM y lectura de pesos desde SSD, lo que permite usar un 422B/24B activos en estacion de trabajo sin cluster.
- Asistente de codigo en local con contexto largo: con 131.072 tokens de ventana se pueden cargar repositorios medianos y mantener conversaciones de refactoring; la model card reporta 40 tokens/s escribiendo codigo en una RTX 5090.
- Redaccion de texto en varios idiomas: rendimiento medido de 43 tokens/s en ingles y 46 tokens/s en portugues, suficiente para generacion interactiva en un puesto de trabajo.
- Agentes con llamadas a funciones: la evaluacion de la model card usa scripts de verificacion sobre llamadas reales a herramientas, con 7 de 10 tareas dificiles y 19 de 20 tareas normales resueltas en esa configuracion.
- Sustitucion de API externas por endpoint compatible con OpenAI o Anthropic: el servidor Basalt expone ambas interfaces, por lo que puede colocarse detras de aplicaciones que ya hablan esos protocolos sin cambiar el cliente.
- Analisis de documentos y prompts de miles de tokens: la lectura de un prompt de 15.062 tokens a 1.401 tokens/s reduce el coste de prefill en tareas de extraccion o resumen sobre entradas largas.
- Laboratorio de evaluacion de cuantizacion de 2 bits: comparar IQ2_XXS en expertos con Q5_K en densas frente al modelo BF16 original en pruebas propias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni equivalentes; solo reporta velocidad y un test propio de agente.

Velocidad medida (media de dos ejecuciones, una peticion, RTX 5090 con 96 GB de RAM a 3600 MT/s, build anterior a la ultima fusion con el Basalt upstream):

| Prueba | Tokens por segundo |
|---|---:|
| Escribir codigo | 40 |
| Escribir prosa en ingles | 43 |
| Escribir en portugues | 46 |
| Leer un prompt de 15.062 tokens | 1.401 |

Calidad en test de agente con llamadas reales a herramientas y verificacion por scripts, en la misma tarjeta:

| Modelo | Tareas dificiles (de 10) | Tareas normales (de 20) |
|---|---:|---:|
| Este archivo | 7 | 19 |
| Mistral 5 Nano, 4 bits | 9 | 20 |

Uno de los tres fallos en tareas dificiles fue por agotar el contexto. La model card anade que Mistral 5 Nano es tambien mucho mas rapido en esa maquina.

## Requisitos de hardware

- VRAM: 32 GB de GPU, segun la model card la variante esta hecha para una tarjeta de 32 GB; la tarjeta utilizada en las pruebas es una RTX 5090 (32 GB).
- RAM del sistema: 96 GB (los datos que no caben en VRAM se leen desde RAM y SSD); el ejemplo de arranque reserva 4096 MiB de RAM (`--ram-reserve-mib 4096`).
- Almacenamiento: SSD rapido, porque el archivo pesa 133.1 GB (123.9 GiB) y parte de los pesos se leen de disco durante la inferencia.
- GPU recomendadas: NVIDIA Blackwell con 32 GB o mas (RTX 5090 en las pruebas). No hay datos para A100, H100 ni otras generaciones; Basalt esta orientado a Blackwell.
- Opciones de despliegue: motor Basalt compilado desde el pull request 2 de TigreGotico/my-basalt, con el comando `bin/basalt serve Mistral-5-Flash-IQ2_XXS-Q5K.basalt --max-context 131072 --kv fp8 --ram-reserve-mib 4096`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en una RTX 5090 con 96 GB de RAM a 3600 MT/s; 40 tokens/s escribiendo codigo, 43 en ingles, 46 en portugues y 1.401 tokens/s leyendo un prompt de 15.062 tokens.
- Sistema operativo: Linux x64, unica plataforma probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-IQ2_XXS-Basalt (este) | 422B totales / 24B activos, expertos en 2 bits | 131.072 tokens | 7/10 dificiles y 19/20 normales en test de agente; 40-46 tokens/s; 1.401 tokens/s de prefill | Mistral 5 Ecosystem Open-Weight License | 0 descargas, 0 likes, requiere codigo de un PR |
| Mistral 5 Nano 4-bit | No disponible | No disponible | 9/10 dificiles y 20/20 normales en el mismo test de agente; mas rapido en la misma tarjeta | No disponible | Usado como referencia en la model card |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B totales / 24B activos | No disponible | No disponible (no hay comparacion publicada en esta ficha) | Mistral 5 Ecosystem Open-Weight License | Repositorio base referenciado |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF | 422B totales / 24B activos, IQ2_XXS | No disponible | No disponible | No disponible | Repositorio publico; origen de los expertos enrutados |

## Limitaciones y advertencias

- Solo texto: la model card indica explicitamente que el archivo no tiene componente de vision.
- Una sola tarjeta y sin adaptadores (LoRA y similares no soportados segun la model card).
- Plataforma probada unicamente Linux x64 con RTX 5090; sin datos para otras GPU ni sistemas operativos.
- No hay ninguna release publica de Basalt que ejecute el archivo: hace falta compilar el codigo del pull request 2 de TigreGotico/my-basalt.
- No hay comparacion de calidad con el modelo original (BF16); la unica referencia es un test de agente propio, no reproducible con datos publicados.
- Cuantizacion agresiva: expertos en 2 bits IQ2_XXS y matrices densas en Q5_K sin matriz de importancia, lo que implica perdida de precision no cuantificada frente al BF16 original; hay que evaluarla en el caso de uso concreto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion de 2 bits, la degradacion puede ser mayor en tareas de razonamiento, matematicas o codigo que en generacion de texto libre.
- Uso comercial restringido: la Mistral 5 Ecosystem Open-Weight License es "other" y exige licencia separada a algunas empresas; hay que leer `LICENSE.md` antes de cualquier despliegue comercial. Se requiere atribucion: 2026 - Mistral.
- La model card declara que tanto la pagina como el codigo estan escritos por un modelo de IA y sin revision humana; conviene auditar el codigo y el formato del archivo antes de produccion.
- Rendimiento dependiente de la memoria: al leer desde SSD y RAM, la latencia puede degradarse si el disco o la RAM no sostienen el ancho de banda; los 96 GB de RAM a 3600 MT/s son un requisito de hecho.
- Datos de idiomas y parametros: los 422B/24B se deducen del nombre del modelo base y los idiomas no tienen listado oficial.
- Repositorio sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jarbas/Mistral-5-Flash-IQ2_XXS-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Archivo IQ2_XXS de expertos (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Codigo necesario para ejecutar el archivo (PR 2): https://github.com/TigreGotico/my-basalt/pull/2
- Licencia: `LICENSE.md` en el repositorio del modelo (https://huggingface.co/Jarbas/Mistral-5-Flash-IQ2_XXS-Basalt/blob/main/LICENSE.md)
