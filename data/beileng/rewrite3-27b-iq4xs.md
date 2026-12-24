# beileng/rewrite3-27b-iq4xs

## Resumen

rewrite3-27b-iq4xs es la versión cuantizada en GGUF con formato IQ4_XS de rewrite3-27B, un modelo especializado en reescritura de novela web china desarrollado por el autor beileng sobre la base de Qwen/Qwen3.8-27B. Su propósito no es la generación genérica, sino transformar borradores degradados por rasgos de texto generado por IA (AIGC) en prosa fluida, con estilo propio del autor y sin copiar literalmente el original. El modelo integra una cadena de pensamiento especializada en reescritura, un criterio externo de puntuación (JEV, que estima la probabilidad de que una frase suene a "AI 八股") y una cabeza MTP (multi-token prediction) afinada para acelerar la decodificación especulativa.

Con 27.320.697.856 parámetros en los metadatos del Hub y un repositorio de 29,9 GB, esta variante pesa 14,4 GB en disco (según la model card) y está pensada para despliegue local con llama.cpp. Es relevante ahora porque el autor publica una comparativa cuantitativa entre formatos (FP8, IQ4_XS, NVFP4) con métricas de calidad de reescritura y de velocidad, algo poco habitual en cuantizaciones GGUF de modelos de 27B, y porque permite ejecutar 8k de contexto con MTP en GPUs de 16 GB de VRAM con la configuración adecuada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP (multi-token prediction) y cuantizacion GGUF IQ4_XS; arquitectura base no detallada en la model card |
| Parametros totales | 27.320.697.856 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma oficial; la model card recomienda 16384 con 24 GB y 8192 con 16 GB de VRAM |
| Tipos de cuantizacion | GGUF IQ4_XS (esta variante, receta v2); el proyecto publica tambien BF16, Q8_0, FP8 W8A8 y NVFP4 W4A4 |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con MTP embebido en `blk.64.nextn.*`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen/Qwen3.8-27B ni el presupuesto de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO. Lo que sí se documenta es el proceso de adaptacion: rewrite3 parte de Qwen3.8-27B y lo especializa en reescritura de novela web china mediante una cadena de pensamiento orientada a tareas de reescritura con generalizacion, un criterio externo de puntuacion (jevnovel3, un scorer de 0,8B que asigna a cada frase una probabilidad de estilo generico) y un afinado de la cabeza MTP para mejorar los tokens por segundo.

La cuantizacion IQ4_XS de este repositorio se actualizo el 21 de noviembre de 2026 a la llamada receta v2, que segun el autor reduce el peso unos 1,2 GB y mantiene o mejora ligeramente la puntuacion JEV en pruebas a ciegas. La decodificacion especulativa se activa en llama.cpp con `--spec-type draft-mtp --spec-draft-n-max 3`, y el estado GDN que usa la MTP se reparte entre los slots paralelos, de modo que el autor recomienda `--parallel 1` para evitar un consumo extra de unos 1,8 GB.

## Capacidades

- Generacion de texto en chino con especializacion en reescritura de novela web.
- Cadena de pensamiento especializada en tareas de reescritura, con el objetivo declarado de aumentar la generalizacion.
- Control agresivo de copia literal: la restriccion dura del proyecto es no copiar 15 caracteres consecutivos del original.
- Decodificacion especulativa nativa mediante la cabeza MTP incluida en el GGUF.
- Compatible con endpoints de la Hub y con el backend companion `bei-leng/rewrite`, que aporta localizacion de texto (`locate`) y puntuacion por frases JEVnovel.
- Integracion con SillyTavern (酒馆) y exposicion de un puerto de API de reescritura a traves del backend companion.
- Idiomas: solo chino (`zh`). No se documentan capacidades de vision, audio, tool calling ni de agente multietapa.

## Casos de uso

- Reescritura de capitulos de novela web: el modelo toma un borrador con rasgos AIGC y lo reescribe manteniendo la trama, con un indice de desvio del original medido por la metrica de "脱稿度" (proporcion de ventanas de 5 caracteres ausentes en el original), que en IQ4_XS alcanza 0,767 en la evaluacion del autor.
- Integracion en SillyTavern: el backend companion permite conectar el modelo desde la interfaz de rol para reescribir mensajes en caliente, sin construir tuberias propias.
- Servicio de reescritura via API: el backend expone un puerto HTTP donde el modelo atiende peticiones de reescritura de varios clausulas, apto para integrarse en un editor o plataforma de publicacion.
- Despliegue local en GPU de 16 GB: con 8192 de contexto, `--parallel 1` y MTP activado, el modelo consume unos 14,7 GiB y permite reescribir documentos largos en un portatil o estacion con RTX 4080/4090.
- Evaluacion y cribado editorial: combinado con el scorer jevnovel3 0,8B, sirve para detectar capitulos con exceso de formulas e iterar sobre ellos en pipelines de control de calidad.
- Comparacion de recetas de cuantizacion en investigacion: el autor publica metricas JEV, desvio y tiempo medio (41 s para IQ4_XS frente a 71 s para FP8 en la misma bateria de 6 prompts), lo que permite estudiar el compromiso entre calidad y velocidad.

## Benchmarks y rendimiento

Datos de la model card para una bateria de 6 prompts, KV cache en bf16 en todos los casos (receta v1 del modelo IQ4_XS):

| Formato | JEV medio (menor mejor) | Desvio del original | Copia maxima (caracteres) | Copia total | Longitud media | Muestras demasiado largas | Tiempo medio |
|---|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0.0966 | 0.844 | 31.2 | 54.2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0.0982 | 0.767 | 25.2 | 86.0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0.1016 | 0.804 | 25.5 | 70.2 | 944 | 0/6 | 43 s |

Criterios de lectura indicados por el autor: JEV por debajo de 0,08 se considera limpio, entre 0,08 y 0,12 es el rango normal de reescritura y por encima de 0,2 aparece el tono reconocible de IA. Orden de preferencia declarado: FP8 > IQ4_XS > NVFP4. BF16 es la referencia de calidad pero no se evaluo en esta bateria; Q3_K_M, Q4_K_M e IQ3_XS quedan pendientes de prueba. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: unos 14,7 GiB para 8192 de contexto en IQ4_XS con `--parallel 1` y MTP activo; el autor recomienda 24 GB o mas para usar 16384 de contexto.
- GPUs recomendadas: las pruebas se hicieron con `nvidia-smi` y llama.cpp; no se enumeran modelos concretos. Por tamano, encaja en RTX 4080/4090 o A6000 para 8k-16k, y en RTX 3090 para 16k con margen. Para NVFP4 el autor menciona que necesita arquitectura Blackwell.
- GPU de consumo: sí, cabe en tarjetas de 16 GB con 8k de contexto y `--parallel 1`; por debajo de 16 GB no esta garantizado.
- Opciones de despliegue: llama.cpp (nightly b12374 o superior), `llama-server` para servicio HTTP y el backend companion `bei-leng/rewrite`; para vLLM se indica cambiar a los repos BF16/FP8/NVFP4.
- Rendimiento: 41 s de tiempo medio por consulta en la bateria de 6 prompts, practicamente la mitad que FP8 (71 s), con el texto de pensamiento y la respuesta incluidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-iq4xs (esta ficha) | 27,3 B | recomendado 8k-16k | GGUF IQ4_XS | apache-2.0 | Hugging Face |
| rewrite3-27b-fp8 | 27,3 B (base) | no disponible | FP8 W8A8 | apache-2.0 | Hugging Face y ModelScope |
| rewrite3-27b-nvfp4 | 27,3 B (base) | no disponible | NVFP4 W4A4 | apache-2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3.8-27B (modelo base) | 27 B | no disponible | checkpoints originales | no disponible en la info | Hugging Face |

No se han documentado modelos alternativos de reescritura de novela web china para comparar de forma justa; la comparativa disponible se limita a los distintos formatos del mismo proyecto.

## Limitaciones y advertencias

- Idioma: solo soporta chino; no se garantiza calidad en castellano u otros idiomas.
- Sesgos: no se detalla la composicion de los datos de entrenamiento de reescritura ni posibles sesgos en genero, estilo o tematicas.
- Alucinacion: es un modelo generativo que puede introducir contenido adicional ("加料") y alargar el texto; el autor recomienda fijar la longitud en el prompt si se desea evitar.
- Copia literal: la restriccion de no copiar 15 caracteres consecutivos es una pauta del proyecto, no un mecanismo garantizado por el modelo; en la evaluacion IQ4_XS alcanza 25,2 caracteres de copia maxima.
- Licencia: apache-2.0 en los metadatos; conviene verificar las condiciones del modelo base Qwen3.8-27B antes de uso comercial.
- Requisitos de llama.cpp: la MTP embebida exige nightly b12374 o superior; versiones antiguas no la cargaran correctamente.
- Contexto: el contexto maximo no esta publicado; 8192/16384 son valores recomendados por VRAM, no necesariamente el maximo del modelo.
- No es un modelo generalista: no se documentan tool calling, agentes ni capacidades multimodales; usarlo como asistente general puede dar resultados peores que modelos genericos del mismo tamano.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Backend companion en GitHub: https://github.com/bei-leng/rewrite
- Variante BF16: https://huggingface.co/beileng/rewrite3-27b-bf16 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16)
- Variante Q8_0: https://huggingface.co/beileng/rewrite3-27b-q8_0 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q8_0)
- Variante FP8: https://huggingface.co/beileng/rewrite3-27b-fp8 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8)
- Variante NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
