# Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-24GB-MLX

## Resumen

Muse-Glimmer-1.5-30B-oQ4e-24GB-MLX es una cuantizacion en 4 bits del checkpoint BF16 de Muse-Glimmer-1.5-30B (familia meta-models), publicada por el usuario Avifenesh en formato MLX para ejecucion local en Apple Silicon. El objetivo declarado del autor es que el modelo quepa en un Mac de 24 GB de memoria unificada dejando espacio para conversaciones largas y para un asistente de decodificacion especulativa (DFlash2/G128). Los pesos cuantizados ocupan 16,97 GB, incluida la torre de vision, dentro de un repositorio de 17,0 GB.

El modelo es multimodal de tipo image-text-to-text, con torre de vision, tokenizer, processor y plantilla de chat incluidos. La cuantizacion combina oQ4e calibrado (pesos afines de 4 bits en grupos de 64) en las proyecciones del modelo de lenguaje y GPTQ de 4 bits en grupos de 32 en las 300 proyecciones cuantizadas de la torre de vision; el proyector y los tensores de normalizacion conservan su precision original. La longitud de contexto verificada por la receta es de 262.144 tokens, incluyendo historial, esquemas de herramientas e imagenes.

Es relevante porque demuestra un flujo reproducible de cuantizacion y despliegue local para un modelo de 30B multimodal en hardware de consumo Apple, con mediciones de decode reportadas (hasta 33,84 tokens/s en codigo Python corto y 18,48 tokens/s en prosa corta) y un instalador que verifica el motor, los pesos y el asistente. La licencia declarada en el repositorio es Apache 2.0, aunque el autor incluye tambien la licencia original y una politica de uso del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; transformer multimodal image-text-to-text con torre de vision y proyector (deducido de los componentes descritos: 300 proyecciones cuantizadas en la torre de vision, proyector y normalizaciones) |
| Parametros totales | 30B nominales segun el nombre del modelo y el modelo base; el recuento no esta verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (verificado por la receta, incluyendo historial, esquemas de herramientas e imagenes) |
| Tipos de cuantizacion | 4 bits: oQ4e calibrado en grupos de 64 para proyecciones del modelo de lenguaje; GPTQ 4 bits en grupos de 32 para las 300 proyecciones cuantizadas de la torre de vision; proyector y normalizaciones en su precision original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (se incluyen la licencia original y la politica de uso del modelo base) |
| Formato de pesos | MLX safetensors (4 shards), 16,97 GB de pesos; repositorio de 17,0 GB |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente el proceso de cuantizacion, no la arquitectura interna ni el entrenamiento del modelo base. El checkpoint original es BF16 (commit 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa del repositorio meta-models/Muse-Glimmer-1.5-30B) y esta cuantizado para MLX con dos esquemas distintos: oQ4e calibrado con pesos afines de 4 bits y tamano de grupo 64 en las proyecciones del modelo de lenguaje, y GPTQ de 4 bits con tamano de grupo 32 en las 300 proyecciones cuantizadas de la torre de vision. El proyector y los tensores de normalizacion mantienen la precision almacenada original. El paquete incluye tokenizer, processor y plantilla de chat.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones de arquitectura propias del base. La principal innovacion de esta publicacion es el propio esquema de cuantizacion y la receta de despliegue asociada: la cuantizacion esta calibrada y sus disenos de proyeccion estan orientados a la GPU paravirtualizada de Apple (M6 virtual con limite de memoria cableada de 20.480 MiB). El autor advierte de que existe otra publicacion oQ4e con precision mixta y distinto tamano de grupo, y que sus pesos y caches de prefijo deben mantenerse separados.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262.144 tokens, incluyendo historial de conversacion.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), mediante torre de vision integrada.
- Cumplimiento de esquemas de herramientas dentro del contexto (tool schemas se contabilizan en la longitud de entrada de 262.144 tokens).
- Razonamiento configurable: la receta menciona un modo de razonamiento bajo ("low reasoning") usado en las mediciones y una asignacion de salida independiente para razonamiento y respuesta.
- Decodificacion especulativa mediante un asistente separado (DFlash2/G128, publicado como Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128).
- Generacion de codigo y de prosa (medida en Python corto y texto corto).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de programacion local en Mac: el modelo genera codigo Python y funciona con decodificacion greedy a temperatura 0, con tasas de 33,8 tokens/s en fragmentos cortos de codigo, lo que permite un bucle interactivo en un portatil de 24 GB sin depender de la nube.
- Analisis de capturas y documentos con texto: la torre de vision incluida permite pasar imagenes junto a instrucciones en el mismo prompt, util para extraer informacion de capturas de pantalla o diagramas en herramientas internas.
- Conversaciones largas con historial extenso: la ventana de 262.144 tokens admite mantener dias de historial, esquemas de herramientas e imagenes en una misma sesion, siempre reservando margen para razonamiento y respuesta.
- Agentes con llamadas a herramientas: los esquemas de herramientas se validan contra el limite de 262.144 tokens del prompt, permitiendo agentes con varios conjuntos de herramientas definidos simultaneamente.
- Evaluacion offline y prototipado en investigacion: al ser una cuantizacion MLX con receta reproducible e instalador que verifica motor y pesos, sirve para experimentar con modelos multimodales de 30B en un equipo de investigador sin GPU dedicada.
- Despliegue con servidor compatible OpenAI: `serve.sh` levanta un endpoint en `http://127.0.0.1:8026/v1` que sirve el nombre `glimmer15`, integrable en clientes que hablan la API de OpenAI en local.
- Aceleracion mediante asistente especulativo: con el asistente INT4 G128 descargado aparte, se puede medir la ganancia de decodificacion especulativa frente al camino greedy en el mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas mediciones reportadas son tasas de decodificacion en un invitado Apple M6 virtual con 24 GiB y limite de memoria cableada de 20.480 MiB, en una conversacion con dos seguimientos, decodificacion greedy y razonamiento bajo:

| Escenario | Mejor valor | Mediana de tres ejecuciones |
|---|---|---|
| Python corto | 33,84 tokens/s | 33,74 tokens/s |
| Prosa corta | 18,48 tokens/s | 18,47 tokens/s |

No hay datos de MMLU, HumanEval, GSM8K ni de tareas de vision en la informacion proporcionada.

## Requisitos de hardware

- Memoria: los pesos ocupan 16,97 GB; el objetivo declarado es un Mac con 24 GB de memoria unificada, dejando margen para el contexto KV y el asistente.
- Hardware de referencia: Apple Silicon con macOS 15 o superior, Git y uv. Las mediciones se hicieron en un Apple M6 virtual con 24 GiB y un limite de memoria cableada de 20.480 MiB.
- GPU dedicadas (A100, H100, RTX 4090): no aplican; el formato es MLX, especifico de Apple Silicon.
- Cabida en GPU de consumo: si, en equipos Apple con 24 GB de memoria unificada o superior, segun las mediciones del autor.
- Despliegue: motor oMLX mediante el repositorio glimmer15-mac-recipe (`./q24/install.sh` y `./q24/serve.sh`), servidor en `http://127.0.0.1:8026/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 33,84 tokens/s en Python corto y 18,48 tokens/s en prosa corta (mejor valor, greedy, low reasoning); latencia no disponible.
- Asistente de decodificacion especulativa: descarga separada (Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128); su coste de memoria no esta detallado.
- Discos y memoria: el autor indica que la memoria disponible y el espacio en SSD determinan lo que cabe; la longitud de entrada maxima practica es menor que 262.144 tokens porque hay que reservar salida para razonamiento y respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Notas |
|---|---|---|---|---|---|
| Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-24GB-MLX | 30B nominales (sin verificar) | 262.144 tokens | MLX safetensors, 4 bits (oQ4e g64 + GPTQ g32 en vision) | Apache 2.0 | Objetivo 24 GB Mac; 16,97 GB de pesos |
| Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX | 30B nominales (sin verificar) | No disponible | MLX safetensors, oQ4e con precision mixta y otro tamano de grupo | Apache 2.0 | El autor recomienda separar pesos y caches de prefijo |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 30B nominales (sin verificar) | No disponible en la informacion | BF16 | Licencia original del modelo base + politica de uso | Checkpoint de partida de la cuantizacion |
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128 | No disponible | No disponible | MLX, INT4, grupo 128 | No disponible | Asistente especulativo, no es un modelo completo alternativo |

No se dispone de datos de rendimiento comparativos con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El recuento de parametros de 30B no esta verificado en los metadatos; no se deben inferir tamano de pesos o VRAM a partir de el.
- La cuantizacion a 4 bits introduce perdida de precision frente al checkpoint BF16; no hay evaluacion publicada del impacto en calidad (ningun benchmark en la informacion disponible).
- Las tasas de decodificacion reportadas corresponden a un unico entorno (Apple M6 virtual, 24 GiB, limite cableado de 20.480 MiB, greedy, razonamiento bajo); no son extrapolables a otros equipos ni a generacion con muestreo.
- El generador usa muestreo por defecto; para reproducir las mediciones hay que enviar temperatura 0.
- Los disenos de proyeccion personalizados estan orientados a la GPU paravirtualizada de Apple; el comportamiento en otro hardware Apple no esta documentado.
- Los dos releases oQ4e (este y el de precision mixta) no son intercambiables: el autor exige mantener pesos y caches de prefijo separados, con riesgo de fallos silenciosos si se mezclan.
- El asistente especulativo es una descarga aparte y no esta incluido en el repositorio.
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 convive con la licencia original y la politica de uso del modelo base incluidas en el repositorio; hay que revisar ambas antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de terceros ni soporte comunitario documentado.
- La longitud de 262.144 tokens es el limite de entrada verificado; hay que reservar margen para razonamiento y respuesta, por lo que la entrada efectiva es menor.
- Requiere macOS 15 o superior y Apple Silicon; no hay soporte para CUDA ni para ejecucion en CPU generica.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-24GB-MLX
- Modelo base (checkpoint BF16): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Otro release oQ4e: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX
- Asistente G128: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128
- Repositorio de receta y mediciones: https://github.com/avifenesh/glimmer15-mac-recipe/tree/main/q24
