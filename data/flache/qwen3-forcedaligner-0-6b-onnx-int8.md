# flache/Qwen3-ForcedAligner-0.6B-ONNX-INT8

## Resumen

Qwen3-ForcedAligner-0.6B-ONNX-INT8 es una conversion a ONNX con cuantizacion de pesos a 8 bits del modelo Qwen/Qwen3-ForcedAligner-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La conversion la firma el usuario flache y su proposito es ejecutar alineamiento forzado (forced alignment) audio-texto multilingue de forma no autorregresiva sobre ONNX Runtime, tanto en CPU como en GPU.

El modelo no transcribe audio: recibe un audio y una transcripcion conocida y devuelve marcas temporales a nivel de palabra y de caracter, con una resolucion de franjas de 80 ms y hasta 5000 franjas. Esta orientado a tareas de sincronizacion, subtitulado, anotacion de corpus y evaluacion de sistemas ASR, no a reconocimiento automatico del habla en sentido estricto.

La relevancia de esta variante concreta esta en su formato: un grafo ONNX (opset 21) con dimensiones dinamicas de batch, secuencia de texto y caracteristicas de audio, pesos cuantizados simetricos por bloques a 8 bits (W8A32, unos 913 MB de pesos) y activaciones en coma flotante de 32 bits. Cubre 11 idiomas (chino, cantonés, ingles, aleman, espanol, frances, italiano, portugues, ruso, coreano y japones) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de alineamiento forzado no autorregresivo basado en Qwen3-ASR (detalle de capas no disponible) |
| Parametros totales | 0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el alineador admite hasta 5000 franjas de 80 ms |
| Tipos de cuantizacion | INT8 simetrica por bloques (W8A32) sobre pesos lineales y embeddings; activaciones FP32 |
| Idiomas soportados | zh, yue, en, de, es, fr, it, pt, ru, ko, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 21) con pesos externos (`forced_aligner.onnx` + `forced_aligner.onnx.data`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un alineador forzado no autorregresivo que, dada una senal de audio y su transcripcion, predice marcas temporales por palabra y por caracter con una resolucion de franja de 80 ms y un maximo de 5000 franjas. El grafo ONNX emplea dimensiones dinamicas para el batch, la secuencia de texto y las caracteristicas de audio, lo que permite procesar lotes y longitudes variables sin reexportar. Incluye el preprocesador de caracteristicas de audio y un tokenizador BPE (vocab y merges copiados sin modificar del checkpoint original), ademas de un diccionario de segmentacion de palabras en coreano (`korean_dict_jieba.dict`) procedente del paquete `qwen-asr`.

La cuantizacion aplicada es de 8 bits simetrica por bloques sobre pesos lineales y embeddings, manteniendo activaciones en FP32. Segun el autor, no se realizo entrenamiento ni ajuste fino durante la conversion; se trata de una transformacion de formato y precision sobre el modelo original. No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Alineamiento forzado audio-texto a nivel de palabra y de caracter con marcas temporales.
- Resolucion temporal de 80 ms por franja y capacidad de hasta 5000 franjas.
- Procesamiento no autorregresivo, lo que reduce la latencia frente a enfoques autoregresivos.
- Soporte multilingue en 11 idiomas: chino, cantonés, ingles, aleman, espanol, frances, italiano, portugues, ruso, coreano y japones.
- Ejecucion sobre ONNX Runtime en CPU y GPU, con dimensiones dinamicas de batch, texto y audio.
- Segmentacion de palabras en coreano mediante diccionario Jieba incluido.
- No realiza transcripcion libre: requiere que se le proporcione la transcripcion de referencia.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Generacion de subtitulos sincronizados: dado un audio y su transcripcion ya validada, el modelo produce marcas temporales por palabra que permiten construir ficheros SRT o VTT con sincronizacion fina, aprovechando la resolucion de 80 ms.
- Anotacion de corpus de voz: en proyectos de investigacion o de entrenamiento de modelos ASR, se puede alinear automaticamente grandes colecciones de audio con sus transcripciones para generar datasets etiquetados temporalmente.
- Evaluacion de sistemas ASR: comparar la salida de un motor de reconocimiento con la transcripcion de referencia y las marcas del alineador permite medir errores de temporizacion y de segmentacion.
- Karaoke y resaltado de texto en tiempo real: las marcas por palabra y caracter facilitan el resaltado sincronizado de letras o guiones en aplicaciones de reproduccion.
- Busqueda y navegacion dentro de audio: indexar un archivo de audio por palabra permite saltar a pasajes concretos en herramientas de transcripcion o de analisis de reuniones.
- Despliegue en entornos sin GPU: al ser ONNX INT8 con unos 913 MB de pesos, puede ejecutarse en servidores CPU o dispositivos de borde donde no hay acelerador dedicado, integrado en pipelines de procesamiento por lotes.
- Verificacion de pronunciacion y diccion fonetico: al alinear fonemas o palabras con el audio se pueden detectar desviaciones de pronunciacion en herramientas de aprendizaje de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan unos 913 MB; con activaciones FP32 y el grafo ONNX, el consumo adicional depende de la longitud de audio y del batch. Como referencia, en GPU se puede operar con holgura en tarjetas de 4 GB o mas.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU con soporte de ONNX Runtime (por ejemplo, series RTX o A-series) es candidata; el autor no publica una lista concreta.
- Cabe en GPU de consumo: si, el tamano de pesos (menos de 1 GB) lo permite en tarjetas consumer con suficiente memoria libre.
- Opciones de despliegue: ONNX Runtime (CPU y GPU) es el runtime objetivo declarado; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un alineador no generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| flache/Qwen3-ForcedAligner-0.6B-ONNX-INT8 | 0,6 B | hasta 5000 franjas de 80 ms | ONNX INT8 | Apache 2.0 | Conversion cuantizada del alineador Qwen3 |
| Qwen/Qwen3-ForcedAligner-0.6B | 0,6 B | hasta 5000 franjas de 80 ms | safetensors (formato original) | Apache 2.0 | Modelo base de referencia, sin cuantizar |
| valoomba/Qwen3-ForcedAligner-0.6B-ONNX | 0,6 B | hasta 5000 franjas de 80 ms | ONNX (precision original) | Apache 2.0 | Exportacion ONNX previa a la cuantizacion |

No se dispone en la informacion proporcionada de datos de rendimiento comparado (precisión de alineamiento, latencia) entre estas variantes ni frente a alineadores de otras familias.

## Limitaciones y advertencias

- No es un modelo ASR autonomo: necesita la transcripcion de referencia para alinear; no transcribe audio por si mismo.
- La resolucion temporal esta limitada a franjas de 80 ms y a un maximo de 5000 franjas, lo que acota la duracion y la precision del alineamiento.
- Al ser una cuantizacion INT8 sin ajuste fino, puede haber una perdida de precision respecto al modelo original; el autor no publica metricas de degradacion.
- La cobertura linguistica se limita a los 11 idiomas declarados; no se garantiza comportamiento en otros.
- Riesgo de alucinacion o de marcas erroneas cuando la transcripcion no coincide con el audio (errores, omisiones o habla solapada).
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial con atribucion; deben conservarse los ficheros LICENSE y NOTICE incluidos.
- La fecha de creacion del repositorio (2026-12-12) y el bajo numero de descargas indican que es una conversion reciente y poco validada por la comunidad; conviene verificar su comportamiento en produccion antes de adoptarla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flache/Qwen3-ForcedAligner-0.6B-ONNX-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Exportacion ONNX de referencia: https://huggingface.co/valoomba/Qwen3-ForcedAligner-0.6B-ONNX
