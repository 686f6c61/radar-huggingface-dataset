# mcnameface/ACE-Music-v1-Flash-hissyfilter

## Resumen

Hissyfilter es un post-filtro de 237 000 parámetros publicado por el usuario mcnameface, derivado del modelo base ACE-Music/ACE-Music-V1-Flash (desarrollado por ACE Music). Su función es eliminar el siseo y la distorsión ("hiss") que introduce el decodificador de audio de ACE Music v1 Flash en las frecuencias altas de sus generaciones, como voces rasposas y colas de reverberación con crepitatciones.

El modelo opera como audio-to-audio: recibe audio de 48 kHz a la salida del decodificador y devuelve una versión filtrada, procesando la señal mediante una STFT de 4096/48 sobre los canales mid y side, aplicando una ganancia compleja por celda y reconstruyendo con iSTFT. Es relevante para cualquiera que use ACE Music v1 Flash para generar canciones, porque elimina un artefacto del decodificador que no puede evitarse a nivel de latente.

El repo es muy pequeño (0,9 MB de pesos en `hissyfilter.safetensors`), con 8 likes y 0 descargas en el momento de la consulta, y la licencia de los pesos es la ACE Music v1 Flash Community License, restringida a uso de investigación, aprendizaje y personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de filtrado espectral (ganancia compleja por celda sobre STFT 4096/48, canales mid/side); detalles internos de capas no disponibles en la model card |
| Parametros totales | 237 000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesa audio por chunks; `--chunk` por defecto 30 s, mínimo 3 s, con solapamiento de 2 s) |
| Tipos de cuantizacion | float32 en CPU, bfloat16 en CUDA (no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | ACE Music v1 Flash Community License (pesos y audio de ejemplo); Apache 2.0 para el código; uso permitido: investigación, aprendizaje y personal |
| Formato de pesos | safetensors (`hissyfilter.safetensors`); el repo incluye herramientas para exportar desde `.pt`/checkpoint de laboratorio |

## Arquitectura y entrenamiento

La model card describe el flujo: el latente pasa al decodificador Flash, que produce audio a 48 kHz; a continuación se aplica una STFT de 4096/48 y los canales mid y side entran en Hissyfilter, que estima una ganancia compleja por celda; finalmente la iSTFT reconstruye el audio filtrado. El origen del artefacto es el propio decodificador: por encima de aproximadamente 1 kHz solo puede colocar fase en su rejilla de frames de 25 Hz, y ningún latente evita ese comportamiento. El código del modelo está en `hissyfilter/model.py`, con `Hissyfilter.apply(audio, strength, chunk_s)` para audio de cualquier duración.

El entrenamiento es en dos etapas sobre una carpeta de pares de archivos (`train.py`) y usa las pérdidas definidas en `hissyfilter/losses.py`; el detalle de las mediciones y la receta está en `RECIPE.md`, del que la model card extrae el resumen. Los pesos publicados corresponden a la ejecución de laboratorio `pf11e` en el paso 10 000 de 10 000. `load()` también acepta los pesos de la primera release (ejecución `pf4`, con capas GroupNorm). No se indica el número de tokens ni el volumen de datos de entrenamiento (no aplica en audio, pero no se especifica el tamaño del dataset), ni si hubo etapas de RLHF/DPO.

## Capacidades

- Filtrado post-decodificador de audio de 48 kHz: elimina el siseo y la distorsión de altas frecuencias generados por el decodificador de ACE Music v1 Flash.
- Audio-to-audio: funciona tanto sobre canciones generadas como sobre audio no latente pasado por un encoder.
- Control de intensidad: el parámetro `--strength` escala la corrección (0 sin cambio, 0.5 la mitad en forma polar, 1.0 como entrenado, 1.5 el extremo superior del rango previsto, 2.0 o más solo para sonidos robóticos persistentes).
- Procesado por chunks con solapamiento y crossfade de 2 s entre bloques adyacentes, de modo que la memoria no depende de la duración del archivo.
- Ejecución en CPU (float32) y en GPU CUDA (bfloat16).
- Conservación del balance estéreo: en la model card se menciona que el entrenamiento mantuvo el balance estéreo en strength 1.0 (el nivel side-mid varía como máximo 0.3 dB por banda).
- No dispone de generación de texto, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Limpieza de canciones generadas con ACE Music v1 Flash: aplicar el filtro a la salida de 48 kHz del decodificador en un pipeline de producción musical para eliminar voces rasposas y reverberaciones crepitantes antes de masterizar.
- Procesamiento batch de catálogos: `python -m hissyfilter in.wav out.wav --weights hissyfilter.safetensors` permitiría recorrer un directorio de generaciones y filtrarlas sin intervención manual; el consumo de memoria está acotado por `--chunk`.
- Integración en un DAW o backend de audio: usar la API Python (`hissyfilter.load` y `net.apply(audio, strength=1.0, chunk_s=30.0)`) para incorporar la limpieza como paso final en un servicio de generación musical.
- Investigación en calidad de audio generado: el modelo sirve para estudiar el artefacto de fase del decodificador (rejilla de 25 Hz por encima de 1 kHz) y comparar métricas antes y después del filtrado.
- Post-procesado de audio no latente: la model card indica que el filtro también se aplica a audio no latente pasado por un encoder, por lo que podría usarse en cadenas que compartan ese decodificador.
- Ajuste fino de intensidad en material problemático: con `strength` entre 1.0 y 1.5 se puede corregir material persistente manteniendo el balance estéreo; los valores de 2.0 o más se reservan para sonidos robóticos obstinados.
- Experimentación con la arquitectura de filtrado: al ser un modelo pequeño (237k parámetros, 0.9 MB) y con código Apache 2.0, es viable reentrenarlo con el loop de `train.py` sobre pares propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas numéricas de calidad (PESQ, SDR, MOS, etc.); remite a `RECIPE.md` para las mediciones del artefacto. Como datos operativos sí se proporciona el pico de memoria VRAM en una RTX 3090 en bfloat16:

| `--chunk` | Pico de VRAM |
|---|---|
| 3 s (mínimo) | 0.52 GiB |
| 5 s | 0.84 GiB |
| 10 s | 1.65 GiB |
| 30 s (por defecto) | 4.86 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0.52 GiB (`--chunk 3`) y 4.86 GiB (`--chunk 30`) por encima del modelo en una RTX 3090 en bfloat16; en CPU funciona en float32 sin VRAM.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GiB libre para chunks pequeños (por ejemplo, RTX 3060 o superior); la model card solo documenta mediciones en RTX 3090. No se mencionan A100 ni H100, pero el modelo es trivial para ellas.
- Cabe en GPU de consumo: sí, con mucho margen; los pesos ocupan 0.9 MB y el pico de VRAM depende únicamente de `--chunk`.
- Opciones de despliegue: paquete Python `hissyfilter` con CLI (`python -m hissyfilter`) y API; requiere Python 3.10+ y las dependencias torch, numpy, soundfile y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este filtro).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible más allá del propio ACE-Music/ACE-Music-V1-Flash, que es el modelo base y no un filtro. Se puede aportar esta comparación directa entre ambos:

| Modelo | Rol | Parametros | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Music/ACE-Music-V1-Flash | Generador de música (decodificador que produce el audio con siseo) | no disponible | latente a audio 48 kHz | ACE Music v1 Flash Community License | Hugging Face |
| mcnameface/ACE-Music-v1-Flash-hissyfilter | Post-filtro sobre la salida del anterior | 237 000 | audio 48 kHz a audio 48 kHz | ACE Music v1 Flash Community License (pesos), Apache 2.0 (código) | Hugging Face (0 descargas, 8 likes) |

No hay más alternativas de filtrado documentadas en la información proporcionada, por lo que la comparativa con otros post-filtros queda no disponible.

## Limitaciones y advertencias

- La entrada debe ser audio de 48 kHz de salida del decodificador de ACE Music v1 Flash; el filtro aprendió los errores concretos de ese decodificador, por lo que su eficacia fuera de ese dominio no está garantizada.
- El uso de `strength` por encima de 1.5 no está respaldado por el entrenamiento: a 2.0 la corrección crece como una potencia y el canal side queda entre 3 y 9 dB demasiado alto respecto al mid, con distorsión del balance estéreo; solo debe usarse para sonidos robóticos persistentes.
- La model card describe el modelo explícitamente como de investigación, aprendizaje y uso personal; la ACE Music v1 Flash Community License restringe el uso comercial de los pesos y del audio de ejemplo, mientras que el código es Apache 2.0.
- Riesgo de alterar el contenido musical: el filtro aplica ganancias complejas en todo el espectro vía mid/side y puede modificar timbre o fase de la señal; no se documentan estudios perceptuales ni métricas de fidelidad.
- La documentación e idioma del modelo no constan; la model card está en inglés y no se especifica comportamiento para material no generado por este decodificador más allá de la mención a audio no latente con encoder.
- Es un modelo muy pequeño (237k parámetros) y una release temprana (8 likes, 0 descargas); el respaldo de la comunidad es mínimo y la API podría cambiar entre releases (se menciona compatibilidad con pesos de `pf4` y `pf11e`).
- No se documentan sesgos específicos ni límites de contexto aplicables, pero al ser un filtro de audio el concepto de "contexto" se limita al tamaño de chunk (`--chunk`), con solapamiento de 2 s; chunks muy pequeños reducen la calidad del crossfade.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Web de ACE Music: https://acemusic.ai
- Licencia de los pesos: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter/blob/main/LICENSE-ACE-Music-v1-Flash
- Ejemplos de audio: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter/tree/main/examples y https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter/blob/main/examples/README.md
- Receta y mediciones: `RECIPE.md` dentro del repositorio
- Diagrama de flujo de datos: `assets/flow.svg` dentro del repositorio
