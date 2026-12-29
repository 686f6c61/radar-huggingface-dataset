# knoguchi/music-llm

## Resumen

music-llm es una coleccion de modelos GPT de escala reducida (25 millones de parametros) desarrollada por el usuario knoguchi para generar musica simbolica en formato MIDI, concretamente partituras de piano. El modelo principal actual, `gpt_plan.pt`, produce primero un plan armonico para toda la pieza y despues genera las notas una a una, lo que le permite estructurar la composicion antes de escribir la partitura.

El proyecto resuelve un problema especifico: generar musica simbolica coherente con una arquitectura transformer estandar de bajo coste computacional. Se entrena sobre PDMX (47.937 partituras) y anotaciones armonicas humanas del corpus When in Rome (713 analisis), e incorpora un modelo auxiliar `analyse.pt` que extrae la armonia de una partitura para validar el resultado.

Es relevante para desarrolladores e investigadores interesados en generacion musical simbolica reproducible, con poco requisito de hardware y con un diseno de planificacion explicito (plan armonico intermedio) frente a la generacion directa nota a nota. El repositorio ocupa 0,5 GB y los checkpoints son ficheros PyTorch que no cargan con `transformers`, sino con el codigo del repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer autoregresivo) |
| Parametros totales | 25M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pt`) |
| Idiomas soportados | no disponible (salida simbolica MIDI; tags de entrada en japones) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch checkpoints) |

Checkpoints incluidos en el repositorio:

| Fichero | Funcion |
|---|---|
| `gpt_plan.pt` | Modelo actual: tags y frase opcional, plan armonico, notas |
| `analyse.pt` | Lee armonia de una partitura; `from_plan` lo usa para comprobar el resultado |
| `gpt_form.pt` | Modelo anterior: tags, esquema, notas |
| `gpt_around.pt` | Escribe una pieza alrededor de una frase dada |
| `gpt_pretrain.pt` | Modelo base, solo prediccion del siguiente token |
| `gpt_bach.pt` | Base continuado con piezas bien valoradas y despues con Bach |

## Arquitectura y entrenamiento

La arquitectura es un GPT estandar de 25 millones de parametros que trabaja sobre representacion simbolica de musica (secuencias de notas con marcas de tiempo), generando la partitura nota a nota. La innovacion principal es la descomposicion en dos fases: `gpt_plan.pt` genera primero un plan armonico de la pieza completa y despues produce las notas condicionadas por ese plan; `analyse.pt` permite extraer la armonia de una partitura existente, y la utilidad `from_plan` lo emplea para verificar el resultado generado. El modelo no usa `transformers`, sino un paquete propio (`music_llm.compose.from_plan`) con dependencias de torch, numpy, music21, symusic y huggingface_hub.

El entrenamiento se basa en dos fuentes: PDMX, con 47.937 partituras, y When in Rome, con 713 analisis armonicos humanos usados para entrenar `analyse.pt` y como planes armonicos adicionales para `gpt_plan.pt`. El modelo base `gpt_pretrain.pt` se entrena con prediccion del siguiente token; `gpt_bach.pt` continua ese entrenamiento con piezas bien valoradas y despues con obras de Bach. No se mencionan en la informacion disponible datos sobre RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generacion de partituras de piano simbolicas en MIDI a partir de etiquetas descriptivas (por ejemplo, autor y tipo de pieza) y, opcionalmente, una frase musical de partida.
- Planificacion armonica explicita de la pieza completa antes de generar las notas (`gpt_plan.pt`).
- Extraccion de armonia a partir de una partitura existente (`analyse.pt`).
- Generacion de piezas alrededor de una frase dada (`gpt_around.pt`).
- Generacion por esquema previo en el modelo anterior (`gpt_form.pt`).
- Variante estilizada hacia Bach (`gpt_bach.pt`) y modelo base de prediccion del siguiente token (`gpt_pretrain.pt`).
- Salida renderizable a audio con `fluidsynth` (bank FluidR3_GM.sf2) y `ffmpeg`.
- Soporte de tool calling, agentes y capacidades multilingues de texto: no disponible.

## Casos de uso

- Composicion asistida de piezas de piano: introducir etiquetas como "作曲者:vivaldi;曲種:協奏曲" y obtener un MIDI completo con su render en MP3, util para prototipado rapido de ideas musicales con muy poca infraestructura (25M de parametros).
- Estilizacion condicionada: generar obras en estilos concretos (por ejemplo, fuga al estilo de Bach con `gpt_bach.pt`) para estudiar diferencias estilisticas o disponer de material de referencia.
- Generacion alrededor de un motivo musical: con `gpt_around.pt`, desarrollar una pieza a partir de una frase dada, util en ejercicios de desarrollo tematico o en composicion asistida.
- Extraccion de armonia para analisis musicologico: `analyse.pt` lee la armonia de una partitura y permite construir o revisar etiquetados armonicos de forma automatica sobre PDMX u otras colecciones simbolicas.
- Validacion de coherencia armonica en pipelines de generacion: `from_plan` comprueba el resultado con `analyse.pt`, de modo que el modelo se puede incrustar en un flujo de generacion y autocorreccion.
- Investigacion en generacion musical simbolica: el proyecto expone un baseline GPT de 25M con datos publicos (PDMX y When in Rome), reproducible en una sola GPU NVIDIA, como referencia para comparar arquitecturas o representaciones.
- Produccion de datos sinteticos MIDI: generacion masiva de partituras etiquetadas para entrenamiento de modelos de musica simbolica o sistemas de recuperacion musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria segun la model card (requiere CUDA para el codigo del repositorio).
- VRAM estimada: no disponible de forma explicita; con 25M de parametros en punto flotante de 32 bits los pesos ocupan aproximadamente 100 MB, mas el overhead del proceso de render con `fluidsynth`.
- GPU recomendadas: no disponibles de forma especifica; por tamano, cualquier GPU NVIDIA consumer reciente (por ejemplo, RTX 30xx o 40xx) resulta suficiente.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (0,5 GB de repositorio completo con todos los checkpoints).
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos `.pt` no cargan con `transformers` y se ejecuta con el paquete propio `music_llm.compose.from_plan`. Dependencias del sistema: `fluidsynth` con `/usr/share/sounds/sf2/FluidR3_GM.sf2` y `ffmpeg`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| knoguchi/music-llm | 25M | no disponible | no disponible | Hugging Face + GitHub | GPT pianistico con plan armonico |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No hay forma musical a gran escala: las piezas rara vez desarrollan hacia un climax y retornan, segun el propio autor.
- Glissando-like bursts de notas muy cortas, con mayor frecuencia en piezas al estilo Chopin.
- En `gpt_plan.pt`, una frase dada se altera o se pierde a menudo.
- Algunas piezas se detienen antes de que termine su plan.
- Los tags de entrada estan en japones, lo que introduce una barrera de uso y posibles sesgos de estilo ligados al etiquetado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Los checkpoints no son compatibles con `transformers`; requieren el código del repositorio y GPU NVIDIA, ademas de `fluidsynth`, el banco de sonido FluidR3 y `ffmpeg`.
- El entrenamiento depende de PDMX y When in Rome; la distribucion de estilos de las fuentes condiciona los sesgos de generacion.
- Riesgo de alucinacion armonica: aunque existe comprobacion con `analyse.pt`, no invalida que algunas piezas terminen de forma incoherente con el plan.
- Repositorio sin descargas ni likes registrados y con ficha sin licencia ni idiomas declarados, lo que limita la confianza en su mantenimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/knoguchi/music-llm
- Repositorio de codigo, notas de diseno y MIDI generado: https://github.com/knoguchi/music-llm
- Dataset PDMX: https://zenodo.org/records/15571083
- Dataset When in Rome: https://github.com/MarkGotham/When-in-Rome
- Muestras de audio (Vivaldi-style concerto): https://huggingface.co/knoguchi/music-llm/resolve/main/samples/vivaldi_00.mp3
- Muestras de audio (Bach-style fugue): https://huggingface.co/knoguchi/music-llm/resolve/main/samples/bach_00.mp3
