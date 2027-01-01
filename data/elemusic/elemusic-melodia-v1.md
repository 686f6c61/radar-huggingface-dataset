# elemusic/elemusic-melodia-v1

## Resumen

`elemusic-melodia-v1` es una implementación en Python puro (NumPy y SciPy) del algoritmo de extracción de melodía predominante basado en contornos de tono publicado por Justin Salamon y Emilia Gómez en IEEE TASLP (2012), junto con el filtro de igual sonoridad de la especificación ReplayGain 1.0. Lo desarrolla eleMusic Labs (eleMusic Inc.) y se distribuye como módulo de un solo archivo con licencia Apache 2.0, sin pesos aprendidos y sin dependencias copyleft.

El problema que resuelve es la extracción de la frecuencia fundamental (f0) de la melodía predominante en mezclas polifónicas —voz, vientos, cuerdas, guitarra o sintetizadores sobre acompañamiento— sin obligar a enlazar dependencias AGPLv3 o GPL en C++ habituales en herramientas de MIR como Melodia o Essentia. Es relevante para pipelines de recuperación de información musical (MIR), identificación de versiones (cover-song identification) y evaluación de audio donde las restricciones de licencia del stack de análisis son un criterio de selección.

Técnicamente no es una red neuronal: es un pipeline determinista de procesado digital de señal en cuatro etapas (pre-énfasis de igual sonoridad, extracción de picos STFT con interpolación parabólica, suma armónica de saliencia en 601 bins y seguimiento iterativo de contornos de tono con decisión de sonoridad). Opera a 44,1 kHz en mono, con un hop de 128 muestras (2,9025 ms) y un rango de tono de 55 Hz (A1) a 1760 Hz (A6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline DSP determinista de 4 etapas (pre-énfasis IIR + STFT con interpolación parabólica + suma armónica de saliencia + seguimiento iterativo de contornos de tono); sin pesos aprendidos |
| Parametros totales | 0 (sin pesos entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa audio a 44,1 kHz con ventana Hann de 2048 muestras, hop de 128 muestras (2,9025 ms) y FFT de 4096 puntos |
| Tipos de cuantizacion | No aplica; la señal se procesa en float64 internamente (el módulo recibe waveform mono float32) |
| Idiomas soportados | Inglés (etiqueta de la model card); el algoritmo es independiente del idioma, opera sobre audio |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (módulo Python `elemusic_melodia.py` de un solo archivo, sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: la implementación deriva directamente de las ecuaciones publicadas del algoritmo de Salamon y Gómez (2012) y de la especificación ReplayGain 1.0 (David Robinson, 2001). El pipeline tiene cuatro etapas encadenadas. La primera aplica un pre-énfasis de igual sonoridad en float64 mediante un filtro IIR Yule-Walker de orden 10 a 44,1 kHz (polo máximo `|z| = 0,8973`) en cascada con un paso alto Butterworth de orden 2 (`|z| = 0,9850`), ejecutado con `scipy.signal.lfilter` para evitar la deriva de polos en recursión float32. La segunda extrae picos de la STFT con ventana Hann centrada de 2048 muestras, hop de 128 muestras, `rfft` de 4096 puntos, interpolación parabólica de bin y amplitud en magnitud logarítmica y poda de picos por fotograma a -40 dB.

La tercera etapa construye una saliencia de suma armónica en 601 bins logarítmicos (resolución de 10 cents por bin, de 55 Hz a 1760 Hz) mediante reparto fino de 5 cents multiplicado en BLAS float64 contra un kernel de 20 armónicos (`alpha = 0,8^(h-1)`, coseno al cuadrado). La cuarta etapa realiza seguimiento iterativo de contornos de tono con siembra y crecimiento (continuidad de 80 cents por hop, puenteo de huecos de 100 ms, duración mínima de contorno de 100 ms), decisión de sonoridad bimodal con guarda unimodal para melodía solista, eliminación de duplicados de octava en 3 pasadas de 1200 ± 50 cents y, opcionalmente con `guessUnvoiced=True`, relleno secundario de fotogramas no sonoros.

## Capacidades

- Extracción de f0 de melodía predominante en mezclas polifónicas, con salida de pitch en Hz por fotograma y una puntuación de confianza.
- Detección de sonoridad (voicing) con decisión bimodal y guarda para melodía solista.
- Eliminación de duplicados de octava en tres pasadas (1200 ± 50 cents).
- Relleno opcional de fotogramas no sonoros desde contornos secundarios (`guessUnvoiced=True`).
- Ejecución como módulo importable (`extract_predominant_f0`) o como CLI independiente (`IN.npy -> OUT.npz`).
- Carga directa desde Hugging Face Hub mediante `hf_hub_download` y `importlib`.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Análisis de MIR en producción sin dependencias copyleft: permite extraer la melodía predominante de pistas polifónicas en pipelines comerciales con licencia Apache 2.0, evitando el enlazado de AGPLv3/GPL de bibliotecas C++ habituales.
- Identificación de versiones (cover-song identification): la salida de contornos de f0 a resolución de 2,9025 ms alimenta comparadores de similitud melódica entre una consulta y un catálogo.
- Evaluación de audio y control de calidad: comparar la melodía extraída con una referencia para detectar desvíos en procesos de masterización, remezcla o síntesis.
- Transcripción asistida de líneas melódicas: obtener contornos de f0 fiables en grabaciones con voz, cuerdas o guitarra solista sobre acompañamiento para alimentar herramientas de notación.
- Segmentación y alineado de pistas en catálogos musicales: usar la confianza por fotograma para localizar secciones vocales o de instrumento solista.
- Investigación reproducible en MIR: servir de referencia determinista y sin pesos para comparar algoritmos de extracción de melodía o validar implementaciones frente a Melodia y Essentia.
- Procesado por lotes en CPU: con un tiempo mediano de 2,835 s por pista de 2 minutos en CPU de Apple Silicon (42,3x tiempo real, un proceso), es viable procesar catálogos completos en un servidor sin GPU.

## Benchmarks y rendimiento

La model card reporta una validación sobre 80 pistas polifónicas estratificadas (207,24 minutos de audio a 44,1 kHz) frente a contornos de melodía predominante de referencia y controles negativos con 20x barajado de compases:

| Métrica | Valor |
|---|---|
| Pearson r (Melody Similarity) | 0,9767 |
| Spearman rho | 0,9727 |
| Delta absoluto medio / mediano | 0,0276 / 0,0218 |
| Margen de acuerdo frente al suelo de control negativo | 98,75 % (79 / 80) |
| Tiempo mediano por pista de 2 minutos (CPU Apple Silicon, 1 proceso) | 2,835 s (42,3x tiempo real) |
| SHA-256 del módulo | `c2d6b84b014bdc32c95d82d6b0272375d02044a9182b152f69dcd918644eb2a0` |

No se han publicado resultados de benchmarks comparativos con otros modelos o bibliotecas (por ejemplo Melodia o Essentia) en la información disponible.

## Requisitos de hardware

- No requiere VRAM: no hay pesos ni inferencia en GPU; la ejecución es en CPU con NumPy y SciPy.
- CPU recomendada: cualquier CPU moderna de escritorio o servidor; la medición de referencia es un Apple Silicon con un solo proceso a 42,3x tiempo real.
- GPU: no aplica y no aporta ventaja, ya que el pipeline es DSP clásico (IIR, FFT, BLAS en float64).
- Despliegue: `pip install git+https://github.com/eleMusicLabs/elemusic-melodia.git`, carga directa del archivo `elemusic_melodia.py` desde Hugging Face Hub o CLI `python elemusic_melodia.py input_mono_44k.npy output_f0.npz '{"guessUnvoiced": true}'`.
- Latencia y throughput: 2,835 s por pista de 2 minutos a 44,1 kHz en CPU de Apple Silicon (un proceso); el resto de hardware no está documentado.
- Almacenamiento: módulo de un solo archivo Python; no requiere descarga de pesos.

## Comparativa con modelos similares

| Criterio | elemusic-melodia-v1 | Melodia (Salamon y Gómez, algoritmo original) | Essentia (predominant melody) |
|---|---|---|---|
| Tipo | Implementación DSP en Python puro | Algoritmo de referencia (implementación C++ histórica) | Biblioteca de MIR en C++ con bindings |
| Pesos | 0 (determinista) | 0 (determinista) | 0 (determinista) |
| Licencia | Apache 2.0 | No disponible en la información proporcionada | AGPLv3 (según el contexto de la model card) |
| Dependencias | NumPy y SciPy (BSD-3-Clause) | No disponible en la información proporcionada | C++ y stack con copyleft |
| Entrada | Mono float32 a 44,1 kHz | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Rango de tono | 55 Hz (A1) a 1760 Hz (A6) | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Rendimiento | Pearson r 0,9767 sobre 80 pistas | No disponible en la información proporcionada | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Frecuencia de muestreo fija: los coeficientes del filtro IIR Yule-Walker de orden 10 están especificados para 44,1 kHz; es obligatorio remuestrear la entrada a 44,1 kHz mono float32 antes de la extracción.
- Rango de tono limitado: la saliencia cubre únicamente de 55 Hz (A1) a 1760 Hz (A6); melodías fuera de ese rango no se representan.
- Sin modelo lingüístico ni generativo: no realiza generación de texto, código, razonamiento ni tool calling; es una herramienta de procesado de señal.
- No dispone de benchmarks comparativos frente a Melodia o Essentia en la información proporcionada, por lo que la superioridad relativa no está demostrada.
- El rendimiento de 42,3x tiempo real está medido en CPU de Apple Silicon con un proceso; no hay datos de latencia en otros entornos.
- Sesgos: al ser un algoritmo determinista sin datos de entrenamiento, no hay sesgos de dataset, pero puede presentar errores sistemáticos en mezclas con instrumentación densa o melodías no dominantes.
- Riesgo de alucinación: no aplica en el sentido habitual; no obstante, la decisión de sonoridad puede asignar pitch a fotogramas sin melodía real, algo mitigable con la puntuación de confianza y con la poda a -40 dB.
- Licencia Apache 2.0 permisiva para uso comercial, con obligación de mantener avisos de licencia y de citar el artículo original según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elemusic/elemusic-melodia-v1
- Repositorio GitHub: https://github.com/eleMusicLabs/elemusic-melodia
- CI: https://github.com/eleMusicLabs/elemusic-melodia/actions/workflows/ci.yml
- EleMusic Labs: https://elemusiclabs.com
- Configuración del MCP de eleMusic Create: https://create.elemusiclabs.com/mcp-setup
- Repositorio del MCP: https://github.com/eleMusicLabs/elemusic-studio-mcp
- EleMusic Free MIDI Studio: https://elemusic.studio
- elemusic.fm: https://elemusic.fm
- Perfil de GitHub: https://github.com/eleMusicLabs
- Perfil de Hugging Face: https://huggingface.co/elemusic
