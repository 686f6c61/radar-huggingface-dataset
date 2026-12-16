# flintglass/PrismGraphQL-4B-GGUF

## Resumen

PrismGraphQL-4B-GGUF es la distribucion en formato GGUF del modelo PrismGraphQL-4B, desarrollado por el usuario flintglass. Se trata de un modelo de lenguaje de 4.205.751.296 parametros especializado en la generacion y manipulacion de GraphQL para APIs y backends, afinado a partir de un corpus propio denominado PrismGraphQL-Hard-Corpus. Su proposito es resolver tareas de escritura de consultas, mutaciones y esquemas GraphQL con alta tasa de validez sintactica.

El modelo se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y esta orientado a inferencia local mediante llama.cpp y Ollama. La model card reporta un 88,40 por ciento de All-3-Fixture Pass@1 (una mejora de 47,80 puntos respecto al modelo base) y un 96,00 por ciento de Schema-Valid sobre el corpus de evaluacion del autor.

Es relevante ahora porque cubre un nicho concreto (GraphQL para backends) con un tamano de 4B que cabe en GPUs de consumo, y porque la distribucion GGUF facilita su despliegue en entornos locales y contenedores sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer, segun el pipeline text-generation) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base esta en flintglass/PrismGraphQL-4B |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se especifica si es un transformer denso, el numero de capas, la dimension de atencion ni el mecanismo de atencion empleado. El pipeline declarado es text-generation y el modelo base es flintglass/PrismGraphQL-4B, del que esta ficha solo cubre la version cuantizada en GGUF.

El entrenamiento se realizo sobre el dataset flintglass/PrismGraphQL-Hard-Corpus, un corpus propio del autor orientado a tareas GraphQL de dificultad alta. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica metrica de entrenamiento reportada es la mejora de 47,80 puntos en All-3-Fixture Pass@1 respecto al modelo base.

## Capacidades

- Generacion de texto en ingles orientada a GraphQL: consultas, mutaciones, fragmentos y esquemas.
- Generacion de codigo para APIs y backends, con enfasis en la validez sintactica del esquema (96,00 por ciento Schema-Valid reportado).
- Razonamiento multi-paso limitado al dominio de GraphQL, segun el corpus de evaluacion del autor.
- Conversacion multi-turno (el repo incluye el tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidad multilingue no documentada: el modelo declara unicamente ingles.

## Casos de uso

- Generacion de consultas GraphQL en editores y asistentes de IDE: el modelo puede autocompletar queries y mutations a partir de una descripcion en lenguaje natural, con una tasa de validez de esquema del 96,00 por ciento que reduce el ciclo de correccion manual.
- Validacion y reparacion de consultas existentes: dado un esquema GraphQL y una query invalida, el modelo puede reescribirla para que cumpla el esquema, lo que resulta util en pipelines de revision de codigo.
- Documentacion automatica de APIs GraphQL: a partir de un esquema, el modelo puede generar descripciones de campos, tipos y ejemplos de uso para portales de desarrolladores.
- Asistencia en migraciones de esquemas: el modelo puede proponer transformaciones de queries cuando cambia un tipo o un campo, gracias a su entrenamiento sobre un corpus de tareas GraphQL de dificultad alta.
- Prototipado de backends: en entornos de desarrollo local con Ollama o llama.cpp, el modelo puede generar resolvers y definiciones de esquema como punto de partida para un servicio.
- Educacion y formacion en GraphQL: el modelo puede explicar consultas y proponer ejercicios, aunque su alcance se limita al ingles y al dominio GraphQL.
- Integracion en herramientas CLI: al ser un GGUF de 2,55 GB en Q4_K_M, puede ejecutarse en portatiles y usarse como asistente de linea de comandos para tareas GraphQL.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, medidos sobre el corpus propio del autor:

| Metrica | Valor | Contexto |
|---|---|---|
| All-3-Fixture Pass@1 | 88,40 % | Sobre flintglass/PrismGraphQL-Hard-Corpus; +47,80 puntos frente al modelo base |
| Schema-Valid | 96,00 % | Sobre el mismo corpus |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores proceden de un corpus propio del autor y no son directamente comparables con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 a 4 GB con la cuantizacion Q4_K_M (archivo de 2,55 GB), mas el overhead de la ventana de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/PrismGraphQL-4B-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de informacion sobre modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo se posiciona como un 4B especializado en GraphQL bajo licencia Apache-2.0 y distribuido en GGUF, lo que lo hace comparable en tamano y formato de despliegue a otros modelos de 4B cuantizados, pero no hay metricas publicadas que permitan establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| PrismGraphQL-4B-GGUF | 4.205.751.296 | no disponible | Apache-2.0 | GGUF | Solo corpus propio del autor |
| Alternativas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento se limita a un corpus propio en ingles orientado a GraphQL, lo que puede sesgar las respuestas hacia ese dominio.
- Riesgo de alucinacion: como todo modelo generativo, puede producir consultas o esquemas plausibles pero incorrectos; la tasa de Schema-Valid del 96,00 por ciento implica que aproximadamente 1 de cada 25 salidas no cumple el esquema en la evaluacion del autor.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas con esquemas muy extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats para produccion: las metricas publicadas provienen de un corpus propio del autor y no de benchmarks independientes; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por terceros. La unica cuantizacion disponible es Q4_K_M, lo que limita el ajuste de precision frente a otras opciones.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/flintglass/PrismGraphQL-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGraphQL-4B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
