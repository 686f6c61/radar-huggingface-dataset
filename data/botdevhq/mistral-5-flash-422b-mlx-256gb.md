# botdevhq/Mistral-5-Flash-422B-MLX-256GB

## Resumen
Mistral 5 Flash 422B para Macs con 256 GB es una conversión en formato MLX de los pesos de Mistral 5 Flash 422B (modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview), preparada por el usuario botdevhq para su uso en Apple Silicon. El bundle conserva los 18.432 expertos enrutados del modelo original y ocupa 186,00 GiB de pesos de texto en RAM (186,01 GiB de carpeta), de modo que entra en el límite por defecto de GPU de 224 GiB de un Mac de 256 GB sin recurrir a búsqueda de pesos en SSD. El fichero es solo de texto, sin componentes multimodales.

El modelo pertenece a la familia Mistral 5 y se publica con la licencia Mistral 5 Ecosystem Open-Weight License. La conversión mantiene una equivalencia del 98,5 % de "lossless" frente a los pesos publicados por Mistral, medidos sobre 70 textos de 10 materias, 71.454 posiciones y el total de 262.144 tokens candidatos. Es relevante ahora porque permite ejecutar en当地人 hardware de Apple Silicon un modelo de escala 422B con contexto de 262.144 tokens sin decompresión ni lectura en disco, algo impracticable con pesos en safetensors estándar.

Esta ficha se basa únicamente en la información de la model card y de los metadatos de Hugging Face; no se han encontrado benchmark públicos de la conversión ni del modelo base en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | 422B (indicado en la denominacion del modelo); no se especifica el reparto exacto entre parametros densos y expertos |
| Parametros activos | No disponible en la informacion proporcionada; el nombre A24B sugiere 24B, pero no se confirma en la documentacion |
| Longitud de contexto | 262.144 tokens confirmados en pruebas con bucle de atencion de 16 bits y sin swap |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el bundle es MLX en precision alta (aprox. 186 GiB de pesos) |
| Idiomas soportados | 44 idiomas declarados: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | MLX (safetensors), ~186,00 GiB en RAM; tamano del repo 349,2 GB |

## Arquitectura y entrenamiento
La información disponible identifica el modelo base como mistralai/NemoChonk-Flash-422B-A24B-Preview y la conversión como "nemochonk", es decir, una mezcla de expertos con enrutamiento sparse, conservando los 18.432 expertos enrutados. La model card no describe la arquitectura interna del transformer ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, más allá de la mención a "three-token prediction" en las mediciones de velocidad.

La innovación principal de este bundle es la estrategia de almacenamiento de pesos: se ha reempaquetado el modelo para que la inferencia se complete en la memoria unificada del Mac sin recurrir a memoria virtual ni a lectura de expertos en SSD. Botdevhq midió una equivalencia del 98,5 % en la probabilidad del siguiente token frente a los pesos oficiales de Mistral, evaluando 71.454 posiciones sobre 262.144 token choices, lo que indica una degradación mínima derivada del formato.

## Capacidades
- Generacion de texto autoregresiva en 44 idiomas, con soporte de los principales idiomas europeos, asiaticos y arabe/farsi.
- Contexto largo efectivo de hasta 262.144 tokens, verificado con cache de atencion completo en 16 bits.
- Razonamiento y generacion de codigo, segun las pruebas realizadas con prompts de codigo Rust y textos tecnicos.
- Inference en Apple Silicon mediante MLX, con "three-token prediction" como modo de aceleracion opcional.
- Servidor local con capacidad de atender conversaciones concurrentes (8 streams de 4K probadas).
- No se documenta tool calling, function calling ni modo "thinking"; la model card no menciona capacidades multimodales y el bundle explicitamente es solo texto.
- Etiquetas de razonamiento: no confirmadas en la informacion disponible.

## Casos de uso
- Programacion asistida en local: el modelo genero codigo Rust en pruebas de 400 tokens a 34,1 tok/s base y 44,3 tok/s con three-token prediction; encaja como asistente de edicion en un IDE o pipeline local sin dependencia de la nube.
- Analisis de repositorios completos: con 262.144 tokens de contexto se pueden pasar varios ficheros grandes, logs largos o documentacion tecnica y hacer preguntas sobre el conjunto.
- Atencion al cliente multilingue: los 44 idiomas soportados y la ventana larga permiten mantener historiales extensos de conversacion en castellano, frances, aleman o arabe.
- Documentacion tecnica multiidioma: traduccion y resumen de informes largos aprovechando el contexto de 262K y el soporte para 44 idiomas.
- Servidor local multitarea: con servidor local y concurrencia de 8 streams de 4K, puede despachar varias peticiones de usuarios o agentes desde un Mac de escritorio.
- Investigacion sin cloud: ejecutar prompts de investigacion sobre corpus privados sin enviar datos a terceros, gracias a la inferencia local y a la ausencia de búsqueda en SSD.
- Automatizacion de tareas de desarrollo: generacion y revision de parches, resumenes de commits o redaccion de tests en un flujo local con `botdev run`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente publica mediciones propias de velocidad y memoria en un Mac M5 Ultra de 512 GB:

| Metrica | Valor |
|---|---|
| Velocidad base (prompt de codigo Rust, 400 tokens) | 34,1 tok/s |
| Velocidad con three-token prediction (mismo prompt) | 44,3 tok/s |
| Mediana con three-token prediction (3 prompts de codigo) | 43,4 tok/s (44,3 / 43,4 / 39,2) |
| Mediana sin prediccion (3 prompts, codigo y redaccion tecnica) | 34,1 tok/s (34,1 / 34,0 / 34,1) |
| Lectura inicial de prompt (~4.283 tokens) | 1.101,7 / 1.100,5 / 1.099,9 tok/s (mediana ~1.100 tok/s) |
| Throughput agregado con 8 streams concurrentes de 4K | 43,6 tok/s con 191,56 GiB de GPU pico y 0 swap |
| Memoria adicional con contexto 262K y three-token prediction | 191,20 GiB wired (190,29 GiB GPU) |
| Equivalencia con pesos originales | 98,5 % de lossless sobre 71.454 posiciones |
| Repositorio | 349,2 GB (pesos de texto 186,00 GiB) |

## Requisitos de hardware
- Memoria: los pesos de texto ocupan 186,00 GiB en RAM; la model card indica que cabe en el límite por defecto de 224 GiB de GPU de un Mac de 256 GB sin swap en las mediciones realizadas con contexto moderado.
- Contexto 262K: requiere entorno de 512 GB (se probo en M5 Ultra de 512 GB); con three-token prediction el pico fue de 191,20 GiB extra, lo que deja margen bajo el tope de 224 GiB de un Mac de 256 GB, aunque el autor aclara que no lo ha confirmado en una maquina fisica de 256 GB.
- GPU recomendadas: Apple M5 Ultra (equipo usado en las mediciones); el bundle no esta pensado para GPUs NVIDIA y requiere Apple Silicon con MLX.
- No cabe en tarjetas consumer (RTX 4090, etc.) ni en Macs de 64/128 GB: la huella de 186 GiB de pesos lo descarta fuera de sistemas con 256 GB o mas de memoria unificada.
- Despliegue: libreria MLX y la herramienta botdev (`botdev run`), que ofrece servidor local con ajuste automatico de contexto segun memoria libre y numero de chats.
- Latencia y throughput: ~34 tok/s base y ~44 tok/s con three-token prediction en M5 Ultra; primera lectura de prompt ~1.100 tok/s.
- Requiere acceso al repo de 349,2 GB para descargar el bundle MLX.

## Comparativa con modelos similares
No disponible: la model card no cita alternativas comparables (ni modelos Mistral de la misma familia publicados con datos de benchmark, ni conversiones de terceros con resultados equivalentes). Las unicas referencias disponibles son los pesos oficiales de Mistral (mistralai/NemoChonk-Flash-422B-A24B-Preview), frente a los cuales esta conversion mantiene el 98,5 % de equivalencia, y la restriccion de memoria es la unica diferencia documentada.

## Limitaciones y advertencias
- Solo texto: el bundle no incluye pesos multimodales, por lo que no puede procesar imagenes ni audio.
- Restricciones de licencia: la licencia Mistral 5 Ecosystem Open-Weight License exige revisar las secciones 2 y 3 si se ofrecen servicios gestionados del modelo o si el grupo supera los 1.000 millones de dosis? No: si el grupo supera los 1.000 millones de dolares de ingresos en 12 meses consecutivos, puede requerirse una licencia separada (contacto en mistral.ai/contact/).
- Equivalencia imperfecta: la conversion preserva el 98,5 % de "lossless"; puede haber pequenas diferencias en probabilidades de siguiente token frente a los pesos oficiales, especialmente en tareas de codigo, donde el autor recomienda probar con bugs propios.
- Memoria: 186 GiB de pesos requiere 256 GB como minimo practico; el propio autor no ha confirmado el ajuste en un Mac fisico de 256 GB con contexto 262K.
- Sin benchmarks: no hay datos de evaluacion estandar (MMLU, HumanEval, GSM8K) que permitan comparar calidad con otros modelos; las unicas cifras son de velocidad y memoria.
- Sin garantia de soporte oficial: es una conversion de terceros dentro de la libreria MLX; la licencia obliga a mantener atribucion a Mistral y la licencia incluida en el repo.
- Riesgo de alucinacion y sesgos: no se documentan, pero al tratarse de un LLM de gran tamano es previsible; no hay evaluaciones de sesgo en la informacion disponible.
- No se describen capacidades de tool calling, function calling ni agentes, por lo que no conviene integrarlo en pipelines que dependan de esas funciones sin validacion previa.

## Enlaces
- Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Flash-422B-MLX-256GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de instalacion en Mac: https://bot.dev/local
- Contacto de licencia comercial: https://mistral.ai/contact/
- Licencia incluida en el repo: LICENSE.md (referenced en la model card)
