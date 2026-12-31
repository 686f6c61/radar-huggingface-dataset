# linshenyuan/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_S-GGUF

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_S-GGUF es una cuantizacion IQ2_S en formato GGUF publicada por el usuario linshenyuan a partir del modelo dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF, un ajuste de la familia Qwen4 de 35B con arquitectura MoE (3B activos segun la nomenclatura del nombre) orientado a conversacion. La cuantizacion se realiza con llama.cpp mediante `llama-quantize --allow-requantize --imatrix` empleando la matriz de importancia oficial del autor original, y esta pensada para inferencia local en equipos con VRAM o RAM reducida.

El fichero principal ocupa 22,81 GB (22.811.961.888 bytes) y se obtiene a partir del GGUF Q8_0 original de 59,98 GB. La receta mantiene los pesos principales en IQ2_S, la tabla PLE/engram (`per_layer_token_embd`) en IQ4_NL y el cabezal MTP (`output_hc_down/up.weight` y todos los tensores `blk.40.*`) en Q4_K. Los metadatos del Hub declaran 56.376.690.560 parametros de pesos completos.

Es relevante ahora porque permite ejecutar localmente un modelo de la familia Qwen4 de gran tamano en configuraciones de consumo, reduciendo el espacio en disco y memoria a menos de la mitad respecto al Q8_0, con un nucleo no-PLE de aproximadamente 14 GB que puede transmitirse en streaming desde SSD en motores compatibles. La ficha se centra en esta cuantizacion concreta; los detalles de entrenamiento y arquitectura del modelo base no se han publicado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (nombre 35B-A3B; detalles de arquitectura del base no disponibles) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun la nomenclatura del nombre |
| Parametros activos | 3B segun la nomenclatura del nombre (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (pesos principales), IQ4_NL (tabla PLE/engram `per_layer_token_embd`), Q4_K (`output_hc_down/up.weight` y `blk.40.*`, cabezal MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 22.811.961.888 bytes) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura ni el proceso de entrenamiento del modelo base. Los datos disponibles indican que el modelo pertenece a la familia Qwen4 con nomenclatura 35B-A3B, lo que sugiere una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token; los metadatos del Hub informan de 56.376.690.560 parametros de pesos completos, cifra que no coincide con la nomenclatura y cuyo motivo no se explica en la informacion disponible.

La innovacion tecnica documentada en esta publicacion es la receta de cuantizacion: se parte del GGUF Q8_0 oficial (59,98 GB) y se aplica requantizacion con importancia matrix (`official imatrix.dat` del autor upstream) usando llama.cpp. La asignacion diferenciada de precision —IQ2_S para el grueso de los pesos, IQ4_NL para la tabla PLE y Q4_K para el cabezal MTP y la capa `blk.40.*`— preserva con mayor precision las componentes mas sensibles al ruido de cuantizacion. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni tecnicas de decodificacion especulativa mas alla de la existencia de un cabezal MTP en las capas citadas.

## Capacidades

- Generacion de texto conversacional: la model card etiqueta el modelo como `conversational`.
- Razonamiento y generacion de codigo: no disponible de forma especifica en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se listan idiomas soportados.
- Contenido para adultos: el modelo se distribuye con la etiqueta `not-for-all-adversaries`/`not-for-all-audiences` y el sufijo NSFW, lo que indica que puede generar contenido sexual o sensible.
- Cabezal MTP: el fichero incluye tensores `blk.40.*` cuantizados en Q4_K que corresponden a un cabezal de prediccion multi-token, aunque la model card no detalla su uso en inferencia.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica compatibilidad con endpoints de inferencia estandar.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Asistentes conversacionales de rol y contenido para adultos en local: el modelo esta ajustado para conversacion NSFW y la cuantizacion IQ2_S de 22,8 GB permite ejecutarlo en estaciones de trabajo con GPU de consumo de gama alta o en sistemas con 32 GB de RAM, evitando enviar conversaciones sensibles a servicios en la nube.
- Investigacion sobre cuantizacion de modelos MoE: el fichero permite comparar el comportamiento de IQ2_S con imatrix frente al Q8_0 original en tareas de generacion; los tensores de mayor sensibilidad (PLE y MTP) se mantienen en IQ4_NL y Q4_K, lo que facilita aislar el impacto de la precision en distintas componentes.
- Experimentos de streaming de pesos: con un nucleo no-PLE de unos 14 GB, el modelo puede ejecutarse en motores que carguen la tabla PLE bajo demanda desde SSD, un caso practico para validar pipelines de inferencia con memoria limitada.
- Evaluacion por desarrolladores de motores GGUF: la cuantizacion sirve como caso de prueba para llama.cpp y otros motores compatibles GGUF con soporte de imatrix y requantizacion.
- Despliegue en entornos aislados o sin conexion: el uso conjunto con la licencia Apache 2.0 y el formato de un solo fichero facilita la distribucion en redes internas para prototipos de chat con contenido adulto controlado.
- Generacion de texto creativo y narrativa: la orientacion conversacional y el ajuste NSFW son adecuados para escritura de ficcion para adultos en local, siempre con revision de contenido y cumplimiento normativo.
- Base para fine-tuning experimental: pese a la baja precision IQ2_S, puede usarse para pruebas rapidas de adaptacion o evaluacion de prompts antes de mover el proyecto al modelo base en mayor precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano en disco del fichero: 22,81 GB (22.811.961.888 bytes); el nucleo no-PLE ocupa aproximadamente 14 GB.
- VRAM/RAM estimada para inferencia completa: al menos 23 GB de memoria unificada en GPU o 24 GB de VRAM mas overhead de contexto; alternativamente, 24 GB de RAM en CPU o un esquema mixto con capas en GPU.
- Streaming de la tabla PLE: con motores que carguen `per_layer_token_embd` desde SSD, la memoria residente puede reducirse al entorno de 14-16 GB, dependiendo del contexto y de los buffers.
- GPU recomendadas: tarjetas de 24 GB o mas (RTX 3090, RTX 4090, RTX 5090) para carga completa; A100 40/80 GB, H100, L40S o RTX A6000 para despliegues mas comodos y contexto largo. En GPU de 16 GB o menos es necesario repartir capas con la CPU o usar streaming del PLE.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas, con margen limitado en contexto; en 16 GB o menos solo con reparto CPU/GPU.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (con importacion directa del GGUF), LM Studio y otros motores compatibles GGUF, como los que ofrecen soporte de carga bajo demanda del PLE.
- Latencia y throughput: no disponibles; al tratarse de una arquitectura MoE con supuestamente 3B activos, el rendimiento por token es sensible al ancho de banda de memoria del dispositivo y al coste de descompresion de IQ2_S, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparativa fiable. La siguiente tabla contrasta únicamente datos verificables de esta cuantizacion con el upstream del que deriva.

| Modelo | Parametros | Cuantizacion | Tamano | Contexto | Licencia |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_S-GGUF (esta publicacion) | 56.376.690.560 pesos en metadatos del Hub (35B-A3B en el nombre) | IQ2_S + IQ4_NL (PLE) + Q4_K (MTP) | 22,81 GB | no disponible | Apache 2.0 |
| dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF (Q8_0 de origen) | no disponible | Q8_0 | 59,98 GB | no disponible | Apache 2.0 (segun tags) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta ajustado para generar contenido para adultos y lleva las etiquetas `not-for-all-audiences`; no es apto para aplicaciones generalistas sin moderacion.
- Perdida de calidad por cuantizacion: IQ2_S es una cuantizacion agresiva; aunque se apoya en imatrix y se preservan PLE en IQ4_NL y MTP en Q4_K, la generacion puede degradarse frente al Q8_0 original en razonamiento, coherencia de contexto largo y tareas sensibles a precision. No hay evaluaciones publicadas que cuantifiquen esa perdida.
- Titularidad y responsabilidad: linshenyuan solo publica la requantizacion; el credito del modelo es del autor upstream, dongfangshuo. Cualquier incidencia de calidad o sesgo debe rastrearse al modelo base.
- Estructura Huffman y requisitos de lectura: el conocimiento de arcilla no permite inferir todos los parámetros; el texto de la model card menciona que debe leerse en contexto de RAM/VRAM y que formato/路径 específicos pueden cambiar por versión.
- Idiomas: no se declaran idiomas soportados; el preentrenamiento del base Qwen4 probablemente cubra varios idiomas, pero no esta confirmado para este ajuste NSFW ni para esta cuantizacion.
- Contexto: la ventana de contexto no se documenta en la informacion disponible, por lo que el despliegue debe validarse empíricamente.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no libera de responsabilidad sobre el contenido generado; para productos se recomienda revisar las obligaciones de redistribucion y aviso de cambios.
- Seguridad: no hay datos de evaluacion de sesgos, toxicidad o seguridad; el ajuste NSFW y la cuantizacion low-bit aumentan la probabilidad de respuestas inapropiadas o alucinaciones, especialmente en contextos largos.
- Evaluacion pendiente: descargas y likes son 0 en el momento de la consulta; no existe evidencia publica de uso ni de validacion independiente de la calidad de esta cuantizacion.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/linshenyuan/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_S-GGUF
- Modelo base en Hugging Face: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF
- Herramienta de cuantizacion: llama.cpp (`llama-quantize --allow-requantize --imatrix`), https://github.com/ggerganov/llama.cpp
- Otros enlaces, papers, blogs o demos: no disponibles en la informacion proporcionada.
