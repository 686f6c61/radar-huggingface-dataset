# cella110n/SushiUI-Harmony

## Resumen

SushiUI Harmony es una familia de modelos pequenos de inferencia en CPU para reconocimiento de acordes, notas de bajo y extensiones armonicas en musica, publicada por el usuario cella110n dentro del ecosistema del proyecto SushiUI. El repositorio agrupa seis versiones (v1, v2, v3, v4.1-motion, v4.2 y v5 experimental) en archivos `safetensors` independientes, cada uno autosuficiente para ejecutarse localmente sin descargar otros modelos.

El modelo resuelve un problema de music information retrieval (MIR): estimar la armonia de una grabacion de audio de forma ligera y local, sin depender de GPUs ni de servicios en la nube. La version v5 incorpora un codificador de pitch sensible a octava de 183.610 parametros aprendidos y un decodificador conjunto que sigue acordes superiores y bajo a intervalos de 100 ms. No utiliza Transformer ni rama separada de timbre.

Su relevancia actual es limitada pero especifica: se trata de un lanzamiento muy reciente (diciembre de 2026), con 0 descargas y 0 likes, pensado para integrarse en las controles de armonia de SushiUI y no como modelo generalista. La licencia Apache 2.0 y el formato safetensors facilitan su reutilizacion en herramientas de analisis musical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal propia con codificador de pitch y decodificador conjunto (sin Transformer) |
| Parametros totales | No disponible (v5: 183.610 parametros aprendidos solo en el codificador de pitch) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (trabaja sobre frames anotados de 100 ms) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La version v5 emplea un codificador de pitch sensible a octava con siete octavas a tres bins por semitono y cuatro capas residuales dilatadas. El decodificador conjunto rastrea el acorde superior y el bajo a intervalos de 100 ms mediante una ruta conjunta de 204 clases de acorde y 12 clases de pitch de bajo, permitiendo que las voces superiores y el bajo cambien de forma independiente o simultanea. Tambien incluye el clasificador candidato de cuartas de versiones anteriores. Las versiones previas (v1 a v4.2) combinan redes de temporalidad, redes base y, en v2, un detector separado para posibles apilamientos de cuartas.

El entrenamiento de v5 utilizo 180 grabaciones completas con supervision parcial y 142 ejemplos sinteticos, con seleccion sobre 31 elementos de validacion; el codificador mas pequeno supero a seis variantes en el objetivo de validacion. La v4.2 realizo fine-tuning mezclando 780 ejemplos previos con 93 grabaciones adicionales, usando solo extractos alineados con la partitura para etiquetar y tratando las extensiones no listadas como desconocidas; la seleccion de checkpoint y la calibracion usaron 65 ejemplos de validacion. No se menciona RLHF ni DPO.

## Capacidades

- Estimacion de acordes (root y calidad) y notas de bajo en audio musical.
- Deteccion de inversiones (root, calidad y bajo correctos en inversiones anotadas).
- Estimacion de extensiones (septimas, acordes de quinta abierta, cuartas).
- Analisis en ventanas de 100 ms, alineado con frames musicales.
- Clasificacion candidata de apilamientos de cuartas (quartal) en v5.
- Inferencia local en CPU sin descarga de modelos adicionales.
- Modos de tension configurables (Standard, Precision, Strict) que ajustan umbrales de extension.
- Verificacion SHA-256 del archivo descargado por el servidor.
- No dispone de tool calling, agentes, capacidades multilingues ni modalidad de vision.

## Casos de uso

- Generacion de partituras cifradas en tiempo casi real: el modelo estima acordes y bajo a 100 ms por frame, lo que permite producir cifrados armonicos sincronizados con la grabacion en aplicaciones de transcripcion musical.
- Analisis armonico offline en dispositivos sin GPU: al ser modelos pequenos y con inferencia en CPU, pueden ejecutarse en portatiles o servidores modestos para procesar bibliotecas de canciones completas.
- Herramientas de practica musical: la deteccion de bajo y extensiones permite mostrar al interprete la progresion armonica y las notas graves mientras toca sobre una pista.
- Investigacion en music information retrieval: disponible bajo Apache 2.0 y en safetensors, sirve como linea base reproducible para comparar metodos de reconocimiento de acordes y de deteccion de inversiones en conjuntos validados.
- Integracion en el servidor SushiUI: el archivo se coloca en `models/harmony/` o se descarga y verifica por SHA-256, habilitando el control de armonia dentro de la aplicacion sin infraestructura adicional.
- Deteccion de acordes con quinta abierta y cuartas: util en generos donde predominan power chords, mediante la version v5 y su clasificador candidato de cuartas.
- Comparacion de versiones en un flujo de evaluacion: el servidor mantiene analisis en cache separados por version, permitiendo alternar v4.2 y v5 para contrastar resultados sobre un mismo audio.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes sobre frames anotados; en v5, la ultima columna es "menor es mejor"):

| Grupo de test | Modelo | Body | Inversions | Extra slash |
|---|---|---|---|---|
| 22 grabaciones de la evaluacion v4.2 | v4.2 | 56,15 | 41,72 | 3,94 |
| Mismas 22 grabaciones | v5 | 62,67 | 50,10 | 5,22 |
| 7 grabaciones adicionales | v4.2 | 62,85 | 41,08 | 3,16 |
| Mismas 7 grabaciones | v5 | 60,85 | 48,87 | 8,17 |

Comparativa de variantes de v4.2 sobre frames de referencia (22 grabaciones de 21 obras):

| Variante | Root + quality | Inversion | Extra sevenths (menor mejor) | Listed sevenths |
|---|---|---|---|---|
| v4.1-motion | 53,02 | 39,24 | 16,38 | 57,55 |
| Solo fine-tuning | 52,50 | 38,21 | 17,21 | 58,45 |
| Solo calibracion | 56,68 | 41,60 | 11,14 | 55,77 |
| v4.2 | 56,15 | 41,72 | 12,12 | 56,60 |

Prueba adicional sobre 160 grabaciones y ejercicios: la comprobacion de acordes slash breves (bajo de un lado y acorde del otro) no detecto casos de 100 ni 200 ms; a 300 ms marco tres casos en v4.2 y uno en v4.1-motion. El autor indica que estos resultados son exploratorios y que los grupos son pequenos.

## Requisitos de hardware

- VRAM estimada: no disponible; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; disenado expresamente para CPU.
- Cabe en GPU consumer: no requiere GPU.
- Opciones de despliegue: servidor SushiUI (descarga y verificacion SHA-256 del archivo o colocacion manual en `models/harmony/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el analisis se realiza por frames de 100 ms y el servidor mantiene caches separadas por version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SushiUI Harmony v5 | No disponible (codificador: 183.610) | No aplica (frames de 100 ms) | Body 62,67 / Inversions 50,10 en 22 grabaciones | Apache 2.0 | Hugging Face |
| SushiUI Harmony v4.2 | No disponible | No aplica | Body 56,15 / Inversions 41,72 en 22 grabaciones | Apache 2.0 | Hugging Face |
| SushiUI Harmony v4.1-motion | No disponible | No aplica | Root+quality 53,02 en el conjunto comparado | Apache 2.0 | Hugging Face |
| Otros modelos de reconocimiento de acordes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los grupos de evaluacion son pequenos (22, 7 y 31 elementos) y el autor advierte de que no establecen una mejora general.
- v5 tiene caracter experimental: puede introducir acordes slash extra y omitir power chords, septimas y extensiones.
- Las partituras de referencia pueden omitir notas reales, lo que introduce ruido en las metricas.
- Los power chords en mezclas completas siguen siendo dificiles de detectar.
- La evaluacion de v4.2 se inclina hacia musica idol y anime, por lo que la generalizacion a otros generos es incierta.
- La calibracion sola supero a v4.2 en root y quality en el conjunto comparado; la comparacion no aisla el efecto de la limpieza de datos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia.
- El repositorio registra 0 descargas y 0 likes y no declara idiomas ni pipeline, lo que indica un proyecto en fase temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cella110n/SushiUI-Harmony
- Indice de versiones y hashes: https://huggingface.co/cella110n/SushiUI-Harmony/blob/main/versions.json
- Licencia Apache 2.0: https://huggingface.co/cella110n/SushiUI-Harmony/blob/main/LICENSE
- Archivo v5 experimental: https://huggingface.co/cella110n/SushiUI-Harmony/blob/main/harmony-v5.safetensors
- Archivo v4.2: https://huggingface.co/cella110n/SushiUI-Harmony/blob/main/harmony-v4.2.safetensors
- Archivo v4.1-motion: https://huggingface.co/cella110n/SushiUI-Harmony/blob/main/harmony-v4.1-motion.safetensors
