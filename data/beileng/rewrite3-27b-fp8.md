# beileng/rewrite3-27b-fp8

## Resumen

rewrite3-27B-FP8 es un modelo de generacion de texto especializado en la reescritura de novelas web chinas, desarrollado por el usuario beileng sobre el modelo base Qwen/Qwen3.8-27B. Su proposito concreto es reescribir textos degradados por generacion automatica (lo que el autor denomina "AIGC") y convertirlos en prosa fluida, con estilo personal del autor y sin copiar literalmente el original. El modelo incorpora un mecanismo de puntuacion externo denominado JEV que guia y evalua la calidad del resultado final.

Esta es la variante FP8 (W8A8) del modelo, cuantizada con `compressed-tensors`, con un peso total de 35,9 GB en el repositorio y etiquetada como el formato de despliegue principal para GPUs de clase 48 GB. Incluye ademas un modulo MTP (multi-token prediction) afinado para decodificacion especulativa, lo que acelera la generacion en vLLM. El modelo esta entrenado y documentado exclusivamente para chino (`zh`), con licencia Apache 2.0.

Su relevancia actual es acotada pero clara: cubre una tarea nicho (reescritura de novelas web en chino) con un pipeline externo listo para usar, disponible en un repositorio acompanado de un backend GitHub que incluye localizacion del cuerpo del texto, puntuacion por frases y exposicion de API. El repositorio tiene 64 descargas y 1 like, por lo que no dispone de traccion amplia ni de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (`qwen3_5_text`), segun tags de libreria |
| Parametros totales | No disponible el recuento verificado; el nombre de modelo indica 27B (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 16384 tokens en el ejemplo de despliegue con vLLM (no se documenta el maximo nativo) |
| Tipos de cuantizacion | FP8 (W8A8) con `compressed-tensors` en este repo; el autor distribuye tambien BF16, NVFP4 y GGUF CNS/IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `compressed-tensors` para FP8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de Qwen3.5 adaptado por el autor mediante un ajuste fino orientado a la reescritura de novelas web chinas. La model card destaca tres intervenciones tecnicas: (1) un "cadena de pensamiento de reescritura" especializada para mejorar la generalizacion, (2) un discriminador externo (`JEVnovel`) que aporta senales de evaluacion a nivel de frase, y (3) un ajuste fino del modulo MTP para incrementar el throughput mediante decodificacion especulativa.

En cuanto a datos de entrenamiento, no se detallan numeros de tokens, composicion del dataset, ni si hubo RLHF o DPO. La model card solo indica que el puntuador `jevnovel3 0.8B` fue entrenado con pares de muestras "con mucho sabor a IA" frente a "de mano humana", y que el objetivo duro del proyecto es prohibir la copia literal de mas de 15 caracteres consecutivos. No hay informacion sobre innovaciones en atencion, longitud efectiva de entrenamiento o regimen de aprendizaje.

## Capacidades

- Generacion y reescritura de prosa en chino a nivel de parrafo y capitulo, orientada a texto de novelas web.
- Control de "sabor a IA" mediante senales de puntuacion a nivel de frase (puntuador JEV externo).
- Restriccion de copia literal: el propio pipeline permite fijar en el prompt un limite de coincidencia exacta con el original.
- Modo de razonamiento con "etiquetas think" descrito por el autor ("especializacion de pensamiento de reescritura"), que se activa y se mide en los benchmarks del propio repo.
- Generacion acelerada mediante decodificacion especulativa con MTP (`qwen3_5_mtp` en vLLM, `--spec-type draft-mtp` en llama.cpp).
- Integracion via API REST a traves del backend open source `bei-leng/rewrite`.
- Soporte de tool calling no documentado de forma explicita; no se describe uso de function calling.
- Capacidad multilingue limitada: la model card solo declara chino.

## Casos de uso

- Reescritura de borradores de novelas web: el modelo se aplica a textos generados por otros modelos para reducir muletillas y cliches, controlar la copia literal y mejorar la fluidez, tarea para la que fue especificamente afinado.
- Limpieza de corpus editoriales largos: integrado en el backend `rewrite`, recorre capitulos, localiza el cuerpo del texto (`locate`) y puntua frases (`JEVnovel`) para reescribir sistematicamente.
- Publicacion de contenido en plataformas de lectura online: para autores que necesitan reescribir rapido capitulos largos, con control de longitud del resultado y de coincidencia exacta con la fuente.
- Integracion en herramientas de escritura asistida (por ejemplo, SillyTavern): el backend ofrece conexion directa con estos clientes para reescritura interactiva en la interfaz de chat.
- API de reescritura como servicio interno: el backend expone un puerto de API que permite a pipelines editoriales enviar texto y recibir la version reescrita, con control de calidad por el `puntuador JEV`.
- Evaluacion de estilos en investigacion: usar el puntuador `jevnovel3` y el propio modelo para comparar distintas estrategias de reescritura o cuantizaciones (el repo publica una tabla comparativa de JEV entre FP8, IQ4_XS y NVFP4).
- Despliegue local en hogar/estudio con cuantizaciones GGUF: para autores individuales con GTX/RTX consumer que quieren reescribir sin enviar el texto a un tercero.

## Benchmarks y rendimiento

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica una evaluacion propia sobre 6 prompts, con puntuacion JEV (probabilidad de "mal texto", a mas bajo mejor), "grado de desvio" del original, coincidencia literal y tiempo medio con KV cache en bf16:

| Formato | JEV medio ↓ | Desvio ↑ | Copia max (caracteres) ↓ | Copia total ↓ | Longitud media | Muestras demasiado largas | Tiempo medio |
|:--|--:|--:|--:|--:|--:|--:|--:|
| FP8 (W8A8) | 0.0966 | 0.844 | 31.2 | 54.2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0.0982 | 0.767 | 25.2 | 86.0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0.1016 | 0.804 | 25.5 | 70.2 | 944 | 0/6 | 43 s |

Conclusión del autor: FP8 rinde mejor que IQ4_XS y NVFP4 en calidad de reescritura. No se han publicado evaluaciones externas ni comparativas frente a modelos de terceros.

## Requisitos de hardware

- FP8 (W8A8): repositorio de 35,9 GB (33,4 GiB); el autor lo situa como opcion "48G 级" (clase 48 GB de VRAM).
- GGUF (cuantizaciones reductivas del mismo modelo): IQ4_XS de 15,5 GB, Q4_K_M de 17,0 GB, Q3_K_M de 13,7 GB y IQ3_XS (tamano no indicado).
- NVFP4: 19,7 GB.
- BF16: 54,7 GB (modelo base sin cuantizar).
- GPU recomendadas: el modelo FP8 encaja en GPUs de 48 GB (por ejemplo, A6000 Ada, L40S o dos RTX 3090/4090 en paralelo); las cuantizaciones GGUF permiten desplegar en RTX 4090, 4080 o 3090 con 16–24 GB de VRAM, segun el propio autor.
- Opciones de despliegue: vLLM (recomendado, con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":3}'` y `--kv-cache-dtype fp8`), llama.cpp para GGUF (`--spec-type draft-mtp`), y backend `bei-leng/rewrite` como capa de servicio.
- Rendimiento medido por el autor: 71 s de media en FP8 frente a 41 s con IQ4_XS y 43 s con NVFP4, para 6 prompts de cerca de 1000 caracteres de salida, incluyendo pensamiento y cuerpo; el contexto de latencia no esta documentado.
- No se dispone de medidas de throughput (TPS) publicadas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas de este modelo con alternativas externas. Se comparan a continuacion las cuantizaciones de la misma familia, segun los datos del autor:

| Modelo | Cuantizacion | Tamano | JEV medio ↓ | Tiempo medio | Licencia |
|:--|:--|--:|--:|--:|:--|
| rewrite3-27B-FP8 | FP8 (W8A8) | 35,9 GB | 0.0966 | 71 s | Apache 2.0 |
| rewrite3-27B-IQ4_XS | GGUF IQ4_XS | 15,5 GB | 0.0982 | 41 s | Apache 2.0 |
| rewrite3-27B-NVFP4 | NVFP4 (W4A4) | 19,7 GB | 0.1016 | 43 s | Apache 2.0 |
| rewrite3-27B-BF16 | BF16 | 54,7 GB | No evaluado en la tabla | No evaluado | Apache 2.0 |

No hay datos publicados para comparar con modelos de reescritura de terceros (por ejemplo, de otros proyectos de escritura creativa chinos o generalistas).

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado solo para chino (`zh`); no hay soporte declarado de otros idiomas.
- El propio autor admite que el modelo "a veces agrega material para cambiar la longitud": en 3 de las 6 muestras FP8 la salida fue mas larga que el original, y los resultados se miden por debajo de los 0.08 JEV como zona limpia, 0.08–0.12 como rango normal y 0.2 en adelante como "sabor AI" evidente.
- La puntuacion JEV es un criterio interno del autor (un discriminador de 0,8B entrenado sobre pares propios); no es una metrica estandar validada de forma independiente, y los resultados de 6 prompts no son estadisticamente robustos.
- El modo FP8 rinde peor en tiempo medio (71 s) que IQ4_XS (41 s) y NVFP4 (43 s) en las mediciones del autor, por lo que no es la mejor opcion para despliegues con presupuesto de latencia estricto.
- La model card recomienda no usar la cuantizacion NVFP4 ("esta cuantizacion no funciona, usa IQ4_XS"), advertencia importante a la hora de elegir variante.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre derechos de autor del contenido reescrito recae en el usuario.
- No hay datos de sesgo, de tasas de alucinacion ni de evaluaciones en dominios ajenos a la novela web china; usar el modelo fuera de ese ambito es no documentado.
- La arquitectura base (Qwen/Qwen3.8-27B) y su comportamiento fuera del fine-tuning no estan descritos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite3-27b-fp8
- Backend de reescritura (GitHub): https://github.com/bei-leng/rewrite
- Variante BF16: https://huggingface.co/beileng/rewrite3-27b-bf16
- Variante NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Variante IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Variante Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km
- Variante Q3_K_M: https://huggingface.co/beileng/rewrite3-27b-q3km
- ModelScope BF16: https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- ModelScope FP8: https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
- ModelScope NVFP4: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- ModelScope IQ4_XS: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
- ModelScope Q4_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
- ModelScope Q3_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-27B (referenciado como `base_model`, disponibilidad no verificada en la busqueda)
