# IAHispano/HSVC-Base-48k_v4.1_21M

## Resumen

HSVC-Base-48k v4.1 21M es un modelo de conversion de voz (voice conversion, VC) y conversion de voz cantada (singing voice conversion, SVC) desarrollado por IAHispano. Se distribuye como checkpoint preentrenado universal para las herramientas Applio y HSVC, y su funcion es transformar una senal de audio de entrada en la voz de un hablante objetivo preservando el contenido linguistico y prosodico. Es relevante porque ofrece una arquitectura compacta (21,8 M de parametros en el generador) que opera de forma nativa a 48 kHz, con adaptacion a un unico checkpoint para todo el rango 16k-48k Hz.

El modelo emplea una sintesis 2D tiempo-frecuencia mediante STFT/iSTFT lineales (`Spec2D`) y sustituye la saturacion global `tanh` por un limitador `soft_headroom_limit` que deja pasar la senal de forma lineal por debajo de +/-0,85. El repositorio incluye generador en FP32 y FP16, ademas de un discriminador de 12 cabezas para el proceso de entrenamiento. Esta pensado para fine-tuning rapido por hablante y para inferencia tanto offline como en streaming.

La version v4.1 se presenta como una mejora sobre v3 y v4 en el benchmark interno `vc-benchmark` (18.630 evaluaciones, 23 configuraciones), con una puntuacion VC de 69,9 +/- 1,0. El modelo se publica bajo licencia MIT y el dataset de entrenamiento asociado es `IAHispano/hsvc-48k-flac-756h`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `48000_v4_spec` con sintesis `Spec2D` 2D tiempo-frecuencia (STFT/iSTFT lineales) y limitador `soft_headroom_limit` |
| Parametros totales | 21,80 M (generador); 5,06 M (discriminador) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | FP32 (generador) y FP16 (generador); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo multilingue segun la model card, sin listado de idiomas) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |
| Frecuencia de muestreo | 48 kHz nativo, adaptable a 16k-48k Hz |
| Ranuras de hablante | 768 slots |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de conversion de voz basada en representaciones foneticas ancladas (ContentVec con anclaje fonetico ponderado, valores 12,0 / 0,88) y una etapa de sintesis espectral bidimensional `Spec2D` que opera directamente sobre STFT/iSTFT lineales. Frente a versiones anteriores, v4.1 elimina la saturacion global `tanh` y la sustituye por `soft_headroom_limit`, que garantiza un paso lineal exacto por debajo de +/-0,85 con una distorsion de intermodulacion sub-umbral de -151,5 dB, y preserva silencio digital puro a -240,0 dBFS.

El entrenamiento se realiza con un discriminador `MultiDomainSANDiscriminator` de 12 cabezas y 5,06 M de parametros (un 54 % mas pequeno que el discriminador LS-GAN de v3), junto con las funciones de perdida `HarmonicPeakValleyLoss`, `swap_contrast_loss` entre hablantes, `SubbandEnvelopeLoss` y filtrado paso alto objetivo a 45 Hz. El dataset declarado es `IAHispano/hsvc-48k-flac-756h` (756 horas en FLAC a 48 kHz). No se detalla en la informacion disponible el numero exacto de tokens de audio, la composicion completa del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables de forma convencional a un modelo de conversion de voz).

## Capacidades

- Conversion de voz (VC) entre hablantes preservando contenido linguistico y prosodia.
- Conversion de voz cantada (SVC), incluyendo registro de soprano y falsete.
- Adaptacion universal a un unico checkpoint para frecuencias de muestreo de 16k a 48k Hz.
- Fine-tuning rapido por hablante: 30 epocas en 6 min 10 s sobre una RTX 3060 Ti.
- Inferencia offline (81,7x tiempo real) y en streaming (computo de 10,2 ms por bloque de 80 ms).
- Soporte de multiples hablantes mediante 768 ranuras de hablante.
- Capacidad multilingue declarada por el autor (sin listado de idiomas disponible).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de audio, no de texto.

## Casos de uso

- Produccion musical y doblaje de voz cantada: permite transformar una grabacion de un cantante en la voz de otro hablante manteniendo la melodia y el contenido, gracias a la sintesis a 48 kHz y a la extension armonica de -19,9 dB en la banda 8-20 kHz.
- Clonacion de voz para audiolibros y narracion: el fine-tuning por hablante en 30 epocas permite adaptar el modelo a una voz concreta con pocos recursos y generar locuciones largas con coherencia de timbre.
- Postproduccion y correccion de voz en cine y video: la preservacion de silencio digital puro (-240,0 dBFS) y el limitador `soft_headroom_limit` evitan artefactos de saturacion en pasajes de silencio y picos.
- Investigacion en conversion de voz: el modelo sirve como linea base reproducible para comparar arquitecturas de sintesis espectral, con benchmark publico de 18.630 evaluaciones y 23 configuraciones.
- Desarrollo de asistentes de voz personalizados: el soporte de streaming (bloques de 80 ms, 10,2 ms de computo) permite integrar la conversion en pipelines de baja latencia para agentes conversacionales.
- Creacion de contenido para redes y videojuegos: la licencia MIT y el reducido tamano (83,2 MiB en FP32) facilitan el despliegue en entornos de produccion y en equipos modestos.
- Prototipado de sistemas de anonimizacion o seudonimizacion de voz: la conversion entre hablantes puede emplearse para sustituir la identidad vocal en grabaciones manteniendo la inteligibilidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark interno `vc-benchmark` (18.630 evaluaciones, 23 configuraciones):

| Metrica | v4.1 | v3 (350k) | v4 (`LinearFIRVocoder`) |
|---|---:|---:|---:|
| VC Score | 69,9 +/- 1,0 | 69,5 | 66,7-67,3 |
| Victorias-derrotas (Holm-Bonferroni) | 15-1 | 12-3 | no disponible |
| Extension armonica 8-20 kHz (offline) | -19,9 dB | -25,0 dB | no disponible |
| Extension armonica 8-20 kHz (streaming) | -18,3 dB | no disponible | no disponible |
| Fine-tuning VCTK p225 (30 epocas) | +2,1 a +2,6 VC Score vs v3 100 epocas | referencia | no disponible |
| Similitud WavLM-SV objetivo (fine-tuning) | +0,028 a +0,072 vs v3 | referencia | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a un modelo de conversion de voz.

## Requisitos de hardware

- VRAM estimada en inferencia offline: 1.631 MB (RTX 3060 Ti, segun el autor).
- VRAM estimada en inferencia streaming: 979 MB (RTX 3060 Ti, segun el autor).
- GPU recomendadas: RTX 3060 Ti o superior para inferencia; cualquier GPU con al menos 2 GB de VRAM para el generador en FP16.
- Cabe en GPU de consumo: si, el generador FP16 ocupa 41,7 MiB en disco y el modelo completo requiere menos de 2 GB de VRAM en streaming.
- Opciones de despliegue: Applio y HSVC (repositorios oficiales); el modelo se distribuye en formato `.pth` de PyTorch y no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 81,7x tiempo real en modo offline; 10,2 ms de computo por bloque de 80 ms en streaming.
- Fine-tuning: 30 epocas en 6 min 10 s sobre RTX 3060 Ti para un hablante del dataset VCTK.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia | Licencia | Contexto/idiomas | Disponibilidad |
|---|---|---|---|---|---|
| HSVC-Base-48k v4.1 21M | 21,80 M (generador) | 48 kHz (16k-48k) | MIT | multilingue declarado | Hugging Face, GitHub |
| HSVC v3 (350k) | no disponible | 48 kHz | MIT (presumible, mismo autor) | no disponible | GitHub IAHispano |
| HSVC v4 (`LinearFIRVocoder`) | no disponible | 48 kHz | MIT (presumible, mismo autor) | no disponible | GitHub IAHispano |
| Applio (framework) | no disponible | segun modelo | MIT | segun modelo | GitHub IAHispano |

No se dispone en la informacion proporcionada de comparativas con modelos de conversion de voz de otros autores (por ejemplo, RVC, So-VITS-SVC o Seed-VC); por tanto, esa comparacion se indica como no disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un modelo de voz, puede heredar sesgos acusticos y de hablante del dataset de entrenamiento (`hsvc-48k-flac-756h`).
- Riesgo de artefactos y de perdida de identidad vocal en hablantes fuera de la distribucion de entrenamiento; el autor solo reporta mejoras en el benchmark interno.
- El listado de idiomas soportados no esta disponible; la model card solo declara capacidad multilingue sin especificar cobertura.
- La licencia MIT permite uso comercial, pero el uso de conversion de voz plantea riesgos de suplantacion de identidad y requiere consentimiento explicito de las voces implicadas.
- El benchmark es interno del autor (`vc-benchmark`), no un benchmark independiente; los resultados deben interpretarse con cautela.
- El modelo no incluye capacidades de texto, razonamiento ni tool calling; no debe evaluarse con benchmarks de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- No se documentan cuantizaciones mas alla de FP32/FP16, lo que limita el despliegue en entornos con restricciones de memoria muy severas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSVC-Base-48k_v4.1_21M
- Repositorio HSVC: https://github.com/IAHispano/HSVC
- Repositorio Applio: https://github.com/IAHispano/Applio
- Informe tecnico: https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Technical_Report.pdf
- Benchmark completo: https://huggingface.co/IAHispano/HSVC-Base-48k_v4.1_21M/blob/main/BENCHMARK.md
- Dataset de entrenamiento: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h
