# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw-BASALT es una empaquetación cuantizada del checkpoint abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw, publicada por el usuario abliter8-ai en Hugging Face. Se distribuye en el formato nativo BASALT, identificado por el sufijo «BASALT» del nombre y por la etiqueta de librería «basalt» en el repositorio. El paquete deriva de un modelo base Gemma-4-12B-it, por lo que hereda el nombre de la familia Gemma 4 de 12.000 millones de parámetros en su variante instruct.

El problema que resuelve es el de ofrecer el checkpoint cuantizado con una asignación de bits por peso (bpw) de 3,5, manteniendo las secciones nativas del formato BASALT con metadatos y sumas de comprobación verificables. El tamaño del repositorio es de 14,0 GB y los pesos nativos ocupan 13,004 GiB. El autor indica que la decodificación y la velocidad en una GPU objetivo no se han medido, así que no hay datos de rendimiento publicados.

El repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta, y los datos de licencia, idiomas y pipeline no están disponibles en la información proporcionada. La relevancia principal es documental: permite evaluar la disponibilidad y la verificación de integridad del paquete BASALT antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de Gemma-4-12B-it; el README no describe la arquitectura del paquete) |
| Parametros totales | no disponible (el nombre indica 12B, sin detalle confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F8_E4M3 (329 tensores), F32 (666 tensores) y BF16 (1 tensor), segun el README; asignacion nominal de 3,5 bpw |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | BASALT (paquete nativo de la libreria basalt), con fichero SHA256SUMS |
| Tamano de pesos nativos | 13,004 GiB |
| Tamano del repositorio | 14,0 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: no indica si es transformer, MoE o híbrido, ni la composición del dataset, el número de tokens de entrenamiento o si hubo estadios de RLHF o DPO. Lo único que consta es que el paquete hereda el checkpoint abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw, que a su vez toma como referencia la familia Gemma-4-12B-it, y que la cuantización queda descrita por la mezcla de tensores: 1 tensor BF16, 666 tensores F32 y 329 tensores F8_E4M3 en el paquete BASALT.

La innovación técnica documentada se limita al contenedor BASALT. El lector nativo del formato ha verificado los metadatos y la suma de comprobación de cada sección incrustada. El autor advierte de que estas comprobaciones cubren solo el contenedor y que la generación y la velocidad en GPU objetivo no se han medido. También precisa que las puntuaciones de perplejidad y KL del checkpoint padre aplican solo a ese checkpoint, no a este paquete cuantizado.

## Capacidades

- Generación de texto e instrucciones: el modelo base es una variante instruct («-it»), por lo que se presupone optimizado para seguir instrucciones, si bien la model card no documenta capacidades concretas.
- Codigo y matematicas: no disponible en la documentación proporcionada.
- Vision: no disponible en la documentación proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declara la lista de idiomas).
- Capacidades especiales (modo pensamiento, audio, etc.): no disponibles.
- Verificación de integridad del paquete: el contenedor incluye sumas de comprobación por sección y un fichero SHA256SUMS comprobable con `sha256sum -c SHA256SUMS`.

## Casos de uso

- Verificación de integridad en pipelines de descarga: antes de servir el modelo en producción, el fichero SHA256SUMS y las sumas de comprobación incrustadas permiten validar que las 996 secciones del contenedor BASALT no se han corrompido en la transferencia, algo relevante con repositorios de 14,0 GB.
- Etiquetado y revisión de datasets en equipos con memoria limitada: la asignación de 3,5 bpw reduce el espacio de pesos a 13,004 GiB, lo que facilita desplegar el checkpoint en una única GPU de gama alta para tareas de clasificación y generación indirecta en lote.
- Prototipado de asistentes de texto en entorno local: al derivar de un modelo instruct de 12B, puede utilizarse en entornos de desarrollo para validar prompts y flujos conversacionales antes de moverlos a una versión sin cuantizar.
- Evaluación comparativa de técnicas de cuantización: el paquete permite medir el impacto real de 3,5 bpw frente al checkpoint padre en tareas propias, dado que el autor no publica métricas de perplejidad ni KL para este contenedor.
- Punto de partida para formatos de almacenamiento nativos: los paquetes BASALT sirven para estudiar el coste de gestión de memoria (buffers de runtime más caché KV) que el autor advierte que hay que presupuestar aparte de los 13,004 GiB de pesos.
- Nodo de inferencia en clústeres con capacidad de memoria restringida: el tamaño reducido permite reservar el resto de la VRAM a la caché KV en escenarios de contexto largo, siempre que se dimensionen los buffers de runtime a partir de pruebas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la generacion y la velocidad en una GPU objetivo no se han medido y que las puntuaciones de perplejidad y KL del checkpoint padre no son extrapolables a este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos nativos ocupan 13,004 GiB; el autor indica que hay que añadir memoria adicional para buffers de runtime y caché KV.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si el formato BASALT tiene soporte de decodificación en tarjetas de gama de consumo.
- Opciones de despliegue: no disponible; la librería declarada es «basalt», pero no se enumeran backends compatibles como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se han medido.
- Almacenamiento: descarga de 14,0 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw-BASALT (este) | 12B segun nombre | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw (padre) | 12B segun nombre | no disponible | no disponible | no disponible | Hugging Face, referenciado en el README |
| Gemma-4-12B-it (familia base) | 12B segun nombre | no disponible | no disponible | no disponible | mencionado en el nombre del modelo |

No se dispone de datos de rendimiento, licencia ni contexto de ninguno de los tres, por lo que la comparativa se limita a la relación de derivación entre el paquete BASALT, el checkpoint cuantizado padre y la familia base.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información documentada en la model card.
- Riesgo de alucinación: no se documenta una evaluación específica de fiabilidad; el autor solo advierte que la codificación nativa «puede cambiar la calidad».
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio original.
- Contexto e idiomas: tanto la longitud de contexto como la lista de idiomas son no disponibles, de modo que no debe darse por hecho el soporte multilingüe.
- Extrapolación de métricas: las puntuaciones de perplejidad y KL del checkpoint padre aplican solo a ese checkpoint, no a este paquete cuantizado.
- Rendimiento no medido: el autor indica explícitamente que la generación y la velocidad en una GPU objetivo no se han medido.
- Memoria real: los 13,004 GiB de pesos nativos no incluyen buffers de runtime ni caché KV; sobreprovisionar la VRAM es obligatorio.
- Madurez del repositorio: 0 descargas y 0 likes y creación y actualización el mismo día, sin historial de uso de la comunidad.
- Alcance de la verificación del contenedor: las comprobaciones de metadatos y sumas de comprobación de secciones cubren solo el contenedor, no la corrección numérica de la cuantización.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT
- Checkpoint padre: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Fichero de verificación: SHA256SUMS en el directorio de descarga del repositorio
