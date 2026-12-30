# ClarifyApp/cordel-preview

## Resumen

Cordel Preview es un modelo de reconocimiento automatico del habla (ASR) de tipo secuencia a secuencia, un ajuste fino de Cohere Transcribe 2 Nano con aproximadamente 456 millones de parametros, desarrollado por Victor Maynard para la aplicacion Clarify (publicado bajo la cuenta ClarifyApp). Su objetivo es la dictacion en dispositivo: convierte voz a texto en portugues de Brasil e ingles sin depender de API alojadas ni de un modelo reescritor adicional.

La caracteristica tecnica distintiva es que los mismos pesos soportan dos modos de transcripcion seleccionables en tiempo de inferencia: `verbatim`, que conserva lo dicho, y `clean`, que reescribe autocorrecciones habladas ("Segunda eu te mando o relatorio. Segunda nao, terca de manha" pasa a "Terca de manha eu te mando o relatorio"). Esto elimina la necesidad de encadenar un segundo modelo de reescritura en el pipeline.

El modelo se distribuye con dos exportaciones alternativas del mismo ajuste: pesos en BF16 para Transformers (CPU o CUDA, 912 MB) y una cuantizacion de 8 bits con tamano de grupo 64 para MLX Audio (Apple silicon, 511 MB). Es relevante para desarrolladores que necesitan dictacion offline con correccion de disfluencias en dispositivos de consumo, con licencia Apache 2.0 y sin dependencia de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Cohere ASR v2, modelo secuencia a secuencia) |
| Parametros totales | ~456 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (Transformers); 8 bits con group size 64 (MLX) |
| Idiomas soportados | portugues de Brasil (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers y MLX) |

Datos adicionales de distribucion:

| Exportacion | Entorno | Peso del archivo |
|---|---|---:|
| BF16 (`./model.safetensors`) | Python + Transformers, CPU o CUDA | 912 MB |
| 8 bits, group size 64 (`./mlx/model.safetensors`) | Apple silicon + MLX Audio | 511 MB |

El tamano total del repositorio es de 1,4 GB.

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base (tipo de encoder, mecanismo de atencion, numero de capas o cabezas). Se sabe que es un modelo de la familia `cohere_asr_v2` y que el ID de arquitectura registrado en Transformers es `AutoModelForSpeechSeq2Seq`. El modelo es un ajuste fino (finetune) de `CohereLabs/cohere-transcribe-2.0-nano`, con adaptadores de decoder fusionados en los pesos; no requiere un adaptador separado en tiempo de inferencia.

Los datos de entrenamiento no estan disponibles: no se publica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La exportacion a MLX omite la cabeza de alineamiento de palabras, por lo que en Apple silicon se obtiene texto sin marcas temporales. La model card remite a `CREDITS.md` para fuentes y atribucion del entrenamiento, sin cifras en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en portugues de Brasil e ingles, con deteccion automatica de idioma (por defecto) o seleccion explicita mediante `--language pt` o `--language en`.
- Dos modos de transcripcion con los mismos pesos: `verbatim` (fidelidad a lo dicho) y `clean` (reescritura de correcciones habladas y disfluencias). El procesador de Transformers usa `verbatim` por defecto y permite solicitar `clean`.
- Correccion de autocorrecciones orales: ejemplo documentado "Monday I'll send you the report. No, not Monday, Tuesday morning." se transforma en "Tuesday morning I'll send you the report.".
- Conservacion selectiva de detalles: numeros, fechas y precisiones explicitas, verificada mediante 197 comprobaciones especificas.
- Inferencia totalmente offline tras la descarga; el ejemplo incluido solo lee archivos locales.
- Ejecucion en CPU, CUDA y Apple silicon (MLX Audio).
- No soporta alineamiento de palabras en la exportacion MLX.
- No soporta subtitulado en directo, traduccion, identificacion de hablante, tool calling ni agentes segun la model card.

## Casos de uso

- Dictacion en aplicaciones de escritorio y movil: el modelo procesa grabaciones cortas al terminar de hablar y devuelve texto limpio en el mismo paso, lo que simplifica el pipeline de una app de notas por voz al evitar el modelo reescritor intermedio.
- Correccion de borradores hablados: en modo `clean` se eliminan las retrocorrecciones y se conserva la version final, adecuado para redaccion rapida de correos, informes internos o borradores de mensajes donde la frase final es la que importa.
- Transcripcion verbatim para citas y actas: en modo `verbatim` se conserva lo dicho palabra por palabra, util para entrevistas, pruebas legales o actas que despues se contrastan con la grabacion.
- Procesamiento offline en dispositivos sin conectividad: al no depender de API externa ni de red, se puede integrar en herramientas de campo, consultas o entornos con requisitos de privacidad donde el audio no debe salir del dispositivo.
- Exportacion a Apple silicon mediante MLX: el paquete de 511 MB en 8 bits permite dictado local en Mac sin GPU dedicada, con la salida de texto y sin marcas temporales.
- Integracion en pipelines Python de transcripcion de audio corto: con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` se puede montar un servicio por lotes sobre archivos WAV mono a 16 kHz, con `language=None` para deteccion automatica y `transcript_mode` seleccionable por peticion.
- Asistencia a la transcripcion de notas por voz en entornos industriales: el modelo admite CPU, por lo que sirve para servidores sin acelerador cuando la carga consiste en clips cortos y no se requiere latencia de tiempo real.

## Benchmarks y rendimiento

Resultados publicados en la model card para grabaciones cortas en ambos idiomas con seleccion automatica de idioma:

| Metrica | Transformers | MLX |
|---|---:|---:|
| WER en modo verbatim (112 clips, 2.720 palabras de referencia) | 3,93 % | 3,82 % |
| Comprobaciones superadas en modo clean (197 comprobaciones de correcciones orales, detalles a conservar y numeros) | 167 de 197 | 167 de 197 |

Notas sobre la medicion: la metrica WER se obtiene con deteccion automatica de idioma; el test de modo `clean` es un conjunto de comprobaciones focalizadas ("targeted checks") en las que un acierto significa que los detalles especificados sobrevivieron a la edicion, no que la frase completa sea correcta. Estas grabaciones se usaron durante el desarrollo, por lo que el rendimiento con nuevas voces y grabaciones mas largas puede diferir.

No se han publicado resultados de benchmarks estandar (MMLU, Common Voice, FLEURS, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos BF16 para Transformers: 912 MB en disco; el ejemplo oficial usa FP32 para el calculo, por lo que la memoria en ejecucion es mayor que el tamano del archivo (la model card advierte que el tamano de archivo no indica el uso de memoria).
- Exportacion MLX 8 bits (group size 64): 511 MB en disco, orientada a Apple silicon.
- Inferencia en CPU: soportada de forma explicita con `--device cpu`.
- GPU recomendadas: no se listan modelos concretos. El ejemplo oficial documenta CPU o CUDA, sin especificar VRAM minima; con ~456 M de parametros en BF16 se puede estimar un consumo de pesos en el orden de 0,9-1 GB mas activaciones, pero la cifra exacta no esta publicada.
- Cabe en GPU de consumo: no se confirma con medidas; no hay datos de VRAM publicados para tarjetas de gama de consumo.
- Opciones de despliegue: Transformers (CPU/CUDA) y MLX Audio en Apple silicon. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el campo `inference: false` de la model card indica que el despliegue gestionado en el Hub no esta habilitado.
- Latencia y throughput: no disponibles. La model card indica que procesa la grabacion tras finalizar el habla y que no ofrece subtitulado en directo.
- Preprocesado obligatorio: entrada mono a 16 kHz; el ejemplo hace downmix a mono y remuestreo a 16 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Estado |
|---|---:|---|---|---|---|
| Cordel Preview (tras la campana de sincronizacion, favor de confirmar el nombre registrado en la tarjeta del autor) | ~456 M | pt-BR, en | no disponible | Apache 2.0 | Publicado en Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | Modelo base del ajuste fino |
| Otros modelos ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados de benchmarks ni de parametros del modelo base en la informacion disponible, por lo que no se puede establecer una comparacion cuantitativa con alternativas. Los modelos comparables de transcripcion en portugues e ingles de aproximadamente 500 millones de parametros no aparecen en la informacion proporcionada; si se requiere, habria que consultar la documentacion de Cohere Transcribe 2 Nano.

## Limitaciones y advertencias

- El modo `clean` puede eliminar una repeticion significativa o una negacion del original; no es seguro para contenidos con negaciones o repeticiones relevantes.
- Ambos modos pueden oir mal nombres propios, omitir palabras, repetir frases o alterar un numero. La model card recomienda revisar fechas, importes e instrucciones antes de enviar texto generado.
- La evaluacion en modo `clean` mide supervivencia de detalles, no correccion total de la frase; el 167/197 no equivale a una tasa de acierto global del texto.
- La evaluacion se hizo con grabaciones usadas durante el desarrollo; el rendimiento con hablantes nuevos y grabaciones largas puede degradarse.
- No es un modelo de transcripcion en directo: procesa el audio despues de terminar la frase; no hace subtitulado, traduccion ni diarizacion.
- Limitacion de idioma: solo portugues de Brasil e ingles.
- La exportacion MLX no incluye la cabeza de alineamiento de palabras; no se pueden obtener marcas temporales por palabra.
- En aplicaciones propias es necesario comprobar que la generacion termino antes de mostrar texto; el ejemplo `transcribe.py` incluye esa comprobacion y un reintento para salida incompleta o repeticiones largas en modo `clean`, pero esas comprobaciones son responsabilidad de quien integra el modelo.
- Licencia Apache 2.0: sin restriccion de uso comercial, con obligaciones de atribucion y aviso (ver `NOTICE`, `CREDITS.md` y `SHA256SUMS` en el repositorio).
- Es una version `preview`: el esquema de uso y la calidad pueden cambiar; la model card no garantiza estabilidad.
- El repositorio tiene `inference: false` y 0 descargas: el despliegue gestionado en el Hub no esta habilitado y el uso requiere descarga local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClarifyApp/cordel-preview
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Perfil del autor: https://huggingface.co/jvmaynard
- Repositorio de Clarify (GitHub): https://github.com/jvictormaynard/clarify
- README en portugues de Brasil: ./README.pt-BR.md (relativo al repositorio del modelo)
- Evaluacion y metodos: ./EVALUATION.md
- Resultados por clip: ./evaluation.csv
- Entrenamiento y creditos: ./CREDITS.md
- Licencia: ./LICENSE
- Aviso legal: ./NOTICE
- Sumas de comprobacion: ./SHA256SUMS
- Ejemplo de inferencia: ./transcribe.py
- Requisitos de Python: ./requirements.txt
