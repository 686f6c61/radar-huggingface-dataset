# grikdotnet/FireRedVAD-ncnn

## Resumen

FireRedVAD-ncnn es la conversión a formato NCNN (fp32) del modelo de detección de actividad de voz (VAD) FireRedVAD, desarrollado originalmente por FireRedTeam (Xiaohongshu) y portado por el usuario grikdotnet. El modelo procesa audio de forma no streaming y devuelve una probabilidad de voz para cada tramo de 10 ms de sonido, lo que permite segmentar grabaciones en regiones con y sin habla.

La relevancia de esta conversión radica en su portabilidad: al estar en formato NCNN, el modelo se integra en el proyecto nVAD, un ejecutable único de 6,5 MB que incluye el runtime NCNN, el modelo y el preprocesado de audio, sin dependencias externas. Esto lo hace adecuado para despliegues en entornos con recursos limitados, aplicaciones de escritorio o sistemas embebidos donde no es viable cargar un stack de Python o PyTorch.

El repositorio no incluye información sobre la arquitectura interna del modelo original, el número de parámetros ni la longitud de contexto, ya que se trata únicamente de una conversión de pesos. La model card se centra en el uso del modelo en C++ y en los resultados obtenidos con el programa nVAD sobre grabaciones de bajo volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VAD original de FireRedTeam, convertido a NCNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa la grabación completa de una vez, no streaming) |
| Tipos de cuantizacion | fp32 (único formato incluido en el repo) |
| Idiomas soportados | multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | NCNN (`firered_vad_non_stream.ncnn.param` y `firered_vad_non_stream.ncnn.bin`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo FireRedVAD original en la documentación proporcionada. Se trata de un modelo de detección de actividad de voz que opera sobre características acústicas: la entrada al modelo NCNN es una matriz de `num_frames` filas por 80 valores normalizados (características tipo fbank), y la salida es un vector de probabilidades de voz, una por cada trama de 10 ms. La implementación en C++ de las características se encuentra en `src/frontend/fbank.h` del proyecto nVAD.

El modelo es una conversión directa de los pesos originales de `FireRedTeam/FireRedVAD` (archivo `VAD/model.pth.tar`, revisión `7990aaccc6b7aec1e527743bd30201f2c4a03b8c`) al formato NCNN en precisión fp32. No se han documentado en la información disponible detalles sobre el conjunto de entrenamiento, el número de tokens o muestras, ni si se emplearon técnicas de ajuste como RLHF o DPO. La conversión se realizó mediante el script `scripts/convert_model.sh` del repositorio nVAD.

## Capacidades

- Detección de actividad de voz (VAD) no streaming: procesa una grabación completa y devuelve una probabilidad de voz por cada trama de 10 ms.
- Segmentación de audio en regiones con y sin habla.
- Soporte multilingüe (el modelo original está etiquetado como multilingüe).
- Integración en C++ mediante la API de NCNN (`ncnn::Net`, `ncnn::Extractor`).
- Ejecución sin dependencias externas a través del ejecutable nVAD, que incluye el runtime NCNN, el modelo y el preprocesado de audio.
- Ganancia adaptativa de volumen en el programa nVAD (no en el modelo) para mejorar la detección de voz en grabaciones de bajo volumen.
- No soporta streaming: el modelo procesa la grabación completa de una vez.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso, por tratarse de un modelo especializado en VAD.

## Casos de uso

- Segmentación de reuniones grabadas: el modelo permite identificar automáticamente los tramos con voz en grabaciones largas, facilitando la posterior transcripción o el análisis de audio. Es adecuado porque procesa la grabación completa y devuelve probabilidades por trama de 10 ms.
- Preprocesado para sistemas de reconocimiento automático del habla (ASR): al eliminar o marcar los segmentos sin voz antes de enviar el audio al ASR, se reduce el cómputo y se mejora la precisión en entornos ruidosos.
- Detección de voz en grabaciones de bajo volumen: el programa nVAD aplica una ganancia adaptativa que reduce la voz no detectada del 37% al 7% en grabaciones de reuniones del dataset AMI, lo que lo hace útil para audio captado con micrófonos lejanos.
- Aplicaciones de escritorio y sistemas embebidos: el ejecutable único de 6,5 MB sin dependencias permite integrar VAD en herramientas nativas en C++ o en dispositivos con recursos limitados donde no es viable un stack de Python.
- Filtrado de audio en pipelines de grabación: el modelo puede integrarse en un pipeline que descarte o marque segmentos sin habla antes de almacenar o procesar el audio, reduciendo el volumen de datos.
- Análisis de calidad de llamadas o entrevistas: al obtener probabilidades de voz por trama, se pueden calcular métricas como la proporción de tiempo hablado, los silencios o la distribución de turnos de palabra en grabaciones de atención al cliente.
- Indexación y búsqueda de contenido hablado: la segmentación VAD sirve como paso previo para dividir grabaciones largas en fragmentos manejables antes de la transcripción y la indexación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente resultados comparativos del programa nVAD sobre 2,5 horas de grabaciones de reuniones de bajo volumen del dataset público AMI:

| Métrica | Sin ganancia | Con ganancia (por defecto) |
|---|---|---|
| Voz no detectada | 37% | 7% |
| Falsos positivos | 0,6% | 2,2% |

La ganancia adaptativa forma parte del programa nVAD, no de los archivos del modelo. Si se ejecutan los archivos del modelo con código propio, se obtienen los resultados sin ganancia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ejecuta en CPU mediante NCNN; no se documenta el uso de GPU.
- GPU recomendadas: no disponible. NCNN soporta aceleración por GPU en algunas plataformas, pero no se especifica en la documentación.
- Consumo de memoria: crece con la longitud de la grabación. Una grabación de 43 minutos tarda 7 segundos y consume 1,7 GB de RAM.
- Cabe en cualquier equipo con CPU moderna y al menos 2 GB de RAM para grabaciones de decenas de minutos; el ejecutable nVAD ocupa 6,5 MB.
- Opciones de despliegue: NCNN (C++), ejecutable nVAD (línea de comandos), integración directa mediante la API de NCNN. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: una grabación de 43 minutos se procesa en 7 segundos en el entorno de prueba del autor, lo que equivale aproximadamente a 370 veces el tiempo real.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de detección de actividad de voz (VAD) y no es directamente comparable con modelos de lenguaje. Alternativas de la misma categoría como Silero VAD o WebRTC VAD no aparecen mencionadas en la información disponible, por lo que no se incluye comparativa.

## Limitaciones y advertencias

- No soporta streaming: el modelo procesa la grabación completa de una vez, lo que lo hace inadecuado para aplicaciones en tiempo real.
- El consumo de memoria crece con la longitud de la grabación: una grabación de 43 minutos requiere 1,7 GB de RAM, lo que limita el procesamiento de audios muy largos en equipos con poca memoria.
- La mejora en la detección de voz en grabaciones de bajo volumen depende de la ganancia adaptativa del programa nVAD, no del modelo. Si se usan los archivos del modelo con código propio, no se obtiene esa mejora y la tasa de voz no detectada puede ser del 37% en grabaciones de bajo volumen.
- La ganancia adaptativa incrementa los falsos positivos del 0,6% al 2,2%, lo que puede ser un compromiso inaceptable en aplicaciones que prioricen la precisión sobre la exhaustividad.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas más allá de la etiqueta multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright de FireRedVAD (Xiaohongshu, FireRedTeam) y los archivos `LICENSE`, `NOTICE` y `LICENSES/FireRedVAD-Apache-2.0.txt`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB, lo que sugiere que la información disponible puede ser incompleta o que el repositorio es reciente.
- No se documentan requisitos de versión de NCNN ni compatibilidad con plataformas específicas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/grikdotnet/FireRedVAD-ncnn
- Modelo original FireRedVAD: https://huggingface.co/FireRedTeam/FireRedVAD
- Proyecto nVAD en GitHub: https://github.com/grikdotnet/nVAD
- Script de conversión: https://github.com/grikdotnet/nVAD/blob/main/scripts/convert_model.sh
- Implementación de características fbank en C++: https://github.com/grikdotnet/nVAD/blob/main/src/frontend/fbank.h
- Repositorio de NCNN (Tencent): https://github.com/Tencent/ncnn
