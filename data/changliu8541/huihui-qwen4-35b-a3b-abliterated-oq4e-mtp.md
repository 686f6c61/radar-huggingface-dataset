# changliu8541/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp es una cuantizacion MLX en 4 bits mixtos del checkpoint BF16 huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una variante "abliterated" (sin capa de rechazo) del modelo Qwen4 de arquitectura MoE con vision y lenguaje. Lo publica el usuario changliu8541 en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante oMLX, con soporte nativo de multi-token prediction (MTP) para decodificacion especulativa.

El modelo conserva el encoder de vision en BF16, las embeddings n-gram y una capa MTP propia que genera borradores de tokens verificados por el modelo principal. El checkpoint ocupa 35,22 GB repartidos en siete shards safetensors. Su relevancia actual radica en que permite ejecutar un MoE de 35B parametros totales con vision en un Mac de 64 GiB de memoria unificada, con incrementos de throughput medidos de hasta un 30% gracias al MTP.

La cuantizacion usa formato afine de 4 bits con grupos de 64 (grupos de 32 en la tabla n-gram) y proyecciones selectivas en 6 y 8 bits, con una media de 4,797 bits por parametro en el backbone de lenguaje. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con encoder de vision y capa MTP; transformer con atencion estandar |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixtos (oQ4e): afine 4 bits con grupos de 64, grupos de 32 en n-gram, proyecciones selectivas en 6 y 8 bits; media de 4,797 bits/parametro en el backbone |
| Idiomas soportados | no disponible (la validacion incluye muestras en ingles y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (7 shards, 35,22 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo Qwen4 con 35B parametros totales y 3B activos, segun la nomenclatura del repositorio. Incluye un encoder de vision en BF16 para tareas image-text-to-text, embeddings n-gram y una capa de multi-token prediction (MTP) que comparte las embeddings y la cabeza de salida con el modelo principal. La capa MTP genera borradores de tokens que el modelo principal verifica, funcionando como decodificacion especulativa nativa. El checkpoint contiene 256 expertos MTP y 10.240 expertos de lenguaje.

La conversion parte del checkpoint BF16 de huihui-ai (33 shards verificados con SHA-256) y aplica cuantizacion de nivel 4 mejorada mediante oMLX 0.8.6rc2 con MLX 0.32.5. La calibracion cubre 1.024 secuencias de 512 tokens; cuatro de los 10.240 expertos de lenguaje no recibieron tokens y usaron importancia uniforme (experto 131 en capa 9, 8 en capa 10, 193 en capa 11 y 177 en capa 13, indexando desde cero). El refinamiento de redondeo cubrio 725 tensores en las 40 capas. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y video (pipeline image-text-to-text; configuraciones de procesador locales).
- Comprension visual: en la validacion identifico correctamente un circulo rojo, un triangulo verde y un cuadrado azul en una imagen de prueba.
- Decodificacion especulativa nativa mediante capa MTP (modos off, profundidad fija 1 y profundidad automatica).
- Soporte multilingue parcial: la validacion de perplejidad incluye muestras en ingles y japones, ademas de codigo Python y codigo mixto.
- Capacidad "abliterated": el modelo base ha sido modificado para eliminar la capa de rechazo, lo que afecta a su comportamiento ante solicitudes sensibles.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agente en la informacion disponible.

## Casos de uso

- Asistente visual local en Mac: el modelo procesa imagenes junto con texto en un M4 Max de 64 GiB, adecuado para prototipos de analisis de capturas, diagramas o documentos escaneados sin salir del dispositivo.
- Generacion de codigo asistida sin conexion: con 3B parametros activos y MTP, mantiene un throughput de 113-148 tokens/s en Apple Silicon, util para autocompletado y refactorizacion en entornos sin acceso a la nube.
- Chat conversacional multilingue: la validacion incluye ingles y japones, por lo que sirve para prototipos de atencion al cliente en esos idiomas, aunque no se documenta cobertura completa de idiomas.
- Investigacion sobre decodificacion especulativa: la capa MTP incluida permite estudiar tecnicas de drafting y verificacion con tasas de aceptacion medibles (448/560 borradores aceptados en profundidad fija 1).
- Evaluacion de modelos abliterated: util para investigar el efecto de la eliminacion del rechazo en calidad y seguridad, con perplejidad medida (9,760 a 9,817, +0,58%).
- Despliegue en edge computing Apple: al caber en memoria unificada de 64 GiB, permite ejecutar un MoE de 35B con vision en portatiles y estaciones de trabajo Mac sin GPU dedicada.
- Clasificacion y descripcion de imagenes por lotes: el encoder de vision en BF16 permite generar descripciones o etiquetas para catalogos de imagenes en local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput MTP off (M4 Max 64 GiB) | 113,6 tokens/s |
| Throughput MTP profundidad fija 1 | 148,7 tokens/s (448/560 borradores aceptados) |
| Throughput MTP profundidad automatica | 143,3 tokens/s (568/755 borradores aceptados) |
| Perplejidad (4.096 predicciones, Python/codigo mixto/ingles/japones) | 9,760 (off) vs 9,817 (MTP), +0,58% |
| Top-1 accuracy | 59,23% (off) vs 59,01% (MTP) |

Las mediciones se realizaron con oMLX 0.8.5 y MLX 0.32.5 en un Apple M4 Max con 64 GiB de memoria unificada, con decodificacion greedy, thinking desactivado y 128 tokens generados por prompt en ocho prompts. Los textos decodificados coincidieron entre los tres modos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 35,22 GB en disco; en inferencia se requiere memoria unificada suficiente para pesos, expertos, embeddings n-gram y contexto. La validacion se hizo en 64 GiB de memoria unificada con expertos y n-gram en memoria.
- GPU recomendadas: Apple Silicon con al menos 64 GiB de memoria unificada (validado en M4 Max). No hay datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no hay informacion sobre GPUs de consumo; el formato es MLX, orientado a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.5/0.8.6rc2 con MLX 0.32.5 (soporte nativo de MTP). Otros cargadores pueden ignorar la capa MTP. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 113,6 tokens/s sin MTP, 148,7 tokens/s con MTP profundidad fija 1 y 143,3 tokens/s con profundidad automatica en M4 Max 64 GiB (excluyendo carga, procesamiento de prompt y primer token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp (este) | 35B totales / 3B activos | no disponible | MLX safetensors 4 bits mixtos | Apache 2.0 | Incluye capa MTP nativa; validado en Apple Silicon |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | BF16 safetensors | Apache 2.0 | Checkpoint fuente sin cuantizar; requiere mas memoria |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | safetensors | no disponible | Modelo base sin modificacion abliterated; no confirmado en la informacion |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminacion de la capa de rechazo implica que el modelo puede generar contenido que el modelo original rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado; la perplejidad medida (9,760-9,817) es sobre muestras limitadas y no garantiza fiabilidad general.
- La cuantizacion 4 bits mixta introduce una degradacion medida de +0,58% en perplejidad y -0,22 puntos en top-1 accuracy frente al modo sin MTP.
- Cuatro expertos de lenguaje no recibieron tokens durante la calibracion y usaron importancia uniforme, lo que puede afectar su calidad.
- El cargador reporto centrado ambiguo de RMSNorm y mantuvo esos pesos sin cambios; Transformers emitio una advertencia de clase de configuracion durante la carga.
- La capa MTP solo es aprovechada por oMLX; otros cargadores pueden ignorarla y perder la aceleracion.
- No hay informacion sobre longitud de contexto, cobertura de idiomas ni soporte de tool calling; no asumir estas capacidades en produccion.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterated del modelo puede entrar en conflicto con politicas de contenido de productos.

## Enlaces

- Hugging Face: https://huggingface.co/changliu8541/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Revision concreta del checkpoint fuente: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/ab982bc91941d8fb1404683ba9e8d3baef3ebe39
- Repositorio oMLX: https://github.com/jundot/omlx
- Informe de calibracion: https://huggingface.co/changliu8541/Qwen4-35B-A3B-abliterated-oQ4e-mtp/blob/main/oq_imatrix_report.json
- Licencia: https://huggingface.co/changliu8541/Qwen4-35B-A3B-abliterated-oQ4e-mtp/blob/main/LICENSE
