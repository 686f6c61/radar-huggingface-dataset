# DOINTEGRATE/gigaam-v4-e2e-rnnt-coreml-int8

## Resumen

GigaAM v4 e2e RNN-T Core ML INT8 es una variante cuantizada del modelo de reconocimiento automático del habla (ASR) GigaAM-v4 de SaluteDevices, preparada para su ejecución en dispositivos Apple mediante Core ML. La ficha corresponde al repositorio DOINTEGRATE/gigaam-v4-e2e-rnnt-coreml-int8, que parte del export Core ML de Sergey Makarov y aplica cuantización int8 simétrica por canal únicamente a los pesos del codificador, reduciendo el tamaño del paquete de 483 MB a 246 MB.

El modelo realiza transcripción de voz a texto en ruso e inglés con puntuación, utilizando una arquitectura end-to-end RNN-T en lugar de pipelines separados de acústica y decodificación. Está pensado para integrarse directamente en aplicaciones de iOS y macOS, donde el reducido tamaño de descarga y la compilación en dispositivo son factores críticos.

Su relevancia actual radica en que demuestra que un modelo ASR bilingüe de gama base puede distribuirse en menos de 250 MB manteniendo el comportamiento del export original en las pruebas realizadas. No obstante, la propia model card advierte de que no se ha medido la tasa de error por palabra (WER) sobre voz real, por lo que su idoneidad en producción debe validarse antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T end-to-end (GigaAM-v4, revision `rnnt`), exportado a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 simetrica por canal en los pesos del codificador (`linear_symmetric`, `per_channel`, `weight_threshold=2048`) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage` / `.mlmodelc`); archivos `GigaAMv4Encoder`, `GigaAMv4DecoderStep`, `GigaAMv4JointStep` y `tokens.json` |
| Tarea | Reconocimiento automatico del habla (ASR) con puntuacion |
| Tamano del repositorio | 0,2 GB (paquete de 246 MB frente a 483 MB del export) |
| Modelo base | ai-sage/GigaAM-v4 (revision `rnnt`) |
| Export de origen | smkrv/gigaam-v4-e2e-rnnt-coreml (revision `bf15fb5fa968c9ebcb02f443707ae8e4209868b6`) |
| Plataformas objetivo | iOS, macOS (Core ML) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base GigaAM-v4 (revision `rnnt`): reconocimiento de voz end-to-end basado en RNN-T, con un componente codificador (`GigaAMv4Encoder`), un decodificador por paso (`GigaAMv4DecoderStep`) y un componente conjunto (`GigaAMv4JointStep`). El repositorio no modifica la arquitectura ni los datos de entrenamiento del modelo base; únicamente sustituye los pesos del codificador por versiones cuantizadas a int8 mediante coremltools 9.0 con cuantización lineal simétrica por canal y un umbral de peso de 2048.

El decodificador, el componente conjunto y el archivo `tokens.json` son los archivos del export Core ML original, sin cambios. El front-end de sonido (características de entrada) también se mantiene tal cual en dicho export. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en el modelo base, ya que la model card no la aporta.

## Capacidades

- Transcripcion de voz a texto en ruso e ingles.
- Salida con puntuacion (la model card recomienda anadir medio segundo de silencio al final del audio para no perder el ultimo signo de puntuacion).
- Inferencia local en dispositivos Apple mediante Core ML, con compilacion del paquete en dispositivo (`MLModel.compileModel(at:)`).
- Modelo end-to-end RNN-T: no requiere un sistema de alineamiento o decodificador externo.
- Ejecucion verificada en Mac con `CPU_ONLY`; otras unidades de computo (GPU, Neural Engine) no fueron comprobadas segun la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio multiuso.

## Casos de uso

- Notas de voz en aplicaciones de iOS: el paquete de 246 MB permite incluirlo o descargarlo en el dispositivo sin depender de la nube, transcribiendo dictados en ruso o ingles con puntuacion.
- Subtitulado de grabaciones en macOS: integracion de los componentes Core ML en una app de escritorio para procesar audio en lote localmente, con la ventaja de que no se envian datos a servidores externos.
- Asistentes de voz offline para usuarios rusohablantes: el soporte nativo de ruso y la ejecucion local son adecuados para entornos con privacidad estricta o conectividad limitada.
- Transcripcion de reuniones bilingues ruso-ingles: el modelo cubre ambos idiomas, aunque no se documenta deteccion automatica de idioma en la card.
- Prototipado rapido de ASR en entornos Apple: utilidad como punto de partida para validar el pipeline Core ML antes de adoptar el export sin cuantizar de mayor tamano.
- Evaluacion de cuantizacion int8 en produccion: el repositorio sirve como referencia reproducible para medir el impacto de la cuantizacion del codificador en un modelo ASR real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, MMLU u otros) en la informacion disponible. La model card solo reporta una comprobacion cualitativa: en un Mac con `CPU_ONLY`, sobre 41 grabaciones de una voz sintetizada en ruso e ingles (algunas con ruido anadido), 40 transcripciones coinciden con las del export original y una difiere en una letra mayuscula. La card indica explicitamente que no se midio WER sobre voz real ni se probaron otras unidades de computo.

## Requisitos de hardware

- VRAM: no disponible. Al ser un paquete Core ML para Apple, la memoria necesaria no se expresa en VRAM de GPU dedicada; el paquete ocupa 246 MB en almacenamiento.
- GPU recomendadas: no disponible para esta variante; la model card solo indica verificacion con `CPU_ONLY` en Mac.
- Compatibilidad con GPU de consumo: no aplica directamente; el objetivo son dispositivos Apple (iOS y macOS) con soporte Core ML.
- Opciones de despliegue: Core ML nativo en iOS y macOS, con compilacion en dispositivo mediante `MLModel.compileModel(at:)`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia.
- Requisito practico: anadir medio segundo de silencio tras el audio para evitar la perdida del ultimo signo de puntuacion.

## Comparativa con modelos similares

| Modelo | Formato | Idiomas | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| DOINTEGRATE/gigaam-v4-e2e-rnnt-coreml-int8 | Core ML, int8 | ru, en | 246 MB | MIT | Variante cuantizada; verificada solo en CPU_ONLY con voz sintetizada |
| smkrv/gigaam-v4-e2e-rnnt-coreml | Core ML, precision del export | ru, en | 483 MB | MIT | Export de origen sin cuantizar; referencia de comportamiento |
| ai-sage/GigaAM-v4 (`rnnt`) | no disponible | ru, en | no disponible | MIT | Modelo base original de SaluteDevices |

## Limitaciones y advertencias

- No se ha medido WER sobre voz real; la unica verificacion es una comparacion cualitativa de 41 grabaciones con voz sintetizada, algunas con ruido.
- Solo se comprobo el funcionamiento con `CPU_ONLY` en Mac; el rendimiento en Neural Engine o GPU no esta verificado.
- Puede perderse el ultimo signo de puntuacion si no se anade medio segundo de silencio al final del audio.
- Solo cubre ruso e ingles; no se documenta deteccion automatica de idioma ni otros idiomas.
- Las transcripciones pueden presentar errores de capitalizacion, como la unica diferencia observada frente al export original.
- Restricciones de licencia: MIT, lo que permite uso comercial con atribucion; deben cumplirse las condiciones de la licencia tanto del modelo base como del export de origen.
- Formato ligado al ecosistema Apple: no es directamente desplegable en Linux ni en infraestructura de GPU tipo NVIDIA sin convertir el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DOINTEGRATE/gigaam-v4-e2e-rnnt-coreml-int8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Export Core ML de origen: https://huggingface.co/smkrv/gigaam-v4-e2e-rnnt-coreml
