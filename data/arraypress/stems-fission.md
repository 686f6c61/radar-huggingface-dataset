# arraypress/stems-fission

## Resumen
Stem Fission es una familia de modelos de separacion de fuentes musicales (source separation) desarrollada originalmente por Meta y redistribuida por arraypress como una conversion nativa para Apple silicon bajo la libreria MLX. El paquete incluye tres variantes: `stems-fission-small` y `stems-fission-large`, que separan una mezcla musical en las pistas de voz, bateria, bajo y resto, y `stems-fission-dereverb`, que extrae la voz y la reverberacion a partir de una pista vocal aislada. La arquitectura se basa en embeddings pre-aprendidos segun el paper de Dunn et al. (arXiv:2612.27694), y los pesos proceden de los checkpoints `v1-Small`, `v1-Large` y `dereverb-v1-Large` de facebook/stem-fission.

La distribucion de arraypress no reentrena ni poda el modelo: rewritesa los pesos de float32 a float16, convierte de PyTorch `.pt` a safetensors y reordena los kernels de convolucion al formato channels-last de MLX. El resultado mantiene una fidelidad respecto al modelo original en float32 de entre 55 y 62 dB de diferencia respecto a cada stem, con un consumo de memoria pico de 2,6 GB (small), 5,7 GB (large) y 5,5 GB (dereverb).

Es relevante ahora porque ofrece una via de inferencia sin Python y acelerada por hardware para macOS, util en flujos de produccion musical, karaoke o postproduccion de audio donde se necesita separacion de stems en local. Ambas partes, modelo original y port, se liberan bajo licencia MIT.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de separacion de fuentes basado en embeddings pre-aprendidos (arquitectura exacta no detallada en la info disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no aplica (modelo de audio; procesa fragmentos de audio, p. ej. chunks de 8 s) |
| Tipos de cuantizacion | float16 (pesos originales en float32 convertidos a float16) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (reescritos desde `.pt` de PyTorch), orden channels-last de MLX |

Variantes incluidas en el repositorio (tamano total del repo: 4,8 GB):

| Carpeta | Nombre en Meta | Salida | Tamano |
|---|---|---|---|
| `stems-fission-small` | `v1-Small` | vocals, drums, bass, other | 887 MB |
| `stems-fission-large` | `v1-Large` | vocals, drums, bass, other | 2,1 GB |
| `stems-fission-dereverb` | `dereverb-v1-Large` | voz y reverberacion | 1,8 GB |

## Arquitectura y entrenamiento
Stem Fission se presenta en el paper "Stem Fission: Source Separation Using Pre-learned Embeddings" (Dunn, Polisi, Qian, Cheng y Yang, 2026) como un sistema de separacion de fuentes que aprovecha embeddings pre-aprendidos. Los encoders de audio derivan del proyecto PupuM2D (MIT), segun indica la model card. La arquitectura concreta (tipo de transformer, capas, atencion, etc.) no se detalla en la informacion disponible.

El modelo no fue entrenado por arraypress: la redistribucion consiste unicamente en la conversion de pesos y kernels para MLX, preservando los nombres de tensor originales de Meta. Cada archivo lleva en sus metadatos el checkpoint de origen y su sha256. La model card no informa de numero de tokens, composicion del dataset, ni de procesos de RLHF/DPO; son modelos de audio, no de lenguaje, por lo que esas metodologias no aplican necesariamente.

## Capacidades
- Separacion de mezclas musicales en cuatro stems: voz, bateria, bajo y "other".
- Extraccion de voz y reverberacion (`dereverberation`) a partir de una pista vocal aislada.
- Procesamiento de audio a audio (`audio-to-audio`) en fragmentos y clips completos (validado en chunks de 8 s y clips de 14 s a 48 kHz).
- Inferencia nativa en Apple silicon mediante MLX, con port en Swift (`swift-stem-fission`) sin dependencia de Python.
- Fidelidad reproducible respecto al modelo PyTorch original en float32 (55-62 dB de diferencia segun variante y stem).
- No se documentan otras capacidades (texto, vision, tool calling, agentes) por tratarse de un modelo especifico de audio.

## Casos de uso
- **Karaoke y separacion de voz**: `stems-fission-large` aisla la voz del acompanamiento en una mezcla completa, util para generar pistas instrumentales en aplicaciones de karaoke o streaming musical en macOS.
- **Produccion y remezcla musical**: separar una cancion en voces, bateria, bajo y "other" permite a productores remezclar o reutilizar pistas individuales sin acceso a los archivos multipista originales.
- **Postproduccion de audio y recuperacion de dialogos**: `stems-fission-dereverb` separa la voz limpia de la reverberacion en grabaciones con sala acustica, aplicable a limpieza de podcast o recuperacion de entrevistas.
- **Aplicaciones de escritorio en macOS**: gracias al port nativo en Swift y MLX, permite integrar separacion de stems en apps de escritorio sin incluir un entorno Python, usando inferencia acelerada en chips M-series.
- **Pipelines offline y privacidad de audio**: al ejecutarse en local (el ejemplo del README usa `hf download` y luego inferencia en el dispositivo), permite procesar audio sin enviar material sensible a la nube.
- **Investigacion en separacion de fuentes**: el repositorio sirve como implementacion de referencia en MLX del paper de Meta, util para comparar resultados con la version PyTorch y para validar conversiones de pesos.
- **Procesamiento por lotes de bibliotecas musicales**: con la variante `small` (887 MB y 2,6 GB de memoria pico) se pueden procesar muchas canciones en un Mac con recursos moderados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje. La model card sí reporta medidas de fidelidad numerica frente al modelo original de Meta en float32:

| Modelo | Un chunk de 8 s | Clip de 14 s a 48 kHz |
|---|---|---|
| small | 56,8 a 60,6 dB, por stem | 59,8 dB (vocals) |
| large (vocals) | 60,2 dB; 61,8 dB tras tres pasadas | no disponible |
| dereverb | 55,5 dB | 58,9 dB |

Memoria pico reportada: small 2,6 GB, large 5,7 GB, dereverb 5,5 GB.

## Requisitos de hardware
- Hardware objetivo: Apple silicon (chips M-series con MLX); los datos de la model card se obtuvieron en un M3 Max.
- Memoria pico en inferencia: 2,6 GB (small), 5,7 GB (large), 5,5 GB (dereverb).
- No aplica a GPU NVIDIA/AMD en el formato publicado; el paquete MLX esta pensado para macOS.
- Opciones de despliegue: libreria MLX (Python) o el port nativo Swift `swift-stem-fission` sin Python; descarga de pesos via `hf download` (Hugging Face CLI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada; se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arraypress/stems-fission (MLX) | no disponible | no aplica (audio) | MIT | Hugging Face, MLX/Swift |
| facebook/stem-fission (PyTorch original) | no disponible | no aplica (audio) | MIT | Hugging Face, PyTorch |
| Otros separadores de fuentes (Demucs, etc.) | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo especifico de audio: no genera texto ni soporta tareas de lenguaje, tool calling o agentes.
- La model card solo valida fidelidad en chunks de 8 s y clips de 14 s a 48 kHz; el comportamiento en audio mas largo o con otras frecuencias de muestreo no esta documentado.
- La version de arraypress es una conversion de pesos, no un reentrenamiento: cualquier limitacion del modelo de Meta se hereda.
- El paquete MLX esta orientado a Apple silicon; en otras plataformas no es ejecutable directamente.
- No se documentan sesgos, idiomas soportados ni composicion del dataset de entrenamiento, por lo que no se pueden evaluar riesgos de sesgo especificos.
- Licencia MIT en el paquete y en el modelo de Meta, con encoders derivados de PupuM2D (MIT): uso comercial permitido, pero se recomienda revisar los archivos `LICENSE` y `LICENSE_PupuM2D`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria todavia.

## Enlaces
- Hugging Face: https://huggingface.co/arraypress/stems-fission
- Modelo original de Meta: https://huggingface.co/facebook/stem-fission
- Paper (arXiv): https://arxiv.org/abs/2612.27694
- Codigo de Meta: https://github.com/facebookresearch/stem-fission
- Port Swift (arraypress): https://github.com/arraypress/swift-stem-fission
- PupuM2D (encoders de audio): https://github.com/sizigi/PupuM2D
