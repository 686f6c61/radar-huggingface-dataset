# Cheolhwilee/realtime-mlx-4bit

## Resumen

Realtime MLX 4-bit es una conversión comunitaria no oficial de la pila de voz en tiempo real de Fish Audio para Apple Silicon, empaquetada en formato MLX Safetensors con cuantización afín de 4 bits. Integra tres componentes de distintos modelos base: el Thinker de Realtime1-Mini (un MoE de 35B de clase con 40 capas, 30 de ellas de atención lineal y 10 de atención completa, que enruta 8 de 256 expertos por token), el detector de turnos ATD y el modelo de síntesis de voz S2 Pro. El objetivo es permitir conversación de voz bidireccional en streaming en local, con detección de turno y capacidad de interrumpir al asistente mientras habla, en mandarín e inglés.

La relevancia de esta ficha radica en que demuestra una técnica de despliegue: cuantización selectiva por componente (4 bits en proyecciones principales, 8 bits en embeddings de S2 Pro, BF16 en el codificador de audio del Thinker y en los parámetros de enrutamiento y normalización), más un cabezal de predicción multi-token (MTP) de 465 MiB que actúa como modelo borrador para decodificación especulativa. Según el autor, esto reduce el pico de memoria de MLX de 36,84 GiB a 25,88 GiB (-29,8 %) y eleva el throughput de decodificación de texto un 27,3 % en respuestas largas en chino y un 21,1 % en explicaciones en inglés.

El repositorio ocupa 28,5 GB y requiere Apple Silicon con Metal; el autor recomienda 64 GB de memoria unificada y 50 GiB de disco libres. No es un modelo autónomo cargable con `from_pretrained()`: necesita el cliente privado del autor, con acceso restringido en GitHub, para orquestar los cuatro grupos de ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: MoE con atención lineal y completa (Thinker) + detector de turnos (ATD) + modelo de síntesis de voz (S2 Pro) |
| Parametros totales | No disponible (el Thinker se describe como "35B 级 MoE"; no se publica el recuento exacto del conjunto) |
| Parametros activos | 8 de 256 expertos enrutados por token en el Thinker (valor absoluto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afín (grupo 64) en proyecciones principales; 8 bits en embeddings de S2 Pro; BF16 en codificador de audio del Thinker, `fc`, normalización y parámetros de enrutamiento; códec de audio a precisión original; MTP en Q4 mixto |
| Idiomas soportados | Chino mandarín (zh), inglés (en) |
| Licencia | `fish-audio-community-and-research` (licencia "other", uso comunitario y de investigación, no comercial) |
| Formato de pesos | MLX Safetensors (23 ficheros de runtime, repartidos en 4 grupos) |
| Entrada de audio | 16 kHz |
| Vocabulario | 252.288 entradas completas; tabla candidata zh/en de 95.658 entradas |
| Capas del Thinker | 40 (30 de atención lineal, 10 de atención completa) |
| Plataforma | Apple Silicon, macOS, Metal; librería MLX (probado con MLX 0.32.5) |
| Tamano del repo | 28,5 GB (26,50 GiB de ficheros de modelo) |

## Arquitectura y entrenamiento

El componente principal es el Thinker de Realtime1-Mini, un transformer con mezcla de expertos de 40 capas en el que 30 capas usan atención lineal y 10 usan atención completa, con enrutamiento top-8 sobre 256 expertos por token. Esta combinación busca reducir el coste cuadrático de la atención en contextos de streaming de audio sin renunciar a capas de atención completa para la recuperación de información global. El Thinker incluye además un codificador de audio que procesa la entrada a 16 kHz y que se almacena en BF16 en el repositorio, aunque el cliente lo cuantiza a Q4 al cargarlo.

Sobre esa base se añaden dos piezas: el cabezal MTP (predicción multi-token), extraído del decimocuarto shard original y cuantizado en Q4 mixto con `fc`, normalización y parámetros de enrutamiento en BF16, que se usa como borrador en decodificación especulativa con K=1 token por ronda; y el módulo ATD, cuyas capas lineales se cuantizan a Q4 y cuya tabla de embeddings se recorta a 13 filas, las necesarias para la detección de turnos. El tercer componente es S2 Pro, convertido desde la versión MLX de 8 bits a Q4F4, con el códec de audio original de 1,74 GiB sin recuantizar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en los modelos base. Tampoco se documenta el proceso de cuantización más allá de los detalles de grupo y precisión por componente. La innovación destacable es de despliegue, no de entrenamiento: la cuantización selectiva por componente y el uso del MTP como borrador especulativo, con reducciones de peso del 75,5 % en ATD, 71,1 % en el MTP y 41,8 % en S2 Pro respecto a sus referencias.

## Capacidades

- Conversación de voz bidireccional en tiempo real en mandarín e inglés, con detección de turno integrada (módulo ATD).
- Interrupción del asistente mientras habla (barge-in), gestionada por el cliente y el detector de turnos.
- Síntesis de voz en streaming mediante S2 Pro, que genera audio mientras el Thinker produce texto.
- Decodificación especulativa con MTP para acelerar la generación de texto del Thinker.
- Procesamiento de entrada de audio a 16 kHz mediante el codificador de audio del Thinker.
- Integración con herramientas del cliente: consultas de clima, noticias, búsqueda web y lectura de aplicaciones y volumen de macOS (según los comandos de autodiagnóstico documentados).
- Modo de traza de turnos y modo offline con pruebas sintéticas sin micrófono.
- No se documentan capacidades de visión, tool calling genérico, agentes multi-paso ni razonamiento explícito más allá de lo que aporte el Thinker base.

## Casos de uso

- Asistente de voz local en macOS: el cliente del autor expone un panel web en `http://127.0.0.1:8765` donde se selecciona el dispositivo de audio y se inicia la conversación; el modelo gestiona la entrada de micrófono, la detección de turno y la respuesta hablada sin salir del equipo.
- Prácticas de conversación con interrupciones: el detector ATD y el soporte de barge-in permiten entrenar o evaluar diálogos donde el usuario corrige al asistente a mitad de respuesta (por ejemplo, pedir "cámbialo a una frase" tras una explicación larga), un escenario habitual en idiomas.
- Evaluación de cuantización y decodificación especulativa: el repositorio publica métricas reproducibles de memoria y throughput (104,02 tok/s sin MTP frente a 130,15 tok/s con MTP Q8 K=1 en respuestas largas en chino), lo que lo convierte en un banco de pruebas para investigar compromisos precisión/latencia en Apple Silicon.
- Investigación en reconocimiento y síntesis de voz en streaming: al separar Thinker, ATD y S2 Pro en grupos de ficheros independientes, se pueden sustituir o medir componentes por separado (por ejemplo, cambiar el códec o el detector de turnos) sin recuantizar todo el conjunto.
- Automatización de consultas con herramientas en escritorio: los comandos `--check-tools` validan clima, noticias, búsqueda web y lectura de aplicaciones y volumen de macOS, de modo que el asistente puede responder preguntas que requieren consultar estado local del sistema.
- Archivado y verificación de pesos para despliegues reproducibles: el manifiesto `weights.json` con tamaños y SHA-256 de los 23 ficheros permite integrar la descarga en pipelines de aprovisionamiento con comprobación de integridad antes de ejecutar el cliente.
- Demostración de inferencia local con requisitos de memoria acotados: con un pico medido de 26,47 GiB en un M5 Pro de 64 GB, es viable ejecutar la pila completa en un portátil de gama alta sin GPU dedicada, útil para prototipos de voz en entornos sin conectividad.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una Apple M5 Pro con 64 GB de memoria unificada y MLX 0.32.5, medidos en diciembre de 2026. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Memoria de MLX:

| Configuración | Memoria activa tras carga | Pico en ejecución |
|---|---:|---:|
| Módulo base · ATD BF16, S2 Q8F8 | 35,01 GiB | 36,84 GiB |
| Módulo optimizado · ATD Q4, S2 Q4F4, sin MTP | 24,45 GiB | 25,88 GiB |
| Integración base · ATD Q4, S2 Q4F4, sin MTP | 24,45 GiB | 25,91 GiB |
| Integración optimizada · ATD Q4, S2 Q4F4, MTP Q4 mixto | 25,01 GiB | 26,47 GiB |

Decodificación especulativa del Thinker (mediana de 3 mediciones, tok/s):

| Configuración MTP | Chino largo | Explicación en inglés | Chino corto |
|---|---:|---:|---:|
| Sin MTP | 104,02 | 103,94 | 103,88 |
| Q8 vocabulario completo, K=1 | 130,15 | 118,56 | 130,57 |

El autor indica que la tasa de aceptación del borrador sigue el mismo orden que las tres columnas de velocidad, pero el dato numérico de aceptación aparece truncado en la información disponible.

Reducción de ficheros de peso respecto a las referencias:

| Componente | Referencia | Publicado | Reducción |
|---|---:|---:|---:|
| ATD · BF16 → Q4, embeddings recortados | 9,06 GiB | 2,22 GiB | 75,5 % |
| Thinker MTP · BF16 → Q4 mixto | 1.611 MiB | 465 MiB | 71,1 % |
| S2 Pro · Q8F8 → Q4F4 | 4,51 GiB | 2,63 GiB | 41,8 % |

## Requisitos de hardware

- Memoria: el autor recomienda 64 GB de memoria unificada; el pico medido de MLX es de 26,47 GiB con todas las optimizaciones activas y 25,88 GiB sin MTP. La memoria activa tras carga es de 24,45 GiB en la configuración optimizada.
- Almacenamiento: 50 GiB libres antes de instalar, según la documentación; el repositorio ocupa 28,5 GB.
- GPU: exclusivamente Apple Silicon con Metal (el autor probó en un M5 Pro). No hay soporte documentado para GPU NVIDIA, AMD ni CPU x86.
- Cabe en GPU de consumo: solo en equipos Apple Silicon con memoria unificada suficiente; con 64 GB hay margen, con 32 GB el pico de 26,47 GiB deja poco espacio para el sistema y otros procesos, y el autor no lo valida.
- Despliegue: el cliente privado del autor (`Console.command`, `Start.command`) crea un entorno Python 3.12, instala MLX-Audio 0.6.11, descarga y verifica los pesos y precalienta el modelo. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 130,15 tok/s en respuestas largas en chino con MTP Q8 K=1, frente a 104,02 tok/s sin MTP; 118,56 tok/s en explicaciones en inglés y 130,57 tok/s en respuestas cortas en chino. No se publican cifras de latencia de extremo a extremo ni de tiempo hasta el primer token de audio.
- Nota: `mx.get_active_memory()` y `mx.get_peak_memory()` solo miden asignaciones de MLX; el sistema y otros procesos consumen memoria unificada adicional, por lo que el pico medido no equivale a un requisito mínimo de dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|---|
| Realtime MLX 4-bit (este) | Thinker "35B 级 MoE", 8/256 expertos activos; total exacto no disponible | No disponible | zh, en | `fish-audio-community-and-research` (no comercial) | Apple Silicon, MLX | Pesos públicos; cliente con acceso restringido en GitHub |
| fishaudio/realtime1-mini-thinker | No disponible | No disponible | No disponible | No disponible | No disponible | Público en Hugging Face |
| fishaudio/realtime1-mini-atd | No disponible | No disponible | No disponible | No disponible | No disponible | Público en Hugging Face |
| mlx-community/fish-audio-s2-pro-8bit | No disponible | No disponible | No disponible | No disponible | Apple Silicon, MLX | Público en Hugging Face |

Los tres modelos de la tabla son los componentes base de los que deriva esta conversión, no alternativas independientes; la información disponible no incluye otros modelos de voz en tiempo real comparables con datos de parámetros, contexto o benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia `fish-audio-community-and-research`: el uso está restringido a fines de investigación y no comerciales según el aviso del autor; cualquier uso en producción requiere revisar `NOTICE.txt` y obtener permisos de Fish Audio.
- Conversión no oficial: el autor declara explícitamente que es una conversión comunitaria; no hay garantía de soporte ni de compatibilidad con versiones futuras de MLX o MLX-Audio.
- Dependencia de un cliente privado: los pesos se descargan anónimamente, pero la ejecución requiere acceso de lectura al repositorio `Cheolhwi/realtime`, que es privado. Sin ese acceso no es posible lanzar el asistente.
- No cargable con `from_pretrained()`: los cuatro grupos de ficheros deben ser orquestados por el motor del cliente; el directorio descargado manualmente no sirve para ejecutar sin el proceso de preparación que restaura rutas y genera el manifiesto de carga.
- Idiomas limitados: solo chino mandarín e inglés; no hay soporte documentado para castellano ni otras lenguas.
- Sin datos de sesgo ni de alucinación: no se publican evaluaciones de sesgo, toxicidad ni tasas de alucinación; al ser un sistema de voz en tiempo real, los errores de reconocimiento o de síntesis se propagan directamente a la respuesta.
- Longitud de contexto no documentada: no se indica la ventana máxima del Thinker, lo que impide planificar conversaciones largas o documentos extensos.
- Requisitos de memoria altos para portátiles: 26,47 GiB de pico de MLX más el consumo del sistema hacen que configuraciones de 32 GB de memoria unificada sean arriesgadas; el autor solo valida 64 GB.
- Métricas de rendimiento con alcance limitado: las cifras de tok/s provienen de tres mediciones en un único equipo (M5 Pro) y de cargas concretas; no hay datos de latencia de audio de extremo a extremo ni de tasa de aceptación completa del borrador MTP.
- Fecha de creación futura en los metadatos (diciembre de 2026): conviene verificar la vigencia de los enlaces y de las versiones de MLX citadas antes de reproducir los resultados.
- Dependencia de macOS y Metal: no hay ruta de despliegue para servidores Linux con GPU, lo que limita su uso en infraestructura de producción convencional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Cheolhwilee/realtime-mlx-4bit
- README en inglés: https://huggingface.co/Cheolhwilee/realtime-mlx-4bit/blob/main/README.en.md
- Aviso de licencia y modificaciones: https://huggingface.co/Cheolhwilee/realtime-mlx-4bit/blob/main/NOTICE.txt
- Manifiesto SHA-256 de pesos: https://huggingface.co/Cheolhwilee/realtime-mlx-4bit/blob/main/weights.json
- Árbol de ficheros del modelo: https://huggingface.co/Cheolhwilee/realtime-mlx-4bit/tree/main
- Cliente de macOS (privado): https://github.com/Cheolhwi/realtime
- Modelo base Thinker: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Modelo base ATD: https://huggingface.co/fishaudio/realtime1-mini-atd
- Modelo base S2 Pro en MLX 8 bits: https://huggingface.co/mlx-community/fish-audio-s2-pro-8bit
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
