# beileng/rewrite3-27b-nvfp4

## Resumen

rewrite3-27b-nvfp4 es una versión cuantizada en NVFP4 (W4A4) del modelo rewrite3-27B, un ajuste fino de Qwen/Qwen3.8-27B orientado específicamente a la reescritura de novelas web en chino. Lo publica el usuario beileng y su propósito es transformar borradores degradados por generación automática (AIGC) en prosa fluida, con estilo de autor y sin copiar literalmente el original. El modelo incorpora un modo de razonamiento especializado en reescritura, un discriminador externo de calidad (JEVnovel) y cabezas MTP (multi-token prediction) afinadas para acelerar la decodificación especulativa.

La relevancia de esta versión concreta radica en su formato de pesos: NVFP4 con cuantización de pesos y activaciones a 4 bits, pensada para aprovechar los tensor cores FP4 de las GPU Blackwell (sm_120) mediante vLLM 0.28 o superior. El repositorio ocupa 39,4 GB y el autor indica un peso de 19,7 GB (18,3 GiB) para esta cuantización, con una revisión v3 (21 de noviembre de 2026) que corrige un error de empaquetado de escala global fusionada en las capas GDN. Todo el soporte lingüístico declarado es chino (zh).

La arquitectura base es la de Qwen3.8-27B, etiquetada en el repositorio como `qwen3_5_text`, con soporte de decodificación especulativa mediante el método `qwen3_5_mtp`. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors con el formato `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.8-27B (etiqueta de arquitectura `qwen3_5_text`), con cabezas MTP para decodificacion especulativa |
| Parametros totales | 27B (segun el nombre del modelo y el modelo base Qwen/Qwen3.8-27B); no disponible el desglose exacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 (W4A4, pesos y activaciones a 4 bits) con `compressed-tensors`; el autor publica tambien BF16, FP8 W8A8 y GGUF (IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); variantes GGUF en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de aproximadamente 27.000 millones de parámetros, y se ajusta para la tarea de reescritura de novelas web chinas. La model card destaca tres elementos de entrenamiento: un modo de razonamiento (etiquetas think) especializado en reescritura para mejorar la generalización, un discriminador externo denominado JEVnovel (un scorer de 0,8B, `jevnovel3`, que asigna a cada frase una probabilidad de ser texto degradado por IA) y el ajuste de las cabezas MTP para aumentar el rendimiento en tokens por segundo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación.

La innovación principal es la combinación del modo de razonamiento de reescritura con señal de supervisión procedente del discriminador JEV y la decodificación especulativa MTP. El autor reporta una restricción dura de no copiar más de 15 caracteres consecutivos del original. La cuantización NVFP4 usa `compressed-tensors` y requiere GPU Blackwell para explotar los tensor cores FP4 en vLLM; la revisión v3 corrige un bug de empaquetado de escala global fusionada en las capas GDN, sin cambiar el tamaño ni la distribución de bits.

## Capacidades

- Generación de texto en chino orientada a la reescritura estilística de ficción y novelas web.
- Modo de razonamiento especializado en reescritura (etiquetas think) para planificar la transformación antes de generar el texto final.
- Control de similitud con el original: el autor impone la restricción de no superar 15 caracteres consecutivos copiados.
- Decodificación especulativa mediante MTP afinado (`qwen3_5_mtp` en vLLM, `--spec-type draft-mtp` en llama.cpp).
- Integración con el backend de código abierto `bei-leng/rewrite`, que incluye localización de cuerpo de texto (`locate`), puntuación a nivel de frase con JEVnovel, interfaz web, conexión con SillyTavern y API HTTP.
- Conversacional según los tags del repositorio; no se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Reescritura de capítulos de novelas web generadas con IA: el modelo recibe un borrador con marcas de texto automático y devuelve prosa más natural, evaluable con el scorer JEV para filtrar resultados por encima del umbral de 0,08-0,12.
- Edición asistida en un flujo de trabajo con SillyTavern: el backend `bei-leng/rewrite` conecta directamente el modelo con el cliente de escritura y aplica la localización de cuerpo y la puntuación por frases.
- Servicio HTTP de reescritura: exposición del modelo en vLLM con `--max-model-len 16384` y hasta 32 secuencias concurrentes para atender peticiones de reescritura desde una aplicación propia.
- Control de calidad editorial: uso del scorer JEVnovel junto al modelo para medir la reducción de "sabor a IA" antes y después de la reescritura, con métricas de desviación respecto al original.
- Despliegue en GPU Blackwell con presupuesto de memoria reducido: la variante NVFP4 (19,7 GB de pesos) permite servir el modelo en tarjetas de 24-32 GB usando tensor cores FP4.
- Experimentación local con GGUF: el autor publica IQ4_XS (14,4 GB), ejecutable en GPU de 16 GB con contexto de 8k mediante llama.cpp para pruebas sin servidor.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre seis prompts, con caché KV en bf16 y medición de tiempo total incluyendo razonamiento y texto final:

| Formato | JEV medio (menor es mejor) | Desvio del original | Copia maxima (caracteres) | Copia total | Longitud del texto | Muestras demasiado largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

La fila de NVFP4 corresponde a la versión v2 (anterior a la corrección del bug de empaquetado); el autor espera que la v3 se sitúe cerca de IQ4_XS en calidad. El autor concluye que el orden de calidad es FP8 > IQ4_XS > NVFP4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: pesos NVFP4 de 19,7 GB (18,3 GiB); el repositorio ocupa 39,4 GB en disco. El ejemplo de despliegue usa `--gpu-memory-utilization 0.9` y caché KV en fp8, lo que deja margen para pesos y caché en GPU de 32 GB o superiores.
- GPU recomendadas: NVIDIA Blackwell (sm_120) para aprovechar los tensor cores FP4 en vLLM 0.28 o superior. En hardware anterior, el autor recomienda FP8 (35,9 GB) o GGUF IQ4_XS (14,4 GB).
- GPU de consumo: IQ4_XS cabe en GPU de 16 GB con contexto de 8k; Q4_K_M (17,0 GB) no cabe según el autor en 16 GB. No se dispone de datos específicos para RTX 4090 con NVFP4, ya que no es Blackwell.
- Despliegue: vLLM con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":3}'`; llama.cpp para las variantes GGUF con `--spec-type draft-mtp`.
- Rendimiento observado: 43 s por muestra en el conjunto de evaluación de seis prompts con NVFP4, frente a 41 s de IQ4_XS y 71 s de FP8. No se ofrecen cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad JEV (menor es mejor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-nvfp4 | 27B, cuantizado W4A4 | no disponible (ejemplo con 16k) | 0,1016 (v2) | Apache 2.0 | Hugging Face y ModelScope |
| rewrite3-27b-fp8 | 27B, W8A8 | no disponible | 0,0966 | Apache 2.0 | Hugging Face y ModelScope |
| rewrite3-27b-iq4xs | 27B, GGUF IQ4_XS | no disponible (8k en 16 GB) | 0,0982 | Apache 2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible (modelo base generalista) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros para comparar con otros modelos de reescritura.

## Limitaciones y advertencias

- Solo se declara soporte para chino; no hay evidencia de rendimiento en otros idiomas.
- La evaluación del autor se limita a seis prompts, lo que no permite extrapolar con solidez.
- Los números de NVFP4 corresponden a la versión v2 con el bug de empaquetado en capas GDN; la v3 corrige el fallo pero todavía no tiene mediciones publicadas en la tabla.
- Requiere GPU Blackwell (sm_120) y vLLM 0.28 o superior para el formato NVFP4; en otro hardware hay que recurrir a FP8 o GGUF.
- Aunque el autor fija una restricción de 15 caracteres, la tabla muestra copias máximas de hasta 31,2 caracteres en FP8, por lo que la restricción no es perfecta.
- Las muestras demasiado largas pueden aparecer con FP8 (3 de 6); hay que fijar la longitud en el prompt si se necesita un control estricto.
- La etiqueta de parámetros del repositorio no está verificada; no debe inferirse el tamaño de pesos ni la VRAM a partir de ella.
- La evaluación de calidad depende del scorer propietario JEVnovel (0,8B), lo que introduce un sesgo hacia el criterio de ese discriminador.
- Modo de razonamiento obligatorio: el tiempo de generación incluye razonamiento y texto final, lo que afecta a la latencia si no se regula la longitud.
- No hay documentación sobre sesgos de contenido, alucinaciones ni riesgos de producción más allá de los avisos editoriales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Variantes del modelo:
  - BF16: https://huggingface.co/beileng/rewrite3-27b-bf16 y https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
  - FP8: https://huggingface.co/beileng/rewrite3-27b-fp8 y https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
  - NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4 y https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
  - IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs y https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
  - Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km y https://modelscope.cn/model (enlace incompleto en la model card)
