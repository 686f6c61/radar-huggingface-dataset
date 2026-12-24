# beileng/rewrite3-27b-bf16

## Resumen

rewrite3-27B (BF16) es un modelo de generación de texto especializado en reescritura de novelas web en chino, desarrollado por el usuario beileng sobre el modelo base Qwen/Qwen3.8-27B. Su propósito es convertir borradores degradados por huellas de generación automática (AIGC) en texto fluido, con estilo de autor propio y sin copiar el original, utilizando un sistema de puntuación externo llamado JEV (JEVnovel) que mide la probabilidad de deterioro a nivel de frase.

El modelo se distribuye en formato BF16 como referencia de calidad (54,7 GB de pesos), acompañado de variantes cuantizadas (FP8, NVFP4 y varios formatos GGUF) y una arquitectura de decodificación especulativa MTP (Multi-Token Prediction) afinada para aumentar el rendimiento en tokens por segundo. Incluye un backend de código abierto (bei-leng/rewrite) que aporta localización automática del cuerpo textual y puntuación JEV, además de integración con interfaz web, SillyTavern y una API de reescritura.

La relevancia actual radica en su enfoque vertical y medible: en lugar de ser un modelo generalista, incorpora un bucle discriminador externo para mejorar la reescritura y publica métricas objetivas (JEV, grado de desapego del original, longitud de copia literal) en lugar de benchmarks genéricos. Todo el proyecto se publica bajo licencia Apache 2.0 y en idioma chino (zh) como único idioma declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), con MTP (Multi-Token Prediction) para decodificación especulativa |
| Parametros totales | 27B (según identificación del modelo; el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | Hasta 16384 tokens en la configuración vLLM publicada (`--max-model-len 16384`) |
| Tipos de cuantizacion | BF16 (referencia), FP8 W8A8, NVFP4 W4A4, GGUF: IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors en variantes cuantizadas), GGUF en versiones llama.cpp |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.8-27B y conserva su backbone transformer con un ajuste fino específico para la tarea de reescritura. El autor destaca tres técnicas: un razonamiento de reescritura especializado("cadena de pensamiento de reescritura") para mejorar la generalización; un discriminador externo (JEVnovel, un evaluador de 0,8B que puntúa la probabilidad de deterioro frase a frase) que guía el ajuste; y un MTP afinado que permite decodificación especulativa, integrado bajo el método `qwen3_5_mtp` en vLLM y accesible en llama.cpp mediante `--spec-type draft-mtp`.

No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon etapas de RLHF o DPO. Sí se declara que el modelo fue entrenado con muestras contrastadas de "texto con fuerte sabor AI" frente a "texto con sabor humano" para calibrar el discriminador. El modelo base pertenece a la familia qwen3_5_text de Qwen, aunque no se especifican detalles adicionales de su arquitectura interna (atención, activaciones, número de capas o cabezas).

## Capacidades

- Generación de texto y reescritura estilística en chino, con foco en prosa de novelas web.
- Control de copia literal: el proyecto fija como restricción dura evitar copias continuas de más de 15 caracteres, y mide el grado de desapego (proporción de ventanas de 5 caracteres ausentes en el original).
- Puntuación de calidad de reescritura mediante el evaluador JEVnovel (0,8B), empleado durante el desarrollo para guiar el proceso.
- Decodificación especulativa con MTP afinada, orientada a mejorar tokens por segundo.
- Soporte de conversación multi-turno (etiqueta `conversational` en la model card).
- Compatible con herramientas de inferencia: vLLM (≥ 0,28), llama.cpp (variantes GGUF) y despliegue de endpoints.
- Idiomas: exclusivamente chino (zh).
- No se declaran capacidades de visión, audio ni tool calling/function calling específicas.

## Casos de uso

- Reescritura de manuscritos de novelas web: sustituir borradores generados por IA por prosa con estilo de autor, usando el backend bei-leng/rewrite para localizar el cuerpo del texto y evitar la copia literal.
- Despliegue de API de reescritura: el backend expone un puerto de API que permite integrar la reescritura como servicio, por ejemplo en pipelines editoriales o en plataformas de publicación web.
- Integración con SillyTavern: el proyecto permita conectar el modelo a esta interfaz mediante su backend, para uso de escritores en flujos conversacionales de generación asistida.
- Control de calidad editorial automatizado: usar el puntuador JEVnovel para filtrar texto con alto "sabor AI" (JEV > 0,2 según la escala del proyecto) y decidir qué fragmentos requieren reescritura.
- Generación de variantes de un mismo pasaje: gracias a la métrica de desapego y a la configuración de reescritura, producir varias versiones de un párrafo con control de longitud (el proyecto reporta un 3/6 de muestras demasiado largas en FP8, corregible mediante instrucciones de longitud).
- Investigación sobre detección de texto sintético: el modelo y su evaluador sirven como banco de pruebas para estudiar la separación entre texto humano y texto generado, dado que el proyecto publica métricas objetivas frente al original.
- Local deployment en un flujo de reescritura interna: con las variantes GGUF IQ4_XS (15,5 GB) o Q4_K_M (17,0 GB), puede ejecutarse en máquinas con 16 GB de VRAM, siendo el IQ4_XS el recomendado por el autor para equipos con 16G.

## Benchmarks y rendimiento

El proyecto publica una comparativa propia (JEV y métricas de copia) sobre 6 prompts, con KV cache en bf16, donde los valores más bajos de JEV son mejores (por debajo de 0,08 se considera limpio; 0,08–0,12 es el rango normal de reescritura; a partir de 0,2 hay "sabor AI" pronunciado):

| Formato | JEV medio ↓ | Grado de desapego ↑ | Copia literal más larga (car.) ↓ | Copia total ↓ | Longitud de texto | Muestras demasiado largas | Tiempo medio |
|---|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0.0966 | 0.844 | 31.2 | 54.2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0.0982 | 0.767 | 25.2 | 86.0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0.1016 | 0.804 | 25.5 | 70.2 | 944 | 0/6 | 43 s |

Notas del autor: el BF16 es la referencia de calidad pero no se incluyó en esta batería de 6 pruebas; los formatos Q3_K_M, Q4_K_M e IQ3_XS no se han evaluado todavía. La ordenación sugerida es FP8 > IQ4_XS > NVFP4, con FP8 como peso principal de despliegue, IQ4_XS para entornos limitados por VRAM, y NVFP4 con uso de memoria favorable en Blackwell pero JEV ligeramente superior.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- BF16 (referencia): pesos de 54,7 GB (50,9 GiB); requiere una GPU con al menos ~60-64 GB de VRAM (clase A100 80GB, H100). El autor no publica una estimación propia.
- FP8 (W8A8, 35,9 GB): el autor lo describe como despliegue de "nivel 48G"; encaja en placas de 48 GB (A6000 Ada, L40S) con KV cache en fp8.
- NVFP4 (19,7 GB): el autor lo señala como adecuado en memoria para Blackwell, aunque recomienda IQ4_XS por calidad.
- IQ4_XS (GGUF, 15,5 GB): autor lo señala como opción "local-first" y apto para tarjetas de 16 GB; Q4_K_M (17,0 GB) no cabe en 16 GB según el propio autor.
- Q3_K_M (13,7 GB): opción con "margen" en tarjetas de 16 GB.
- Opciones de despliegue: vLLM ≥ 0,28 con MTP (`qwen3_5_mtp`, `num_speculative_tokens: 3`), llama.cpp con `--spec-type draft-mtp` para GGUF. No se mencionan Ollama ni TGI.
- El repositorio BF16 ocupa 54,7 GB; el total de pesos en disco para las versiones GGUF/FP8 oscila entre 13,7 y 35,9 GB según el formato.
- Los tiempos de la tabla (71 s para FP8, 41 s para IQ4_XS, 43 s para NVFP4 sobre 6 prompts) son la única referencia de rendimiento publicada; no se detallan throughput ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b (BF16) | 27B | 16384 (config vLLM) | JEV 0,0982 (IQ4_XS) / 0,0966 (FP8) sobre 6 prompts; 41-71 s | Apache 2.0 | HF y ModelScope |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible | No disponible | No indicada en la ficha | HF |
| Modelos de la familia Qwen3 generalistas | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas especializadas en reescritura china | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con modelos similares en la información proporcionada; los únicos modelos con datos parciales son el base Qwen3.8-27B y las variantes cuantizadas del propio rewrite3.

## Limitaciones y advertencias

- Idioma limitado: solo chino (zh); no es adecuado para tareas en castellano ni en otros idiomas sin resultados adicionales.
- Modelo base no verificado: el recuento de parámetros del repositorio no está verificado y no se ha evaluado BF16 en la batería de 6 prompts, así que la "referencia de calidad" no tiene datos propios publicados.
- NVFP4 desaconsejado por el autor ("este cuantizado se ha roto, usar IQ4_XS").
- Alucinaciones y "加料": el propio autor advierte de que el modelo puede "añadir contenido para cambiar la longitud" (3/6 de muestras demasiado largas con FP8); se mitiga fijando la longitud deseada en el prompt.
- Riesgo de copia literal: aunque la restricción dura es de hasta 15 caracteres consecutivos, se observan copias literales más largas (31,2 caracteres en FP8, 25,2 en IQ4_XS), por lo que no está garantizado el cumplimiento en todos los casos.
- Dependencia de prompt del sistema: los distintos modelos de la familia rewrite3 requieren prompts de sistema diferentes; usar el prompt equivocado degrada resultados.
- El discriminador JEVnovel es una señal de control interno del proyecto, no un evaluador neutral independiente; sus umbrales (0,08 / 0,12 / 0,2) están calibrados por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se publica información sobre las licencias del modelo base más allá de la del propio repositorio.
- Sin resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- Descargas bajas (159) y un solo "like": poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beileng/rewrite3-27b-bf16
- ModelScope (BF16): https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- ModelScope (FP8): https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
- ModelScope (NVFP4): https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- ModelScope (IQ4_XS): https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
- ModelScope (Q4_K_M): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
- ModelScope (Q3_K_M): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
