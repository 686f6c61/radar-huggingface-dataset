# beileng/rewrite3-27b-iq3xs

## Resumen

rewrite3-27B es un modelo de lenguaje de 27.320.697.856 parámetros (unos 27,3 mil millones) derivado de Qwen/Qwen3.8-27B y ajustado específicamente para la reescritura de novelas web en chino. Lo publica el usuario beileng en Hugging Face, y el repositorio reseñado aquí es la variante cuantizada IQ3_XS en formato GGUF (12,2 GB de pesos, 24,6 GB de tamaño total del repositorio). El objetivo del modelo es convertir borradores degradados generados por IA o por autores inexpertos en texto fluido, con estilo personal del autor y sin copia literal del original.

El enfoque técnico combina tres piezas: un ajuste fino con cadenas de razonamiento especializadas en reescritura, la integración de un discriminador externo ("JEVnovel", un modelo de puntuación por frases de 0,8B que estima la probabilidad de que una frase suene a texto generado por IA) para guiar la reescritura, y un módulo de predicción multi-token (MTP) afinado para acelerar la decodificación especulativa. La variante IQ3_XS presentada aquí es una cuantización de 3 bits con receta de cuantización dinámica tipo Unsloth, pensada para despliegues locales con poca VRAM.

Resulta relevante ahora porque el autor publica un ecosistema completo (backend de reescritura en GitHub, versiones FP8/NVFP4/BF16/IQ4_XS/Q8_0/Q4_K_M/Q3_K_M) que hace viable la reescritura asistida por IA de novelas web chinas en producción, con evaluación cuantitativa del "sabor a IA" y límites estrictos de copia literal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.8-27B con módulo MTP (predicción multi-token) para decodificación especulativa; no se especifica si es MoE |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de despliegue con llama-server); el modelo base no se cita en la información disponible |
| Tipos de cuantización | IQ3_XS (este repositorio, GGUF, 12,2 GB); el autor publica además BF16 (54,7 GB), Q8_0 (29,0 GB), FP8 W8A8 (35,9 GB), NVFP4 W4A4 (19,7 GB), IQ4_XS (14,4 GB), Q4_K_M (17,0 GB) y Q3_K_M (13,7 GB) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; también existen versiones en safetensors (BF16/FP8/NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se ajusta finamente para la tarea de reescritura de novelas web en chino. La model card destaca tres pilares de entrenamiento: una cadena de razonamiento especializada en reescritura para mejorar la generalización, un discriminador externo en bucle (JEVnovel, modelo de 0,8B entrenado con pares de texto "muy IA" frente a "muy humano") que orienta la selección de candidatos, y el ajuste del módulo MTP para decodificación especulativa con el fin de aumentar los tokens por segundo.

La cuantización IQ3_XS sigue la receta v2 (actualizada el 21 de noviembre de 2026), con un reparto dinámico de bits orientado a proteger tensores sensibles, similar al usado por Unsloth. El repositorio incluye la cabeza MTP incrustada en el propio GGUF (tensores `blk.32.nextn.*`), por lo que no hace falta un modelo borrador separado para la decodificación especulativa en llama.cpp.

## Capacidades

- Generación y reescritura de texto narrativo en chino: orientada a novelas web, con control de longitud y de grado de reescritura.
- Cadena de razonamiento específica para reescritura (etiquetas think) que separa el análisis del resultado final.
- Discriminación de estilo "sabor a IA" mediante el discriminador JEVnovel externo, que el backend utiliza para puntuar frases y filtrar.
- Decodificación especulativa nativa mediante el módulo MTP incluido en los pesos.
- Restricción de copia literal: el proceso está configurado con el límite de no reproducir más de 15 caracteres consecutivos del original.
- Integración con agentes/backend: el proyecto bei-leng/rewrite expone localización de cuerpo de novela (`locate`), puntuación JEV por frases, interfaz web, plugin para SillyTavern y API HTTP.
- Multilingüe: solo chino (`zh`).
- No se documentan capacidades de visión, audio, tool calling genérico ni function calling fuera del ecosistema de reescritura.

## Casos de uso

- Reescritura de borradores generados por IA en novelas web: el modelo recibe un capítulo con "sabor a IA" y devuelve una versión reformulada con estructura y léxico más humanos, controlada por el límite de 15 caracteres de copia literal.
- Asistencia a autores en plataformas de publicación china: a través del backend bei-leng/rewrite, un autor sube su texto y recibe una versión pulida con control de longitud y de grado de desvío respecto al original (métrica de "脱稿度").
- Integración en el ecosistema SillyTavern: el autor ofrece un plugin de conexión directa, útil para quienes escriben ficción interactiva con prompts en chino y necesitan suavizar el estilo generado.
- Servicio de reescritura como API: el backend expone un puerto HTTP que permite integrar la reescritura en editores o CMS de ficción.
- Despliegue en máquinas locales de 16 GB: la versión IQ4_XS (14,4 GB) o la IQ3_XS (12,2 GB) permiten ejecutar el modelo en GPUs consumer con 8k de contexto, ideal para autores sin acceso a servidores grandes.
- Aceleración de pipelines de edición con decodificación especulativa: el MTP incluido y la carga con `--spec-type draft-mtp --spec-draft-n-max 3` en llama.cpp aceleran la generación respecto a decodificación estándar.
- Filtrado de calidad editorial: el discriminador JEVnovel (0,8B) puntúa frases del texto reescrito; un umbral por debajo de 0,08 se considera "limpio", entre 0,08 y 0,12 es rango normal, y a partir de 0,2 el texto suena a IA.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una misma batería de 6 prompts, con KV cache en bf16 en todos los casos. La métrica JEV (cuanto más baja, mejor), "脱稿度" (proporción de ventanas de 5 caracteres que no aparecen en el original, cuanto más alta, mejor), y la longitud de la copia literal más larga y total (cuanto más bajas, mejor):

| Formato | JEV medio ↓ | 脱稿度 ↑ | Copia literal máxima (caracteres) ↓ | Copia literal total ↓ | Longitud media del texto | Muestras sobredimensionadas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

Notas: la variante IQ3_XS (la de este repositorio) no aparece en dicha tabla; el autor indica que las cuantizaciones de 3 y 4 bits (Q3_K_M, Q4_K_M, IQ3_XS) están pendientes de evaluación. Tampoco se coloca BF16 en esta tabla porque se usa como referencia de calidad y no se corrió con esos 6 prompts. El autor concluye un orden FP8 > IQ4_XS > NVFP4.

## Requisitos de hardware

- Inferencia en GGUF IQ3_XS: pesos de 12,2 GB; el despliegue del autor usa `-c 16384 --n-gpu-layers 99`, lo que exige unos 16 GB de VRAM si se quiere el modelo completo en GPU más el KV cache.
- IQ4_XS (14,4 GB) está pensado para "16 GB de VRAM con 8k de contexto", según el propio autor.
- Q4_K_M (17,0 GB) no cabe en 16 GB, según las notas del autor; se recomienda IQ4_XS en ese caso.
- Q3_K_M (13,7 GB) deja margen en tarjetas de 16 GB.
- FP8 (35,9 GB) y NVFP4 (19,7 GB) requieren GPUs de clase servidor (A100/H100 o similar; NVFP4 exige arquitectura Blackwell según el autor).
- BF16 (54,7 GB) requiere múltiples GPUs o una GPU con > 64 GB.
- Opciones de despliegue: llama.cpp (llama-server versión nightly b12374 o superior para GGUF con MTP) y vLLM (para BF16/FP8/NVFP4).
- Aceleración: `--spec-type draft-mtp --spec-draft-n-max 3` en llama.cpp.
- Rendimiento: el autor reporta 41 s de tiempo medio para IQ4_XS, 43 s para NVFP4 y 71 s para FP8 en su máquina de referencia con 6 prompts. No se proporcionan tokens por segundo por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---:|---|---|
| rewrite3-27B IQ3_XS (este) | 27,3B | 16.384 (en ejemplo de despliegue) | chino | Apache 2.0 | Ajustado para reescritura de novelas web; MTP incluido; IQ3_XS 12,2 GB |
| rewrite3-27B IQ4_XS | 27,3B | igual que el anterior | chino | Apache 2.0 | Mejor equilibrio calidad/velocidad según el autor; 14,4 GB |
| rewrite3-27B FP8 | 27,3B | igual que el anterior | chino | Apache 2.0 | Mejor JEV (0,0966) y máxima "脱稿度" (0,844); 35,9 GB |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible en la información proporcionada | no disponible en la información proporcionada | Apache 2.0 | Modelo base; no ajustado para reescritura de novelas web |

No se han encontrado en la información disponible otros modelos directamente comparables de reescritura de novelas web en chino.

## Limitaciones y advertencias

- El modelo está especializado únicamente en chino; no se le atribuye capacidad multilingüe ni se han documentado evaluaciones en otros idiomas.
- La cuantización IQ3_XS (3 bits) no ha sido evaluada por el autor en la tabla de benchmarks JEV; los datos de JEV se refieren a FP8, IQ4_XS y NVFP4, por lo que el rendimiento exacto en esta variante concreta es desconocido.
- Se observa el fenómeno de "alargar el texto para intercambiar longitud" en algunas muestras; el autor recomienda fijar la longitud deseada en el prompt para evitarlo.
- La copia literal máxima registrada en los benchmarks es de 25 a 31 caracteres consecutivos, por encima del límite duro de 15 caracteres que el proyecto se impone, lo que indica que el límite no siempre se cumple sin control posterior.
- Dependencia de un discriminador externo (JEVnovel, 0,8B) para guiar la calidad; los resultados dependen de que el backend bei-leng/rewrite esté desplegado y correctamente configurado.
- La versión GGUF requiere llama.cpp nightly b12374 o posterior para cargar el MTP correctamente; versiones más antiguas no funcionarán.
- La versión NVFP4 requiere GPU con arquitectura Blackwell, según el autor.
- Licencia Apache 2.0, permisiva, pero el autor no documenta restricciones adicionales; conviene revisarla si se redistribuye el modelo derivado.
- El README del repositorio ha sido redactado con ayuda del propio modelo, lo que introduce sesgo editorial en la presentación de la calidad (el autor lo declara explícitamente al inicio).
- Riesgo de alucinación en la generación de contenido narrativo: no se documenta ningún mecanismo de verificación factual más allá del propio modelo; para uso en ficción el riesgo es bajo, pero para prompts factuales sería alto.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/beileng/rewrite3-27b-iq3xs
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Versión BF16: https://huggingface.co/beileng/rewrite3-27b-bf16
- Versión Q8_0: https://huggingface.co/beileng/rewrite3-27b-q8_0
- Versión FP8: https://huggingface.co/beileng/rewrite3-27b-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Versión IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Versión Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km
- ModelScope (espejo de versiones): https://modelscope.cn/models/alkaid55555
