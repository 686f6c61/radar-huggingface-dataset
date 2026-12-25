# N71-AE/MODL-25M

## Resumen

MODL-25M es un modelo de lenguaje de investigación de pesos abiertos desarrollado por N71-AE, orientado a la generación de texto en inglés y árabe (incluido el dialecto emiratí). Su propuesta no es competir en escala, sino estudiar la combinación de varias técnicas arquitectónicas en un mismo modelo compacto: profundidad mediante transformer con bucles (looped transformer), memoria N-grama descargada a flash (Engram), anchura de FFN dinámica (Matformer) y adaptadores LoRA intercambiables en caliente.

El modelo declara 25,76 millones de parámetros activos en el backbone más 16,78 millones de parámetros en tablas Engram descargadas a flash, para un total de 42,54 millones. Se distribuye con pesos en safetensors y variantes GGUF para `llama.cpp` bajo la arquitectura `modl1`, además de un harness en Rust puro para Android. La licencia es GPL-3.0.

Su relevancia actual es acotada pero concreta: es un banco de pruebas reproducible para arquitecturas eficientes en el borde (edge-AI), con evaluación pública en `lm-evaluation-harness` y mediciones de velocidad en CPU de escritorio, y con adaptadores LoRA especializados de 3,05 MiB para tareas de filtrado y seguridad de mensajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) + memoria N-grama Engram descargada a flash + FFN de anchura dinamica (Matformer) + adaptadores LoRA |
| Parametros totales | 42,54 M (25,76 M activos en backbone + 16,78 M en tablas Engram descargadas a flash) |
| Parametros activos | 25,76 M |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_0 (variantes full y lite50); adaptadores LoRA en FP16 |
| Idiomas soportados | Ingles y arabe (incluido dialecto emirati) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors, GGUF (`modl1`), adaptadores LoRA |

## Arquitectura y entrenamiento

El backbone tiene 6 bloques físicos: 1 de entrada, 4 bloques compartidos que se ejecutan en bucle cuatro veces y 1 de salida, lo que da 18 capas efectivas. Las dimensiones son `d_model = 384` y `d_ff = 1536` en configuración completa o `768` en la variante lite. Usa GQA con proporción 6:2, RoPE, RMSNorm y SwiGLU. La memoria Engram se descarga a flash en dos puntos (tras la entrada y a mitad del bucle), lo que separa los parámetros activos de los almacenados.

El entrenamiento declarado es de 2,0 mil millones de tokens de preentrenamiento, una cifra muy por debajo de los modelos comparables (Pythia 14M y 31M se entrenaron con 300B; Ettin con 2T). No se detalla en la información disponible la composición del dataset ni si hubo RLHF o DPO. La innovación destacable es la combinación de profundidad efectiva vía bucles con memoria N-grama fuera de cómputo y adaptadores LoRA que, según el autor, se añaden sobre la base sin degradar la capacidad general.

## Capacidades

- Generación de texto en inglés y árabe, incluido el dialecto emiratí.
- Razonamiento y conocimiento general de nivel bajo, coherente con un modelo de 25,8 M de parámetros activos.
- Adaptadores LoRA especializados para clasificación y filtrado de mensajes: phishing bilingüe, estafas en emiratí, ataques homoglíficos adversarios, filtrado de mensajes en cinco clases, detección de ingeniería social multi-turno y enrutado de intención en cuatro clases.
- Navegación de ajustes en 18 clases mediante adaptador especializado.
- Ejecución nativa en `transformers`, en `llama.cpp` (GGUF `modl1`) y en un harness en Rust puro para Android.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de spam y phishing en mensajería: los adaptadores LoRA alcanzan F1 de 1,0000 con 0,0 % de falsos positivos en el conjunto de evaluación de phishing bilingüe, lo que permite desplegar un clasificador binario en dispositivo sin enviar mensajes a la nube.
- Detección de estafas en árabe emiratí: el adaptador específico obtiene F1 de 0,9600–0,9764 con 0,0 % de falsos positivos, útil para moderación en plataformas regionales donde los modelos multilingües grandes rinden peor en dialecto.
- Enrutado de intención en asistentes de voz o chat: el adaptador de router de cuatro clases logra 92,0–92,4 % de exactitud, suficiente para dirigir consultas a servicios especializados antes de invocar un modelo mayor.
- Navegación de ajustes en aplicaciones móviles: el adaptador de 18 clases alcanza 100,0 % en el conjunto de estrés y 84,0 % en el conjunto difícil, aplicable a asistentes de configuración offline en Android.
- Detección de ingeniería social multi-turno: con F1 de amenaza de 0,9692 en conversaciones de tres turnos, sirve como primera capa de moderación en chats.
- Clasificación de mensajes en dispositivos de bajos recursos: con 19–28 MiB activos y 32 MiB mapeados en memoria, el modelo cabe en un móvil o en un equipo sin GPU y procesa 1.204–1.944 tokens por segundo en decodificación sobre CPU x86 de escritorio.
- Investigación en arquitecturas eficientes: el modelo permite reproducir y comparar looped transformers, Engram y Matformer en un mismo checkpoint con evaluación pública.

## Benchmarks y rendimiento

Evaluación zero-shot con `lm-evaluation-harness` y Bits-per-Byte congelado sobre 150 documentos no vistos en seis dominios.

| Benchmark | MODL-25M | Pythia 14M | Pythia 31M | Ettin 17M | Ettin 32M | DataDecide DCLM 20M | DataDecide Edu 20M | Ettin 68M |
|---|---|---|---|---|---|---|---|---|
| Parametros activos | 25,8M | 14,1M | 30,5M | 16,9M | 32,1M | 28,8M | 28,8M | 68,5M |
| Tokens de preentrenamiento | 2,0B | 300B | 300B | 2T | 2T | 1,9B | 1,9B | 2T |
| PIQA (mayor mejor) | 57,5 | 56,6 | 57,2 | 57,3 | 57,4 | 57,9 | 58,0 | 61,1 |
| ARC-Easy (mayor mejor) | 41,8 | 34,1 | 36,7 | 32,3 | 33,2 | 38,6 | 44,6 | 35,9 |
| SciQ (mayor mejor) | 62,6 | 50,1 | 60,1 | no disponible | no disponible | 56,8 | 64,7 | no disponible |
| HellaSwag (mayor mejor) | 27,4 | 26,3 | 27,2 | 26,6 | 28,4 | 26,3 | 27,0 | 31,9 |
| WinoGrande (mayor mejor) | 50,9 | 51,8 | 48,6 | 48,5 | 51,5 | 50,4 | 50,9 | 50,7 |

| Bits-per-Byte (menor mejor) | MODL-25M | Pythia 14M | Pythia 31M | Ettin 17M | Ettin 32M | DataDecide DCLM 20M | DataDecide Edu 20M | Ettin 68M |
|---|---|---|---|---|---|---|---|---|
| 4 dominios EN/Tech | 0,875 | 1,333 | 1,201 | 1,095 | 0,993 | 1,320 | 1,398 | 0,899 |
| Arabe MSA | 0,675 | 1,545 | 1,446 | 1,572 | 1,482 | 1,859 | 1,915 | 1,375 |
| Dialecto emirati | 1,209 | 1,819 | 1,782 | 1,793 | 1,734 | 1,981 | 2,045 | 1,677 |
| Media 6 dominios | 0,897 | 1,449 | 1,339 | 1,291 | 1,198 | 1,520 | 1,592 | 1,108 |

Rendimiento de inferencia en CPU de escritorio (AMD Ryzen 9 7900X3D, 4 hilos, sin GPU, `llama-bench`):

| Variante GGUF | Tamano | Activo / descargado | Prompt pp512 | Decode tg128 |
|---|---|---|---|---|
| q8_0 (recomendada) | 60,0 MiB | ~28 MiB / 32 MiB mmap | 3.724 tok/s | 1.204 tok/s |
| q4_0 | 53,8 MiB | ~22 MiB / 32 MiB mmap | 5.621 tok/s | 1.622 tok/s |
| lite50 q8_0 | 54,6 MiB | ~23 MiB / 32 MiB mmap | 6.381 tok/s | 1.733 tok/s |
| lite50 q4_0 | 50,9 MiB | ~19 MiB / 32 MiB mmap | 7.869 tok/s | 1.944 tok/s |

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; en CPU usa entre 19 y 28 MiB de memoria activa más 32 MiB mapeados en memoria para las tablas Engram.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU y ejecución en el borde. Cualquier GPU con más de 1 GB de VRAM lo ejecuta sin problema, pero no se han publicado mediciones en GPU.
- Cabe en cualquier GPU de consumo y en móviles Android mediante el harness en Rust del autor.
- Opciones de despliegue: `transformers` de Hugging Face, `llama.cpp` con arquitectura `modl1` (GGUF), y el harness y aplicación Android en Rust puro del repositorio del autor.
- Latencia y throughput: 1.204 tok/s en decodificación con q8_0 y 1.944 tok/s con lite50 q4_0 sobre CPU x86 de escritorio con 4 hilos; no hay datos de latencia en móvil ARM.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| MODL-25M | 25,8M (+16,8M Engram) | no disponible | GPL-3.0 | Hugging Face, GGUF, Android | Mejor BPB en arabe MSA y emirati; PIQA 57,5 |
| Pythia 14M | 14,1M | no disponible | Apache-2.0 | Hugging Face | Entrenado con 300B tokens; PIQA 56,6 |
| Pythia 31M | 30,5M | no disponible | Apache-2.0 | Hugging Face | Entrenado con 300B tokens; PIQA 57,2 |
| Ettin 17M / 32M | 16,9M / 32,1M | no disponible | Apache-2.0 | Hugging Face | Entrenados con 2T tokens; PIQA 57,3 / 57,4 |
| DataDecide DCLM 20M | 28,8M | no disponible | no disponible | Hugging Face | Entrenado con 1,9B tokens; PIQA 57,9 |

MODL-25M iguala o supera a los modelos de tamaño similar en PIQA, ARC-Easy y SciQ pese a entrenarse con 2,0B tokens frente a los 300B de Pythia o los 2T de Ettin, y muestra una ventaja clara en Bits-per-Byte para árabe. La contrapartida es la licencia GPL-3.0 frente al Apache-2.0 de Pythia y Ettin, y la ausencia de datos de contexto.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con productos propietarios; revisar antes de uso comercial.
- Modelo de investigación con 25,8 M de parámetros activos y 2,0B tokens de entrenamiento: el conocimiento factual y el razonamiento son muy limitados; no es apto para generación abierta de calidad en producción.
- Riesgo alto de alucinación en generación libre; los benchmarks de generación (HellaSwag 27,4) son propios de un modelo de este tamaño.
- Longitud de contexto no documentada en la información disponible.
- Cobertura lingüística restringida a inglés y árabe (con dialecto emiratí); no hay evaluación en otras lenguas.
- Los buenos resultados en tareas de clasificación provienen de adaptadores LoRA especializados, no del modelo base; no deben extrapolarse a tareas fuera de las suites evaluadas.
- Las mediciones de velocidad son en CPU x86 de escritorio con 4 hilos; no hay datos publicados para móvil ARM ni para GPU.
- El recuento de parámetros está marcado como no verificado por Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/N71-AE/MODL-25M
- Repositorio del harness y aplicación Android en Rust: https://github.com/N71-AE/MODL-25M
