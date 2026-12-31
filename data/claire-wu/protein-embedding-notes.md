# claire-wu/protein-embedding-notes

## Resumen

`claire-wu/protein-embedding-notes` es un repositorio de Hugging Face presentado por su autora como un "encoder de proteinas pequeno de referencia para experimentos de representacion de secuencias". Segun la propia model card, se trata de un fixture ficticio: no se entreno ni se publico ningun modelo derivado, y el modelo real subyacente es el checkpoint upstream `facebook/esm2_t6_8M_UR50D`, propiedad de su publicador original.

El interes tecnico del repositorio es, por tanto, el del modelo base que referencia: ESM-2 (Evolutionary Scale Modeling 2), un transformer de 8 millones de parametros y 6 capas disenado para generar embeddings de secuencias de proteinas a partir de aminoacidos (vocabulario UR50D). Es relevante en bioinformatica porque permite extraer representaciones densas de proteinas para tareas downstream (prediccion de estructura, anotacion funcional, clustering) sin necesidad de GPU de gran capacidad.

La ficha se centra en lo disponible en el repositorio y en su modelo base; todos los datos que no aparecen en la informacion proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ESM-2) |
| Parametros totales | 8 millones (modelo base `esm2_t6_8M_UR50D`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | no disponible en la informacion proporcionada; la model card remite a la licencia del modelo upstream |
| Formato de pesos | no disponible |
| Modelo base declarado | `facebook/esm2_t6_8M_UR50D` (tag `base_model:biohub/esm2_t6_8M_UR50D`) |
| Tipo de tarea | Extraccion de embeddings de proteinas |
| Descargas / likes en el repo | 0 / 0 |
| Fecha de creacion / actualizacion | 2026-12-09 / 2026-12-29 |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura propia. Lo unico documentado es que se trata de un "encoder de proteinas pequeno" basado en `facebook/esm2_t6_8M_UR50D`, un transformer encoder de 6 capas y 8 millones de parametros con tokenizador UR50D (vocabulario de aminoacidos). La model card aclara explicitamente que no se entreno ni publico ningun modelo derivado: es un fixture ficticio, y el modelo real corresponde al checkpoint original de Facebook.

No hay informacion en la fuente sobre datos de entrenamiento (corpus de secuencias, numero de tokens), proceso de evaluacion, RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Tampoco se declara ningun procedimiento de fine-tuning sobre el prefijo `biohub/`.

## Capacidades

- Generacion de embeddings de secuencias de proteinas (representaciones vectoriales por proteina o por residuo).
- Modelo de solo codificacion (encoder), no de generacion de texto ni de lenguaje natural.
- Uso tipico como extractor de caracteristicas para tareas downstream de bioinformatica.
- No se informa de soporte de tool calling, function calling ni agentes.
- No se informa de capacidades multilingues.
- No se informa de vision, audio ni modo de razonamiento.

## Casos de uso

- Extraccion de embeddings de proteinas para busqueda por similitud y clustering funcional: usar el encoder como modelo congelado para vectorizar secuencias y construir indices vectoriales sobre grandes bases de proteinas.
- Clasificacion de familias proteicas: congelar el encoder y entrenar solo una cabeza ligera (por ejemplo, regresion logistica) por encima de los embeddings, reduciendo coste computacional.
- Prediccion de propiedades de residuos (localizacion subcelular, solubilidad): los embeddings por token sirven como entrada a modelos supervisados pequenos.
- Preprocesamiento en pipelines de bioinformatica: componente de bajo coste dentro de un flujo que consume secuencias FASTA y produce representaciones para etapas posteriores.
- Baseline de referencia en experimentos academicos: comparar representaciones de una arquitectura nueva frente a un encoder ESM-2 de 8 M de parametros.
- Prototipado en equipos con recursos limitados: al ser un modelo pequeno, es viable para experimentos de investigacion en entornos CPU o de una sola GPU domestica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por tamano (8 M de parametros), es esperable que reduzca la memoria de una GPU consumer, pero no se aporta cifra.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponibles; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `claire-wu/protein-embedding-notes` | 8 M (modelo base) | no disponible | no disponible | Repositorio Hugging Face, 0 descargas | Fixture ficticio, sin modelo derivado |
| `facebook/esm2_t6_8M_UR50D` | 8 M | no disponible | no disponible | Hugging Face (upstream) | Modelo base real referenciado |
| `biohub/esm2_t6_8M_UR50D` | 8 M | no disponible | no disponible | Tag de modelo base declarado | Referencia en los tags del repo, sin detalles |
| Otros encoders de proteinas (p. ej. familias ESM-2 de mayor tamano) | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card declara explicitamente que el repositorio es un fixture ficticio: no hay modelo derivado ni pesos propios. No debe tratarse como un checkpoint entrenado.
- La licencia no figura en la informacion proporcionada; la propia model card remite a la licencia y condiciones de acceso del modelo upstream.
- Al ser un modelo de secuencias de proteinas, no es un modelo de lenguaje natural y no genera texto.
- Se desconoce la longitud de contexto efectiva y las limitaciones de entrada.
- No hay informacion sobre sesgos, tasas de alucinacion, limitaciones de idioma ni evaluaciones de produccion.
- El repositorio es de 0 descargas, 0 likes y actualizacion reciente (2026-12-29); la madurez y mantenimiento no estan verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/claire-wu/protein-embedding-notes
- Modelo base upstream: https://huggingface.co/facebook/esm2_t6_8M_UR50D
- Archivos del modelo base: https://huggingface.co/facebook/esm2_t6_8M_UR50D/tree/main
