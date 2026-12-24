# aikexue170/rewrite3-27b-iq3xs

## Resumen

rewrite3-27b-iq3xs es una cuantizacion GGUF de 3 bits (formato IQ3_XS) de rewrite3, un modelo de 27.320.697.856 parametros derivado de Qwen/Qwen3.8-27B y especializado en la reescritura de novelas web en chino. Lo publica el usuario aikexue170 en Hugging Face y resuelve un problema muy concreto: convertir borradores degradados, con estilo marcadamente generado por IA, en texto fluido, con voz de autor y sin copiar literalmente el original. Su relevancia radica en que incorpora un sistema de puntuacion externo (JEVnovel) para medir el "sabor a IA" a nivel de frase, ademas de una cabeza MTP (multi-token prediction) integrada para acelerar la decodificacion especulativa.

El modelo esta pensado para ejecutarse en equipos con 16-24 GB de VRAM: el repositorio ocupa 24,6 GB e incluye pesos IQ3_XS junto con la cabeza MTP embebida (`blk.32.nextn.*`). Se distribuye bajo licencia Apache 2.0 y solo declara soporte para chino (zh). Tiene una traccion moderada en el Hub (2.830 descargas) y una model card muy detallada sobre el proceso de cuantizacion, las metricas de calidad por formato y el ecosistema de despliegue asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B) con cabeza MTP integrada |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo del autor usa `-c 16384`) |
| Tipos de cuantizacion | IQ3_XS (GGUF, calibracion imatrix, "variante v2"); en el proyecto existen ademas BF16, Q8_0, Q4_K_M, Q3_K_M, IQ4_XS, FP8 (W8A8) y NVFP4 (W4A4) |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `compressed-tensors` como tag de libreria) |

## Arquitectura y entrenamiento

El modelo se construye como ajuste fino del checkpoint Qwen/Qwen3.8-27B (27.320.697.856 parametros en pesos completos), por lo que hereda la arquitectura transformer densa del modelo base. Sobre esa base, el autor ha aplicado un proceso de alineacion especifico para tareas de reescritura: segun la model card, destaca un "razonamiento de reescritura especializado" (cadena de pensamiento adaptada al dominio), un "discriminador externo" que puntua las salidas para reforzar la calidad del texto y el ajuste fino de la cabeza MTP para incrementar los tokens por segundo en decodificacion especulativa.

La cuantizacion IQ3_XS se realizo con calibracion imatrix y, desde el 21 de noviembre de 2026, emplea un "reparto v2" que asigna mas bits a los tensores sensibles, reduciendo ligeramente el tamano del fichero a cambio de una mayor estabilidad teoricamente equivalente. El autor no publica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, por lo que estos datos deben considerarse no disponibles. La cabeza MTP embebida (`blk.32.nextn.*`) permite usar decodificacion especulativa tipo `draft-mtp` en llama.cpp.

## Capacidades

- Reescritura de texto en chino: transforma borradores con estilo de IA en prosa con voz de autor, respetando una restriccion dura de no copiar bloques de mas de 15 caracteres consecutivos del original.
- Razonamiento de reescritura especializado: el modelo genera una cadena de pensamiento orientada a la reescritura antes de producir el texto final.
- Generacion de texto de uso general en chino (pipeline `text-generation`, tag `conversational`).
- Decodificacion especulativa con la cabeza MTP integrada, disponible en llama.cpp con `--spec-type draft-mtp`.
- Soporte de llamada a herramientas (tool calling): no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas a chino; no se declaran otros idiomas.
- Capacidades especiales: puntuacion externa JEVnovel (modelo auxiliar de 0,8 B que puntua probabilidad de "sabor a IA" a nivel de frase), integracion con el backend `bei-leng/rewrite` que aporta localizacion de parrafos (`locate`) y puntuacion por frases, y compatibilidad con SillyTavern.

## Casos de uso

- Produccion de novelas web en chino: el modelo convierte capitulos generados con modelos generales en texto con estilo humano, con un sistema de puntuacion JEV que permite filtrar automaticamente los capitulos por debajo de 0,12 (zona considerada limpia) antes de publicarlos.
- Plataformas editoriales con control de calidad: se puede integrar el backend `bei-leng/rewrite` como API y exponer un endpoint que reciba un borrador y devuelva una version reescrita con metricas de "sabor a IA" por frase, permitiendo revisiones objetivas y trazables.
- Edicion asistida en梁 (autor-editor) para autoria: la cadena de pensamiento de reescritura permite al autor ver no solo la version final, sino la justificacion estilistica de cada cambio, lo que ayuda a mantener coherencia de voz en sagas largas.
- Puntuacion automatizada de manuscritos: usar el modelo companion jevnovel3 (0,8 B) para auditar textos ajenos (incluidos textos del propio modelo original) y detectar secciones con estilo de IA, sin necesidad de que el modelo grande reescriba en ese paso.
- Despliegue en local para escritores con GPU de consumo: con 12,2 GB de pesos (11,4 GiB) IQ3_XS y 16-24 GB de VRAM, el autor puede hacer reescrituras por lotes en local sin enviar manuscritos a servicios en la nube, algo relevante por confidencialidad editorial.
- Integracion en herramientas narrativas: el backend expuesto por API permite conectar el modelo a SillyTavern o a pipelines propios de escritura asistida, reescribiendo continuamente las respuestas generadas por otros modelos para eliminar cliches.
- Investigacion sobre deteccion de texto generado: el modelo y su discriminador JEV sirven como banco de pruebas para estudiar separabilidad entre escritura humana y generada en chino; los resultados por cuantizacion publicados en la model card (FP8, IQ4_XS, NVFP4) son datos de referencia para comparar tecnicas de cuantizacion.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si publica una evaluacion interna de reescritura con seis prompts, ejecutada en las mismas condiciones (KV cache en bf16, misma maquina) para comparar formatos de cuantizacion. Los resultados son los siguientes:

| Formato | JEV medio (mas bajo es mejor) | "Libertad" de reescritura (mayor mejor) | Copia literal mas larga (caracteres, menor mejor) | Copia total (menor mejor) | Longitud del texto | Muestras demasiado largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

Notas de interpretacion del autor: el JEV es una probabilidad de "sabor a IA" por frase, donde menos de 0,08 es limpio, 0,08-0,12 es el rango normal de reescritura y mas de 0,2 es claramente estereotipico. La "libertad" es la proporcion de ventanas de 5 caracteres que no aparecen en el original. La restriccion dura del proyecto es no copiar mas de 15 caracteres consecutivos. El autor concluye FP8 > IQ4_XS > NVFP4, y aclara que BF16 es la referencia de calidad pero no se evaluo en este banco; IQ3_XS no aparece en la tabla y queda pendiente de medicion.

## Requisitos de hardware

- VRAM estimada: los pesos IQ3_XS ocupan 12,2 GB (11,4 GiB); con KV cache en bf16 y contexto de 16.384 tokens, se recomienda al menos 16 GB de VRAM para uso comodo; el repositorio completo ocupa 24,6 GB en disco.
- GPU recomendadas: el autor indica que IQ4_XS (14,4 GB) cabe en tarjetas de 16 GB con contexto de 8k, lo que sugiere que IQ3_XS tambien cabe; para FP8 (35,9 GB) se necesitan 48 GB (A100 48 GB, L40S, H100). NVFP4 esta pensado para Blackwell (B200/RTX 50) con vLLM.
- GPU de consumo: si, en RTX 4090 (24 GB) e incluso en tarjetas de 16 GB (RTX 4080/4060 Ti 16 GB) con contexto moderado, segun la propia recomendacion del autor para IQ4_XS.
- Opciones de despliegue: llama.cpp (nightly b12374 o posterior) con `llama-server`, `-c 16384 --n-gpu-layers 99 --spec-type draft-mtp --spec-draft-n-max 3`; vLLM para las variantes BF16, FP8 y NVFP4; backend `bei-leng/rewrite` para el flujo completo de reescritura.
- Latencia y throughput: en el banco de seis prompts, IQ4_XS tardo 41 s de media (unos 1.000 caracteres de salida, incluyendo pensamiento y texto final) frente a 71 s de FP8; el autor atribuye la aceleracion a la combinacion de cuantizacion y MTP. No se publican cifras absolutas de tokens/s ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion comparada | Licencia | Observaciones |
|---|---|---|---|---|---|
| rewrite3-27b-iq3xs (este) | 27,32 B | no disponible (ejemplo: 16k) | IQ3_XS, 12,2 GB | Apache 2.0 | Especializado en reescritura de novela web en chino, con cabeza MTP |
| rewrite3-27b-iq4xs (beileng) | 27,32 B | no disponible | IQ4_XS, 14,4 GB | Apache 2.0 | Misma base, mas calidad y mas peso; recomendado por el autor para 16 GB |
| rewrite3-27b-fp8 (beileng) | 27,32 B | no disponible | FP8 W8A8, 35,9 GB | Apache 2.0 | Referencia de calidad del proyecto, requiere 48 GB |
| Qwen/Qwen3.8-27B (modelo base) | 27,32 B | no disponible | sin cuantizacion publicada aqui | Apache 2.0 (segun la ficha) | Modelo generalista; rewrite3 se construye sobre el |

Para alternativas generalistas fuera del proyecto no hay datos comparables en la informacion proporcionada (no se publican benchmarks academicos ni comparaciones con Llama, DeepSeek u otros modelos de 27 B), por lo que no es posible establecer una comparativa de rendimiento homogenea.

## Limitaciones y advertencias

- Sesgos e idioma: la model card solo declara chino (zh). El modelo no esta pensado para castellano, ingles ni otros idiomas; utilizarlo fuera del chino no esta soportado ni documentado.
- Dominio: es un modelo especializado en reescritura de novela web china; puede degradarse en generacion generalista, codigo o matematicas.
- Al riesgo de alucinacion: no se documenta, pero al reescribir sin copiar mas de 15 caracteres, el modelo puede anadir contenido no presente en el original ("加料换长度"); el autor reconoce que a veces alarga el texto sin motivo.
- Restriccion de longitudes: alguno de los formatos (FP8) produjo 3 de 6 muestras mas largas que el original; se recomienda fijar la longitud en el prompt si es critica.
- Licencia: Apache 2.0 permite uso comercial, pero como derivado de Qwen/Qwen3.8-27B conviene revisar tambien las condiciones del modelo base publicadas por Qwen, no incluidas en esta informacion.
- Cuantizacion IQ3_XS sin evaluar: el propio autor indica que el nivel IQ3_XS no estaba evaluado en el banco de calidad; la tabla publicada solo cubre FP8, IQ4_XS y NVFP4.
- Herramientas y agentes: no se documenta soporte de function calling ni planificacion multi-paso; no asumir su disponibilidad.
- Versionado de prompts: la model card advierte que rewrite3 y generaciones posteriores comparten backend pero tienen prompts de sistema distintos; usar el prompt correspondiente a esta version si se integra el backend.
- Repositorio de terceros: esta variante IQ3_XS la publica aikexue170, no el autor original beileng; para produccion conviene verificar cual es la cuantizacion oficial del proyecto.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variantes oficiales mencionadas en la model card:
  - BF16: https://huggingface.co/beileng/rewrite3-27b-bf16
  - Q8_0: https://huggingface.co/beileng/rewrite3-27b-q8_0
  - FP8: https://huggingface.co/beileng/rewrite3-27b-fp8
  - NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4
  - IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs
  - Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km
  - Q3_K_M: la model card menciona esta variante (13,7 GB) pero el enlace quedo truncado en la informacion disponible
- ModelScope (espejos): https://modelscope.cn/models/alkaid55555/rewrite3-27b-*
- llama.cpp (nightly b12374 o superior, necesario para MTP): https://github.com/ggml-org/llama.cpp
