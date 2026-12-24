# beileng/rewrite3-27b-q3km

## Resumen

rewrite3-27b-q3km es una cuantizacion en formato GGUF Q3_K_M del modelo rewrite3-27B, desarrollado por el usuario beileng y construido sobre la base de Qwen/Qwen3.8-27B. Se trata de un modelo afinado especificamente para la reescritura de novelas web en chino: su objetivo es reescribir borradores con estilo marcadamente AIGC (generado por IA) para convertirlos en texto fluido, con estilo personal del autor y sin copiar literalmente el original. La version cuantizada ocupa 13,7 GB de peso y esta pensada para caber con margen en GPU de 16 GB de VRAM.

El modelo destaca por dos innovaciones: un proceso de reescritura con cadena de pensamiento especializada (que segun el autor mejora la generalizacion) y un discriminador externo, JEVnovel, que puntua a nivel de frase la probabilidad de que un texto tenga "sabor a IA". Ademas, el autor ha afinado el cabezal MTP (multi-token prediction) integrado, lo que habilita decodificacion especulativa para aumentar los tokens por segundo en inferencia local.

La relevancia de esta publicacion es principalmente practica para un nicho concreto: el ecosistema chino de novelas web y el procesado automatizado de texto en chino. La cuantizacion Q3_K_M se ofrece como la variante de menor huella de la familia (13,7 GB) frente a BF16 (54,7 GB), FP8 (35,9 GB) o IQ4_XS (14,4 GB). El modelo cuenta con 27.320.697.856 parametros y un contexto declarado en los ejemplos de despliegue de 16.384 tokens. licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) con cabezal MTP (multi-token prediction) y formato GGUF |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens en los ejemplos de despliegue (no se especifica la maxima nativa del modelo base) |
| Tipos de cuantizacion | Q3_K_M (este repo); la familia incluye BF16, Q8_0, FP8 W8A8, NVFP4 W4A4, IQ4_XS y Q4_K_M |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo principal); tambien safetensors en variantes BF16, FP8 y NVFP4 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del modelo base Qwen/Qwen3.8-27B, con 27.320.697.856 parametros y arquitectura transformer. La informacion disponible no detalla la composicion del conjunto de datos de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona que el modelo incorpora un "modo de pensamiento" de reescritura especializado (cadena de pensamiento orientada al proceso de reescritura) que, segun indica, mejora la generalizacion, y un discriminador externo JEVnovel que se aplica antes del proceso para guiar la reescritura a nivel de frase.

Una innovacion tecnica destacable es la inclusion de un cabezal MTP (multi-token prediction) afinado e integrado en el propio archivo GGUF bajo el prefijo `blk.32.nextn.*`. Este cabezal permite decodificacion especulativa (speculative decoding) de tipo draft-MTP en llama.cpp, lo que incrementa los tokens por segundo. El tag `jev` y el nombre "rewrite3" indican que la reescritura se guia mediante puntuaciones del discriminador JEVnovel, un modelo de 0,8B entrenado para distinguir "estilo IA" de "estilo humano".

El repo tambien incluye el tag `compressed-tensors`, aunque el formato principal es GGUF; `compressed-tensors` hace referencia a las variantes FP8 y NVFP4 de la misma familia.

## Capacidades

- Generacion de texto en chino orientada a la reescritura de novelas web.
- Reescritura con "cadena de pensamiento" especializada para mejorar la generalizacion.
- Integracion con un discriminador externo (JEVnovel) para evaluar y guiar la calidad del texto reescrito.
- Decodificacion especulativa mediante cabezal MTP integrado (draft-MTP).
- Respuesta a prompts conversacionales en chino (tag `conversational`).
- Uso como modelo de text-generation en pipelines de transformers, llama.cpp y servidores compatibles.
- No se declaran capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Reescritura de novelas web generadas con IA para publicacion: el pipeline `locate` (posicionamiento del cuerpo de texto) y JEVnovel (puntuacion a nivel de frase) del backend asociado identifican los pasajes con "sabor IA" y el modelo los reescribe con estilo humano, manteniendo el contenido.
- Control de calidad editorial en plataformas de contenido en chino: el modelo evalua y corrige borradores de autores con asistencia de IA antes de la revision humana, reduciendo el trabajo de edicion manual.
- Integracion en SillyTavern: el modelo puede conectarse como backend de reescritura para usuarios de rol conversacional y narrativa en chino, segun el backend oficial.
- Servicio de API de reescritura: el repositorio companion expone un endpoint HTTP, de modo que aplicaciones externas pueden solicitar reescritura de texto sin manejar directamente la inferencia.
- Despliegue local en GPU de consumo para escritores: la cuantizacion Q3_K_M (13,7 GB) permite ejecutar el modelo en tarjetas de 16 GB de VRAM, habilitando uso offline sin coste por token.
- Evaluacion de estilo en corpus: el modelo puede usarse como generador de variantes de un mismo texto para comparar estilos y ayudar en tareas de anotacion humana en investigacion lingüistica.
- Ahorro de latencia en servidores: la decodificacion especulativa MTP integrada permite atender mas peticiones por segundo con el mismo hardware que con el modelo base sin el cabezal afinado.

## Benchmarks y rendimiento

Los datos de la model card comparan variantes de cuantizacion del propio modelo sobre un conjunto fijo de seis prompts, midiendo la puntuacion JEV (probabilidad de que el texto parezca generado por IA, donde mas bajo es mejor), la "tasa de desvio" (proporcion de ventanas de 5 caracteres que no aparecen en el original), la longitud de copia literal maxima y total, y el tiempo medio por lote.

| Formato | JEV medio (↓ mejor) | Desvio (↑ mejor) | Copia max (car.) | Copia total (↓ mejor) | Longitud media | Muestras sobredimensionadas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0.0966 | 0.844 | 31.2 | 54.2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0.0982 | 0.767 | 25.2 | 86.0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0.1016 | 0.804 | 25.5 | 70.2 | 944 | 0/6 | 43 s |
| Q3_K_M (este repo) | no disponible (no se ha probado aun) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun el autor, el orden de calidad relativa es FP8 > IQ4_XS > NVFP4. BF16 se considera el punto de referencia de calidad, pero no se ejecuto en esa bateria. Las variantes de 3 y 4 bits, incluida la presente Q3_K_M, no disponen de resultados todavia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,7 GB de pesos en formato Q3_K_M; hay que sumar KV cache y overhead de llama.cpp. Con KV cache en bf16 a 16.384 tokens, el requisito realista se situa en el entorno de 14-16 GB de VRAM.
- GPU recomendadas: tarjetas con 16 GB de VRAM (por ejemplo, RTX 4080, RTX 4090 o GPU de datacenter con >= 16 GB). El autor indica que esta cuantizacion es la indicada para "margen en tarjetas de 16 GB".
- Cabida en GPU de consumo: si, en tarjetas de 16 GB o superiores; Q4_K_M (17,0 GB) no cabe en 16 GB segun el autor.
- Opciones de despliegue: llama.cpp (llama-server), con soporte directo del cabezal MTP via `--spec-type draft-mtp --spec-draft-n-max 3`; vLLM para las variantes BF16, FP8 y NVFP4; Ollama y TGI no se mencionan explicitamente.
- Comando de ejemplo en la model card: `llama-server -m rewrite3-27b-Q3_K_M.gguf -c 16384 --n-gpu-layers 99 --spec-type draft-mtp --spec-draft-n-max 3`.
- Latencia y throughput estimados: no disponible para esta cuantizacion; en las otras variantes el tiempo medio por lote de seis prompts fue de 41 s (IQ4_XS), 43 s (NVFP4) y 71 s (FP8).
- Aviso: `options de despliegue` adicionales en vLLM y similares no estan confirmadas para GGUF en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| rewrite3-27b-q3km | 27.320.697.856 | 16.384 (ejemplo de despliegue) | Reescritura de novelas web en chino | Apache 2.0 | Hugging Face, repo GGUF |
| rewrite3-27b-iq4xs | 27.320.697.856 (misma base) | 16.384 (ejemplo de despliegue) | Reescritura de novelas web en chino | Apache 2.0 | Hugging Face, repo GGUF |
| rewrite3-27b-bf16 | 27.320.697.856 (misma base) | 16.384 (ejemplo de despliegue) | Reescritura de novelas web en chino | Apache 2.0 | Hugging Face, formato safetensors |
| Qwen/Qwen3.8-27B (base) | 27.320.697.856 | no disponible | Modelo generalista en chino | no disponible en la informacion | Hugging Face |

Las alternativas directas disponibles son las propias variantes de la familia rewrite3-27b. No se ha identificado en la informacion proporcionada un modelo comparable de otro autor enfocado especificamente a reescritura de novelas web en chino.

## Limitaciones y advertencias

- Sesgos: el modelo esta entrenado con datos y prompts en chino y orientado a novelas web; probablemente no es adecuado para otros dominios en la misma calidad.
- Riesgo de alucinacion: al tratarse de un modelo de reescritura, puede introducir contenido nuevo no presente en el original; la metrica "desvio" del autor indica que la reescritura suele añadir material.
- Constraint de copia: el proyecto fija un constraint duro de no copiar literalmente mas de 15 caracteres consecutivos; ello no garantiza que se cumpla siempre, por lo que recomienda verificar.
- Sobrerepresentacion de contenido: 3 de 6 muestras en FP8 superaron la longitud del original; puede requerir prompts que fijen la longitud objetivo.
- Contexto: los ejemplos de despliegue usan 16.384 tokens; la maxima nativa del modelo base no se declara en la informacion disponible.
- Idiomas: solo chino; no se indica soporte multilingue.
- Licencia: Apache 2.0, lo que permite uso comercial siempre que se conserven los avisos de atribucion. No obstante, el modelo base Qwen3.8-27B tiene su propia licencia que conviene revisar.
- Resultados de la presente cuantizacion Q3_K_M: no hay benchmarks publicados para esta variante; el autor advierte de que las variantes de 3 y 4 bits estan pendientes de medir.
- Aviso sobre prompts: el autor especifica que cada version del modelo requiere su propio system prompt, y que el backend companion no sustituye esa necesidad.
- Compatibilidad: el GGUF con cabezal MTP requiere llama.cpp nightly b12374 o superior; versiones anteriores pueden no reconocer el cabezal.
- No se declaran capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/beileng/rewrite3-27b-q3km
- Backend companion (GitHub): https://github.com/bei-leng/rewrite
- Variantes en Hugging Face:
  - BF16: https://huggingface.co/beileng/rewrite3-27b-bf16
  - Q8_0: https://huggingface.co/beileng/rewrite3-27b-q8_0
  - FP8: https://huggingface.co/beileng/rewrite3-27b-fp8
  - NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4
  - IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs
  - Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km
  - Q3_K_M: https://huggingface.co/beileng/rewrite3-27b-q3km
- ModelScope (espejo de las variantes): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
