# Avesed/MAGI-2-PerExpert-2.2bit

## Resumen

MAGI-2-PerExpert-2.2bit es una cuantizacion del modelo de generacion de video y audio MAGI-2, desarrollado originalmente por Sand AI (sand-ai/MAGI-2), publicada por el usuario Avesed en Hugging Face. Se trata de una modificacion experimental que reduce el peso de los 147.456 expertos de la arquitectura MoE a una media de 2,13 bits por parametro, pasando de 965 GB a 164 GB de peso total.

El modelo resuelve el problema de la huella de memoria extrema de MAGI-2 original, que necesita casi un terabyte solo para los pesos. La aproximacion es granular: en lugar de aplicar un unico ancho de bits uniforme por capa, mide la sensibilidad de cada experto individualmente y le asigna entre 1 y 4,5 bits segun su impacto en la salida. Todo lo que no son expertos (atencion, routers, normalizaciones y cabezas de salida) se mantiene en su precision original, lo que eleva el total a 37 GB adicionales.

Es relevante ahora porque demuestra que es viable ejecutar un modelo MoE de video generado con audio en dos RTX 4090 (13 GB y 4 GB de VRAM respectivamente) con 165 GB de RAM del sistema, algo impensable con los pesos completos. Sin embargo, el formato es completamente nuevo y carece de soporte en las herramientas habituales (ComfyUI, vLLM, SGLang), lo que limita su adopcion inmediata a entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 36 capas, segun los datos de calibracion; arquitectura base no detallada |
| Parametros totales | No disponible en numero absoluto; el peso es de 164 GB con una media de 2,13 bits por peso de experto |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion granular por experto entre 1 y 4,5 bits (media 2,13 bits); tronco (atencion, routers, normas, cabezas) en precision original |
| Idiomas soportados | No disponible (las etiquetas indican ausencia de datos de idiomas) |
| Licencia | MAGI Model Community License (uso no comercial; uso comercial requiere licencia de Sand AI) |
| Formato de pesos | Formato propio de la libreria `magi-2` (directorios `experts/` y `trunk/`), incompatible con safetensors/GGUF estandar; `decode_expert.py` muestra la lectura |

## Arquitectura y entrenamiento

MAGI-2 es un modelo de generacion texto-a-video e imagen-a-video que tambien produce audio, con una arquitectura de mezcla de expertos de la que se conocen 36 capas. Esta cuantizacion conserva la arquitectura original intacta: la atencion, los routers de enrutamiento, las normalizaciones y las cabezas de salida permanecen en precision original (37 GB), mientras que solo los pesos de los expertos se comprimen. El proceso de cuantizacion, llamado FITQ, se basa en mediciones de sensibilidad por experto sobre clips de calibracion: a cada uno de los 147.456 expertos se le asigna una precision entre 1 y 4,5 bits segun cuanto afecta al error cuadratico relativo de la salida de la capa.

Los datos de entrenamiento del modelo original no estan disponibles en la informacion proporcionada. Tampoco se detalla si el modelo base uso RLHF o DPO. La unica innovacion tecnica documentada es la cuantizacion FATQ con precision variable por experto: los resultados reportados muestran un error cuadratico relativo medio de 1,8 % en video, 0,3 % en audio y 2,0 % en texto, frente a errores de entre 1,5 % y 5,6 % obtenidos con un ancho de bits uniforme por capa. El texto de entrada se codifica mediante caracteristicas de Qwen3.5-27B (archivo `text.pt`) y la decodificacion usa el VAE de Wan2.2-TI2V-5B junto con el VAE de audio EAR_VAE (earlab/EAR_VAE).

## Capacidades

- Generacion de video a partir de texto (text-to-video), con clips de muestra de 3 segundos a 896x512 y 16 pasos de difusion.
- Generacion de video a partir de imagen (image-to-video), segun las etiquetas del repositorio.
- Generacion de audio acoplada al video, con un VAE de audio de 44 kHz.
- Compresion de prompts de texto mediante caracteristicas de un modelo Qwen3.5-27B.
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente ni modo de razonamiento (thinking).
- No hay informacion disponible sobre capacidades multilingues ni sobre el manejo de contexto largo.

## Casos de uso

- Prototipado academico de generacion video+audio en GPUs de consumo: con dos RTX 4090 y 165 GB de RAM del sistema se puede generar un clip de 3 segundos en 22 minutos, lo que permite investigar destilacion, cuantizacion adicional o el impacto de los MoE sin acceso a clusters.
- Evaluacion de tecnicas de cuantizacion por experto: el repositorio incluye estadisticas de los 147.456 expertos en `stats/` y scripts de decodificacion (`decode_expert.py`), utiles como caso de estudio de FITQ frente a esquemas uniformes.
- Benchmarking de calidad de generacion audiovisual: comparar el error de reconstruccion por capa (tabla de calidad del autor) con modelos no cuantizados y medir degradacion perceptual en video, audio y texto simultaneamente.
- Generacion de clips cortos para storyboards y previsualizacion de conceptos: 3 segundos a 896x512 con audio es suficiente para validar planos narrativos en un flujo de preproduccion, aunque con latencias altas (22 minutos por clip).
- Reproducibilidad de resultados de cuantizacion: los clips de calibracion y codigos de FITQ se publican en IHaBiS/MAGI-2-FITQ, lo que permite replicar el proceso con otros anchos de bits.
- Investigacion sobre trade-offs entre precision y memoria en MoE multimodales: la separacion entre `experts/` (126 GB, cuantizado) y `trunk/` (37 GB, precision original) permite aislar el efecto de la cuantizacion y alimentar estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni metricas de video como VBench) en la informacion disponible. El autor solo reporta errores de reconstruccion de la salida de cada capa en los clips de calibracion:

| Capa | Bits | Error relativo cuadratico video / audio / texto (%) de este modelo | Con ancho uniforme por capa (%) |
|---|---|---|---|
| 2 | 2,33 | 0,5 / 0,2 / 1,2 | 1,5 / 1,2 / 2,2 |
| 20 | 2,00 | 2,3 / 0,4 / 2,0 | 3,8 / 2,3 / 3,3 |
| 36 | 2,17 | 2,2 / 0,3 / 2,7 | 5,6 / 2,2 / 4,9 |
| Media de las 36 capas | 2,13 | 1,8 / 0,3 / 2,0 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica 13 GB + 4 GB de memoria de tarjeta grafia en el ejemplo probado, con 165 GB de RAM del sistema: la mayor parte de los 164 GB de pesos debe residir en memoria RAM y moverse bajo demanda a la GPU.
- GPU recomendadas: el ejemplo verificado usa 2 x RTX 4090. No hay datos para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: si, en dos RTX 4090 segun el autor; no hay datos sobre una unica GPU de consumo.
- Opciones de despliegue: no hay cargador para ComfyUI, vLLM ni SGLang; el uso se limita al script `sample.py` del repositorio, que necesita CUDA y el codigo `ComfyUI-MAGI2-FITQ` y `comfyui-fitq` (usados via PYTHONPATH). `decode_expert.py` ilustra el formato.
- Latencia y throughput: un clip de 3 segundos, 896x512, 16 pasos, tarda 22 minutos en 2 x RTX 4090 segun el autor.

## Comparativa con modelos similares

No hay datos publicados en la informacion disponible para comparar especificaciones (parametros activos, contexto, benchmarks) con modelos como Wan2.2, Open-Sora u otros generadores video+audio. La unica comparacion directa disponible es con el modelo base MAGI-2 (sand-ai/MAGI-2):

| Modelo | Tamano en disco | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAGI-2 (base) | 965 GB | Precision original | MAGI Model Community License | Hugging Face, sand-ai/MAGI-2 |
| MAGI-2-PerExpert-2.2bit (este) | 164 GB | Media 2,13 bits por experto | MAGI Model Community License | Hugging Face, Avesed/MAGI-2-PerExpert-2.2bit |

El resto de alternativas equivalentes en tarea (generacion texto-a-video con audio) queda como "no disponible" por falta de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: uso no comercial; el uso comercial exige licencia de Sand AI, y los pesos y las salidas no pueden emplearse para entrenar otros modelos. El autor lo recalca en negrita.
- Precisión degradada: el error relativo cuadratico medio es de 1,8 % en video, 2,0 % en texto y 0,3 % en audio segun el autor; en capas concretas como la 20 y la 36 el error en video supera el 2 %.
- Ecosistema inexistente: no hay soporte en ComfyUI, vLLM ni SGLang; el formato de pesos es propio y solo se documenta en `decode_expert.py`. El autor lo califica de "todavia no".
- Requisitos de memoria muy altos: 165 GB de RAM del sistema ademas de dos GPUs, lo que descarta despliegues en servidores convencionales sin ampliacion.
- Latencia elevada: 22 minutos para un clip de 3 segundos en dos RTX 4090, incompatible con aplicaciones interactivas.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre sesgos, contenido generado, filtros de seguridad ni evaluacion etica.
- Idiomas: no hay datos sobre cobertura linguistica; el codificador de texto viene de Qwen3.5-27B, pero no se documenta que idiomas se validaron.
- Sin datos de rendimiento estandar: no existen benchmarks publicos de este modelo, por lo que no se puede verificar su calidad frente al original mas alla de la tabla de error por capa.
- Estado experimental: 0 descargas y 0 likes en el momento de la consulta; el propio autor avisa de que no hay cargadores para las herramientas habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avesed/MAGI-2-PerExpert-2.2bit
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Codigos, encoder y clips de calibracion (FITQ): https://huggingface.co/IHaBiS/MAGI-2-FITQ
- Repositorio ComfyUI-MAGI2-FITQ: https://github.com/IHaBiS02/ComfyUI-MAGI2-FITQ
- Repositorio comfyui-fitq: https://github.com/IHaBiS02/comfyui-fitq
- VAE de audio EAR_VAE: https://huggingface.co/earlab/EAR_VAE
- VAE de video: Wan2.2-TI2V-5B (no se proporciona URL directa en la informacion disponible)
- Clip de ejemplo: sample.mp4 (incluido en el repositorio del modelo)
