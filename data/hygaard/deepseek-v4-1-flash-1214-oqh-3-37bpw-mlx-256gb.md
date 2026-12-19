# Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB

## Resumen

DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB es una cuantizacion de terceros (no oficial) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, preparada por el usuario Hygaard para ejecutarse en Apple Silicon mediante MLX y el runtime oMLX. El objetivo declarado es maximizar la precision retenida en un Mac de 256 GB de memoria unificada, dejando espacio suficiente para contextos largos.

El modelo base es un transformer de tipo MoE (mixture of experts) con capacidad multimodal de tipo image-text-to-text y decodificacion especulativa mediante MTP (multi-token prediction), segun las etiquetas del repositorio. La cuantizacion emplea el formato oQh v2 trellis a 3,37 bits por peso (excluyendo las tablas Engram), con 26 ficheros de pesos que suman 411,10 GiB, de los cuales 188,83 GiB corresponden a tablas y escalas Engram en FP8.

Su relevancia practica es que demuestra la viabilidad de servir un modelo MoE de gran escala con ventanas de contexto de hasta 1M de tokens en hardware de consumo de gama alta (Mac con 256 GB), con tasas de decodificacion superiores a 100 tokens/s en un solo flujo y capacidad de mantener cuatro flujos concurrentes de 1M de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (multi-token prediction) y componente Engram; multimodal image-text-to-text |
| Parametros totales | 258.314.847.266 (metadatos del Hub); 566.591.466.194 contabilizados en la cuantizacion (excluyendo Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M de tokens (probado con 1M en inferencia) |
| Tipos de cuantizacion | oQh v2 trellis a 3,37 bits por peso (excluyendo Engram); tablas Engram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX); 26 ficheros, 411,10 GiB en total |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas `moe` y `mtp` del repositorio, e incluye un componente denominado Engram cuyas tablas y escalas se mantienen en FP8 en esta conversion. La cuantizacion oQh v2 trellis reduce el resto de pesos a 3,37 bits por peso, lo que permite alojar el modelo completo en 256 GB de memoria unificada junto con cache de contexto para ventanas de hasta 1M de tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica destacable de esta ficha es la propia cuantizacion: el autor reporta una fidelidad de prediccion del 91,96% de coincidencia top-1 con el checkpoint original sobre 33.746 predicciones de siguiente token en 126 ejemplos, con un 96,60% en codigo y un 99,81% de coincidencia top-5 global. Cuando el modelo original asignaba al menos un 90% de probabilidad a su primera opcion, ambos modelos coincidieron en las 12.013 posiciones evaluadas.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contexto largo de hasta 1M de tokens.
- Razonamiento y escritura tecnica, con fidelidad de cuantizacion medida especificamente en categorias de razonamiento, prosa y escritura tecnica.
- Generacion de codigo, con la mayor fidelidad de cuantizacion reportada (96,60% top-1) y picos de decodificacion de hasta 187,09 tokens/s con MTP en prompts de Python.
- Generacion de JSON y llamadas a herramientas (tool calling), evaluada como categoria especifica de fidelidad (93,83% top-1).
- Capacidad multimodal image-text-to-text, segun el pipeline declarado en el Hub.
- Capacidades multilingues, evaluadas en la comparativa de fidelidad de cuantizacion (89,45% top-1).
- Decodificacion especulativa mediante MTP, que produce picos de velocidad en tareas de codigo.
- Ejecucion concurrente de multiples flujos: probado con 4 peticiones de 1M, 8 de 512K y 16 de 64K tokens.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac de 256 GB: el modelo mantiene un 96,60% de coincidencia top-1 con el original en codigo y alcanza picos de 187 tokens/s con MTP, lo que permite autocompletado y generacion de funciones en un flujo de trabajo interactivo sin depender de la nube.
- Analisis de repositorios completos: con 1M de tokens de contexto se puede cargar un codebase mediano y hacer preguntas sobre el, con una tasa de prefill de 1.413 tokens/s en un solo flujo a 1M y decodificacion de 108,7 tokens/s.
- Procesamiento de documentos largos y contratos: la ventana de 1M tokens permite ingerir expedientes completos; el modelo mantiene un 88,57% de fidelidad top-1 en prosa y un 88,87% en escritura tecnica frente al original.
- Agentes con tool calling: la categoria JSON y tool calls muestra un 93,83% de coincidencia top-1, adecuada para pipelines de agentes que invocan APIs y ejecutan pasos multi-turno.
- Atencion al cliente multi-turno: el modelo soporta conversaciones largas con 16 flujos concurrentes de 64K tokens (166,8 tokens/s combinados), util para servir varios usuarios simultaneamente en un solo Mac.
- Traduccion y tareas multilingues: la categoria multilingue reporta un 89,45% de fidelidad top-1, suficiente para tareas de traduccion y generacion multilingue en local.
- Prototipado de modelos multimodales: al ser image-text-to-text, permite experimentar con entradas de imagen y texto en un entorno local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica benchmarks de rendimiento de inferencia en un M5 Ultra con 256 GB, que se resumen a continuacion (tasas en tokens/s, medianas por peticion):

| Contexto | Flujos | Prefill por peticion | Prefill combinado | Decode por peticion | Decode combinado |
|---|---:|---:|---:|---:|---:|
| 8K | 1 | 2.473 | 2.473 | 102,3 | 102,3 |
| 8K | 4 | 482 | 1.681 | 33,6 | 142,0 |
| 64K | 1 | 2.604 | 2.604 | 105,6 | 105,6 |
| 64K | 8 | 240 | 1.784 | 16,0 | 150,2 |
| 64K | 16 | 121 | 1.906 | 11,1 | 166,8 |
| 256K | 1 | 2.856 | 2.856 | 98,1 | 98,1 |
| 512K | 1 | 2.713 | 2.713 | 121,2 | 121,2 |
| 512K | 8 | 216 | 1.726 | 16,7 | 99,4 |
| 1M | 1 | 1.413 | 1.413 | 108,7 | 108,7 |
| 1M | 4 | 269 | 1.075 | 24,0 | 94,3 |

El autor recomienda cuatro slots concurrentes para uso diario: duplicar de cuatro a ocho flujos solo aumento el decode combinado un 3,3%, mientras que la velocidad mediana por peticion cayo un 57%. El pico de decode en un solo flujo con MTP fue de 187,09 tokens/s en un prompt de Python de 1K con 8K de salida.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 411,10 GiB en disco; la ejecucion requiere un Mac con 256 GB de memoria unificada. El autor reporta picos de uso del 95-96% de la memoria unificada en oMLX.
- GPU recomendadas: Apple Silicon de gama alta con 256 GB (probado en M5 Ultra). No esta soportado en GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en GPU de consumo: no en el sentido habitual; requiere un Mac con 256 GB de memoria unificada, no cabe en RTX 4090 ni en configuraciones de 24-48 GB.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior (el formato oQh v2 trellis requiere esa version). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato oQh/MLX.
- Latencia y throughput: prefill de 1.413-2.868 tokens/s por peticion segun contexto; decode de 98-121 tokens/s en un flujo; decode combinado de hasta 166,8 tokens/s con 16 flujos de 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX (esta ficha) | 258,3B (metadatos Hub) | Hasta 1M | MLX/oQh, Mac 256 GB | MIT | Hugging Face, 599 descargas |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | Checkpoint original, requiere hardware de datacenter | no disponible | Hugging Face (deepseek-ai) |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | MLX, safetensors | MIT (heredada) | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros no oficial: el autor es Hygaard, no DeepSeek. La fidelidad respecto al original es del 91,96% top-1 global, con un 8,04% de discrepancias en la siguiente prediccion de token; en categorias como prosa y multilingue baja al 88,57% y 89,45% respectivamente.
- Requiere oMLX 0.8.6rc2 o posterior por el formato oQh v2 trellis; no funciona en otros runtimes MLX ni en ecosistemas fuera de Apple Silicon.
- Requiere un Mac con 256 GB de memoria unificada; el uso de memoria alcanza el 95-96%, lo que deja poco margen para otras aplicaciones.
- El numero de parametros reportado en los metadatos del Hub (258,3B) difiere del contabilizado en la cuantizacion (566,6B excluyendo Engram); conviene verificar la arquitectura real del modelo base antes de planificar despliegues.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- La licencia MIT del repositorio de cuantizacion no garantiza que el modelo base tenga la misma licencia; debe verificarse la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- Riesgo de alucinacion no evaluado en la informacion disponible; la cuantizacion a 3,37 bits puede amplificar errores en tareas de razonamiento (90,95% top-1) y dialogo multi-turno (90,06% top-1).
- El rendimiento reportado corresponde a un M5 Ultra concreto; en otros chips Apple Silicon las tasas pueden variar significativamente.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision concreta del modelo base citada por el autor: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Runtime oMLX 0.8.6rc2: https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
- Grafica de throughput por contexto: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB/resolve/main/charts/1214-lines-8k.png
- Grafica de barras de throughput: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-oQh-3.37bpw-MLX-256GB/resolve/main/charts/1214-bars-8k.png
