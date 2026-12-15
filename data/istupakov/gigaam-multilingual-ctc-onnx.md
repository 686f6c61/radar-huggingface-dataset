# istupakov/gigaam-multilingual-ctc-onnx

## Resumen

GigaAM Multilingual CTC ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual, desarrollado originalmente por el equipo de GigaAM (ai-sage) y empaquetado por istupakov para su uso con la librería onnx-asr. El modelo transcribe audio en cinco idiomas: ruso, inglés, kazajo, kirguís y uzbeko, lo que lo convierte en una opción poco habitual para ASR multilingüe centrado en lenguas túrquicas y eslavas de Asia Central.

La exportación ONNX permite ejecutar la inferencia sin depender de PyTorch, con soporte para aceleración por CPU, CUDA, TensorRT, WebGPU, MLX y otros backends según la variante. El repositorio ocupa 1,1 GB e incluye pesos en FP32 por defecto y una versión pre-cuantizada en INT8. La licencia MIT facilita su integración en productos comerciales y pipelines de producción.

El modelo base es ai-sage/GigaAM-Multilingual, y esta versión se distribuye bajo el identificador `gigaam-multilingual-ctc` en onnx-asr, con 483 descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con cabecera CTC; arquitectura del backbone no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 3.200.319 muestras a 16 kHz por segmento (aproximadamente 200 segundos) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | ruso (ru), ingles (en), kazajo (kk), kirguis (ky), uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del backbone del modelo base GigaAM-Multilingual (numero de capas, dimensiones, mecanismo de atencion o tipo de encoder). Lo que si se especifica es que la salida utiliza una cabecera CTC (Connectionist Temporal Classification), lo que implica un reconocimiento sin necesidad de alineamientos explicitos y sin decodificador autoregresivo, con la consiguiente ventaja en latencia y simplicidad de despliegue.

Los grafos FP32 se generaron con el exportador oficial de GigaAM (repositorio salute-developers/GigaAM) y se empaquetaron para onnx-asr. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ruso, ingles, kazajo, kirguis y uzbeko.
- Decodificacion CTC sin modelo de lenguaje externo obligatorio.
- Procesamiento de grabaciones largas mediante segmentacion: el encoder admite hasta 3.200.319 muestras a 16 kHz por segmento (unos 200 segundos), y se puede acoplar un modelo VAD (por ejemplo, silero-vad) para transcribir por segmentos de voz con marcas de inicio y fin en segundos.
- Ejecucion con distintos backends de aceleracion: CPU, CUDA, TensorRT, WebGPU, MLX y otros, segun la variante de exportacion disponible.
- Cuantizacion INT8 pre-calculada para reducir huella de memoria y acelerar la inferencia.
- Integracion directa con la libreria onnx-asr mediante `onnx_asr.load_model("gigaam-multilingual-ctc")`.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion automatica ni salida con marcas de tiempo a nivel de palabra en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y llamadas en entornos multilingues de Asia Central: el modelo cubre ruso, kazajo, kirguis y uzbeko en un unico artefacto, lo que evita mantener varios modelos ASR por idioma y simplifica el despliegue en empresas con operaciones en la region.
- Subtitulado y archivado de contenido audiovisual en ruso e ingles: la ventana de aproximadamente 200 segundos por segmento permite procesar clips y programas completos con segmentacion VAD, generando transcripciones con marcas temporales de inicio y fin por segmento.
- Sistemas de atencion al cliente con transcripcion en tiempo real: la decodificacion CTC y la exportacion ONNX con soporte CUDA o TensorRT reducen la latencia, lo que resulta adecuado para pipelines de voz a texto en centros de contacto.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la variante INT8 y la ejecucion en CPU via onnx-asr permiten transcribir grandes volumenes de grabaciones en infraestructura convencional sin dependencias de PyTorch.
- Aplicaciones de escritorio o en navegador: el soporte de WebGPU y MLX en onnx-asr habilita la transcripcion local en clientes sin enviar audio a la nube, relevante por privacidad en entornos sanitarios o legales.
- Generacion de actas y notas a partir de grabaciones de campo en kirguis o uzbeko: el modelo cubre idiomas con pocos recursos y escasa oferta de ASR de calidad, lo que lo hace util para ONG, medios locales o proyectos de documentacion linguistica.
- Integracion en pipelines de analisis de audio para moderacion o busqueda: la transcripcion previa permite indexar contenido hablado y aplicar busqueda por texto sobre archivos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,1 GB, por lo que la variante FP32 requiere del orden de 1 GB de memoria y la INT8 aproximadamente la mitad, aunque el dato exacto no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no se especifican modelos concretos; la documentacion de onnx-asr menciona soporte para CUDA, TensorRT, WebGPU y MLX, lo que abarca desde GPUs de consumo hasta aceleradores de datacenter.
- Cabe en GPU de consumo: si, dado el tamano del repositorio (1,1 GB) es compatible con GPUs de consumo actuales, aunque no se detallan modelos concretos.
- Opciones de despliegue: onnx-asr (libreria principal), con backends CPU, CUDA, TensorRT, WebGPU y MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual CTC ONNX (este) | no disponible | hasta ~200 s por segmento a 16 kHz | ru, en, kk, ky, uz | MIT | ONNX |
| ai-sage/GigaAM-Multilingual (base) | no disponible | no disponible | ru, en, kk, ky, uz | no disponible en la informacion proporcionada | no disponible |
| Whisper (OpenAI) | no disponible en la informacion proporcionada | 30 s por ventana | multilingue amplio | MIT | multiples |
| Silero ASR | no disponible en la informacion proporcionada | no disponible | ruso principalmente | no disponible en la informacion proporcionada | ONNX |

La comparativa se limita a referencias generales: no se dispone de datos de parametros, benchmarks ni contexto de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del modelo; al ser un ASR entrenado sobre datos de cinco idiomas, es previsible un rendimiento desigual entre ellos, pero no hay cifras que lo confirmen.
- Riesgo de alucinacion en ASR: los modelos CTC pueden producir transcripciones incorrectas en audio con ruido, acentos no vistos o idiomas fuera de los cinco soportados; no se aportan tasas de error (WER) en la informacion proporcionada.
- Limitacion de contexto: el encoder admite hasta aproximadamente 200 segundos por segmento; grabaciones mas largas requieren segmentacion con VAD o corte previo, y la memoria disponible puede obligar a usar segmentos mas cortos.
- Cobertura linguistica restringida a ruso, ingles, kazajo, kirguis y uzbeko; no se garantiza soporte para otros idiomas.
- La licencia MIT permite uso comercial sin restricciones destacadas, pero se recomienda verificar las condiciones del modelo base ai-sage/GigaAM-Multilingual, cuya licencia no se detalla en la informacion proporcionada.
- El modelo no incluye puntuacion, diarizacion ni marcas de tiempo a nivel de palabra de forma nativa en la informacion disponible; para marcas temporales por segmento es necesario acoplar un VAD.
- La disponibilidad de aceleracion por hardware depende de la variante de exportacion y del modelo, segun advierte la propia documentacion de onnx-asr.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-ctc-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentacion de onnx-asr (instalacion y aceleracion por hardware): https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guia de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD en onnx-asr: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Exportador oficial de GigaAM a ONNX: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
