# CollectionStudio/magenta-realtime

## Resumen

Magenta RealTime es un modelo abierto de generacion musical desarrollado por Google DeepMind, construido sobre la misma investigacion y tecnologia que MusicFX DJ y Lyria RealTime. Su proposito es la generacion continua de audio musical estereo a 48 kHz, controlada en tiempo real mediante prompts de texto, ejemplos de audio o una combinacion ponderada de ambos. La relevancia actual radica en que traslada capacidades de generacion musical en streaming, hasta ahora reservadas a productos propietarios, a un modelo abierto con pesos publicos y un tamano contenido que permite su despliegue en entornos con recursos limitados, incluido hardware de consumo o TPUs de Colab gratuitas.

Tecnicamente no es un unico modelo, sino un sistema de tres componentes: un codec de audio discreto llamado SpectroStream (basado en SoundStream RVQ), un modelo contrastivo de embeddings texto-audio llamado MusicCoCa, y un transformer encoder-decoder que genera tokens de audio condicionado por el contexto y el estilo. El repositorio ocupa 10 GB y la libreria asociada es `magenta-realtime`, con pesos bajo licencia CC-BY 4.0 y codigo bajo Apache 2.0.

La ficha se elabora a partir de la model card oficial y los enlaces de referencia; no se dispone de resultados de benchmarks publicados en la informacion proporcionada, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de tres componentes: codec de audio discreto SpectroStream (RVQ), modelo contrastivo MusicCoCa y transformer encoder-decoder para generacion de tokens de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 s de contexto de audio (1000 tokens con profundidad RVQ 4) en la entrada del encoder; salida de 2 s por paso (800 tokens con profundidad RVQ 16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el control es por texto en lenguaje natural; no se especifican idiomas) |
| Licencia | Pesos: CC-BY 4.0; codigo: Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 10 GB, libreria `magenta-realtime`) |

Especificaciones adicionales de los componentes:

| Componente | Detalle |
|---|---|
| SpectroStream (codec) | Entrada/salida de waveform estereo a 48 kHz; tokens discretos a 25 Hz, profundidad RVQ 64, codigos de 10 bits, 16 kbps |
| MusicCoCa (embeddings) | Entrada: audio mono a 16 kHz o texto de estilo musical; salida: embedding de 768 dimensiones cuantizado a RVQ 12, codigos de 10 bits |
| Transformer LLM | Entrada: contexto de audio (1000 tokens, RVQ 4) y estilo (6 tokens); salida: 800 tokens (2 s de audio, RVQ 16) |

## Arquitectura y entrenamiento

Magenta RealTime se compone de tres modulos encadenados. SpectroStream es un codec de audio discreto que convierte audio estereo a 48 kHz en tokens, construido sobre el codec SoundStream RVQ (Zeghidour et al., 2021). MusicCoCa es un modelo entrenado de forma contrastiva que proyecta audio y texto a un espacio comun de embeddings, apoyandose en los trabajos de Yu et al. (2022) y Huang et al. (2022). El tercer componente es un transformer encoder-decoder que genera tokens de audio a partir de tokens de contexto y de un embedding de estilo tokenizado de MusicCoCa, siguiendo el metodo MusicLM de Agostinelli et al. (2023).

El flujo de inferencia es el siguiente: el encoder recibe 10 s de contexto de audio tokenizado (1000 tokens con profundidad RVQ 4) mas un embedding de estilo cuantizado (6 tokens), y el decoder produce 800 tokens que corresponden a 2 s de audio con profundidad RVQ 16. Este esquema de generacion por bloques cortos es lo que habilita la generacion continua y en tiempo real. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de audio musical estereo a 48 kHz de forma continua y en tiempo real.
- Control por prompt de texto que describe el estilo musical (por ejemplo, "heavy metal").
- Control por ejemplo de audio, usando un fragmento como referencia de estilo.
- Combinacion ponderada de multiples prompts de texto y/o ejemplos de audio.
- Generacion condicionada por contexto de audio de 10 s, lo que permite continuidad estilistica entre bloques.
- Produccion de bloques de 2 s por paso de decodificacion, encadenables para sesiones prolongadas.
- Extraccion de representaciones musicales mediante MusicCoCa para tareas de reconocimiento (transfer learning).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, dado que es un modelo de generacion musical y no de texto general.

## Casos de uso

- Interpretacion musical en directo e improvisacion: el modelo permite generar acompanamiento continuo mientras el interprete manipula los embeddings de estilo o el contexto de audio, gracias a la generacion por bloques de 2 s que mantiene la continuidad.
- Bandas sonoras adaptativas en videojuegos: los desarrolladores pueden generar musica en tiempo real que reaccione a las acciones y al entorno del jugador, combinando prompts de texto ponderados segun la situacion de juego.
- Creacion musical accesible y musicoterapia: personas con barreras para tocar instrumentos tradicionales (falta de habilidad, discapacidades) pueden participar en sesiones de improvisacion usando prompts de texto o ejemplos de audio como control.
- Prototipado rapido de ideas musicales: un compositor puede explorar generos e instrumentos escribiendo descripciones en lenguaje natural y escuchando el resultado de inmediato, sin necesidad de sintetizadores ni samples.
- Investigacion en representaciones musicales: MusicCoCa y el transformer pueden emplearse para transfer learning en tareas de reconocimiento de informacion musical, aprovechando los embeddings de 768 dimensiones.
- Educacion musical: el control por lenguaje natural permite experimentar con conceptos de genero, instrumentacion e historia de la musica de forma interactiva.
- Personalizacion de estilo (prevista): la model card indica que el fine-tuning con el catalogo propio del musico estara disponible proximamente, lo que permitiria adaptar el modelo a un estilo personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 10 GB, lo que da una referencia del orden de magnitud del almacenamiento necesario.
- GPU recomendadas: no se especifican modelos concretos. La model card indica que el tamano relativamente pequeno permite desplegarlo en entornos con recursos limitados, incluidas TPUs de Colab gratuitas.
- Cabe en GPU de consumo: la model card afirma que es desplegable en entornos con recursos limitados y en ajustes de interpretacion en directo, pero no se confirma un modelo de GPU de consumo concreto.
- Opciones de despliegue: la libreria oficial es `magenta-realtime`; existe un repositorio en GitHub y un notebook de demostracion en Colab. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el diseno genera bloques de 2 s de audio por paso de decodificacion a partir de 10 s de contexto, lo que sostiene la generacion continua; no se proporcionan cifras de latencia ni throughput medidos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables (como MusicGen, AudioLDM u otros generadores musicales) que permitan una comparacion rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- La model card esta truncada en el apartado de sesgos, riesgos y limitaciones; no se detallan sesgos conocidos concretos.
- Riesgo de alucinacion: no aplica en el sentido de texto factual, pero el modelo puede generar audio que no se corresponda con el estilo solicitado; no se documenta una evaluacion al respecto.
- Limitaciones de contexto: el encoder trabaja con 10 s de contexto de audio y el decoder produce bloques de 2 s, lo que condiciona la coherencia en composiciones largas.
- Idiomas: no se especifican idiomas soportados para los prompts de texto.
- Restricciones de licencia: los pesos estan bajo CC-BY 4.0 (requiere atribucion) y el codigo bajo Apache 2.0. Los terminos de uso piden no generar contenido que infrinja derechos de terceros, incluidos derechos de contenido con copyright. Google no reclama derechos sobre las salidas generadas, pero el usuario es el unico responsable de su uso.
- Uso comercial: permitido por las licencias, sujeto a las condiciones de atribucion y a los terminos de uso indicados.
- El fine-tuning con catalogo propio esta anunciado como "proximamente", por lo que no esta disponible en la version actual.
- Para produccion: no hay benchmarks publicados que permitan estimar calidad objetiva frente a alternativas; conviene validar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/CollectionStudio/magenta-realtime
- Hugging Face oficial: https://huggingface.co/google/magenta-realtime
- Blog: https://g.co/magenta/rt
- Paper: https://arxiv.org/abs/2508.04651
- Repositorio GitHub: https://github.com/magenta/magenta-realtime
- Demo en Colab: https://colab.research.google.com/github/magenta/magenta-realtime/blob/main/notebooks/Magenta_RT_Demo.ipynb
- Referencia SoundStream RVQ: https://arxiv.org/abs/2107.03312
- Referencia MusicCoCa (Yu et al.): https://arxiv.org/abs/2205.01917
- Referencia MusicCoCa (Huang et al.): https://arxiv.org/abs/2208.12415
- Referencia MusicLM: https://arxiv.org/abs/2301.11325
- MusicFX DJ: https://labs.google/fx/tools/music-fx-dj
- Lyria RealTime: http://goo.gle/lyria-realtime
