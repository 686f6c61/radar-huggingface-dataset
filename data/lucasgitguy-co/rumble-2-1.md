# Lucasgitguy-co/Rumble-2.1

## Resumen
Rumble-2.1 es un modelo de reconocimiento automatico del habla (ASR) publicado por el usuario Lucasgitguy-co sobre el modelo base Reson8/Rumble-2-Flash. El modelo añade dos adaptadores LoRA especificos de idioma, uno para gales (cy) y otro para suajili (sw), seleccionables por nombre o codigo ISO, mientras las demas lenguas se resuelven con los pesos originales. La arquitectura subyacente es un modelo de speech recognition de la familia qwen3-asr entrenado con PEFT/LoRA y empaquetado con la libreria `rumble`.

La aportacion principal es la mejora de la transcripcion en dos lenguas con recursos limitados: sobre FLEURS, el WER en gales baja del 44,66 % al 38,04 % y en suajili del 65,86 % al 26,65 %, manteniendo intactos los resultados en ingles (3,67 %) y neerlandes (4,89 %). El entrenamiento se realizo sobre los splits de FLEURS con dos epocas y seleccion de checkpoint por WER, con decodificacion voraz y pista de idioma explicita.

Es relevante como ejemplo de personalizacion ligera y reproducible de un modelo ASR abierto: adaptadores pequenos (repo de 0,1 GB), evaluacion held-out documentada con conteos y predicciones por enunciado, y la licencia Apache 2.0. La model card advierte de que Rumble-2.2, publicado posteriormente, es mejor en gales, pero Rumble-2.1 sigue siendo superior en suajili.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla de tipo qwen3-asr con adaptadores LoRA acoplados en el decodificador; detalles arquitectonicos exactos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en el repo principal; existe un repo GGUF aparte (Rumble-2.1-GGUF) y un repo MLX (Rumble-2.1-MLX) |
| Idiomas soportados | Gales (cy), suajili (sw), ingles (en) y neerlandes (nl); los adaptadores nuevos requieren seleccion explicita de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con adaptadores PEFT/LoRA sobre Reson8/Rumble-2-Flash; versiones GGUF y MLX en repos separados |

## Arquitectura y entrenamiento
Rumble-2.1 parte de Reson8/Rumble-2-Flash y del modelo perteneciente a la familia qwen3-asr. Sobre el checkpoint base se añaden dos adaptadores LoRA especificos de idioma aplicados al decodificador: uno para gales y otro para suajili. La seleccion del adaptador se hace por nombre de idioma o codigo ISO; cualquier otra lengua o la deteccion automatica recae en los pesos originales. Cada nueva ruta exige una evaluacion held-out superada registrada en su fichero de metricas.

El entrenamiento de cada adaptador se realiza durante dos epocas sobre los splits de entrenamiento `train` de FLEURS en el idioma correspondiente. El checkpoint se selecciona con una muestra fija de 72 enunciados de validacion, eligiendo el de menor WER. Para evaluar, el modelo original y el checkpoint seleccionado transcriben el split `test` completo con la misma pista de idioma y decodificacion voraz. El WER de corpus se calcula como ediciones totales de palabras divididas por el total de palabras de referencia; la puntuacion aplica casefold Unicode, normaliza apostrofos, convierte otra puntuacion en espacios y tokeniza por espacios en blanco. Las predicciones de cada prueba se registran en JSONL.

## Capacidades
- Reconocimiento automatico del habla multilingue en gales, suajili, ingles y neerlandes.
- Transcripcion de grabaciones de formato a mono a 16 kHz, pensada para clips de longitud de enunciado.
- Seleccion explicita de idioma para activar los adaptadores de gales y suajili; el resto de combinaciones usa el modelo base.
- Compatibilidad con sondas de ruteo en ingles y neerlandes (verificadas con 32 enunciados cada uno).
- Ejecucion en GPU con BF16 y alternativa en CPU con FP32.
- Reproducibilidad mediante scripts de entrenamiento y evaluacion, con revisiones fijadas de pesos y datos.
- Formato alternativo GGUF para inferencia en llama.cpp y formato MLX para Apple Silicon (repos derivados).
- No se declaran capacidades de tool calling, razonamiento multi-paso, agentes, vision ni generacion de texto no vocal.

## Casos de uso
- Transcripcion de audio en suajili para servicios de informacion comunitaria: el adaptador de suajili reduce el WER al 26,65 % sobre FLEURS, aproximadamente la mitad del error del modelo base, lo que resulta adecuado para notas de voz, programas de radio o mensajes ciudadanos.
- Procesado de contenidos en gales en administraciones y medios locales: con un WER del 38,04 % frente al 44,66 % del base, mejora la generacion de subtitulos preliminares que luego se revisan manualmente.
- Pipelines de subtitulado en ingles y neerlandes sin cambios respecto al base: los resultados identicos (3,67 % y 4,89 %) permiten integrar el modelo como sustituto directo del checkpoint original.
- Evaluacion reproducible de adaptadores en investigacion ASR: los scripts `modal run cloud.py::prepare` y `modal run cloud.py::run` permiten reproducir el entrenamiento y evaluacion en Modal y recuperar predicciones JSONL, util para comparar variantes.
- Archivado y busqueda de voz en lenguas con pocos datos: al ser adaptadores ligeros (0,1 GB de repo) se pueden desplegar junto a otros adaptadores de idioma sin duplicar el modelo base.
- Demos locales en Apple Silicon mediante el repo MLX, o en equipos de consumo con la version GGUF, para pruebas de transcripcion sin GPU dedicada.
- Investigacion en fine-tuning de ASR: el directorio `training/` y la herramienta `lvw-calibrate` documentan el proceso para añadir nuevas lenguas con requisitos de evaluacion held-out.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre FLEURS (no verificados):

| Lengua | Enunciados test | WER Rumble-2-Flash | WER Rumble-2.1 |
|---|---:|---:|---:|
| Gales (cy_gb) | 1.021 | 44,66 % | 38,04 % |
| Suajili (sw_ke) | 487 | 65,86 % | 26,65 % |
| Ingles (en_us) | 32 | 3,67 % | 3,67 % |
| Neerlandes (nl_nl) | 32 | 4,89 % | 4,89 % |

Las pruebas de ingles y neerlandes produjeron transcripciones identicas en todos los enunciados; las demas lenguas originales no se evaluaron y usan los pesos base.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere pesos y adaptadores ligeros, pero el tamaño exacto del modelo base determina la VRAM real.
- GPU recomendadas: no disponible; el script indica uso de CUDA con BF16 para GPU y FP32 como alternativa en CPU.
- Compatibilidad con GPU de consumo: probable dado el tamaño del repo, pero sin datos de VRAM publicados no se puede confirmar modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: script propio `rumble.py` con la libreria `rumble` en Python 3.11; versiones GGUF para llama.cpp; versiones MLX para Apple Silicon; entrenamiento/evaluacion en Modal mediante `cloud.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Licencia | Idiomas | WER FLEURS | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.1 | Apache 2.0 | cy, sw, en, nl | cy 38,04; sw 26,65; en 3,67; nl 4,89 | safetensors/LoRA, GGUF, MLX | Hugging Face |
| Reson8/Rumble-2-Flash | Apache 2.0 | no disponible (los evaluados: cy, sw, en, nl) | cy 44,66; sw 65,86; en 3,67; nl 4,89 | safetensors | Hugging Face |
| Rumble-2.2 | no disponible | no disponible | Mejor que Rumble-2.1 en gales; peor en suajili segun la card | GGUF, ONNX, OpenVINO, safetensors | Hugging Face |
| Qwen3-ASR generico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los adaptadores de gales y suajili requieren seleccion explicita de idioma; la deteccion automatica no los activa y recurre al modelo base.
- Los benchmarks son mediciones del autor no verificadas externamente (`verified: false`).
- Los tamanos muestrales de ingles y neerlandes son muy pequenos (32 enunciados cada uno), por lo que esas cifras tienen poca potencia estadistica.
- Solo cubre habla leida de FLEURS y clips de longitud de enunciado; no hay datos sobre habla espontanea, ruido o audio largo.
- El WER en gales (38,04 %) sigue siendo alto para produccion; en suajili (26,65 %) tambien exige revision humana.
- Otros idiomas del modelo base no fueron evaluados y usarian los pesos originales.
- Textos con puntuacion y apostrofos se normalizan antes del scoring; la exactitud del texto literal no esta medida.
- La model card remite a Rumble-2.2 como mejor opcion en gales.
- Riesgo de alucinacion y sesgos linguisticos: no se aportan datos.
- Uso comercial: permitido bajo Apache 2.0, sin condiciones adicionales documentadas; los datos FLEURS son CC BY 4.0.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-GGUF
- Version MLX: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-MLX
- Version posterior Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Codigo, entrenamiento y evaluacion: https://github.com/Gitguy268/rumble-2.1
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
