# inclusionAI/GroovaMusic

## Resumen

GroovaMusic es un sistema de generacion de musica de extremo a extremo desarrollado por inclusionAI que convierte peticiones multimodales (texto, imagenes o ambas) en canciones completas y coherentes. El sistema se compone de dos piezas: Composer, que traduce la intencion del usuario en condiciones musicales estructuradas, y Producer, que sintetiza audio de alta fidelidad a partir de esas condiciones. Esta release publica unicamente el codigo de inferencia y los pesos preentrenados de Producer.

Producer es un modelo autorregresivo que opera sobre representaciones musicales continuas y genera canciones estereo a 48 kHz a partir de un prompt de estilo y una letra estructurada por secciones (`[intro]`, `[verse]`, `[chorus]`, `[bridge]`, `[outro]`). Su pipeline de inferencia encadena tres etapas: un modelo de lenguaje que condiciona la generacion con estilo y letra, un modelo autorregresivo que produce representaciones acusticas continuas y un decodificador Msvae (configurado como BigVGAN v2 48 kHz, 25 Hz, VAE64) que convierte esas representaciones en forma de onda estereo.

La relevancia actual del modelo radica en su enfoque de representaciones acusticas continuas autorregresivas para generacion de canciones largas con estructura a nivel de seccion, una alternativa a los enfoques de difusion predominantes en text-to-music. La release esta restringida a investigacion academica no comercial mediante la GroovaMusic Academic Research License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: LM de condicionamiento + modelo autorregresivo sobre representaciones acusticas continuas + decodificador Msvae (BigVGAN v2 48 kHz, 25 Hz, VAE64) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el ejemplo de prompt usa una balada folk en mandarin, pero no se declara lista de idiomas) |
| Licencia | GroovaMusic Academic Research License (uso comercial y despliegue en produccion prohibidos) |
| Formato de pesos | safetensors (checkpoint `groova/model.safetensors` y `msvae/model.safetensors`), con `config.json`, `tokenizer.json` y `tokenizer_config.json` |

Datos adicionales del repositorio: tamano aproximado de 25,3 GB, libreria PyTorch, pipeline `text-to-audio`, 0 descargas y 12 likes en el momento de la consulta, creado el 17 de diciembre de 2026 y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

El checkpoint liberado de Producer se organiza en dos directorios: `groova/`, que contiene el checkpoint autorregresivo y los ficheros del tokenizador, y `msvae/`, que contiene el decodificador de forma de onda con configuracion `bigvgan_v2_48khz_25hz_base_vae64.json`. La inferencia pasa por tres fases: (1) un modelo de lenguaje condiciona la generacion a partir de un prompt de estilo y una letra; (2) un modelo autorregresivo genera representaciones acusticas continuas; (3) el decodificador Msvae transforma esas representaciones en una forma de onda estereo de 48 kHz.

El sistema GroovaMusic completo anade planificacion y orquestacion de agente alrededor de Producer, pero esos componentes no se incluyen en esta release. La interfaz de inferencia ofrece un modo opcional de planificacion intermedia en formato ABC activado con la bandera `--cot`. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni otras innovaciones de entrenamiento.

## Capacidades

- Generacion de musica condicionada por estilo y letra, con prompts de estilo en lenguaje natural.
- Generacion de canciones de larga duracion con estructura a nivel de seccion mediante etiquetas en la letra: `[intro]`, `[verse]`, `[chorus]`, `[bridge]`, `[outro]`.
- Representaciones acusticas continuas autorregresivas como espacio intermedio de generacion.
- Salida de audio estereo a 48 kHz en formato WAV.
- Entrada multimodal en el sistema completo (texto, imagenes o ambas) segun la descripcion del autor, aunque en esta release solo se documenta la entrada de estilo y letra para Producer.
- Modo opcional de planificacion intermedia en ABC a traves de la interfaz de inferencia (`--cot`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision o audio de entrada en el checkpoint liberado.

## Casos de uso

- Prototipado de canciones para investigacion en generacion musical: el modelo recibe un prompt de estilo y una letra con etiquetas de seccion y devuelve una cancion completa a 48 kHz, lo que permite evaluar sistemas text-to-music de forma reproducible en entornos academicos.
- Composicion asistida con estructura explicita: un compositor puede definir la estructura formal de la pieza con etiquetas `[verse]`/`[chorus]` y obtener una maqueta estereo que respete esa organizacion de secciones.
- Estudio de representaciones acusticas continuas: el checkpoint `groova/` y el decodificador `msvae/` se pueden analizar por separado, lo que resulta util para investigar modelos autorregresivos sobre codecs o latentes musicales.
- Generacion de bandas sonoras de estilo controlado: el prompt de estilo permite fijar genero, instrumentacion y tipo de voz (por ejemplo, balada folk con guitarra pulsada y voz masculina), util para crear material de referencia en proyectos de investigacion sobre audio.
- Evaluacion comparativa de text-to-music: el modo ABC (`--cot`) permite estudiar el efecto de una planificacion intermedia simbolica frente a la generacion directa, un escenario habitual en trabajos academicos de ablacion.
- Docencia y demostraciones: el repositorio incluye `infer.py` y una demo web, lo que facilita montar sesiones practicas sobre pipelines generativos de audio sin entrenar modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion comentada con las suites previstas (GroovaScore, SongBench, SongEval, MuQ-MuLan y AudioBox) pero todos los valores figuran como pendientes ("TBD") y no se han hecho publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 25,3 GB en safetensors, por lo que se necesita capacidad de memoria suficiente para cargar el checkpoint autorregresivo y el decodificador Msvae; el requisito exacto depende de la precision de carga y del backend, extremos que el autor no documenta.
- GPU recomendadas: no disponibles. El autor no especifica GPU probadas ni minimas.
- Encaje en GPU de consumo: no disponible. Con un checkpoint de 25,3 GB, las GPU de consumo con menos memoria no podrian cargar los pesos completos sin tecnicas de descarga parcial o cuantizacion, que no estan documentadas.
- Opciones de despliegue: la release proporciona codigo de inferencia PyTorch en el repositorio GitHub (`infer.py`) y descarga mediante Hugging Face CLI (`hf download`). No se documenta integracion con vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles. El autor advierte de que el contenido generado puede variar segun hardware, versiones de dependencias, kernels de atencion y backend de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con modelos de text-to-music de la misma categoria no esta disponible. Cualquier comparacion de parametros, contexto, rendimiento, licencia y disponibilidad frente a alternativas requeriria datos que esta ficha no puede verificar sin inventarlos.

| Aspecto | GroovaMusic (Producer) | Alternativas |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no disponible (benchmarks pendientes) | no disponible |
| Licencia | Academic Research License, sin uso comercial | no disponible |
| Disponibilidad | Pesos y codigo de inferencia en HF y GitHub | no disponible |

## Limitaciones y advertencias

- El contenido generado puede variar entre ejecuciones segun el hardware, las versiones de dependencias, los kernels de atencion y el backend de inferencia.
- El modelo no garantiza correccion factual, estilistica, de letra ni de derechos de autor.
- Los usuarios son responsables de los prompts, letras, referencias y audio generado que utilicen o distribuyan.
- La licencia es una licencia de investigacion academica: el uso comercial y el despliegue en produccion estan prohibidos explicitamente.
- Esta release solo incluye Producer; Composer, la planificacion y la orquestacion de agente del sistema GroovaMusic completo no se distribuyen.
- No se publican datos de sesgos, idiomas soportados, evaluacion de calidad ni de alucinacion.
- Los benchmarks anunciados en la model card estan pendientes, por lo que no existe evidencia publicada de rendimiento frente a alternativas.
- El repositorio es de gran tamano (25,3 GB), lo que condiciona el despliegue en entornos con memoria y almacenamiento limitados.
- No se documentan cuantizaciones oficiales ni compatibilidad con runtimes optimizados, lo que puede complicar la inferencia en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/GroovaMusic
- Repositorio GitHub: https://github.com/inclusionAI/GroovaMusic
- Demo web: https://www.inclusion-ai.org/GroovaMusic/
- Licencia: https://huggingface.co/inclusionAI/GroovaMusic/blob/main/LICENSE.txt
