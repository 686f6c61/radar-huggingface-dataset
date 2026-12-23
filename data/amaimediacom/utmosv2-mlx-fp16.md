# AMAImediacom/UTMOSv2-MLX-fp16

## Resumen

UTMOSv2-MLX-fp16 es una conversion a FP16 y formato MLX del predictor de calidad de voz UTMOSv2, desarrollado originalmente por el laboratorio sarulab-speech y empaquetado de forma independiente por AMAImedia (Ilia Bolotnikov) como parte de su plataforma NOESIS de doblaje multilingue automatizado. El modelo no genera texto ni audio: es un estimador de calidad perceptual que asigna a una grabacion de voz una puntuacion MOS (Mean Opinion Score) en una escala de 1 a 5, util para evaluar automaticamente la naturalidad de voces sinteticas o dobladas.

La relevancia de esta variante concreta es de despliegue: al estar convertida a FP16 y empaquetada con el runtime `speech-mlx`, permite ejecutar la inferencia localmente en macOS sobre Apple Silicon (M1 Max y otras chips de la serie M) mediante MLX y Metal, sin necesidad de GPU NVIDIA ni de descargar dependencias en tiempo de ejecucion. El paquete pesa 2,1 GB e incluye cinco shards de pesos (`weights_fold0` a `weights_fold4`), correspondientes a un esquema de validacion cruzada de cinco folds.

Conviene subrayar que se trata de una conversion no oficial: los autores originales conservan todos los derechos sobre los pesos y la arquitectura, y la model card remite a la licencia del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de calidad de voz UTMOSv2 (fusion_stage3); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: audio WAV remuestreado a 16 kHz) |
| Tipos de cuantizacion | FP16 (F16) en pesos principales; 4410 tensores auxiliares/cabeza en F32; se menciona tambien una variante FP16 4-bit MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 segun el fichero LICENSE del paquete; la model card remite a la licencia del repositorio upstream |
| Formato de pesos | safetensors (5 shards: `weights_fold0_fp16_20261221.safetensors` ... `weights_fold4_fp16_20261221.safetensors`) |

## Arquitectura y entrenamiento

El modelo upstream es UTMOSv2, un predictor de calidad perceptual de voz (MOS predictor) desarrollado por sarulab-speech y publicado originalmente en Hugging Face el 26 de febrero de 2025. El paquete incluye los pesos de `fusion_stage3` distribuidos en cinco folds, lo que sugiere un entrenamiento con validacion cruzada de cinco particiones; la inferencia selecciona el fold mediante el parametro `--fold 0..4`.

La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens o muestras, ni si se emplearon tecnicas de ajuste fino especificas. La conversion realizada por AMAImedia consiste en transformar los tensores de punto flotante a FP16 (`F16`=10100 tensores, `F32`=4410 tensores residuales segun las cabeceras de safetensors), preservando las claves y formas originales, y en empaquetar el codigo de inferencia en la carpeta `speech-mlx/` con el punto de entrada `predict_hf_v2.py`. El `config.json` incluido es una configuracion de checkpoint, no una configuracion de model card de Hugging Face.

## Capacidades

- Prediccion de calidad de voz: asigna una puntuacion MOS en escala de 1 a 5 a una grabacion WAV, donde valores mas altos indican mayor naturalidad percibida.
- Evaluacion de audio sintetico: pensado para verificar la calidad de voces generadas por TTS o doblaje automatizado.
- Inferencia local en Apple Silicon mediante MLX y Metal, con soporte para `mlx_lm`, `mlx_audio` o el loader MLX correspondiente a arquitecturas de voz/TTS/aligner.
- Interfaz de linea de comandos con modo de verificacion (`--check`) que comprueba la presencia de ficheros y dependencias e imprime `CHECK_OK`.
- Remuestreo interno de la entrada a 16 kHz, aceptando rutas relativas o absolutas a ficheros WAV.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es un modelo de regresion sobre audio, no un modelo de lenguaje.

## Casos de uso

- Control de calidad en pipelines de doblaje automatizado: dentro de la plataforma NOESIS, el modelo puntua cada segmento de voz doblada y permite descartar o regenerar automaticamente aquellos con MOS por debajo de un umbral definido.
- Evaluacion de sistemas TTS en desarrollo: comparar la naturalidad de distintas voces o configuraciones de sintesis midiendo la puntuacion MOS media sobre un conjunto de pruebas fijo, sin recurrir a evaluacion humana costosa.
- Filtrado de datasets de audio: puntuar grabaciones de un corpus antes de usarlo para entrenar modelos de voz, eliminando muestras con calidad perceptual baja.
- Monitorizacion de calidad en produccion: ejecutar el scorer sobre muestras periodicas de audio generado para detectar degradaciones tras cambios en el pipeline de sintesis.
- Validacion local en macOS: investigadores con equipos Apple Silicon pueden ejecutar la evaluacion completamente en local gracias al empaquetado MLX/FP16, sin GPU NVIDIA ni descargas en tiempo de ejecucion.
- Comparativa de proveedores de voz: puntuar sistematicamente las salidas de distintos servicios de TTS o clonacion de voz con una metrica objetiva y reproducible antes de decidir un proveedor.
- Verificacion de integridad del paquete en entornos de CI: el modo `--check` permite validar en un paso que los cinco shards y las dependencias estan presentes antes de lanzar la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el paquete completo ocupa 2,1 GB en disco (1,9 GB segun `du -sh`); en inferencia se carga un unico fold de pesos FP16, por lo que el consumo de memoria es del orden de cientos de MB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: Apple Silicon (M1 Max y otras chips de la serie M) mediante MLX y Metal; es el objetivo declarado del empaquetado.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta orientado a MLX/Metal y no incluye pesos GGUF.
- Opciones de despliegue: runtime MLX (`mlx_lm`, `mlx_audio` o el loader MLX local para arquitecturas de voz/TTS/aligner), invocando `python speech-mlx/predict_hf_v2.py --wav <path.wav> --fold 0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UTMOSv2-MLX-fp16 (este) | Predictor MOS de voz, conversion MLX FP16 | no disponible | no disponible (audio 16 kHz) | Apache 2.0 en el paquete; upstream segun su model card | Hugging Face, 0 descargas, 0 likes |
| sarulab-speech/UTMOSv2 (upstream) | Predictor MOS de voz | no disponible | no disponible | segun model card upstream | Hugging Face, repositorio oficial |
| Otras metricas de calidad de voz (p. ej. DNSMOS, NISQA) | Predictores MOS no intrusivos | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: AMAImedia no es el autor original; los derechos sobre pesos y arquitectura pertenecen a sarulab-speech. Para uso comercial conviene verificar la licencia del repositorio upstream, ya que la model card remite a ella y el paquete incluye Apache 2.0 en su propio LICENSE.
- El modelo solo produce una puntuacion MOS; no es un modelo de lenguaje y no debe usarse para tareas de generacion, razonamiento o clasificacion de texto.
- La puntuacion es una estimacion perceptual automatica, no una evaluacion humana; puede presentar sesgos frente a determinados idiomas, acentos, generos o condiciones acusticas no representadas en su entrenamiento (composicion del dataset no disponible).
- La model card advierte de que 4410 tensores residuales permanecen en F32, por lo que la precision no es homogenea en todo el paquete.
- El `config.json` es una configuracion de checkpoint y no una configuracion estandar de Hugging Face; la integracion con herramientas que esperen el formato habitual puede requerir adaptaciones.
- Requiere macOS con Apple Silicon y el runtime MLX; no hay pesos GGUF ni soporte documentado para CUDA.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- El modelo se distribuye con cinco folds; es necesario seleccionar explicitamente el fold en la inferencia, y no se documenta cual es el recomendado ni como agregar sus salidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/UTMOSv2-MLX-fp16
- Repositorio upstream: https://huggingface.co/sarulab-speech/UTMOSv2
- Web de AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
