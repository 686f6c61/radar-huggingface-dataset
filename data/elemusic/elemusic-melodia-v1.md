# elemusic/elemusic-melodia-v1

## Resumen

`elemusic-melodia-v1` es un módulo de procesamiento de señal de audio en Python puro (NumPy y SciPy) desarrollado por eleMusic Labs (eleMusic Inc.) que implementa la extracción de melodía predominante (contorno de `f0`) en música polifónica. No es un modelo neuronal: no contiene pesos entrenados ni aprendizaje automático, sino una implementación desde cero del algoritmo de cuatro etapas de Salamon y Gómez (IEEE TASLP, 2012) junto con el filtro de igual sonoridad de la especificación ReplayGain 1.0.

El problema que resuelve es la obtención de la trayectoria de tono fundamental de la voz o instrumento principal en mezclas polifónicas sin depender de bibliotecas C++ con licencias copyleft (AGPLv3 o GPL). Se distribuye como archivo único `elemusic_melodia.py` con licencia Apache 2.0, sin dependencias más allá de NumPy y SciPy (BSD-3-Clause).

Su relevancia radica en que cubre una necesidad habitual en pipelines de MIR, identificación de versiones (cover-song identification) y evaluación de audio, ofreciendo una alternativa permisiva y portable con un rendimiento en tiempo real de aproximadamente 42x sobre CPU Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Algoritmo DSP determinista de 4 etapas (sin red neuronal, 0 pesos aprendidos) |
| Parametros totales | 0 (sin parametros entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesamiento por tramas; ventana Hann de 2048 muestras, hop de 128 muestras a 44.1 kHz) |
| Tipos de cuantizacion | No aplica; calculo en float64 (filtros IIR y saliencia) y salida float32 |
| Idiomas soportados | No aplica (procesamiento de audio; la model card declara `en` como idioma de documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; modulo Python unico `elemusic_melodia.py` (SHA-256 `c2d6b84b014bdc32c95d82d6b0272375d02044a9182b152f69dcd918644eb2a0`) |

## Arquitectura y entrenamiento

El modulo implementa el algoritmo publicado por Salamon y Gomez (2012) para extraccion de melodia predominante mediante caracteristicas de contorno de tono, en cuatro etapas: (1) preenfasis de igual sonoridad con un filtro IIR Yule-Walker de orden 10 a 44.1 kHz (`max |z| = 0.8973`) en cascada con un paso alto Butterworth de orden 2 (`max |z| = 0.9850`), todo en float64 para evitar deriva de polos en recursiones; (2) extraccion de picos de STFT con ventana Hann centrada de 2048 muestras, hop de 128 muestras (2.9025 ms a 44.1 kHz), `rfft` de 4096 puntos, interpolacion parabolica en magnitud logaritmica y poda de picos por debajo de -40 dB; (3) suma armonica de saliencia sobre 601 bins logaritmicos con resolucion de 5 cents y nucleo de 20 armonicos (`alpha = 0.8^(h-1)`, coseno al cuadrado) entre 55 Hz (A1) y 1760 Hz (A6); y (4) seguimiento iterativo de contornos con siembra y crecimiento (continuidad de 80 cents por hop, puenteo de huecos de 100 ms, duracion minima de 100 ms), decision de sonoridad bimodal con guarda unimodal para melodia solista, eliminacion de duplicados de octava en 3 pasadas (1200 +/- 50 cents) y relleno opcional de tramas no sonoras mediante contornos secundarios (`guessUnvoiced=True`).

No existe entrenamiento ni ajuste con datos: todos los coeficientes provienen de las ecuaciones publicadas y de la especificacion ReplayGain 1.0 de David Robinson (2001). La validacion se realizo sobre 80 pistas polifonicas estratificadas (207.24 minutos de audio a 44.1 kHz) comparando contra contornos de referencia y controles negativos con orden de compases aleatorizado 20 veces.

## Capacidades

- Extraccion de `f0` predominante (melodia) en audio polifonico mono a 44.1 kHz, con salida de frecuencia en Hz por trama (0.0 en tramas no sonoras) y un valor de confianza.
- Resolucion temporal de 2.9025 ms por trama (hop de 128 muestras).
- Rango de tono cubierto de 55 Hz (A1) a 1760 Hz (A6) con bins de 10 cents en la saliencia.
- Filtrado de igual sonoridad conforme a ReplayGain 1.0.
- Relleno opcional de tramas no sonoras mediante contornos secundarios (`guessUnvoiced`).
- Interfaz programatica (`extract_predominant_f0`) y CLI independiente (`IN.npy -> OUT.npz`).
- Carga directa del modulo desde Hugging Face Hub mediante `hf_hub_download`.
- Sin dependencias copyleft: solo NumPy y SciPy (BSD-3-Clause).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Identificacion de versiones (cover-song identification): extraer el contorno de `f0` de la melodia predominante de una mezcla y compararlo con el de la grabacion original; la tolerancia a acompanamiento polifonico y la resolucion de 2.9 ms permiten alinear contornos incluso con diferencias de tempo o instrumentacion.
- Evaluacion de sistemas de separacion de fuentes: usar el contorno extraido como referencia objetiva para medir si la pista vocal separada conserva la trayectoria melodica de la mezcla original.
- Transcripcion melodica asistida: alimentar el contorno de `f0` a un transcriptor simbolico posterior (cuantizacion a notas MIDI) en herramientas de notacion o analisis musical.
- Indexacion y busqueda de catalogo musical: generar descriptores de melodia por pista para busqueda por similitud o deteccion de plagio en bibliotecas grandes, aprovechando el rendimiento de 42.3x en tiempo real (2.835 s medianos por pista de 2 minutos en CPU Apple Silicon).
- Analisis de interpretacion vocal o instrumental: estudiar vibrato, desviaciones de afinacion y articulacion a partir de la serie temporal de `f0` con confianza por trama.
- Pipeline de produccion sin riesgo de licencias: integrar la extraccion en servicios comerciales o distribuidos sin arrastrar dependencias AGPLv3/GPL, al ser Apache 2.0 y solo requerir NumPy y SciPy.
- Procesamiento por lotes en servidor: el worker CLI (`python elemusic_melodia.py input_mono_44k.npy output_f0.npz '{"guessUnvoiced": true}'`) permite ejecutar la extraccion como paso aislado en colas de trabajos o contenedores sin entorno Python complejo.

## Benchmarks y rendimiento

Datos de validacion publicados en la model card sobre 80 pistas polifonicas estratificadas (207.24 minutos a 44.1 kHz):

| Metrica | Valor |
|---|---|
| Pearson r (similitud de melodia) | 0.9767 |
| Spearman rho | 0.9727 |
| Delta absoluto medio / mediano | 0.0276 / 0.0218 |
| Margen de acuerdo frente a control negativo | 98.75% (79 / 80) |
| Tiempo mediano por pista de 2 minutos (CPU Apple Silicon, 1 proceso) | 2.835 s (42.3x tiempo real) |

No se han publicado comparativas frente a otras implementaciones de extraccion de melodia (por ejemplo, la implementacion original en MATLAB o wrappers de Essentia/Vamp) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modulo se ejecuta en CPU y no usa GPU.
- CPU: cualquier procesador con Python 3 y NumPy/SciPy; el benchmark de referencia se midio en Apple Silicon con un unico proceso.
- Memoria: el procesamiento es por tramas sobre el array de audio completo en memoria; para pistas de varios minutos a 44.1 kHz en float32 el consumo es del orden de decenas de MB, sin requisitos especiales.
- GPU recomendadas: no aplica.
- Despliegue: instalacion via `pip install git+https://github.com/eleMusicLabs/elemusic-melodia.git`, carga del archivo unico desde Hugging Face Hub con `hf_hub_download`, o ejecucion como CLI independiente (`IN.npy -> OUT.npz`).
- Latencia y throughput: 2.835 s medianos por pista de 2 minutos en CPU Apple Silicon (42.3x tiempo real); no se han publicado cifras para otras plataformas.

## Comparativa con modelos similares

| Herramienta | Tipo | Licencia | Dependencias | Notas |
|---|---|---|---|---|
| elemusic-melodia-v1 | DSP puro Python (NumPy/SciPy) | Apache 2.0 | NumPy, SciPy (BSD-3-Clause) | Implementacion desde cero de Salamon y Gomez (2012); 0 pesos; 42.3x tiempo real en CPU Apple Silicon |
| Implementacion original de Salamon y Gomez (2012) | MATLAB | No disponible en la informacion proporcionada | MATLAB | Algoritmo de referencia del que deriva este modulo |
| Especificacion ReplayGain 1.0 | Especificacion de filtro | No disponible en la informacion proporcionada | No aplica | Solo define los coeficientes del filtro de igual sonoridad, no la extraccion de melodia |

No se dispone de datos comparativos de rendimiento frente a otras implementaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Frecuencia de muestreo fija: los coeficientes del filtro IIR Yule-Walker de orden 10 estan especificados para 44.1 kHz; es obligatorio remuestrear la entrada a 44.1 kHz mono float32 antes de la extraccion.
- Rango de tono limitado: la saliencia cubre de 55 Hz (A1) a 1760 Hz (A6); notas fuera de ese rango no se detectan.
- Entrada mono: el modulo espera una forma de onda mono; las mezclas estereo deben convertirse previamente.
- Sin aprendizaje: al ser un algoritmo DSP determinista, su precision depende de las suposiciones del metodo original (melodia predominante con contorno continuo); pasajes con multiples melodias simultaneas o texturas muy densas pueden degradar la deteccion.
- El relleno de tramas no sonoras (`guessUnvoiced=True`) es opcional y puede introducir contornos secundarios que no correspondan a la melodia principal.
- Licencia Apache 2.0: permisiva para uso comercial; se solicita citar el articulo original de Salamon y Gomez (2012) si se usa la implementacion.
- El modulo no realiza ninguna funcion de generacion, clasificacion semantica ni comprension de audio; su alcance es exclusivamente la extraccion de `f0` predominante.

## Enlaces

- Hugging Face: https://huggingface.co/elemusic/elemusic-melodia-v1
- Repositorio GitHub: https://github.com/eleMusicLabs/elemusic-melodia
- Integracion continua (CI): https://github.com/eleMusicLabs/elemusic-melodia/actions/workflows/ci.yml
- eleMusic Labs: https://elemusiclabs.com
- eleMusic Create (servidor MCP remoto): https://create.elemusiclabs.com/mcp-setup
- GitHub elemusic-studio-mcp: https://github.com/eleMusicLabs/elemusic-studio-mcp
- eleMusic Free MIDI Studio: https://elemusic.studio
- elemusic.fm: https://elemusic.fm
- Perfil GitHub de eleMusicLabs: https://github.com/eleMusicLabs
- Articulo de referencia: Salamon, J. y Gomez, E., "Melody Extraction From Polyphonic Music Signals Using Pitch Contour Characteristics", IEEE Transactions on Audio, Speech, and Language Processing, vol. 20, no. 6, pp. 1759-1770, 2012, DOI: 10.1109/TASL.2012.2188515
