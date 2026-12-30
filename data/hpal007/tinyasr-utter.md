# hpal007/tinyasr-utter

## Resumen

TinyASR-Utter es un paquete de reconocimiento automatico del habla (ASR) orientado a dictado en hindi, ingles y frases mezcladas de ambos idiomas (hinglish), desarrollado por el usuario hpal007 a partir del proyecto TinyASR de dkaraush. No es un modelo de lenguaje general, sino un sistema ASR empaquetado para la aplicacion de dictado Utter, con modelos separados para ingles (`en.tzf`) y hindi (`hi.tzf`, reentrenado en diciembre de 2026) y deteccion de voz Silero VAD. El modelo transcribe hindi en escritura devanagari e ingles en alfabeto latino, con soporte explicito de code-switching dentro de una misma frase.

La relevancia actual reside en su enfoque de inferencia local en CPU, sin necesidad de GPU, con un peso de descarga de aproximadamente 71 MB por paquete y un repositorio total de 0,4 GB. Esto lo posiciona para escenarios de privacidad estricta y despliegue en dispositivos de escritorio (macOS con Apple silicon y Windows 10/11 x64). El entrenamiento se realizo con 20 horas de audio: 8 de hinglish, 6 de hindi y 6 de ingles, de las cuales 6,8 horas provienen del dataset publico VAANI de ARTPARK-IISc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (arquitectura base no especificada en la model card; se distribuye como modelos preentrenados `en.tzf` y `hi.tzf` con detector Silero VAD) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo ASR por fragmento de audio; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en formato propietario `.tzf`) |
| Idiomas soportados | Hindi (devanagari), ingles (latino) y hinglish (mezcla code-switching en una misma frase) |
| Licencia | GPL-3.0-or-later para el programa y `hi.tzf`; Apache-2.0 para TinyASR y `en.tzf` (desde el 29 de diciembre de 2026) |
| Formato de pesos | `.tzf` (formato propio de TinyASR) dentro de paquetes `.tar.bz2` para macOS y Windows; codigo fuente en `source/` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de TinyASR (no se especifica si es un transformer, conformer, RNN-T o CTC). Lo que si se documenta es que el modelo base TinyASR se distribuye con dos variantes de pesos (`en.tzf` y `hi.tzf`), acompanadas de Silero VAD para la deteccion de actividad vocal y un programa auxiliar (`tinyasr-helper`) que lee audio por stdin y escribe texto por stdout, con un protocolo documentado en `source/tinyasr-helper/src/main.rs`. La aplicacion Utter aplica un parche (`source/tinyasr-helper/patches/utter.patch`, ya aplicado en `source/tinyasr`).

El entrenamiento de `hi.tzf` se extendio en diciembre de 2026 con 20 horas de audio: 8 horas de hinglish, 6 de hindi y 6 de ingles, incluyendo 6,8 horas del dataset VAANI (ARTPARK-IISc, licencia CC BY 4.0). El resto del audio no se ha liberado publicamente. No se mencionan datos de RLHF, DPO ni tecnicas de alineacion, ni innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Transcripcion de voz a texto en hindi, ingles y hinglish con code-switching dentro de una misma frase.
- Escritura especifica por idioma: hindi en devanagari e ingles en alfabeto latino.
- Inferencia local en CPU, totalmente en el dispositivo, sin dependencia de servicios en la nube.
- Deteccion de voz integrada mediante Silero VAD, con filtrado de segmentos sin habla.
- Operacion como programa de linea de comandos con protocolo stdin/stdout, apto para integracion en tuberias.
- Distribucion multiplataforma: paquetes para macOS Apple silicon y Windows 10/11 x64.
- No se documentan capacidades de vision, audio bidireccional, generacion de texto libre, tool calling, agentes, matematicas ni razonamiento simbolico.

## Casos de uso

- Dictado personal en escritorio: el programa lee el microfono por stdin y devuelve texto por stdout, integrandose en editores o campos de texto de aplicaciones en macOS y Windows. Es adecuado porque funciona en CPU y con un peso de unos 71 MB por paquete.
- Aplicaciones de notas privadas: al ejecutarse completamente en el dispositivo, evita el envio de audio a servidores, lo que resulta adecuado para grabaciones sensibles como reuniones internas o notas medicas.
- Transcripcion de llamadas informales en india: el modelo se evaluo especificamente en 297 clips de llamadas grabadas, donde reduce la tasa de errores de 26,0% a 21,8% respecto a TinyASR base, lo que lo hace idoneo para soporte o atencion en mercados de habla hindi-ingles.
- Subtitulado de videos con mezcla de idiomas: para contenido donde los hablantes alternan hindi e ingles en una misma intervencion, el soporte de code-switching evita errores típicos de sistemas monolingues.
- Integracion en pipelines de transcripcion por lotes: el protocolo stdin/stdout permite alimentar audio desde scripts o herramientas de automatizacion (por ejemplo, conversiones masivas de grabaciones) sin añadir dependencias de GPU.
- Aplicaciones sin conectividad: en entornos con internet limitado o restringido, el modelo local elimina la latencia y la dependencia de red.
- Prototipado de ASR en entornos academicos: al ser software libre salvo el exporter GPL, se puede modificar y reentrenar `hi.tzf` a partir del codigo fuente y los datos liberados.

## Benchmarks y rendimiento

La model card publica resultados en tres conjuntos no publicos, medidos como proporcion de palabras erróneas (menor es mejor, sin contar diferencias de escritura). No hay cifras de MMLU, HumanEval ni GSM8K porque no es un modelo de lenguaje.

| Test | TinyASR | TinyASR-Utter |
|---|---|---|
| Llamadas grabadas, 297 clips | 26,0% | 21,8% |
| Dictado hinglish, 40 clips | 25,8% | 24,2% |
| Dictado en ingles, 199 clips, con el modelo hindi | 22,5% | 23,0% |

El autor advierte de que solo la diferencia en llamadas es superior al azar, que los conjuntos son pequeños y no publicos, y que la transcripcion de referencia para las llamadas proviene de otra aplicacion de voz y no fue verificada por escucha. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos ASR de referencia como Whisper o Wav2Vec2.

## Requisitos de hardware

- RAM/VRAM: el modelo funciona en CPU; no se especifica requisito de VRAM porque no precisa GPU dedicada. El paquete de descarga ocupa aproximadamente 71 MB por plataforma.
- GPU recomendadas: no aplica; no se documenta soporte GPU. La ejecucion es "fully on the device" en CPU.
- Compatibilidad con GPU de consumo: no aplica; cualquier CPU de ordenador de escritorio moderno deberia servir, aunque no se publican especificaciones minimas de CPU.
- Plataformas objetivo: macOS con Apple silicon y Windows 10/11 x64.
- Despliegue: programas empaquetados `.tar.bz2` con `tinyasr-helper`, modelos `.tzf` y Silero VAD. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

Modelos ASR de proposito general (Whisper de OpenAI, Wav2Vec2/XLS-R de Meta, IndicWhisper, ai4bharat IndicWav2Vec) son las alternativas habituales para transcripcion hindi-ingles, pero la model card no aporta comparativas directas. Se recogen unicamente los datos disponibles de la propia ficha:

| Modelo | Idiomas | Contexto / formato | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| TinyASR-Utter | hi, en, hinglish | ASR por fragmento, `.tzf` | GPL-3.0-or-later (programa y `hi.tzf`); Apache-2.0 | Hugging Face (hpal007/tinyasr-utter), paquetes macOS/Windows | WER 21,8% en llamadas; 24,2% en hinglish; 23,0% en ingles (modelo hindi) |
| TinyASR (base) | hi, en | ASR por fragmento, `.tzf` | Apache-2.0 (desde 29-12-2026) | GitHub dkaraush/tinyasr | WER 26,0% en llamadas; 25,8% en hinglish; 22,5% en ingles |
| Whisper / Wav2Vec2 / XLS-R | multiples | no comparable en formato | MIT (Whisper) u otras | Hugging Face / OpenAI | no disponible en esta ficha |

La principal diferencia observada frente a TinyASR base es una mejora de 4,2 puntos porcentuales en llamadas reales (26,0% a 21,8%), mientras que en dictado hinglish la mejora es de 1,6 puntos y en dictado en ingles el modelo hindi empeora ligeramente (22,5% a 23,0%).

## Limitaciones y advertencias

- A veces omite palabras o añade una palabra al final del clip.
- En sonido sin habla, el modelo hindi sigue escribiendo palabras en 88 de 1.179 clips reales; el modelo ingles lo hizo en 12 clips.
- Los nombres poco frecuentes suelen ser mal escritos con frecuencia.
- El modelo puede escribir mejor los nombres presentes en su audio de entrenamiento que otros.
- La evaluacion se apoya en conjuntos pequeños y no publicos; solo la mejora en llamadas es estadisticamente significativa segun el autor.
- La referencia de las llamadas proviene de otra aplicacion de voz y no fue verificada por escucha, por lo que las cifras de WER podrian estar sesgadas.
- Licencia GPL-3.0-or-later para el programa y `hi.tzf`: implica obligaciones de distribucion de codigo fuente en derivados y puede restringir su uso dentro de productos propietarios. El modelo ingles (`en.tzf`) y TinyASR base permanecen en Apache-2.0.
- La model card no documenta sesgos etnicos, de genero o dialectales; las 20 horas de entrenamiento son limitadas para cubrir la variabilidad dialectal del hindi.
- No se publican datos sobre robustez a ruido de fondo, acentos regionales, distancia del microfono ni tasas de calidad de audio.
- El package `2026-12-26` tiene defectos conocidos (no devuelve las palabras de un hablante aun en curso y omite grabaciones silenciosas en ingles); debe usarse la version `2026-12-30b` o posterior.
- No sirve para generacion de texto, razonamiento, codigo ni otras tareas de LLM; su pipeline es `automatic-speech-recognition`.

## Enlaces

- Hugging Face: https://huggingface.co/hpal007/tinyasr-utter
- TinyASR (repositorio base): https://github.com/dkaraush/tinyasr
- Dataset VAANI: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Silero VAD: https://github.com/snakers4/silero-vad
