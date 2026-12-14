# cqwerity/nemo-fastconformer-ctc-int8

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un espejo de las exportaciones ONNX en int8 de dos modelos de reconocimiento automatico del habla (ASR) de NVIDIA NeMo, concretamente de la rama CTC de las variantes FastConformer hibridas. El autor, cqwerity, publica copias sin modificar de los artefactos que el proyecto sherpa-onnx distribuye en su release `asr-models` de GitHub, con el objetivo de ofrecer una descarga directa en formato de ficheros planos. La relevancia practica esta en que permite desplegar ASR de NVIDIA en entornos de inferencia ligeros (onnxruntime) sin depender de la cadena de herramientas NeMo ni de descargas desde GitHub.

Se incluyen dos carpetas: `en/`, derivada de `nvidia/stt_en_fastconformer_hybrid_large_pc`, y `multi/`, derivada de `nvidia/stt_multilingual_fastconformer_hybrid_large_pc`, que cubre diez idiomas (be, de, en, es, fr, hr, it, pl, ru, uk). Ambos ficheros son `model.int8.onnx` con una entrada de caracteristicas log-mel de 80 bins de NeMo (`audio_signal` con forma [N, 80, T] y `length`) y una salida `logprobs`, acompanados de un `tokens.txt` en el que el token blank es el ultimo. La cuantizacion a int8 reduce el peso y acelera la inferencia en CPU, lo que hace estos modelos utiles para transcripcion en servidores sin GPU o en dispositivos con recursos limitados.

La ficha se centra en el modelo subyacente (FastConformer CTC hibrido de NVIDIA), ya que la model card del espejo no aporta datos adicionales de entrenamiento ni de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (Conformer con atencion de submuestreo) con rama CTC, exportado a ONNX |
| Parametros totales | no disponible (la model card no indica el recuento; las variantes "large" de NeMo FastConformer hibridas se situan en el orden de cientos de millones, sin cifra confirmada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la memoria; no se especifica en la model card) |
| Tipos de cuantizacion | int8 (unico artefacto publicado) |
| Idiomas soportados | en (variante `en/`); be, de, en, es, fr, hr, it, pl, ru, uk (variante `multi/`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es un FastConformer, una variante de Conformer que aplica submuestreo en las capas iniciales para reducir la longitud de la secuencia antes de la atencion, lo que disminuye el coste computacional en tareas de audio largo. Las variantes publicadas son hibridas (CTC y atencion), pero este repositorio incluye unicamente la rama CTC, que produce directamente log-probabilidades por fotograma sin decodificador autorregresivo. La exportacion a ONNX y la cuantizacion int8 fueron realizadas por el proyecto sherpa-onnx (k2-fsa); el autor del repositorio no ha modificado los artefactos.

La model card del espejo no proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino con RLHF o similares. Tampoco detalla innovaciones adicionales mas alla del submuestreo propio de FastConformer. Cualquier dato de entrenamiento debe consultarse en las fichas originales de NVIDIA en NGC.

## Capacidades

- Reconocimiento automatico del habla (ASR) en modo CTC, generando log-probabilidades por fotograma a partir de caracteristicas log-mel de 80 bins.
- Transcripcion en ingles con la variante `en/`.
- Transcripcion multilingue en diez idiomas con la variante `multi/`: belorruso, aleman, ingles, espanol, frances, croata, italiano, polaco, ruso y ucraniano.
- Ejecucion via onnxruntime, sin dependencia de PyTorch ni de la libreria NeMo en tiempo de inferencia.
- Inferencia cuantizada a int8, orientada a CPU y a entornos con memoria limitada.
- No incluye tool calling, function calling, capacidades de agente, vision ni audio mas alla de la transcripcion.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: la variante `en/` procesa audio continuo y devuelve log-probabilidades que se decodifican con un decodificador CTC (greedy o con beam search) para obtener texto.
- Subtitulado automatico multilingue: la variante `multi/` cubre diez idiomas europeos, lo que permite generar subtitulos en un mismo pipeline sin cambiar de modelo por idioma.
- Servicios de atencion al cliente con transcripcion de llamadas: al ejecutarse en onnxruntime sobre CPU, puede desplegarse en el mismo servidor que el resto de la infraestructura sin GPU dedicada.
- Indexacion y busqueda de contenido audiovisual: la transcripcion permite generar indices de texto sobre archivos de audio o video para busqueda posterior.
- Cumplimiento y auditoria de grabaciones: transcripcion de conversaciones para revision y archivo, con la ventaja de que el modelo corre en local y no requiere enviar audio a terceros.
- Prototipado rapido en entornos embebidos o de bajo consumo: el formato int8 y la ausencia de dependencias pesadas facilitan pruebas en dispositivos con recursos limitados.
- Pipeline de datos para entrenamiento de otros modelos: las transcripciones sirven para etiquetar corpus de audio a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye tasas de error de palabra (WER) ni comparaciones con otros modelos; dichos datos, si existen, deben consultarse en las fichas originales de NVIDIA en NGC.

## Requisitos de hardware

- VRAM estimada: no disponible con cifra concreta; al ser int8 y ejecutarse en onnxruntime, el modelo esta pensado para CPU y no requiere GPU.
- GPU recomendadas: no aplica de forma obligatoria; puede ejecutarse en CPU. Si se usa GPU, onnxruntime permite el proveedor CUDA, pero no se especifican requisitos.
- Cabe en GPU de consumo: si, al ser un artefacto int8 de un modelo ASR de tamano moderado; no se dispone de cifra exacta de memoria.
- Opciones de despliegue: onnxruntime (libreria declarada), sherpa-onnx, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cqwerity/nemo-fastconformer-ctc-int8 (este) | no disponible | no disponible | en; multi (10 idiomas) | CC BY 4.0 | ONNX int8 |
| nvidia/stt_en_fastconformer_hybrid_large_pc | no disponible | no disponible | en | CC BY 4.0 | NeMo (.nemo) |
| nvidia/stt_multilingual_fastconformer_hybrid_large_pc | no disponible | no disponible | 10 idiomas | CC BY 4.0 | NeMo (.nemo) |
| Whisper large-v3 (OpenAI) | no disponible en esta ficha | no disponible | multilingue | MIT | varios (incl. ONNX comunitario) |

La comparativa con Whisper se incluye como referencia de categoria, pero no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo de artefactos de terceros; el autor no ha entrenado ni modificado los modelos, por lo que no puede corregir posibles defectos de las exportaciones originales.
- Solo se incluye la rama CTC; no hay decodificador de atencion ni funcionalidad de puntuacion o diarizacion.
- La cuantizacion int8 puede introducir una perdida de precision respecto al modelo en punto flotante original; no se documenta el impacto en WER.
- No se especifican sesgos conocidos ni el comportamiento del modelo con acentos, ruido o audio fuera de dominio.
- Riesgo de alucinacion inherente a los sistemas ASR: posibles transcripciones erroneas en audio ruidoso o con habla solapada.
- La licencia CC BY 4.0 permite uso comercial con atribucion a NVIDIA y al proyecto sherpa-onnx; es necesario cumplir las condiciones de atribucion.
- No se dispone de informacion sobre el rendimiento en espanol de la variante multilingue mas alla de que el idioma esta listado.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cqwerity/nemo-fastconformer-ctc-int8
- Modelo original en ingles (NGC): https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_en_fastconformer_hybrid_large_pc
- Modelo original multilingue (NGC): https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_multilingual_fastconformer_hybrid_large_pc
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
