# Iskandm/feli-models

## Resumen
`Iskandm/feli-models` es un repositorio de distribucion de copias convertidas y cuantizadas del modelo de reconocimiento automatico del habla `shyngys879/kazakh-whisper-large-v3-turbo`, un ajuste fino en kazajo de `openai/whisper-large-v3-turbo`. El autor, Iskandm, no ha reentrenado los pesos: solo ha transformado el `model.safetensors` original en F16 a formatos listos para ejecutar en dispositivos finales, concretamente ggml (para whisper.cpp) y MLX (para Apple Silicon).

El objetivo practico es evitar que la aplicacion Feli, en telefonos y ordenadores, tenga que descargar y convertir el modelo original de 1,6 GB. El repositorio ofrece dos artefactos: un binario ggml q5_0 de 574 MB y una carpeta MLX cuantizada a 4 bits con tamano de grupo 64 de 464 MB.

Es relevante para desarrolladores que necesiten transcripcion de voz en kazajo o ruso en entornos con recursos limitados, especialmente en movil (iPhone, Windows via whisper.cpp) o en Mac con Apple Silicon via MLX, sin depender de conversion manual del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder con decodificacion turbo) |
| Parametros totales | no disponible (el modelo base es whisper-large-v3-turbo; no se indica cifra exacta en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ggml q5_0 (matrices 2D), F16 en convoluciones, F32 en biases/norms/embeddings; MLX 4-bit con group size 64 |
| Idiomas soportados | kazajo (kk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (`.bin`) y MLX (carpeta `mlx/whisper-kazakh-turbo-q4/`); original en safetensors F16 |

## Arquitectura y entrenamiento
El modelo subyacente es `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de la familia Whisper orientado a reconocimiento automatico del habla, con la variante "turbo" que reduce el numero de capas del decoder para acelerar la inferencia. Sobre esa base, `shyngys879/kazakh-whisper-large-v3-turbo` es un ajuste fino en kazajo.

En este repositorio concreto no se ha realizado ningun entrenamiento adicional: los pesos se han convertido y cuantizado a partir del `model.safetensors` F16 original. Para ggml se mapearon los nombres de tensor segun el script `convert-h5-to-ggml.py` de whisper.cpp, tomando la cabecera (hiperparametros, filtros mel, vocabulario) de `ggml-large-v3-turbo-q5_0.bin` tras verificar que la arquitectura coincide. Para MLX se mapearon los nombres al layout de `mlx_whisper`, se paso a F16 y se cuantizo con `mlx.nn.quantize` a 4 bits con group size 64; los `alignment_heads` se copiaron de `mlx-community/whisper-large-v3-turbo-q4`. No se menciona uso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades
- Reconocimiento automatico del habla (ASR) en kazajo y ruso.
- Transcripcion de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Ejecucion en dispositivos finales: iPhone y Windows con whisper.cpp (formato ggml), y Mac con Apple Silicon mediante MLX.
- Distribucion optimizada para aplicaciones moviles y de escritorio (la app Feli), evitando conversion local del checkpoint original.
- Verificacion de integridad mediante checksums SHA-256 en `SHA256SUMS`.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso
- Transcripcion de voz en kazajo en aplicaciones moviles: el binario ggml q5_0 de 574 MB se carga directamente en whisper.cpp en iPhone o Windows, permitiendo dictado o subtitulado sin convertir el modelo de 1,6 GB en el dispositivo.
- Subtitulado de audio en ruso y kazajo en Mac con Apple Silicon: la carpeta MLX cuantizada a 4 bits (464 MB) se ejecuta con `mlx_whisper`, aprovechando la aceleracion de GPU de Apple.
- Integracion en la app Feli: el repositorio existe precisamente para que la aplicacion descargue copias listas para ejecutar, reduciendo el tiempo de arranque y el consumo de almacenamiento del usuario final.
- Procesamiento de audio en entornos con almacenamiento limitado: los artefactos cuantizados reducen el espacio en disco frente al checkpoint F16 original (574 MB o 464 MB frente a 1,6 GB).
- Pipelines de ASR en servidores con whisper.cpp: el formato ggml es compatible con el binario estandar, facilitando despliegue en contenedores sin dependencias de Python.
- Prototipado rapido en local de transcripcion kazajo/ruso: al estar ya convertidos, los desarrolladores pueden evaluar el modelo sin ejecutar scripts de conversion propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: no se proporciona cifra explicita; los artefactos ocupan 574 MB (ggml q5_0) y 464 MB (MLX 4-bit), por lo que el consumo de memoria debe ser del orden de esos tamanos mas overhead del runtime.
- GPU recomendadas: Apple Silicon (Mac) para MLX; iPhone y Windows para whisper.cpp; no se especifican modelos de GPU NVIDIA.
- Cabe en hardware de consumo: si, disenado explicitamente para telefonos y ordenadores personales (iPhone, Windows, Mac con Apple Silicon).
- Opciones de despliegue: whisper.cpp (ggml), MLX (`mlx_whisper`), y la app Feli como cliente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Iskandm/feli-models (este repo) | no disponible (base whisper-large-v3-turbo) | no disponible | kk, ru | Apache 2.0 | ggml q5_0, MLX 4-bit |
| shyngys879/kazakh-whisper-large-v3-turbo | no disponible | no disponible | kk, ru | no disponible en la informacion | safetensors F16 (1,6 GB) |
| openai/whisper-large-v3-turbo | no disponible | no disponible | multilingue | no disponible en la informacion | safetensors |
| mlx-community/whisper-large-v3-turbo-q4 | no disponible | no disponible | multilingue | no disponible en la informacion | MLX 4-bit |

La diferencia principal frente al modelo base es que este repositorio ofrece formatos cuantizados listos para ejecutar en dispositivos finales, mientras que el original requiere conversion. Frente a `mlx-community/whisper-large-v3-turbo-q4`, la diferencia es el ajuste fino en kazajo.

## Limitaciones y advertencias
- La cuantizacion puede degradar ligeramente la calidad frente al modelo original F16; el propio autor lo advierte.
- El alcance linguistico se limita a kazajo y ruso; no hay datos sobre otros idiomas.
- No se han publicado benchmarks que permitan verificar el rendimiento real tras la cuantizacion.
- El repositorio tiene 0 descargas y 1 like en el momento de la informacion, por lo que la validacion comunitaria es minima.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del ajuste fino original.
- No se especifican requisitos exactos de memoria ni latencia; el despliegue en produccion requiere medir en el hardware objetivo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Iskandm/feli-models
- Modelo original ajustado: https://huggingface.co/shyngys879/kazakh-whisper-large-v3-turbo
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Referencia MLX utilizada para `alignment_heads`: https://huggingface.co/mlx-community/whisper-large-v3-turbo-q4
