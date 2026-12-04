# beileng/rewrite4-medium-fp8

## Resumen

rewrite4-medium-fp8 es la versión cuantizada en FP8 (W8A8) del modelo rewrite4-medium, un ajuste fino de Qwen/Qwen3.8-27B desarrollado por el usuario beileng. Está especializado en la reescritura de novelas web en chino: recibe un texto original anotado con puntuaciones JEV (generadas por un modelo auxiliar jevnovel3 0.8B) y devuelve una versión reescrita que reduce los patrones típicos de texto generado por IA, manteniendo el formato, el registro y la coherencia de personajes. El modelo se distribuye con licencia Apache 2.0 y solo declara soporte para chino.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a un flujo de trabajo muy específico de reescritura literaria. Su interés técnico reside en que combina un transformer denso de 27B con decodificación especulativa MTP reentrenada y un formato de pesos FP8 generado con ModelOpt, además de documentar una ablación de parámetros de muestreo poco habitual en model cards.

El repositorio ocupa 10,4 GB, aunque la model card indica que los pesos FP8 pesan 30,4 GB (28,3 GiB); la discrepancia no se explica en la información disponible. La arquitectura declarada en los tags es qwen3_5_text, con pipeline de generación de texto y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag qwen3_5_text), basado en Qwen/Qwen3.8-27B |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16384 tokens en la configuración de servicio recomendada (max-model-len); longitud nativa de entrenamiento no disponible |
| Tipos de cuantizacion | FP8 W8A8 (este repositorio); la familia incluye BF16, NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8, generado con ModelOpt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros, y se ajusta para la tarea de reescritura de novelas web chinas. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; solo indica que la versión FP8 es la misma que se usa en producción y que las recetas de cuantización NVFP4 v3 y GGUF v2 reutilizan la configuración validada en rewrite3 junto con un conjunto de calibración de cuatro dominios denominado v15.

La innovación técnica destacable es la inclusión de un módulo MTP (multi-token prediction) reentrenado para decodificación especulativa, que se activa en vLLM mediante speculative-config con el método qwen3_5_mtp y dos tokens especulativos. El flujo de inferencia es peculiar: el texto de entrada se anota previamente con puntuaciones JEV de un modelo auxiliar (jevnovel3 0.8B), se concatena el archivo INSTRUCTION.txt del repositorio y el modelo genera una cadena de razonamiento de reescritura seguida del texto final, separadas por etiquetas think. La model card insiste en que debe usarse el INSTRUCTION.txt de rewrite4 y no el de rewrite3.

## Capacidades

- Reescritura de texto narrativo en chino con reducción de patrones de estilo generado por IA.
- Generación de cadenas de razonamiento largas (CoT de 6k a 10k caracteres según la model card) antes del texto final.
- Conservación de formato de前端 (marcado y estructura del texto original) durante la reescritura.
- Mantenimiento de coherencia de personajes, voz narrativa y consistencia entre idiomas presentes en el texto.
- Capacidad declarada de expresividad NSFW, según la propia model card.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- No se declara capacidad multilingüe más allá del chino, aunque la model card menciona "consistencia entre idiomas" en el texto de entrada.

## Casos de uso

- Reescritura editorial de novelas web: el modelo recibe capítulos anotados con puntuaciones JEV y devuelve una versión con menor huella de IA, adecuada para publicación en plataformas de serialización.
- Reducción de "sabor a IA" en textos ya generados: útil para autores que parten de borradores sintéticos y necesitan un pulido estilístico manteniendo la trama.
- Control de calidad de personajes en series largas: el contexto de 16k tokens permite procesar capítulos completos de 2.500 a 3.000 caracteres sin truncamiento, según la ablación documentada.
- Preservación de formato en pipelines editoriales: al mantener el marcado del original, la salida puede integrarse en sistemas de gestión de contenido sin postprocesado manual.
- Investigación sobre estilometría y detección de IA: el modelo sirve como objeto de estudio para medir hasta qué punto una reescritura altera las métricas JEV de un texto.
- Despliegue local en estaciones de trabajo con 32-48 GB de VRAM: la versión FP8 está pensada para servicios con GPU de 48 GB o 72 GB, mientras que las variantes GGUF IQ4_XS (14,4 GB) cubren equipos de 16 GB.
- Generación de contenido narrativo para adultos en entornos controlados, dado el énfasis NSFW declarado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una ablación de parámetros de muestreo sobre cuatro textos reales de 1.259 a 2.997 caracteres, con 72 generaciones controladas, medida con la métrica JEV (menor es mejor) y tasa de truncamiento:

| Grupo | Parámetros | Truncamiento | JEV medio | Proporción ≥0.3 |
|---|---|---|---|---|
| Original | — | — | 0.1662 | 21,1 % |
| Baseline antiguo | t=0.90, p=0.95, rp=1.05 | 0/12 | 0.0659 | 3,3 % |
| Solo sin penalización | t=0.90, p=0.95, rp=1.00 | 3/12 | 0.0860 | 6,1 % |
| Penalización ligera | t=0.85, p=0.90, k=20, rp=1.02 | 1/12 | 0.1033 | 9,2 % |
| Baja temperatura | t=0.80, p=0.85, k=20, rp=1.00 | 3/12 | 0.1304 | 15,0 % |
| Recomendado | t=0.85, p=0.90, k=20, rp=1.00 | 0/12 | 0.1010 | 8,7 % |

Estos datos miden calidad de reescritura según la métrica propia del autor, no capacidades generales del modelo.

## Requisitos de hardware

- Pesos FP8: 30,4 GB (28,3 GiB) según la model card; el tamaño del repositorio en Hugging Face figura como 10,4 GB.
- VRAM recomendada: 48 GB o 72 GB para la versión FP8, que es la usada en producción.
- Alternativas para GPU de consumo: IQ4_XS (14,4 GB) funciona en 16 GB de VRAM; Q4_K_M (17,0 GB) en 24 GB; Q3_K_M (13,7 GB) para 16 GB con margen de contexto; IQ3_XS (12,2 GB) para 12 GB.
- Despliegue principal con vLLM, usando las variables de entorno VLLM_USE_FLASHINFER_SAMPLER=0 y la desactivación de los kernels NVFP4 de FlashInfer, max-model-len 16384, max-num-seqs 32, gpu-memory-utilization 0,85 y kv-cache-dtype fp8.
- Decodificación especulativa con MTP k=2 mediante speculative-config; existe además un modelo borrador DFlash2 (3,8 GB) que solo supera ligeramente al MTP integrado con concurrencia menor o igual a 4.
- llama.cpp y GGUF como alternativa de despliegue local; en ese caso puede usarse min_p=0.05, no disponible en vLLM con MTP.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-fp8 | 27B denso | 16k configurado | Reescritura de novela web china | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | Propósito general | No disponible en la información | Hugging Face |
| rewrite3 (generación anterior) | No disponible | No disponible | Reescritura de novela web china | No disponible | Hugging Face (referenciado) |
| jevnovel3 0.8B | 0,8B | No disponible | Puntuación JEV auxiliar | No disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo declara chino y está entrenado exclusivamente para reescritura de novelas web; su uso fuera de ese dominio no está validado.
- Riesgo de alucinación y de alteración de hechos: la propia ablación documenta casos de "篡改事实" (alteración de hechos) y de pérdida de caracteres con parámetros inadecuados.
- Sensibilidad extrema a repetition_penalty: incluso 1.02 provoca pérdida de palabras, sustituciones extrañas y confusión de pronombres; debe mantenerse en 1.0.
- Dependencia de un prompt específico: mezclar el INSTRUCTION.txt de rewrite3 o prescindir de él degrada gravemente el resultado.
- Cadena de razonamiento muy larga (6k-10k caracteres), lo que incrementa el coste de inferencia y exige max_tokens de 10240 para evitar truncamientos.
- Contenido NSFW declarado: requiere políticas de moderación y control de acceso si se despliega en producción.
- Licencia Apache 2.0 permite uso comercial, pero la model card restringe explícitamente el uso a fines de investigación y prohíbe generar contenido ilegal.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de comunidad ni de validación externa.
- No se documentan sesgos específicos ni evaluación de seguridad independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
