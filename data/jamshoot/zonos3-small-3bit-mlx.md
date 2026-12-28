# Jamshoot/ZONOS3-Small-3bit-MLX

## Resumen

ZONOS3-Small-3bit-MLX es una cuantización no oficial en 3 bits del modelo de síntesis de voz Zyphra/ZONOS3-Small, publicada por el usuario Jamshoot y empaquetada para ejecutarse en Apple Silicon mediante la librería MLX Audio. El modelo convierte texto en voz con clonación de hablante a partir de una muestra de referencia corta: 5 a 10 segundos de audio son suficientes. Es un modelo Mixture-of-Experts con aproximadamente 9.739 millones de parámetros totales según los metadatos del Hub.

La relevancia de esta versión es práctica: reduce el tamaño en disco a 33,02 GB frente a los 40,41 GB de la variante MLX NVFP4, y en una prueba medida en un chip M5 Pro con 48 GB de memoria unificada reduce el tiempo mediano de generación de 55,21 s a 9,87 s (5,6 veces más rápido), con calidad de voz y error de palabra prácticamente idénticos en 20 prompts cortos en inglés. Es, por tanto, una opción pensada para inferencia local en Mac con memoria unificada, no un modelo de texto.

El modelo hereda la cobertura multilingüe del base (más de 120 códigos de idioma, incluidos español, catalán, euskera, gallego y asturiano) y la licencia Apache 2.0. No obstante, el benchmark publicado por el autor solo cubre inglés, y el propio autor advierte de que los resultados pueden variar en otros idiomas, con pasajes largos o sin referencia de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (etiqueta del autor: "mixture-of-experts"); arquitectura interna detallada no disponible |
| Parametros totales | 9.739.002.816 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (expertos cuantizados con capas de 3 bits integradas en MLX Audio) |
| Idiomas soportados | Más de 120 códigos de idioma, incluidos af, am, ar, as, ast, az, ba, be, bg, bn, bo, br, bs, ca, ceb, ckb, cs, cy, da, de, el, en, eo, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, ht, hu, hy, id, ig, is, it, ja, jv, ka, kab, kam, kea, kk, km, kn, ko, ku, ky, la, lb, lg, ln, lo, lt, luo, lv, mg, mhr, mi, mk, ml, mn, mr, ms, mt, my, nb, ne, nl, nn, no, nso, ny, oc, om, or, pa, pl, ps, pt, ro, ru, rw, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tn, tr, ts, tt, ug, uk, umb, ur, uz, vi, wo, wuu, xh, yi, yo, yue, zh, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 33,0 GB) |

## Arquitectura y entrenamiento

La model card solo indica que el modelo es de tipo Mixture-of-Experts, que deriva de Zyphra/ZONOS3-Small y que esta publicación es una cuantización a 3 bits de los expertos, cargada mediante un cargador personalizado (`generate.py`) que configura las capas de 3 bits integradas en MLX Audio. El autor señala que el cargador por defecto de MLX Audio no es capaz de seleccionar estas capas automáticamente. No se publican detalles sobre el número de expertos, el número de parámetros activos por token, la arquitectura de la red neuronal física (codec o decodificador de audio), los datos de entrenamiento ni si hubo ajuste con RLHF o DPO.

Del material de referencia se deduce el proceso de cuantización y evaluación: el modelo se compara contra la variante MLX NVFP4 del mismo base, usando la misma referencia de voz de 44,1 kHz mono, sin transcripción, semilla 0, temperatura 0,75, top-k 80, top-p 0,69, penalización de repetición 2,4 y un máximo de 240 frames. La cuantización a 3 bits se aplica a los expertos, mientras que el decodificador de audio parece mantenerse fuera de esa reducción, dado que las métricas de calidad predicha y similitud de voz no se degradan de forma apreciable.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida de audio.
- Clonación de voz a partir de una referencia de 5 a 10 segundos de habla clara, sin necesidad de transcripción de la referencia.
- Diseño de voz ("voice-design" según las etiquetas del autor).
- Cobertura multilingüe amplia: más de 120 códigos de idioma, con soporte declarado para español, catalán, euskera, gallego y asturiano.
- Control de generación mediante semilla, temperatura, top-k, top-p, penalización de repetición y longitud máxima en segundos/frames.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso o modos de pensamiento; es un modelo de audio, no un LLM conversacional.
- No disponible: capacidades de visión o audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Audiolibros y narración local en Mac: el modelo permite generar voz sintética en un portátil con Apple Silicon sin depender de la nube; la generación de una frase corta ronda los 10 s en un M5 Pro con 48 GB, con una velocidad de 1,56 segundos de proceso por segundo de audio.
- Clonación de voz para accesibilidad: un usuario con dificultades para hablar puede grabar 5-10 segundos de su propia voz y generar mensajes personalizados; el flujo de referencia corta lo hace viable sin un corpus grande.
- Doblaje y localización de contenido: gracias a la cobertura de más de 120 idiomas, se pueden generar pistas de voz en distintos idiomas manteniendo la misma voz de referencia; útil para prototipos de doblaje antes de contratar locución profesional.
- Asistentes de voz embebidos en aplicaciones de escritorio macOS: el formato MLX y el requisito de Apple Silicon permiten integrar TTS en apps nativas con memoria unificada, sin GPU dedicada.
- Generación de avisos y notificaciones personalizadas: para sistemas que necesitan anunciar texto variable (recordatorios, alertas, mensajes de estado) con una voz consistente, el modelo ofrece baja latencia por frase y control de semilla para reproducibilidad.
- Investigación en síntesis de voz multilingüe: el modelo sirve como baseline cuantizado para estudiar el efecto de la cuantización a 3 bits en calidad y similitud de voz, dado que el autor publica las 40 mediciones del benchmark en `benchmark.csv`.
- Pruebas de calidad de voz y evaluación de TTS: la combinación de referencia de voz, semilla fija y parámetros de muestreo documentados facilita experimentos reproducibles en entornos de investigación con hardware Apple.

## Benchmarks y rendimiento

La model card publica un benchmark en inglés comparando esta versión 3 bits con la variante MLX NVFP4 del mismo modelo base, sobre 20 prompts cortos del conjunto ZTTS2-Eval Mini English Clean.

| Metrica | NVFP4 | Este modelo (3 bits) |
|---|---:|---:|
| Tamaño de ficheros del modelo, incluido decodificador | 40,41 GB | 33,02 GB |
| Tiempo mediano de generación | 55,21 s | 9,87 s |
| Duración mediana del audio | 5,97 s | 6,17 s |
| Segundos de proceso por segundo de audio (menor es mejor) | 7,97 | 1,56 |
| Tasa de error de palabra (WER, menor es mejor) | 2,37 % | 2,03 % |
| Similitud de voz (mayor es mejor) | 0,7718 | 0,7698 |
| Calidad de audio predicha (escala 1-5, mayor es mejor) | 3,474 | 3,515 |

Notas metodológicas del autor: los tiempos incluyen la codificación de la referencia y la decodificación, y excluyen la carga del modelo y la E/S de ficheros; cada prompt se midió una vez por modelo, incluyendo la primera petición; NVFP4 se ejecutó en dos sesiones (medianas de 98,72 s y 32,51 s) y la versión 3 bits en una; la carga del sistema varió entre sesiones. El benchmark se realizó en un M5 Pro con 48 GB de memoria unificada. No se publican resultados en otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni en idiomas distintos del inglés.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 33,02 GB en disco; el autor probó con 48 GB de memoria unificada en un M5 Pro. No se indica el mínimo exacto de memoria requerido.
- Hardware soportado: exclusivamente Apple Silicon (macOS, arm64). No hay soporte documentado para GPU NVIDIA, AMD o CPU x86.
- GPU recomendadas: no disponible (el modelo no está pensado para GPU dedicadas).
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon; el autor probó con 48 GB. No se indica si cabe en configuraciones de 16, 24 o 32 GB.
- Opciones de despliegue: MLX Audio con el script `generate.py` incluido y un cargador personalizado; el cargador por defecto de MLX Audio no selecciona automáticamente las capas de 3 bits. Requiere Python 3.12 arm64, Git y las dependencias de `requirements.txt`.
- Latencia y throughput: mediana de 9,87 s por generación de audio de 6,17 s en M5 Pro con 48 GB, lo que equivale a 1,56 segundos de proceso por segundo de audio.
- No disponible: latencia y throughput en otras configuraciones de memoria o chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware | Tamaño en disco |
|---|---|---|---|---|---|---|
| ZONOS3-Small-3bit-MLX (este) | 9,739 mil millones | No disponible | 3 bits MLX | Apache 2.0 | Apple Silicon | 33,02 GB |
| Zyphra/ZONOS3-Small (base) | 9,739 mil millones | No disponible | Original (sin cuantizar) | Apache 2.0 | No disponible | No disponible |
| mlx-community/ZONOS3-Small-nvfp4 | No disponible | No disponible | NVFP4 MLX | Apache 2.0 | Apple Silicon | 40,41 GB |

No se han identificado en la información disponible otros modelos de TTS comparables de la misma familia o tamaño con datos suficientes para una comparativa más amplia.

## Limitaciones y advertencias

- Cuantización no oficial: es un trabajo de terceros (Jamshoot), no validado por Zyphra; el autor indica que el cargador por defecto de MLX Audio no funciona y hay que usar `generate.py`.
- Rendimiento no verificado en idiomas distintos del inglés: el benchmark solo cubre 20 prompts cortos en inglés con referencia de voz; el autor advierte de que los resultados pueden variar en otros idiomas, pasajes largos o sin referencia.
- Reproducibilidad del benchmark limitada: cada prompt se midió una sola vez por modelo, las sesiones de NVFP4 tuvieron medianas muy distintas (98,72 s y 32,51 s) y la carga del sistema varió; el autor recomienda interpretar los tiempos con cautela.
- Restricciones de memoria: sin soporte documentado para hardware que no sea Apple Silicon; no se indica el mínimo de memoria unificada, aunque el autor probó con 48 GB.
- Riesgo de clonación indebida de voz: el propio autor recomienda usar solo voces propias o con permiso explícito y divulgar que el audio es sintético al compartirlo.
- Licencia Apache 2.0: permite uso comercial, pero al ser una obra derivada cuantizada conviene revisar los términos del modelo base y las dependencias de MLX Audio.
- No disponible: sesgos conocidos del modelo base, tasas de alucinación en el texto de entrada, y comportamiento con entradas muy largas.
- Requiere un archivo de referencia `voice.wav` de 5 a 10 segundos de habla clara; no hay evaluación publicada del modo sin referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jamshoot/ZONOS3-Small-3bit-MLX
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Variante MLX NVFP4 de comparación: https://huggingface.co/mlx-community/ZONOS3-Small-nvfp4
- Dataset de evaluación: https://huggingface.co/datasets/Zyphra/ztts2_eval_mini/tree/f5e879de0ff2dcb870b9b09835145e8d2bfb2b0b/clean
- Resultados completos del benchmark (CSV): https://huggingface.co/Jamshoot/ZONOS3-Small-3bit-MLX/blob/main/benchmark.csv
- Muestras de audio, ejemplo 1 (NVFP4): https://huggingface.co/Jamshoot/ZONOS3-Small-3bit-MLX/resolve/main/samples/uttid_186-nvfp4.wav
- Muestras de audio, ejemplo 1 (3 bits): https://huggingface.co/Jamshoot/ZONOS3-Small-3bit-MLX/resolve/main/samples/uttid_186-w3.wav
- Muestras de audio, ejemplo 2 (NVFP4): https://huggingface.co/Jamshoot/ZONOS3-Small-3bit-MLX/resolve/main/samples/uttid_758-nvfp4.wav
- Muestras de audio, ejemplo 2 (3 bits): https://huggingface.co/Jamshoot/ZONOS3-Small-3bit-MLX/resolve/main/samples/uttid_758-w3.wav
- Script de generación: https://huggingface.co/Jamshoot/ZONOS3-Small-3bit-MLX/blob/main/generate.py
