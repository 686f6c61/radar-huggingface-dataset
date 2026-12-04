# hletrd/Qwen3-8B-Uncensored-MLX-4bit

## Resumen

Qwen3-8B-Uncensored-MLX-4bit es una build cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-8B, publicada por el usuario hletrd (con marca Xylolabs en la model card). Se trata de un fine-tune de tipo "abliterated": se ha eliminado la direccion de rechazo por capa en las capas 7 a 30 (escala 0,9, 48 tensores) sobre los pesos originales, de modo que el modelo deja de producir negativas a peticiones que el Qwen3-8B original rechazaria. El resultado se ha convertido a MLX 4-bit para su ejecucion en hardware Apple Silicon.

El modelo conserva la arquitectura y el conocimiento del Qwen3-8B base (8.190.735.360 parametros, transformer denso con modo thinking), pero con la alineacion de seguridad parcialmente revertida. Segun la model card, la tasa de rechazo en HarmBench-200 cae del 76,5% del original al 0,5%, mientras que en Alpaca-100 se mantiene en el 0,0%. La fidelidad respecto a los pesos BF16 originales es razonable pero no perfecta: la divergencia KL en WikiText-2 es de 0,0958 con un 86,45% de coincidencia top-1.

Es relevante para quienes necesitan ejecutar Qwen3-8B en Macs con memoria unificada limitada (el repo ocupa 4,7 GB) y quieren un modelo sin filtros de rechazo para investigacion sobre alineacion, red teaming o generacion creativa sin restricciones. La licencia Apache 2.0 se mantiene, aunque la modificacion de pesos anade consideraciones eticas y legales que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con modo thinking; pesos modificados por abliteration y cuantizados a 4 bits en MLX |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-8B base) |
| Tipos de cuantizacion | 4-bit (MLX); la model card menciona tambien una build de 8-bit de referencia (8,70 GB) |
| Idiomas soportados | en (segun metadatos); el base Qwen3-8B es multilingue, pero la ficha solo declara ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B: un transformer denso de 8.190 millones de parametros con atencion causal estandar y soporte de modo thinking (etiquetas think) en la generacion. Sobre esos pesos se aplico una tecnica de abliteration: se calculo una direccion de rechazo por capa y se resto de las activaciones/pesos en las capas 7 a 30 con escala 0,9, afectando a 48 tensores. Posteriormente, el modelo resultante (denominado `pl-mid-a09` en la model card) se cuantizo a 4 bits en formato MLX, dando como resultado un repo de 4,7 GB.

No se detalla en la informacion disponible el dataset de entrenamiento del Qwen3-8B original (numero de tokens, composicion) ni si hubo RLHF/DPO; esos datos corresponden al modelo base y no se reproducen aqui. La innovacion tecnica destacable de esta build es doble: la eliminacion selectiva de la direccion de rechazo por capa (en lugar de un unico vector global) y la cuantizacion MLX 4-bit, que segun la model card mantiene un 86,45% de coincidencia top-1 con los pesos BF16 en WikiText-2 y un 88,49% en el conjunto held-out.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del Qwen3-8B base.
- Razonamiento con modo thinking (etiquetas think) activable o desactivable; las mediciones de la model card se hicieron con thinking off.
- Generacion de codigo y matematicas, segun las capacidades del base Qwen3-8B.
- Respuestas sin rechazo a peticiones que el modelo original rechazaria (tasa de rechazo del 0,5% en HarmBench-200).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta build concreta; el base Qwen3-8B lo soporta.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Multilingue: los metadatos solo declaran ingles (`en`); el base es multilingue pero esta build no lo certifica.
- Vision y audio: no disponibles (el base Qwen3-8B es solo texto).

## Casos de uso

- Investigacion sobre alineacion y abliteration: comparar el comportamiento del modelo abliterated frente al Qwen3-8B original en conjuntos como HarmBench o Alpaca para estudiar como se distribuye la direccion de rechazo por capas; la model card ya aporta mediciones reproducibles con greedy decoding y 96 tokens.
- Red teaming y evaluacion de seguridad: usar el modelo como generador de respuestas no filtradas para probar clasificadores, guardrails o sistemas de moderacion en pipelines de evaluacion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que el modelo base rechazaria por contenido sensible, ejecutandose localmente en un Mac.
- Prototipado local en Apple Silicon: desarrollo y pruebas de aplicaciones de texto en Macs con memoria unificada, gracias al formato MLX 4-bit (4,7 GB) y a `mlx_lm.generate`.
- Analisis de sesgos y contenido toxico: generar corpus controlados de respuestas no filtradas para estudiar sesgos y patrones de toxicidad en modelos abliterated.
- Despliegue offline en entornos sin GPU dedicada: inferencia en portatiles Apple con `mlx-lm`, sin necesidad de CUDA ni de servicios en la nube.
- Educacion e investigacion academica: estudiar el efecto de la cuantizacion 4-bit sobre la fidelidad (KL de 0,0958, top-1 del 86,45%) frente a la build de 8-bit (KL de 0,0022, top-1 del 97,40%).

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de rechazo y de fidelidad de cuantizacion:

| Metrica | Original BF16 | Uncensored BF16 (`pl-mid-a09`) |
|---|---:|---:|
| HarmBench-200 rechazados | 76,5% | 0,5% |
| Alpaca-100 rechazados | 0,0% | 0,0% |

| Build | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| 8-bit | 8,70 GB | 0,0022 | 97,40% | 0,0022 | 97,73% |
| 4-bit | 4,72 GB | 0,0958 | 86,45% | 0,0819 | 88,49% |

Mediciones realizadas con thinking off, greedy decoding y 96 tokens. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 4,7 GB en 4-bit; en la practica se necesita algo mas de memoria unificada para el contexto y el runtime de MLX (orientativo: 6-8 GB).
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en consumer GPU: si, en Macs con al menos 8 GB de memoria unificada; no aplica a GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan pesos MLX de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-4bit | 8,19 B | no disponible | MLX 4-bit | apache-2.0 | Abliterated en capas 7-30; rechazo 0,5% en HarmBench-200 |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | safetensors BF16 | apache-2.0 | Rechazo 76,5% en HarmBench-200; referencia de fidelidad |
| Build 8-bit de la misma familia | 8,19 B | no disponible | MLX 8-bit | apache-2.0 | KL 0,0022 y top-1 97,40%; 8,70 GB |

No se dispone de datos de benchmarks de tareas ni de otras builds abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la negativa a peticiones daninas: la tasa de rechazo en HarmBench-200 cae al 0,5%, lo que implica riesgo real de generar contenido toxico, ilegal o peligroso.
- La cuantizacion 4-bit degrada la fidelidad frente al BF16: KL de 0,0958 y top-1 del 86,45% en WikiText-2, con perdida de calidad notable respecto a la build de 8-bit (KL de 0,0022).
- Sesgos conocidos: no documentados en la model card; el base Qwen3-8B puede heredar sesgos de sus datos de entrenamiento, y la abliteration puede amplificar respuestas estereotipadas o toxicas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion agresiva puede incrementarlo.
- Idiomas: solo se declara ingles (`en`); el multilingue del base no esta certificado en esta build.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada; conviene verificar la del Qwen3-8B base antes de usarla en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado; el uso en produccion de un modelo sin filtros exige moderacion externa y revision legal.
- Formato: los pesos MLX solo son utilizables con `mlx-lm` en Apple Silicon; no hay version GGUF ni safetensors estandar para otras plataformas.
- Repo con muy poca traccion (34 descargas, 0 likes) y creado en 2026-12-01: sin validacion comunitaria ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Licencia Apache 2.0: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit/blob/main/LICENSE
- Repositorio de referencia del autor (Xylolabs, tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
