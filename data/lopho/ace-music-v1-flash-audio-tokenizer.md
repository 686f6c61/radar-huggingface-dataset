# lopho/ACE-Music-v1-Flash-Audio-Tokenizer

## Resumen

ACE Music v1 Flash Audio Tokenizer es un tokenizador de audio especializado en música, desarrollado por el usuario lopho como un derivado comunitario del modelo ACE Music v1 Flash. Su funcion es convertir audio real (canciones) en la secuencia de tokens que el modelo generativo ACE Music v1 Flash utiliza internamente, ya que el tokenizador original de Flash no es publico. El modelo produce 25 tokens por segundo con identificadores en el rango 0 a 32767, replicando el formato del tokenizador propietario.

Se trata de un fine-tuning de WannabeTokenizer V3 (de ManyOtherFunctions, originalmente creado para YuE2) sobre 437 canciones generadas por Flash, con los tokens producidos por Flash como objetivo de entrenamiento. El resultado es un modelo de extraccion de caracteristicas de 1,7 GB en formato safetensors que permite alimentar audio real al modelo Flash, por ejemplo como referencia para covers o para entrenar LoRAs.

Su relevancia radica en que desbloquea una capacidad no disponible oficialmente: introducir audio real en el espacio de tokens de Flash. No obstante, es un modelo aproximado, con una tasa de coincidencia del 22,8% en canciones no vistas durante el entrenamiento, y su licencia restringe el uso a investigacion, aprendizaje y proyectos personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de WannabeTokenizer V3) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador de audio, 25 tokens por segundo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | ACE Music v1 Flash Community License (solo investigacion, aprendizaje y proyectos personales) |
| Formato de pesos | safetensors (1,7 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de WannabeTokenizer V3, un tokenizador de audio no oficial desarrollado para YuE2. La arquitectura concreta no se detalla en la informacion disponible, pero el checkpoint mantiene el formato de WannabeTokenizer, de modo que su codigo de inferencia lo carga sin modificaciones. Un detalle tecnico relevante es que el checkpoint declara `head.offset` a 0, es decir, no aplica desplazamiento de frame, a diferencia de algunos tokenizadores de YuE2.

El entrenamiento utilizo 437 canciones (13,8 horas de audio), todas generadas por Flash, con los tokens que Flash produjo para cada cancion como objetivo. De ellas, 148 eran canciones propias del autor y 289 se generaron especificamente para el entrenamiento a partir de captions variados, con 90 segundos de duracion cada una. Se entrenaron 700 pasos completos del modelo, con una duracion aproximada de 5 minutos en una sola H100. Se reservaron 20 canciones de Flash como conjunto de validacion, nunca vistas durante el entrenamiento.

La metrica de coincidencia de tokens con los producidos por Flash evoluciono desde un 16,0% en el paso 0 (WannabeTokenizer V3 sin ajustar) hasta un 22,8% en el paso 700 (version publicada), pasando por 21,2% en el paso 100, 21,8% en el 200 y 22,6% en el 400.

## Capacidades

- Tokenizacion de audio musical: convierte canciones en secuencias de 25 tokens por segundo con IDs de 0 a 32767, el mismo formato que usa Flash.
- Generacion de texto de referencia: el script `flash_reference.py` produce un archivo `.npy` con los IDs y un `.txt` con los tokens en el formato que espera el slot Reference de Flash (por ejemplo, `<|01332|><|08665|>...`).
- Seleccion de segmento: permite extraer la parte mas fuerte de una cancion (40 segundos por defecto), el inicio o la cancion completa.
- Normalizacion de sonoridad: las canciones fuera del rango del checkpoint (-19 a -13 dBFS) se desplazan al borde mas cercano antes de tokenizar.
- Integracion con el slot Reference de Flash: al introducir los tokens en ese slot junto a una partitura, el autor reporta una mejora notable en la generacion de covers.
- Uso para entrenamiento de LoRA: los tokens sirven como datos de entrenamiento para adaptar Flash a un estilo o repertorio concreto.
- No soporta tool calling, agentes, razonamiento multilingue ni capacidades de vision o audio generativo; es exclusivamente un extractor de caracteristicas de audio.

## Casos de uso

- Generacion de covers con Flash: se tokeniza una cancion de referencia (40 segundos de la parte mas fuerte, con voces incluidas) y se insertan los tokens en el slot Reference del prompt de Flash junto a una partitura. El autor indica que esta combinacion produce una mejora grande en la calidad del cover.
- Entrenamiento de LoRA sobre Flash: los tokens permiten construir pares audio-token para ajustar el modelo generativo a un artista, genero o estilo concreto sin depender del tokenizador propietario.
- Investigacion sobre representaciones de audio musical: el modelo permite estudiar como Flash codifica la musica en un espacio discreto de 32768 simbolos a 25 Hz, util para analisis de estructura musical o comparacion de tokenizadores.
- Creacion de datasets de referencia: el script `flash_reference.py` automatiza la extraccion de referencias en lote para construir un banco de tokens de canciones propias o de dominio publico.
- Experimentos de condicionamiento por referencia en pipelines de generacion musical: integrable en el codigo oficial de Flash (`acemusic/lm/stages.py`) sustituyendo el valor `none` del slot Reference.
- Evaluacion comparativa de tokenizadores de audio: al mantener el formato de WannabeTokenizer, permite medir la coincidencia con los tokens de Flash en canciones nuevas y comparar variantes del tokenizador.
- Prototipado de herramientas de edicion musical basadas en tokens: la representacion discreta a 25 tokens por segundo facilita manipulaciones simbolicas (cortes, sustituciones, empalmes) antes de volver a generar audio con Flash.

## Benchmarks y rendimiento

El autor publica una unica metrica: la proporcion de tokens identicos a los que genero Flash en 20 canciones reservadas (no vistas en entrenamiento).

| Paso | Coincidencia con tokens de Flash |
|---|---|
| 0 (WannabeTokenizer V3) | 16,0% |
| 100 | 21,2% |
| 200 | 21,8% |
| 400 | 22,6% |
| 700 (publicado) | 22,8% |

Diversidad de tokens en las canciones reservadas: 53,7% de tokens distintos frente al 66% del tokenizador propio de Flash. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 1,7 GB en safetensors, por lo que la inferencia cabe holgadamente en GPUs consumer con 4-8 GB de VRAM en precision completa o reducida.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el ejemplo de la model card usa `device="cuda"`. El entrenamiento se realizo en una H100 en aproximadamente 5 minutos para 700 pasos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060 o superior, e incluso GPUs integradas con suficiente memoria).
- Opciones de despliegue: el modelo se carga mediante la libreria `wannabe_tokenizer` (instalada desde el repositorio de Yue2-WannabeTokenizer) y el script `flash_reference.py`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El autor indica que el entrenamiento completo tardo unos 5 minutos en una H100, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Coincidencia con Flash | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash Audio Tokenizer (este) | Tokenizador de audio | WannabeTokenizer V3 | 22,8% en 20 canciones reservadas | ACE Music v1 Flash Community (solo investigacion y uso personal) | Hugging Face, 0 descargas |
| ACE Music v1 Flash LM Audio Tokenizer (HoppouAI) | Tokenizador de audio | LM propio de Flash | No disponible; el autor indica que coincide y suena mucho mas cerca | No disponible | Hugging Face; recomendado por el autor de este modelo |
| WannabeTokenizer V3 (ManyOtherFunctions) | Tokenizador de audio | No disponible | 16,0% en las mismas 20 canciones | Licencia propia; lado YuE2 bajo CC BY-NC 4.0 | Hugging Face |
| Tokenizador propio de Flash | Tokenizador de audio | Propietario | 100% (referencia) | No publico | No disponible |

## Limitaciones y advertencias

- No es el tokenizador real de Flash: es una aproximacion aprendida a partir de canciones generadas por Flash, con solo un 22,8% de coincidencia en canciones no vistas.
- Sesgo de dominio: todas las canciones de entrenamiento fueron generadas por Flash, por lo que las grabaciones reales quedan mas lejos de la distribucion vista durante el entrenamiento.
- Menor diversidad de tokens: el 53,7% de tokens distintos frente al 66% del tokenizador de Flash, con repeticiones consecutivas del mismo token mas frecuentes (herencia de WannabeTokenizer V3).
- No probado con YuE2: aunque deriva de un tokenizador de YuE2, solo se ha validado con Flash.
- Sensibilidad al desplazamiento de frame: el checkpoint declara `head.offset` a 0; si el codigo propio desplaza los tokens un frame, la coincidencia cae a aproximadamente el 1%.
- Licencia restrictiva: ACE Music v1 Flash Community License, limitada a investigacion, aprendizaje y proyectos personales; no se permite uso comercial. WannabeTokenizer y los modelos subyacentes tienen sus propias licencias, y el lado YuE2 es CC BY-NC 4.0.
- Modelo comunitario no afiliado: no cuenta con el respaldo de ACE Music, aunque se comparte con su permiso.
- Riesgo de alucinacion no aplicable en el sentido habitual (no genera texto), pero la tokenizacion puede producir representaciones imprecisas que degraden la calidad de la generacion posterior en Flash.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lopho/ACE-Music-v1-Flash-Audio-Tokenizer
- Modelo base (WannabeTokenizer V3): https://huggingface.co/ManyOtherFunctions/Yue2-WannabeTokenizer
- Alternativa recomendada (ACE Music v1 Flash LM Audio Tokenizer): https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-Audio-Tokenizer
- Modelo generativo ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Encoder de audio relacionado: https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- Sitio de ACE Music: https://acemusic.ai
