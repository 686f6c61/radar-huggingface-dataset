# measuredinstruments/bilmawen-e4b

## Resumen

BILMAWEN E4B (v0.1.0) es un modelo de traduccion y transliteracion centrado en dariya marroqui (codigo de idioma `ary`), desarrollado por Nathaniel Gibson y su equipo de agentes en Measured Instruments. Se construye como un fine-tuning con LoRA sobre `google/gemma-4-E4B-it` (revision `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`), una arquitectura multimodal image-text-to-text de Google, y traduce frases cortas de dariya a ingles, espanol y frances (y viceversa), ademas de convertir palabras y lineas entre escritura arabe y "Arabi" (alfabeto latino con digitos 3, 7 y 9, tambien llamado arabizi).

El modelo resuelve un problema practico poco cubierto: la dariya marroqui rara vez aparece en los corpus de los LLM generalistas, y su representacion escrita es inestable (arabe estandar, arabizi o mezcla). BILMAWEN E4B aprende ambas representaciones y permite cambiar entre ellas, lo que resulta util para normalizar texto, traducir contenido cotidiano y construir herramientas para hablantes de dariya. El repositorio publica el checkpoint fusionado en safetensors, el adaptador LoRA original (rank 16, solo decodificador de texto), cuantizaciones GGUF (bf16, Q6_K y Q4_K_M con importance matrix) y una receta para Ollama.

Es relevante ahora porque demuestra que un fine-tuning pequeno y de bajo coste sobre un modelo base abierto puede especializarse en un idioma de bajos recursos, y porque el autor publica de forma transparente sus limitaciones: las metricas miden cercania al curso de entrenamiento (Wakha), no correccion linguistica de dariya, y ninguna persona nativa ha revisado las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Gemma 4 E4B) con adaptador LoRA rank 16 solo en el decodificador de texto, fusionado en el checkpoint publicado |
| Parametros totales | No disponible (el recuento de parametros sin verificar; no se infiere tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa `-c 4096`) |
| Tipos de cuantizacion | bf16 (safetensors y GGUF sin perdida), Q6_K, Q4_K_M con importance matrix (imatrix generada con 2.000 filas de entrenamiento) |
| Idiomas soportados | ary (dariya marroqui), en, fr, es; dariya en escritura arabe y en arabizi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado, 15,9 GB), adaptador LoRA separado (140 MB), GGUF (bf16 14,9 GB, Q6_K 6,2 GB, Q4_K_M-imat 5,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal de Google con capacidad image-text-to-text. Sobre ese base se entrena un adaptador LoRA de rango 16 que afecta unicamente al decodificador de texto, y el checkpoint publicado en la raiz del repositorio es la fusion del LoRA en el base bf16. El adaptador original se conserva en `adapter/` como fuente de verdad.

El entrenamiento se realizo sobre el "curso de dariya de Wakha", una aplicacion de aprendizaje de idiomas. La model card advierte explicitamente de que el dariya del curso fue escrito en parte por autores no nativos y solo parcialmente revisado por un hablante nativo. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El modelo se entrena y evalua con decodificacion greedy (temperatura 0) y un system prompt fijo que define la tarea; para direcciones distintas de dariya a ingles, el prompt incluye una linea de tarea seguida de una linea en blanco y el texto.

## Capacidades

- Traduccion de frases cortas de dariya a ingles, espanol y frances, y viceversa.
- Transliteracion de palabras y lineas de dariya entre escritura arabe y arabizi (letras latinas con digitos 3, 7 y 9).
- Consulta del significado de palabras de dariya en espanol.
- Manejo de dariya escrito tanto en alfabeto arabe como en arabizi.
- Generacion de texto conversacional en el marco de la tarea (el base es image-text-to-text, aunque el LoRA solo adapta el decodificador de texto).
- Soporte de chat template con `enable_thinking=False` en el ejemplo de transformers.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo no documentadas en la informacion disponible.

## Casos de uso

- Normalizacion de texto de dariya: convertir mensajes escritos en arabizi a escritura arabe (o al reves) para alimentar bases de datos o motores de busqueda que esperan una representacion concreta; el modelo aprende ambas direcciones con exactitud reportada del 50,6-51,9 % (arabe a arabizi) y 73,2-75,6 % (arabizi a arabe) en palabras no vistas.
- Traduccion de contenido cotidiano para hablantes de dariya: traducir frases cortas de la vida diaria a ingles, espanol o frances para atencion al publico, formularios o comunicaciones; la direccion desde dariya obtiene chrF++ de 69,8-73,3 en test.
- Localizacion de interfaces y contenidos: generar versiones en dariya (en arabizi) de cadenas cortas en ingles, espanol o frances, usando las lineas de tarea que el modelo aprendio.
- Herramientas educativas de dariya: integrar el modelo en una app de aprendizaje para dar ejemplos de traduccion y transliteracion, dado que se entreno sobre el curso de Wakha.
- Procesamiento de redes sociales y mensajeria: detectar y normalizar arabizi en mensajes de usuarios marroquies antes de aplicar analisis de sentimiento o clasificacion.
- Asistencia a traductores humanos: generar borradores de traduccion o transliteracion que una persona nativa revisa, aprovechando la advertencia del autor de que ninguna salida ha sido validada por hablantes nativos.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (5,3 GB) y Q6_K (6,2 GB) permiten ejecutar el modelo en una GPU de consumo como la GTX 1080 citada en la model card, mediante Ollama o llama.cpp.

## Benchmarks y rendimiento

Las metricas publicadas miden cercania al curso de entrenamiento, no correccion linguistica de dariya. Las frases se evaluan con chrF++ (solapamiento de caracteres, 0-100), media de seis direcciones (dariya en arabizi hacia y desde ingles, espanol y frances), con una referencia por linea. Las palabras se evaluan con exact match %, en el orden "escritura arabe a arabizi / arabizi a escritura arabe", sobre palabras del curso reservadas con todas sus grafias enlazadas.

| Metrica | Resultado | Split | Que mide |
|---|---|---|---|
| Frases, media de seis direcciones | 62,67 | dev | cercania al curso |
| Frases, media de seis direcciones | 58,8 | test (visto una vez) | cercania al curso |
| Desde dariya: a ingles / espanol / frances | 73,3 / 69,8 / 72,4 | test (visto una vez) | cercania al curso |
| Hacia dariya (arabizi): desde ingles / espanol / frances | 44,8 / 45,8 / 46,7 | test (visto una vez) | cercania al curso |
| Palabras no vistas, arabe a arabizi / arabizi a arabe | 50,6 / 75,6 | dev | cercania al curso |
| Palabras no vistas, arabe a arabizi / arabizi a arabe | 51,9 / 73,2 | test (visto una vez) | cercania al curso |

La model card menciona una fila adicional "same test" que no aparece desarrollada en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, los tamanos de fichero publicados son 15,9 GB (safetensors bf16), 14,9 GB (GGUF bf16), 6,2 GB (Q6_K) y 5,3 GB (Q4_K_M-imat). A estos tamanos hay que anadir la memoria de contexto y overhead del runtime.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor indica que probo Ollama en Windows con una GTX 1080.
- Cabe en GPU de consumo: si, segun el autor, al menos con la GTX 1080 usando las cuantizaciones GGUF; el ejemplo de llama.cpp usa `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: transformers (checkpoint fusionado o base mas `adapter/`), Ollama (receta `Modelfile` con Q6_K y system prompt), llama.cpp (`llama-server` con `--jinja`), vLLM (comandos en `SERVE.md`, con lo probado y no probado documentado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia documentado es el propio modelo base, `google/gemma-4-E4B-it`, sobre el que se aplica el LoRA; no se publican metricas del base en dariya en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento en dariya | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BILMAWEN E4B | no disponible | no disponible | chrF++ 58,8 en test (media de seis direcciones, cercania al curso) | Apache 2.0 | Hugging Face, GGUF, Ollama, llama.cpp, vLLM |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas especializadas en dariya | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas miden cercania al curso de Wakha, no correccion de dariya; el dariya del curso fue escrito en parte por no nativos y solo parcialmente revisado por un hablante nativo.
- Ninguna persona nativa ha revisado las salidas del modelo y no existe un conjunto de test nativo; el autor recomienda verificar con un hablante de dariya cualquier contenido importante.
- El modelo esta disenado para frases cortas y cotidianas; no hay evidencia de rendimiento en textos largos, dominios tecnicos o generacion abierta.
- La direccion hacia dariya (desde ingles, espanol o frances) obtiene puntuaciones notablemente mas bajas (44,8-46,7) que la direccion desde dariya (69,8-73,3).
- El modelo se entreno y evaluo con decodificacion greedy (temperatura 0) y un system prompt concreto; desviarse de esa configuracion puede degradar el rendimiento.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero plausibles dado el entrenamiento sobre un corpus pequeno y parcialmente no nativo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google y se distribuye con su model card original (`GEMMA_4_MODEL_CARD.md`) y un fichero `NOTICE`; conviene revisar sus terminos antes de produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/measuredinstruments/bilmawen-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Ficheros de despliegue incluidos en el repositorio: `SERVE.md`, `Modelfile`, `RECIPE.json`, `checks/sha256.txt`
- Licencia y avisos incluidos en el repositorio: `LICENSE`, `NOTICE`, `GEMMA_4_MODEL_CARD.md`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
