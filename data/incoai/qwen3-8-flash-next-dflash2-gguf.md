# incoai/Qwen3.8-Flash-Next-DFlash2-GGUF

## Resumen

Qwen3.8-Flash-Next-DFlash2-GGUF es un repositorio de conversiones GGUF de `incoai/Qwen3.8-Flash-Next-DFlash2`, el modelo borrador (draft model) de DFlash 2 para el modelo objetivo Qwen3.8-Flash-Next, publicado por incoai bajo licencia Apache 2.0. No es un modelo de lenguaje autonomo: funciona dentro de un servidor de decodificacion especulativa y genera tokens candidatos que el modelo objetivo verifica.

DFlash 2 es un drafter de difusion por bloques que predice un bloque completo de tokens en una sola pasada, conserva los mejores candidatos en cada posicion y usa un selector ligero para trazar una ruta coherente entre ellos. Dos convoluciones dinamicas de dos tomas en el backbone evitan que el borrador pierda calidad hacia el final del bloque. La decodificacion es sin perdidas: en modo greedy la salida coincide exactamente con la del modelo objetivo y en muestreo se preserva su distribucion.

Su relevancia practica es inmediata para quien sirva Qwen3.8-Flash-Next en local con llama.cpp: el repositorio ofrece pesos de 362 MB (Q4_K_M) a 1,22 GB (BF16), con hasta 4,20 tokens aceptados por paso de verificacion en las pruebas del autor, lo que reduce de forma apreciable la latencia de decodificacion sin cambiar la calidad de la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusion por bloques (block-diffusion) con selector de ruta candidata y convoluciones dinamicas de dos tomas (draft model para decodificacion especulativa) |
| Parametros totales | 603.065.600 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en difusion por bloques: en lugar de generar tokens uno a uno, predice un bloque entero en una pasada, mantiene los mejores candidatos en cada posicion y un selector ligero elige una trayectoria coherente. Las convoluciones dinamicas de dos tomas del backbone mitigan la degradacion del borrador hacia el final del bloque, un problema habitual en drafters paralelos. El resultado es una decodificacion sin perdidas respecto al modelo objetivo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los pesos publicados en este repositorio son conversiones GGUF del checkpoint original `incoai/Qwen3.8-Flash-Next-DFlash2`, no un reentrenamiento. La integracion en llama.cpp llego con la build b11822 (22 de octubre de 2026) y el autor verifico el archivo BF16 con la build b13721, usando el tipo de especulacion `draft-dflash`.

## Capacidades

- Generacion de tokens candidatos en paralelo por bloques para acelerar la inferencia del modelo objetivo Qwen3.8-Flash-Next.
- Decodificacion sin perdidas: coincidencia exacta con la salida greedy del modelo objetivo y preservacion de la distribucion en muestreo.
- Seleccion de ruta coherente entre los mejores candidatos por posicion mediante un selector ligero.
- Uso como modelo borrador dentro de un servidor de decodificacion especulativa (llama-server con `--spec-type draft-dflash`).
- Flujo de trabajo orientado a sesiones de agente de codigo, segun los prompts de evaluacion empleados por el autor.
- No es un modelo autonomo: no genera texto por si mismo ni soporta tool calling, agentes, vision, audio ni capacidades multilingues propias.

## Casos de uso

- Aceleracion de inferencia local de Qwen3.8-Flash-Next en llama.cpp: se carga el GGUF del borrador junto al modelo objetivo cuantizado (por ejemplo UD-Q4_K_XL) con `--spec-type draft-dflash` y `--spec-draft-n-max 7`, reduciendo la latencia de decodificacion sin alterar la salida.
- Servidores de desarrollo en equipos de sobremesa: con el archivo Q4_K_M de 362 MB el borrador apenas anade consumo de memoria, por lo que cabe en GPU de consumo junto al modelo objetivo cuantizado.
- Evaluacion de pipelines de agentes de codigo: el autor midio la aceptacion sobre los primeros turnos de 16 sesiones publicas de coding agents, un escenario representativo de este tipo de carga.
- Generacion de codigo asistida por IA en local: la decodificacion especulativa mantiene la calidad del modelo objetivo (greedy identico) mientras acorta el tiempo por token en respuestas largas.
- Integracion en entornos de CI o pruebas de regresion: al ser sin perdidas, el borrador puede activarse o desactivarse sin cambiar el resultado determinista de la generacion, lo que facilita comparativas A/B de rendimiento.
- Prototipado de infraestructura de serving: permite probar decodificacion especulativa en llama.cpp con un borrador pequeno antes de valorar despliegues con motores alternativos como vLLM o TGI.

## Benchmarks y rendimiento

Evaluacion publicada por el autor (modelo objetivo `unsloth/Qwen3.8-Flash-Next-GGUF:UD-Q4_K_XL`, llama.cpp b13721, greedy, 7 tokens de borrador por paso, maximo 200 tokens nuevos, primeros turnos de 16 sesiones publicas de coding agents):

| Borrador GGUF | Longitud de aceptacion media |
|---|---:|
| BF16 | 4,20 |

La longitud de aceptacion se define como la media por peticion de tokens de finalizacion dividida entre pasos de verificacion; cuanto mayor, mejor. El autor advierte que otras model cards de GGUF usan prompts distintos y sus cifras no son comparables con esta. Las evaluaciones completas del checkpoint base estan en la model card principal del draft model.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,36 GB en Q4_K_M, 0,43 GB en Q5_K_M, 0,51 GB en Q6_K, 0,65 GB en Q8_0 y 1,22 GB en BF16, ademas de la memoria del modelo objetivo, que domina el consumo total.
- Cabe en cualquier GPU de consumo junto a un modelo objetivo cuantizado en 4 bits, incluidas tarjetas con 8-12 GB de VRAM; no se especifican modelos concretos recomendados en la informacion disponible.
- Despliegue mediante llama-server de llama.cpp (build b11822 o superior; el autor probo BF16 con b13721) con `--spec-type draft-dflash` y `--spec-draft-n-max 7`.
- Para otros motores, el autor remite al blog de inco.ai; no se detallan en la model card.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; la metrica disponible es la longitud de aceptacion de 4,20 tokens por paso de verificacion en la configuracion de evaluacion citada.

## Comparativa con modelos similares

No se proporcionan datos de otros borradores o modelos en la informacion disponible, por lo que la comparativa numerica queda como no disponible. A nivel descriptivo, este repositorio se diferencia de los borradores autoregresivos clasicos en que predice bloques completos en una pasada (difusion por bloques) y es compatible con llama.cpp desde la build b11822.

| Aspecto | Qwen3.8-Flash-Next-DFlash2-GGUF | Borradores comparables |
|---|---|---|
| Parametros | 603 millones | no disponible |
| Estrategia | Difusion por bloques con selector de ruta | no disponible |
| Cuantizaciones | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Motor | llama.cpp | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: sin un modelo objetivo y un servidor de decodificacion especulativa que lo orqueste, los pesos no generan texto util.
- Solo es valido para el modelo objetivo Qwen3.8-Flash-Next; no se documenta compatibilidad con otros modelos.
- Requiere una version reciente de llama.cpp (b11822 o superior); en versiones anteriores no existe soporte para `draft-dflash`.
- Los datos de evaluacion provienen de un unico escenario (16 sesiones de agentes de codigo, greedy, 7 tokens de borrador, 200 tokens nuevos) y no son extrapolables a todas las cargas ni comparables con las cifras de otras model cards del mismo autor.
- La longitud de aceptacion depende del prompt y del modelo objetivo; un valor bajo puede hacer que la decodificacion especulativa no aporte ganancia o incluso aumente el coste de verificacion.
- No se documentan sesgos, idiomas soportados ni comportamiento en contextos largos para este borrador; al ser sin perdidas, la calidad final la determina el modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar tambien las condiciones del modelo objetivo Qwen3.8-Flash-Next.
- El repositorio se actualiza con frecuencia (ultima actualizacion el 26 de diciembre de 2026); conviene fijar una revision concreta en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2-GGUF
- Checkpoint original del draft model: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF del modelo objetivo usado en la evaluacion: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
- Release de llama.cpp b11822: https://github.com/ggml-org/llama.cpp/releases/tag/b11822
