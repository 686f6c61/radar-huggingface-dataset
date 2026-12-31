# Backas03/vocalrc-align-v1

## Resumen

vocalrc-align-v1 es un modelo de alineacion forzada de letras (lyrics alignment, ALA) desarrollado por Backas03, pensado para determinar en que instante exacto se cantan cada linea, palabra y letra de canciones en japones, coreano e ingles. No necesita separacion previa de la voz ni timestamps existentes: recibe audio a 16 kHz junto con el texto de la letra y devuelve marcas temporales de inicio y fin, que pueden volcarse directamente a un archivo LRC para karaoke o visualizadores de letra sincronizada.

El modelo no es una red neuronal entrenada desde cero, sino una cabeza CTC de unos 25 MB montada sobre el encoder congelado de Whisper large-v3-turbo (1,6 GB), que se descarga en la primera ejecucion. Esta restriccion mantiene el entrenamiento barato y el modelo pequeno, mientras aprovecha las representaciones acusticas multilingues de Whisper.

Es relevante ahora por su coste de inferencia muy bajo: unos 3 GB de VRAM y aproximadamente 1 segundo para alinear una cancion de 4 minutos en una RTX 5080, con una licencia MIT permisiva. Forma parte del ecosistema VocaLRC, una herramienta de linea de comandos publicada en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza CTC (25 MB) sobre el encoder congelado de Whisper large-v3-turbo (transformer encoder-decoder) |
| Parametros totales | No disponible de forma desglosada; cabeza CTC de aproximadamente 25 MB mas encoder de Whisper large-v3-turbo (1,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de 30 s de Whisper en el encoder; el modelo alinea canciones completas por segmentos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja), coreano (ko), ingles (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos alojados en Hugging Face; la cabecera se carga con la libreria vocalrc) |

## Arquitectura y entrenamiento

El componente entrenado es una cabeza CTC anadida sobre el encoder congelado de Whisper large-v3-turbo: el encoder de Whisper procesa el audio a 16 kHz y la cabeza CTC aprende a alinear la secuencia de caracteres o subunidades de la letra con las posiciones temporales del audio. La cabeza pesa unos 25 MB; el encoder base no se entrena y se descarga aparte (1,6 GB).

Los datos de entrenamiento consisten en 904 canciones Vocaloid japonesas, 197 coreanas y 127 inglesas, unas 47,6 horas en total. El audio proviene de YouTube y las letras de VocaDB y LRCLIB. El autor advierte explicitamente de que no se comprobaron las licencias de las canciones individuales usadas para entrenar; no se distribuye ni audio ni letra de los datos de entrenamiento, y ninguna de las canciones de evaluacion esta en el conjunto de entrenamiento.

## Capacidades

- Generacion de timestamps de linea, palabra y letra individual a partir de audio y letra en texto.
- Alineacion forzada sin separacion de voz ni timestamps previos.
- Salida en formato LRC directamente usable en reproductores y paginas web.
- Soporte multilingue: japones, coreano e ingles.
- Funciona con canciones Vocaloid y voces sinteticas, ademas de voz humana cantada.
- Inferencia en CPU o GPU; el modelo base de Whisper puede cargarse con el helper `load_aligner` y `pick_device`.
- No incorpora tool calling, vision, audio de entrada distinto del fonema/letra ni modo de razonamiento explicito.

## Casos de uso

- Generacion de karaoke sincronizado: a partir de un MP3 y un TXT con la letra, la CLI `vocalrc align song.mp3 lyrics.txt -o song.lrc` produce un LRC listo para reproductores; el coste de 1 s por canciones de 4 minutos en RTX 5080 lo hace viable en pipelines por lotes.
- Visualizadores de letra en tiempo real en paginas web: el ejemplo de la demo muestra la letra de una cancion de Vocaloid con timestamps por linea y palabra, util para reproductores o sitios de musica.
- Sincronizacion de catalogo para plataformas: alinear cientos de canciones ya disponibles como audio y texto sin disponer de LRC originales, reduciendo el coste respecto a analisis manual.
- Creacion de datasets de letra-timestamp: alinear canciones en japones, coreano o ingles para entrenar modelos de separacion vocal, transcripcion o analisis musical.
- Investigacion en alineacion forzada: utilizar el modelo y el script de evaluacion del repositorio como linea base para experimentos sobre CTC, ventanas de 30 s o variantes de encoder de Whisper.
- Edicion y remasterizacion de videos musicales: sustituir o retimear subtitulos en contenidos donde la letra existe como texto pero no hay marcas de tiempo por palabra.

## Benchmarks y rendimiento

No hay valores numericos publicados en la informacion disponible: la model card incluye graficas de precision por umbral de error, pero no tablas con cifras. El autor indica que, sobre 145 canciones de test (6.298 lineas), las graficas muestran, para cada umbral de error permitido, la fraccion de lineas cuyo inicio cae dentro de ese error, comparando VocaLRC, MMS y Whisper large-v3-turbo. Ademas, sobre 20 canciones de Jamendo (5.693 palabras) se evaluo la precision de inicio y fin de palabra. Se advierte que parte de las reglas de alineacion se ajusto mirando esas canciones de test y que en canciones no vistas las puntuaciones pueden ser ligeramente inferiores; asimismo, las referencias de Jamendo estan anotadas a mano y el resto provienen de LRC de internet con errores propios.

## Requisitos de hardware

- VRAM estimada: unos 3 GB en inferencia con el encoder de Whisper large-v3-turbo y la cabeza CTC.
- Latencia: aproximadamente 1 segundo para una cancion de 4 minutos en una RTX 5080.
- GPU recomendadas: no se enumeran modelos concretos; el autor solo menciona la RTX 5080 como referencia. Con 3 GB de VRAM cabe en tarjetas de gama media (por ejemplo, 6-8 GB) y probablemente en GPUs de gama de entrada, aunque no hay datos de esas configuraciones.
- Opciones de despliegue: la libreria oficial `vocalrc` (instalable con `pip install git+https://github.com/Backas03/VocaLRC`) y `huggingface_hub.snapshot_download` para descargar los archivos; el modelo permite seleccionar CPU o GPU con `pick_device`. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI, ya que no es un LLM.
- Entrada de audio obligatoriamente a 16 kHz.
- Descarga inicial: el encoder de Whisper large-v3-turbo pesa 1,6 GB y se descarga en el primer arranque.

## Comparativa con modelos similares

| Aspecto | vocalrc-align-v1 | Whisper large-v3-turbo | MMS (Meta) |
|---|---|---|---|
| Tarea | Alineacion forzada de letra con timestamps | Transcripcion y timestamps por palabra | Alineacion forzada |
| Parametros | Cabeza CTC de ~25 MB + encoder de Whisper (1,6 GB) | No disponible en la informacion; encoder de 1,6 GB mencionado | No disponible |
| Contexto | Ventana de 30 s del encoder de Whisper | No disponible | No disponible |
| Idiomas | ja, ko, en | Multilingue (segun Whisper) | Multilingue |
| Licencia | MIT | No disponible en la informacion | No disponible |
| Rendimiento | Graficas comparativas frente a ambos modelos, sin cifras publicadas | Graficas comparativas, sin cifras publicadas | Graficas comparativas, sin cifras publicadas |
| Disponibilidad | Hugging Face + VocaLRC | Hugging Face | No disponible |

## Limitaciones y advertencias

- Sesgos: el entrenamiento se concentra en Vocaloid japones (904 canciones de 1.228 totales), por lo que el rendimiento puede degradarse en otros estilos vocales, generos o acentos.
- Riesgo de alucinacion o error de alineacion: las graficas de evaluacion muestran umbrales de error; el autor admite que algunas reglas se ajustaron sobre las canciones de test y que en canciones nuevas la precision puede ser algo inferior.
- Precaucion sobre los datos: el autor declara que no se comprobaron las licencias de las canciones individuales usadas en entrenamiento, lo que exige revision legal antes de un uso comercial de gran escala.
- Idiomas limitados a ja, ko y en; no hay soporte declarado para castellano.
- Audio obligatoriamente a 16 kHz; entradas con otra frecuencia deben remuestrearse.
- No admite peticiones con timestamps previos ni separacion vocal integrada: el pipeline asume audio mixto.
- No es un modelo de transcripcion libre: requiere la letra como texto de entrada.
- El modelo base (Whisper large-v3-turbo) se descarga por su cuenta en el primer arranque, lo que anade un paso de red y 1,6 GB de disco.
- No se documenta cuantizacion, despliegue en servidores HTTP ni latencias en CPU.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un modelo recien publicado, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Backas03/vocalrc-align-v1
- Repositorio VocaLRC: https://github.com/Backas03/VocaLRC
- README en coreano: https://github.com/Backas03/VocaLRC/blob/master/README.ko.md
- README en japones: https://github.com/Backas03/VocaLRC/blob/master/README.ja.md
- Guia de evaluacion: https://github.com/Backas03/VocaLRC/blob/master/docs/evaluation.md
- Model card extendida en GitHub: https://github.com/Backas03/VocaLRC/blob/master/docs/model_card.md
- Issues para retirar canciones del entrenamiento: https://github.com/Backas03/VocaLRC/issues
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Demo (video): https://huggingface.co/Backas03/vocalrc-align-v1/resolve/main/assets/demo.mp4
- Grafica de lineas: https://huggingface.co/Backas03/vocalrc-align-v1/resolve/main/assets/lines-light.png
- Grafica de palabras: https://huggingface.co/Backas03/vocalrc-align-v1/resolve/main/assets/words-light.png
- VocaDB: https://vocadb.net
- LRCLIB: https://lrclib.net
- Cancion de la demo: https://www.youtube.com/watch?v=YyX9J1Azkx0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
