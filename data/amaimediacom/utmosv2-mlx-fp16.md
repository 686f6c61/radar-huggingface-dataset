# AMAImediacom/UTMOSv2-MLX-fp16

## Resumen

UTMOSv2-MLX-fp16 es una conversion a FP16 del predictor de calidad de voz UTMOSv2 (originalmente desarrollado por sarulab-speech) preparada por AMAImedia para ejecutarse en macOS sobre Apple Silicon mediante MLX y Metal. El modelo asigna a una grabacion de voz una puntuacion MOS en una escala de 1 a 5, donde valores altos indican mayor naturalidad percibida. Se distribuye como parte de la plataforma NOESIS de automatizacion de doblaje multilingue, donde se emplea para evaluar automaticamente la naturalidad de las voces dobladas.

El paquete incluye cinco shards de pesos en safetensors correspondientes a cinco folds (`weights_fold0_fp16_20261221.safetensors` a `weights_fold4_fp16_20261221.safetensors`), junto con un runtime propio denominado `speech-mlx` que contiene el codigo de inferencia (`predict_hf_v2.py`). El repositorio ocupa 2,1 GB (1,9 GB en la copia local del autor) e incluye todos los ficheros necesarios, sin descargas en tiempo de ejecucion.

Su relevancia radica en que permite ejecutar localmente en Apple Silicon un evaluador objetivo de calidad de voz sin depender de servicios en la nube, con huella de memoria reducida gracias a FP16 en memoria unificada. No es una release oficial del autor original, sino una conversion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de calidad de voz UTMOSv2 (fusion_stage3); arquitectura exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de puntuacion de audio, no de texto) |
| Tipos de cuantizacion | FP16 (tensiones principales en F16, 10100 tensores) con 4410 tensores auxiliares/cabeza residuales en F32; el autor menciona tambien una variante FP16 4-bit MLX |
| Idiomas soportados | No disponible (evaluador de audio independiente del idioma) |
| Licencia | Apache License 2.0 segun el fichero LICENSE incluido; el autor remite a la licencia y model card upstream para los pesos y arquitectura originales |
| Formato de pesos | safetensors (5 shards, uno por fold: fold0 a fold4) |

## Arquitectura y entrenamiento

UTMOSv2 es un predictor de opinion media (MOS) para voz que fusiona representaciones en una etapa final (`fusion_stage3`) para producir una puntuacion continua en el rango 1-5. La informacion disponible no detalla la arquitectura interna concreta, el numero de parametros ni la composicion del dataset de entrenamiento del modelo upstream. La conversion de AMAImedia mantiene las claves y formas de tensor originales, sustituyendo los pesos principales por F16 para reducir el consumo de memoria en Apple Silicon, y conserva 4410 tensores en F32 como auxiliares o cabezas.

El entrenamiento original fue realizado por sarulab-speech (release en Hugging Face el 2025-02-26). No se dispone de informacion sobre regimen de entrenamiento, tokens o datos, ni sobre tecnicas de ajuste como RLHF o DPO, al tratarse de un modelo de evaluacion perceptual y no de un LLM. La innovacion practica de esta release es el empaquetado de un runtime MLX autocontenido con cinco folds entrenados, lo que permite inferencia offline en macOS sin dependencias descargadas en ejecucion.

## Capacidades

- Prediccion de calidad de voz: asigna una puntuacion MOS en escala 1-5 a un fichero WAV, con valores mas altos indicando mayor naturalidad.
- Evaluacion con multiples folds: los cinco shards permiten seleccionar el fold mediante el parametro `--fold 0` a `--fold 4`.
- Verificacion de integridad: el script `predict_hf_v2.py` ofrece un modo `--check` que confirma que todos los ficheros y dependencias estan presentes (`CHECK_OK`).
- Manejo de rutas y remuestreo: acepta nombres de fichero o rutas completas y remuestrea el audio WAV de entrada.
- Inferencia offline en Apple Silicon: ejecucion via MLX/Metal, sin descargas en tiempo de ejecucion.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Control de calidad en doblaje automatico: dentro de la plataforma NOESIS, cada pista de voz doblada se puntua con el modelo para detectar tomas con MOS bajo antes de la revision humana, gracias a la inferencia local sin coste por llamada.
- A/B testing de voces TTS: comparar dos sintetizadores o dos voces generando muestras del mismo texto y seleccionando automaticamente la de mayor puntuacion MOS.
- Monitorizacion de pipelines de sintesis en produccion: integrar el scorer como paso de validacion que marque y descarte audios por debajo de un umbral (por ejemplo, MOS < 3,5).
- Filtrado de datasets de audio: evaluar grandes lotes de grabaciones para descartar muestras con mala calidad perceptiva antes de usarlas en entrenamiento.
- Evaluacion de modelos de mejora o restauracion de voz: medir el incremento de MOS que aporta un algoritmo de denoising o enhancement sobre un conjunto de referencia.
- Desarrollo local en macOS: investigadores con Mac M1 Max u otros chips M pueden prototipar evaluaciones acusticas sin GPU dedicada ni conexion a servicios externos, aprovechando la memoria unificada.
- Verificacion de regresiones en cambios de voz: ejecutar el scorer sobre un set fijo de audios tras modificar un modelo TTS para detectar degradaciones cuantificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: repositorio de 2,1 GB (1,9 GB local) en FP16; en Apple Silicon se usa memoria unificada en lugar de VRAM dedicada.
- GPU recomendadas: Apple M-series (el autor cita M1 Max como referencia); no se mencionan GPU NVIDIA o AMD porque el runtime es MLX/Metal.
- Compatibilidad consumer: si, en Macs con Apple Silicon; no se ha documentado soporte para GPU consumer de otros fabricantes en esta release.
- Despliegue: runtime propio `speech-mlx` con `python speech-mlx/predict_hf_v2.py --wav <path.wav> --fold 0`; el autor indica compatibilidad con cargadores MLX para arquitecturas de voz/TTS/aligner (`mlx_lm`, `mlx_audio` o el cargador local correspondiente). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UTMOSv2-MLX-fp16 (este) | No disponible | No aplica | No disponible | Apache 2.0 (LICENSE incluido) | Hugging Face, conversion independiente AMAImedia |
| sarulab-speech/UTMOSv2 (upstream) | No disponible | No aplica | No disponible | Segun model card upstream (no disponible) | Hugging Face, oficial |
| Otros predictores MOS (p. ej. DNSMOS, NISQA) | No disponible | No aplica | No disponible | No disponible | No evaluados en la informacion proporcionada |

## Limitaciones y advertencias

- Conversion no oficial: es una release independiente de AMAImedia; el autor original retiene los derechos sobre los pesos y la arquitectura, y la licencia efectiva de los pesos upstream debe consultarse en su model card.
- Precedente residual: 4410 tensores auxiliares/cabeza permanecen en F32, por lo que no es una conversion FP16 pura; se desconoce el impacto exacto en la puntuacion frente al original.
- Sesgos: no se documentan sesgos conocidos, pero al ser un predictor perceptual su comportamiento puede variar segun idioma, dominio acustico y calidad de grabacion; no hay datos disponibles sobre su robustez fuera del dominio de entrenamiento.
- Riesgo de alucinacion: no aplica como LLM, pero la puntuacion MOS es una estimacion automatica que puede divergir de la opinion humana; no debe usarse como unica validacion en produccion.
- Alcance limitado: solo evalua calidad de voz; no genera, transcribe ni traduce audio.
- Ecosistema restringido: dependiente de MLX/Metal y macOS Apple Silicon; no hay rutas de despliegue documentadas para Linux o GPU NVIDIA.
- Datos incompletos: no hay informacion publica sobre parametros, licencia exacta upstream, idiomas ni benchmarks; el pipeline no esta definido en Hugging Face.
- Caveat de configuracion: el `config.json` es de checkpoint y no de model card; la precision se verifico desde las cabeceras safetensors, no desde metadatos estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImediacom/UTMOSv2-MLX-fp16
- Modelo base upstream: https://huggingface.co/sarulab-speech/UTMOSv2
- Organizacion AMAImedia: https://www.amaimedia.com
- X/Twitter del autor: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/AMAImediacom
- Enlaces de donacion citados en la model card: https://boosty.to/amaimediacom, https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6, https://www.donationalerts.com/r/djbionicl
