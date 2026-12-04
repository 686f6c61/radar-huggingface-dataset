# mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un ajuste fino (fine-tune) del modelo google/gemma-4-26B-A4B-it, desarrollado por el investigador independiente mr-andrey-isachenko bajo el paraguas del proyecto Tenet. El modelo parte de una arquitectura Gemma 4 de tipo mezcla de expertos (MoE) con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi el sufijo A4B), lo que lo situa en la categoria de modelos de razonamiento eficientes en inferencia. La intervencion principal consiste en lo que el autor denomina "cirugia Lancet": una eliminacion quirurgica de la direccion de rechazo (de-refusal o abliteration) y una limpieza de respuestas genericas ("unslop"), seguida de un ajuste con GRPO con compuertas y exportacion a FP8 (E4M3).

El modelo se distribuye como checkpoint compatible con transformers y vLLM, sin codigo personalizado ni necesidad de trust_remote_code, y con cuantizaciones oficiales GGUF y MLX-4bit en repositorios companeros. Esta pensado para despliegues agente y de tool-use donde el modelo base mostraba rechazos excesivos o respuestas formulaicas, manteniendo el soporte multilingue (ingles, chino y ruso) y las capacidades de vision del modelo original.

Su relevancia actual radica en que ofrece una alternativa "desbloqueada" a un modelo Gemma 4 MoE de 26B con licencia Apache 2.0, orientada a pipelines de agentes, generacion de codigo y tareas de instruccion estricta, con un conjunto de benchmarks declarados por el autor sobre 3.566 prompts evaluados en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), fine-tune de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0); MLX-4bit |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B-it: un transformer con mezcla de expertos en el que solo se activan unos 4.000 millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de 26B. Sobre esa base, el autor aplica el motor "Lancet", descrito como una cirugia de subespacio bi-proyectada que preserva la norma: identifica la direccion de rechazo tanto en la proyeccion de entrada (residual stream) como en la de salida (unembedding), elimina el componente de forma bidireccional y restaura exactamente la norma residual para mantener las magnitudes de activacion en la variedad original. Esto se diferencia de la abliteration ingenua en que no desestabiliza las distribuciones de tokens posteriores.

Tras la cirugia, el modelo se finaliza con "gated unslop GRPO", una optimizacion de preferencias por grupos con compuertas que penaliza respuestas genericas y refuerza el cumplimiento de instrucciones. Los datasets empleados incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset. El checkpoint final se exporta en FP8 (E4M3) listo para proveedores.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (resultados declarados en MATH-500 y GSM8K).
- Generacion de codigo y tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling, orientado a flujos agente.
- Razonamiento multi-paso y uso agentico.
- Capacidades de vision: el pipeline declarado es image-text-to-text, heredado del modelo base.
- Multilingue: ingles, chino y ruso.
- Modo "desbloqueado" (abliterated/uncensored): menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- Cumplimiento estricto de instrucciones (IFEval).
- Compatibilidad con vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, gracias a su naturaleza MoE que abarata la inferencia por token.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con la ventaja de un checkpoint FP8 listo para vLLM.
- Agentes autonomos multi-paso: su entrenamiento con GRPO y su orientacion agentica lo hacen adecuado para bucles de planificacion y ejecucion con llamadas a herramientas.
- Analisis de incidentes y generacion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere uso en entornos de operaciones donde se traducen incidentes a consultas SQL.
- Procesamiento de documentos con vision: al ser image-text-to-text, puede extraer informacion de imagenes y documentos escaneados en flujos de digitalizacion.
- Asistentes multilingues para mercados de habla inglesa, china y rusa: cubre los tres idiomas declarados sin necesidad de modelos separados.
- Despliegue en hardware de consumo: las cuantizaciones GGUF y MLX-4bit permiten ejecutarlo en estaciones de trabajo y Mac con memoria unificada, util para prototipado y demos locales.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 26 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 40 GB o mas para contexto amplio.
- En cuantizacion Q4_K_M (GGUF) el peso ronda los 15-16 GB, lo que permite ejecucion en GPUs de 24 GB como la RTX 4090 o la RTX 3090.
- En MLX-4bit cabe en Mac con memoria unificada de 16 GB o mas, segun el autor.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090/3090 para desarrollo y despliegue en consumo.
- Opciones de despliegue: vLLM (recomendado, sin trust_remote_code), llama.cpp, Ollama, LM Studio, MLX y proveedores OpenRouter.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 | 25,8B | ~4B | no disponible | Apache 2.0 | Fine-tune abliterado de Gemma 4 |
| google/gemma-4-26B-A4B-it | 25,8B | ~4B | no disponible | Gemma (terminos propios) | Modelo base, con rechazos estandar |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; los resultados de GSM8K (46%) y MMLU-Pro (24,6%) son notablemente bajos y sugieren degradacion en razonamiento general respecto al modelo base.
- El proceso de abliteration puede degradar capacidades de razonamiento y seguridad; el modelo puede generar contenido que el modelo base rechazaria, con implicaciones legales y eticas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el ajuste de preferencias.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta garantizado.
- La cuantizacion uniforme por terceros puede degradar las compuertas del router MoE y la ortogonalidad del subespacio Lancet; el autor recomienda usar exclusivamente los GGUF oficiales con proteccion CKA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma tiene terminos propios que deben respetarse.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- MLX-4bit oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- DOI: https://doi.org/10.5281/zenodo.24705758
