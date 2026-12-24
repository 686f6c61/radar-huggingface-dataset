# aikexue170/rewrite3-27b-fp8

## Resumen

rewrite3-27b-fp8 es una cuantización en FP8 (W8A8, mediante compressed-tensors) del modelo rewrite3-27B, desarrollado por el usuario aikexue170 (el README remite al espacio beileng/rewrite3) y derivado de Qwen/Qwen3.8-27B. Se trata de un modelo especializado en la reescritura de capítulos de novela web en chino: toma borradores degradados por generación automática de texto (estilo "AIGC") y los reescribe para que resulten fluidos, mantengan una voz de autor y no copien literalmente el original.

La propuesta técnica es poco habitual en modelos open source: el ajuste está guiado por un discriminador externo de puntuación a nivel de frase ("JEVnovel"), que penaliza los clichés típicos de texto sintético, combinado con una cadena de pensamiento específica de reescritura y un módulo MTP (multi-token prediction) afinado para decodificación especulativa y mayor rendimiento en tokens por segundo. El repositorio pesa 35,9 GB en safetensors, con ventana de contexto configurada en 16 384 tokens en el ejemplo de despliegue con vLLM.

Su relevancia actual radica en que ocupa un nicho muy concreto —producción de ficción serializada en chino— y viene acompañado de un backend listo para usar (bei-leng/rewrite) con localización de texto y puntuación JEV integrados, además de variantes GGUF para ejecución local. La licencia apache-2.0 elimina las fricciones habituales para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso heredado de Qwen/Qwen3.8-27B (tipo `qwen3_5_text`), con módulo MTP afinado para decodificación especulativa |
| Parametros totales | 27B (el nombre del modelo indica 27 mil millones; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica: el modelo es denso, no MoE |
| Longitud de contexto | 16 384 tokens en la configuración recomendada de vLLM (`--max-model-len 16384`) |
| Tipos de cuantizacion | Este repositorio: FP8 W8A8 con `compressed-tensors`. Existen otras versiones del mismo modelo en BF16, NVFP4 (W4A4) y GGUF (IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (35,9 GB, 33,4 GiB) compatibles con `transformers` y `compressed-tensors`; hay variantes GGUF para llama.cpp en otros repositorios |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros con soporte nativo de etiquetas think (modo de razonamiento), y se somete a un ajuste específico para reescritura. El autor describen tres palancas de entrenamiento: (1) una cadena de pensamiento especializada en reescritura para mejorar la generalización; (2) un discriminador externo, el puntuador JEVnovel (un modelo de 0,8B entrenado con pares de textos "con aroma a IA" frente a textos humanos) que guía el ajuste hacia texto con menor probabilidad de ser clasificado como sintético; y (3) un afinado del módulo MTP orientado a reducir el tiempo por token mediante decodificación especulativa.

No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO; el autor solo indica el uso del discriminador externo como señal de calidad. La cuantización a FP8 (W8A8) se realiza con `compressed-tensors` sobre los pesos del modelo base ajustado, y el repositorio incluye los artefactos necesarios para que vLLM cargue el módulo MTP mediante el método `qwen3_5_mtp`.

## Capacidades

- Reescritura de texto narrativo en chino: transformación de borradores de novela web con estilo automático en prosa más natural y con voz de autor.
- Cadena de pensamiento específica de reescritura, expuesta mediante etiquetas think.
- Control de plagio literal: el proyecto impone una restricción dura de no copiar más de 15 caracteres consecutivos del original.
- Decodificación especulativa mediante MTP para aumentar el rendimiento de generación.
- Generación de texto conversacional e instruccional, heredada del modelo base Qwen.
- Integración con el backend abierto bei-leng/rewrite para localización automática de fragmentos, puntuación JEV por frase, uso en interfaz web, conexión con SillyTavern y servicio de API.
- Soporte de llama.cpp en las variantes GGUF, con MTP embebido y activable con `--spec-type draft-mtp`.
- No se documentan capacidades de visión, audio ni de tool calling o function calling.

## Casos de uso

- Reescritura de capítulos de novela web: el modelo recibe un borrador generado por IA y devuelve una versión con menos clichés, medido por el puntuador JEV. Es el caso de uso principal por el que se entrenó.
- Pipeline de producción editorial seriada: integrado detrás de la API del backend bei-leng/rewrite, se puede conectar a un gestor de capítulos para reescribir lotes antes de publicación, con la ventana de 16 384 tokens suficiente para capítulos largos.
- Plataformas de escritura interactiva tipo SillyTavern: el backend ofrece conexión de un clic y el modelo reescribe respuestas generadas por otros modelos para igualar el tono de un autor concreto.
- Servicio de "humanización" de texto en chino: las métricas de脱稿度 (proporción de ventanas de 5 caracteres ausentes del original, 0,844 en FP8) lo hacen adecuado para tareas donde se exige una redacción que no copie la fuente.
- Generación asistida con control de longitud: las pruebas del autor muestran una longitud media de 1036 caracteres; si se requiere ajuste estricto, se puede fijar la longitud en el prompt de sistema.
- Despliegue local en GPU de gama alta para estudios literarios o de análisis estilístico: la cuantización FP8 reduce el peso a 35,9 GB, permitiendo ejecutarlo en tarjetas de 48 GB y experimentar con su comportamiento sin costes de API.
- Evaluación comparativa de cuantizaciones: el repositorio publica datos empíricos (JEV, tiempo de respuesta) para FP8, IQ4_XS y NVFP4 que sirven de referencia en proyectos de optimización de inferencia sobre arquitecturas Qwen3.x.

## Benchmarks y rendimiento

El autor publica una comparativa interna de cuantizaciones ejecutada sobre seis prompts, con KV cache en bf16 y contabilizando el tiempo del modo pensamiento y del texto generado. JEV mide la probabilidad de que el texto parezca generado por IA (menor es mejor); la "脱稿度" es la proporción de ventanas de 5 caracteres no presentes en el original (mayor es mejor); "最长照抄" y "照抄总量" miden caracteres copiados literalmente (menor es mejor).

| Formato | JEV medio | 脱稿度 (originalidad) | Máx. copia (caracteres) | Copia total | Longitud media | Muestras demasiado largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

La conclusión del autor es FP8 > IQ4_XS > NVFP4 en calidad, mientras que IQ4_XS gana en velocidad. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible; el BF16 no se incluyó en esta evaluación y las variantes de 3 y 4 bits (Q3_K_M, Q4_K_M, IQ3_XS) están pendientes de medir.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 35,9 GB; con KV cache en FP8 y longitud 16 384, la memoria total recomendada es de 48 GB.
- GPU recomendadas: NVIDIA H100, A100 de 80 GB o L40S/A40 de 48 GB con soporte de FP8. El autor resume el escenario como "主力部署（48G 级）".
- Consumo en GPU de consumo: no cabe en tarjetas de 24 GB con FP8; para 16 GB se recomienda IQ4_XS (15,5 GB) o Q3_K_M (13,7 GB) en GGUF. La variante NVFP4 (19,7 GB) aprovecha memoria en Blackwell, aunque el autor la desaconseja por su peor calidad.
- Despliegue: vLLM (≥ 0,28) con `qwen3_5_mtp` para la decodificación especulativa; llama.cpp con `--spec-type draft-mtp` para GGUF; compatibilidad declarada con Ollama vía GGUF y con el backend bei-leng/rewrite expuesto en API.
- Latencia y rendimiento: en la comparativa interna, FP8 tarda 71 s y IQ4_XS 41 s por las seis muestras; no se publican tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Cuantizaciones disponibles | Licencia |
|---|---|---|---|---|---|
| rewrite3-27b-fp8 (este) | 27B (no verificado) | 16 384 | Reescritura de novela web en chino guiada por JEV + MTP | FP8, BF16, NVFP4, GGUF IQ4_XS/Q4_K_M/Q3_K_M/IQ3_XS | Apache 2.0 |
| rewrite3-27b (BF16) | 27B | 16 384 | Igual | BF16 (54,7 GB) | Apache 2.0 |
| rewrite3-27b (GGUF IQ4_XS) | 27B | 16 384 | Igual | IQ4_XS (15,5 GB) | Apache 2.0 |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | Modelo generalista multilingüe | 17,00±0,06 puntos | Apache 2.0 |

Las variantes FP8, BF16 y GGUF de rewrite3 son esencialmente el mismo modelo en diferentes cuantizaciones; no se dispone de resultados de benchmarks frente a otros modelos generalistas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo está entrenado exclusivamente en chino y sobre un dominio muy concreto (novela web), por lo que su comportamiento fuera de ese registro es incierto.
- Riesgo de alucinación: en reescritura puede introducir contenido que no estaba en el original (la métrica de 脱稿度 mide precisamente cuánto se aleja); el autor reconoce que "偶尔会「加料换长度」", es decir, ocasionalmente alarga el texto añadiendo material. La restricción de 15 caracteres consecutivos es una convención recomendada en prompt, no un control técnico duro.
- Longitud: en los datos publicados, 3 de las 6 muestras con FP8 resultaron más largas que el original, lo que puede requerir instrucciones explícitas de longitud en el prompt de sistema.
- Idioma: solo se declara chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Licencia: Apache 2.0 en este repositorio, pero el modelo base Qwen declara también licencia Apache 2.0 en los metadatos, sin que se publiquen condiciones adicionales en la información disponible; conviene verificar los términos del modelo base antes de uso comercial.
- Prompt de sistema: el autor advierte de que cada versión de modelo requiere su prompt de sistema específico y que usar uno incorrecto degrada la calidad.
- Parámetros: el recuento de parámetros no está verificado en el repositorio; no se deben inferir VRAM a partir del nombre del modelo sin comprobar el tamaño real de los pesos.
- Cuantización no recomendada: la variante NVFP4 presenta, según el autor, calidad insuficiente en comparación con IQ4_XS.

## Enlaces

- Repositorio Hugging Face (esta cuantización FP8): https://huggingface.co/aikexue170/rewrite3-27b-fp8
- Variante BF16: https://huggingface.co/beileng/rewrite3-27b-bf16 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16)
- Variante FP8: https://huggingface.co/beileng/rewrite3-27b-fp8 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8)
- Variante NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4)
- Variante IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs)
- Variante Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km)
- Variante Q3_K_M: https://huggingface.co/beileng/rewrite3-27b-q3km (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km)
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
