# mikinko/wav2vec2-base-SK-17k_fav-kky-forced-aligner-VR26

## Resumen

El modelo `mikinko/wav2vec2-base-SK-17k_fav-kky-forced-aligner-VR26` es un alineador forzado (forced aligner) para eslovaco desarrollado por el usuario mikinko. Dado un audio y su transcripcion, devuelve los tiempos de inicio y fin de cada palabra, ademas de etiquetas de eventos (pausas, risas, respiraciones) y palabras cortadas. No es un sistema de reconocimiento automatico del habla: no transcribe, solo temporiza un texto que ya se posee. Se construye sobre el encoder `fav-kky/wav2vec2-base-sk-17k` (95 M parametros), afinado para producir posteriores de fonemas.

La relevancia tecnica del modelo radica en su diseno hibrido NN-HMM: en lugar de una cabeza CTC (que produce picos y desplazamientos de frontera), emplea una capa lineal que mapea 768 dimensiones a 186 clases (62 unidades x 3 estados HMM) y decodifica con Viterbi sobre un grafo de palabras construido a partir de la transcripcion. Segun la model card, esto elimina el sesgo constante de las fronteras tipico de los alineadores CTC.

El repositorio ocupa 0,4 GB y se distribuye bajo una licencia no comercial derivada de la nyra health Non-Commercial Research License, ademas de la CC-BY-NC-SA 4.0 del modelo base. No carga en un pipeline estandar de `transformers`; requiere el script `align.py` incluido en el repositorio. La fecha de creacion indicada es el 17 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 base + cabeza lineal con decodificacion hibrida NN-HMM (Viterbi sobre grafo de palabras) |
| Parametros totales | 95 M (encoder); cabeza lineal 768 -> 186 clases |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por fragmentos; el entrenamiento uso recortes de hasta 12 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eslovaco (sk) |
| Licencia | other (nyra health Non-Commercial Research License + CC-BY-NC-SA 4.0 del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema consta de cuatro componentes: un encoder Wav2Vec2 base afinado que produce tramas de 20 ms remuestreadas a 10 ms; una cabeza lineal de 768 a 186 clases (45 fonemas eslovacos, silencio y 15 etiquetas de evento, multiplicados por 3 estados HMM); un decodificador que divide las posteriores por las probabilidades a priori de clase y ejecuta Viterbi sobre un grafo de palabras generado desde la transcripcion (el mismo grafo y decodificador del alineador nyra); y un front-end de texto con reglas de grafema-a-fonema para eslovaco, con variantes de asimilacion y lecturas multiples para numeros, ordinales, fechas, horas, porcentajes, abreviaturas y palabras extranjeras. Incluye una regla de parada que hace comenzar las palabras con oclusiva o africada en la explosion, no en el cierre silencioso previo.

El entrenamiento se realizo por destilacion de conocimiento desde un profesor HMM: un alineador nyra (WavLM-large + GMM-HMM, no publicado) etiqueto cada trama de 10 ms del audio de entrenamiento y esa ruta de estados fue el objetivo de la entropia cruzada. Se usaron aproximadamente 65 horas (19,5 mil clips) de habla eslovaca con transcripciones verificadas manualmente (lectura, conversacional y espontanea, parte con ruido de fondo). La receta: 15.000 pasos, batch 8, recortes de hasta 12 s, AdamW (encoder 5e-5, cabeza 1e-3, schedule one-cycle), extractor de caracteristicas congelado y un 30 % de lotes con musica o ruido anadido a 5-15 dB. Entrenamiento en una RTX 3090 durante unos 40 minutos. Segun el autor, partir de un afinado CTC de ASR del mismo base en lugar del encoder preentrenado crudo dio las mismas puntuaciones, por lo que no se necesita etapa ASR.

## Capacidades

- Alineacion forzada de palabras: devuelve inicio y fin en segundos de cada token de la transcripcion, en orden.
- Temporizacion de etiquetas de relleno y eventos: `[UH]`, `[UM]`, `[laughter]`, `[breath]`, entre otras.
- Temporizacion de palabras cortadas (tipo `dob-`) y de tokens escritos como numeros, simbolos y abreviaturas (`2024`, `15 %`, `DPH`, `napr.`, `s. r. o.`).
- Front-end de texto eslovaco con grafema-a-fonema y variantes de asimilacion.
- Lecturas multiples para numeros, ordinales, fechas, horas, porcentajes, parrafos y palabras extranjeras comunes, con seleccion por parte del decodificador segun el audio.
- Regla de parada para oclusivas y africadas que ajusta el inicio al estallido.
- Salida en JSON y TextGrid.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- No soporta vision ni audio mas alla del procesamiento de senal de entrada.

## Casos de uso

- Subtitulado y sincronizacion de subtitulos: dado un video con transcripcion verificada, el modelo produce marcas de tiempo por palabra para generar subtitulos karaoke o resaltados sincronizados, gracias a su error medio de inicio de 21-22 ms en habla leida y conversacional.
- Correccion y control de calidad de transcripciones: al alinear una transcripcion existente contra el audio, los tokens que no se pueden colocar (`null`) o los desajustes de duracion revelan errores u omisiones en el texto.
- Analisis linguistico y corpus orales: extraccion de duraciones de palabra, pausas y eventos (risas, respiraciones) para estudios foneticos o de habla espontanea, con salida TextGrid compatible con Praat.
- Anotacion de datasets de habla: generacion automatica de alineaciones a nivel de palabra para corpus eslovacos que luego se usan en entrenamiento de ASR u otros modelos, con la ventaja de que el modelo no altera el texto.
- Investigacion en tecnologias del habla: linea base reproducible para comparar alineadores CTC frente a hibridos NN-HMM, con el codigo `align.py` y las metricas publicadas.
- Verificacion de locuciones y doblaje: comprobacion de que la duracion de cada palabra en una locucion coincide con el guion, util en doblaje o audiodescripcion.
- Preprocesado para pipelines de audio: temporizacion de eventos y palabras como paso previo a segmentacion, diarizacion o analisis de solapamientos.

## Benchmarks y rendimiento

Evaluacion con fronteras de palabra temporizadas manualmente en Praat: 21 clips de habla leida (474 palabras, inicios y fines) y 36 clips conversacionales y con ruido (613 palabras, inicios). Ningun clip esta en los datos de entrenamiento. Error absoluto medio en milisegundos (menor es mejor), regla de parada activada.

| Metrica | Profesor (nyra, WavLM-large) | Este modelo | Alineador CTC de letras, mismo base |
|---|---|---|---|
| Habla leida, inicio de palabra | 19,2 | 21,0 | 28,1 |
| Conversacional, inicio de palabra | 20,8 | 22,6 | 28,8 |
| Con ruido, inicio de palabra | 19,8 | 21,2 | 31,0 |
| Conversacional, fin de palabra | 23,8 | 28,7 | 55,4 |
| Inicios conversacionales dentro de 50 ms | 93,1 % | 92,9 % | 89,2 % |
| Inicio conversacional con musica a 10 dB | 24,0 | 24,7 | no disponible |

El error medio con signo de inicios y fines se mantiene dentro de ±6 ms. El modelo queda unos 2 ms por detras de su profesor en inicios y 5 ms en fines, con un encoder 3 veces mas pequeno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 95 M parametros en el encoder, la huella es reducida (del orden de menos de 1 GB en fp32, estimacion no publicada).
- GPU recomendadas: el autor entreno en una RTX 3090; la inferencia puede ejecutarse en GPU o CPU (`--device cpu`).
- Cabe en GPU de consumo: si, por el tamano del encoder; el repositorio ocupa 0,4 GB.
- Opciones de despliegue: script `align.py` incluido en el repositorio (dependencias: torch, transformers, numpy, numba, soundfile, soxr). No carga en un pipeline estandar de `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Error de inicio (conversacional) | Licencia |
|---|---|---|---|---|
| Este modelo (wav2vec2-base-SK-17k VR26) | 95 M | Hibrido NN-HMM con Viterbi | 22,6 ms | No comercial (nyra + CC-BY-NC-SA 4.0) |
| Profesor nyra (WavLM-large + GMM-HMM) | no disponible (WavLM-large) | Hibrido NN-HMM | 20,8 ms | no disponible (no publicado) |
| Alineador CTC de letras, mismo base | 95 M | CTC | 28,8 ms | no disponible |

## Limitaciones y advertencias

- Solo eslovaco. Las palabras extranjeras fuera de la lista incluida (`lib/swa/lex/foreign.tsv`) se leen con ortografia eslovaca mas una conjetura de tipo ingles.
- La transcripcion debe coincidir con lo dicho: palabras ausentes o sobrantes desplazan los tiempos vecinos.
- Lecturas inusuales de numeros (por ejemplo `4.` dicho "po stvrte") reciben la lectura mas cercana; una pausa dentro de un token escrito puede degradar la alineacion.
- No es un reconocedor: no tiene vocabulario de letras y no puede transcribir.
- No carga en un pipeline estandar de `transformers`; requiere el script incluido.
- Licencia no comercial: prohibido el despliegue en produccion, los servicios alojados o APIs, y cualquier modelo derivado hereda los mismos terminos. Requiere aceptar el acceso condicionado en Hugging Face.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de alineaciones incorrectas cuando el audio y el texto no coinciden.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikinko/wav2vec2-base-SK-17k_fav-kky-forced-aligner-VR26
- Modelo base: https://huggingface.co/fav-kky/wav2vec2-base-sk-17k
