# debdut/cohere-transcribe-2.0-nano-mixed_4_8_tight

## Resumen

`cohere-transcribe-2.0-nano-mixed_4_8_tight` es una conversion cuantizada en formato MLX del modelo de reconocimiento automatico del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario `debdut` en Hugging Face. No es un modelo entrenado desde cero, sino un artefacto derivado: el checkpoint original en `bfloat16` se ha reempaquetado con una receta de cuantizacion mixta 4/8 bits (`mixed_4_8_tight`) para ejecutarse en el framework MLX de Apple sobre Apple Silicon.

El modelo resuelve transcripcion de voz a texto multilingue en 14 idiomas mas deteccion automatica de idioma, con dos modos de salida (`verbatim`, que conserva muletillas y disfluencias, y `clean`), streaming de tokens y troceado de audio en ventanas de 35 s con 5 s de solapamiento. Su relevancia practica esta en el perfil de despliegue: ocupa 299,4 MB en disco y alcanza un pico de 724,5 MB de memoria Metal, lo que permite transcripcion en tiempo real en portatiles con chip Apple.

La arquitectura interna corresponde a la familia `cohere_asr_v2` (codificador-decodificador orientado a ASR), con 90.199.040 parametros de pesos completos segun los metadatos del Hub. La model card reporta un RTFx de 101,0x y un WER global del 2,21 % sobre una evaluacion de 36 muestras en 14 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo ASR codificador-decodificador; detalles internos no disponibles) |
| Parametros totales | 90.199.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como tokens; ventana de audio de 35 s con 5 s de solapamiento |
| Tipos de cuantizacion | mixta 4/8 bits (`mixed_4_8_tight`), formato MLX |
| Idiomas soportados | 14 + auto: `ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh` (mas `unklang` para deteccion automatica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 299,4 MB en disco |

## Arquitectura y entrenamiento

La model card solo identifica la arquitectura como `cohere_asr_v2` y describe el artefacto como una conversion cuantizada MLX del checkpoint `CohereLabs/cohere-transcribe-2.0-nano` en `bfloat16` con la receta `mixed_4_8_tight`. No se publican detalles sobre numero de capas, dimensiones ocultas, mecanismo de atencion, tipo de tokenizador de audio ni composicion del dataset de entrenamiento del modelo base.

Tampoco se documenta el proceso de entrenamiento (horas de audio, idiomas por volumen, uso de RLHF/DPO o ajuste fino supervisado). La unica innovacion tecnica descrita es la propia cuantizacion mixta 4/8 bits aplicada a los pesos para reducir el tamano a 299,4 MB manteniendo, segun el autor, un WER global del 2,21 %. El pipeline de inferencia incluye troceado de audio de 35 s con 5 s de solapamiento, streaming de tokens y condicionamiento opcional mediante prompt de contexto (`--context`).

## Capacidades

- Transcripcion de voz a texto en 14 idiomas (`ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`) mas deteccion automatica de idioma (`unklang`).
- Dos modos de transcripcion: `verbatim` (por defecto, conserva muletillas y disfluencias) y `clean` (elimina ruido verbal).
- Streaming de tokens mediante `--stream`, apto para subtitulado y transcripcion en vivo.
- Troceado automatico de audio en segmentos de 35 s con 5 s de solapamiento para entradas largas.
- Condicionamiento con prompt de contexto (`--context`) para sesgar el reconocimiento hacia vocabulario o dominio concreto.
- Seleccion explicita de idioma (`--lang <code>`) o deteccion automatica.
- Inferencia local en Apple Silicon mediante MLX, con carga en 0,05 s y pico de memoria Metal de 724,5 MB.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado en directo en macOS: el streaming de tokens y el RTFx de 101,0x permiten generar subtitulos casi en tiempo real sobre audio capturado por microfono, con consumo de memoria inferior a 1 GB en chips Apple.
- Transcripcion de reuniones multilingues: la deteccion automatica de idioma (`unklang`) y el soporte de 14 idiomas permiten procesar grabaciones donde los participantes alternan idiomas, troceando el audio en ventanas de 35 s con solapamiento para no perder palabras en los cortes.
- Actas y notas de voz en aplicaciones de productividad: el modo `clean` elimina muletillas y disfluencias, produciendo texto directamente utilizable en resumenes y documentos sin postprocesado adicional.
- Transcripcion de contenido audiovisual para subtitulos y busqueda: el modo `verbatim` conserva la fidelidad literal necesaria para subtitulado profesional y para indexar transcripciones en motores de busqueda.
- Dictado por voz en herramientas de desarrollo: el condicionamiento con `--context` permite sesgar el reconocimiento hacia nombres de API, identificadores y jerga tecnica, reduciendo errores en dictado de comandos y documentacion.
- Procesado por lotes de archivos de audio en local: la carga en 0,05 s y el bajo uso de memoria hacen viable transcribir cientos de ficheros en un portatil Apple sin GPU dedicada, integrándolo en scripts de linea de comandos.
- Atencion al cliente con grabaciones: la transcripcion multilingue de llamadas permite alimentar sistemas de analitica y control de calidad, con la advertencia de revisar el rendimiento en arabe y chino (ver limitaciones).

## Benchmarks y rendimiento

Evaluacion del autor sobre 36 muestras en 14 idiomas:

| Metrica | Valor |
|---|---|
| Tamano en disco (`model.safetensors`) | 299,4 MB |
| Pico de memoria Metal | 724,5 MB |
| Tiempo de carga | 0,05 s |
| RTFx | 101,0x |
| WER global | 2,21 % |
| CER global | 0,56 % |

WER % / CER % por idioma:

| `ar` | `de` | `el` | `en` | `es` | `fr` | `it` | `ja` | `ko` | `nl` | `pl` | `pt` | `vi` | `zh` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5,5/1,0 | 0,0/0,0 | 1,3/0,2 | 3,2/0,8 | 0,0/0,0 | 4,7/2,4 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 85,7/5,5 |

No se han publicado resultados comparativos frente a otros modelos ASR en la informacion disponible. El tamano muestral (36 muestras para 14 idiomas) es muy reducido, por lo que los valores de 0,0 % deben interpretarse con cautela.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 724,5 MB de pico en Metal segun el autor; el fichero de pesos ocupa 299,4 MB.
- GPU recomendadas: exclusivamente Apple Silicon con soporte MLX (series M1, M2, M3, M4 y posteriores). No hay soporte documentado para GPU NVIDIA, AMD o CPU x86.
- Cabe holgadamente en cualquier Mac con chip Apple, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX mediante el script `infer_mlx.py` (CLI) y la clase `CohereAsrV2MLX` del paquete `cohere_mlx_infer` (Python). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato MLX especifico.
- Latencia y throughput: RTFx de 101,0x y tiempo de carga de 0,05 s reportados por el autor; no se especifica el hardware exacto de la medicion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia estructural, este artefacto es una conversion cuantizada del modelo `CohereLabs/cohere-transcribe-2.0-nano`; la comparacion natural es con el checkpoint original en `bfloat16`, que ofrece mayor precision numerica pero mayor tamano y no esta optimizado para MLX. Cualquier comparacion con otros sistemas ASR (Whisper, Parakeet u otros) requeriria datos que no estan disponibles aqui.

## Limitaciones y advertencias

- El rendimiento en chino es claramente deficiente en la evaluacion del autor: WER del 85,7 % frente a valores cercanos a cero en la mayoria de idiomas. No debe usarse en produccion para `zh` sin validacion adicional.
- El arabe (WER 5,5 %) y el frances (WER 4,7 %) muestran tasas de error notablemente superiores al resto; conviene evaluarlos en el dominio concreto antes de desplegar.
- La evaluacion se basa en solo 36 muestras para 14 idiomas, lo que hace que los valores de 0,0 % no sean estadisticamente significativos.
- La licencia no esta disponible en los metadatos del Hub; no se puede asumir uso comercial sin consultar la licencia del modelo base `CohereLabs/cohere-transcribe-2.0-nano`.
- El artefacto esta restringido a MLX y Apple Silicon; no es desplegable en infraestructura NVIDIA, AMD o CPU x86 con las herramientas documentadas.
- Al ser una conversion cuantizada en 4/8 bits, puede presentar degradacion adicional frente al checkpoint original en `bfloat16`, especialmente en audio ruidoso o con acentos marcados.
- No se documentan sesgos demograficos ni linguisticos del modelo base; al tratarse de un modelo ASR, los sesgos se manifestarian como diferencias de WER entre variedades dialectales y acentos dentro de cada idioma.
- Riesgo de alucinacion en segmentos de silencio o audio no verbal: no se documenta comportamiento en audio sin habla ni en condiciones de ruido extremo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-mixed_4_8_tight
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
