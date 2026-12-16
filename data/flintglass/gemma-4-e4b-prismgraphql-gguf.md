# flintglass/Gemma-4-E4B-PrismGraphQL-GGUF

## Resumen

Gemma-4-E4B-PrismGraphQL-GGUF es la version cuantizada en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismGraphQL, un ajuste fino del modelo base Gemma-4-E4B orientado a la generacion de GraphQL para APIs y backends. Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta disenado para ejecutarse en llama.cpp y Ollama, con una unica cuantizacion disponible (Q4_K_M, 4,94 GB).

El modelo parte de un backbone Gemma-4-E4B de aproximadamente 7.463 millones de parametros segun los metadatos del Hub, ajustado sobre el dataset flintglass/PrismGraphQL-Hard-Corpus. Segun la model card, alcanza un 89,00 % de All-3-Fixture Pass@1 (+24,40 puntos respecto al modelo base) y un 95,60 % de Schema-Valid en ese corpus, lo que lo hace relevante para tareas de generacion de consultas GraphQL con validez de esquema.

Su interes practico radica en que ofrece un modelo especializado en GraphQL con licencia permisiva (Apache-2.0), empaquetado para despliegue local y compatible con endpoints tipo OpenAI mediante llama.cpp u Ollama, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada, 4,94 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Gemma-4-E4B ni el proceso de ajuste fino mas alla de indicar que se entreno sobre el dataset flintglass/PrismGraphQL-Hard-Corpus. El modelo se presenta como un ajuste fino especializado en generacion de GraphQL para APIs y backends, y los metadatos del Hub indican un total de 7.463.013.674 parametros.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica innovacion declarada es el resultado de especializacion: una mejora de +24,40 puntos en All-3-Fixture Pass@1 frente al modelo base en el corpus de evaluacion.

## Capacidades

- Generacion de texto orientada a GraphQL: consultas, mutaciones y esquemas para APIs y backends.
- Generacion con validez de esquema: la model card reporta un 95,60 % de Schema-Valid en el corpus de evaluacion.
- Soporte de conversacion (tag conversational en los metadatos del Hub).
- Compatibilidad con endpoints tipo OpenAI (tag endpoints_compatible).
- Ejecucion local mediante llama.cpp y Ollama.
- Capacidades multilingues: solo ingles declarado.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de consultas GraphQL en desarrollo backend: el modelo produce consultas y mutaciones ajustadas al esquema del corpus de entrenamiento, con una tasa declarada de validez de esquema del 95,60 %, lo que reduce el ciclo de correccion manual en el editor.
- Asistente de codigo para APIs GraphQL en el IDE: al ejecutarse en local via Ollama o llama.cpp, puede integrarse en extensiones de editor para autocompletar resolvers y consultas sin enviar codigo a servicios externos.
- Generacion de esquemas y tipos GraphQL: util para prototipar definiciones de tipos y esquemas a partir de descripciones en lenguaje natural, dado su ajuste sobre un corpus especifico de GraphQL.
- Automatizacion de pruebas de contrato de API: el modelo puede generar fixtures y consultas de prueba que se validan contra el esquema, aprovechando la metrica All-3-Fixture Pass@1 reportada.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF Apache-2.0 ejecutable en local, encaja en pipelines donde el codigo de la API no puede salir de la infraestructura propia.
- Servicio de generacion de GraphQL con API compatible con OpenAI: los tags endpoints_compatible y llama-cpp permiten exponer el modelo tras un servidor local y consumirlo desde clientes que ya usan la interfaz de OpenAI.
- Educacion y documentacion tecnica: generacion de ejemplos de consultas GraphQL comentadas para documentacion de APIs, en ingles.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| All-3-Fixture Pass@1 | 89,00 % | +24,40 pts vs modelo base |
| Schema-Valid | 95,60 % | — |

Los datos provienen de la model card y se evaluan sobre flintglass/PrismGraphQL-Hard-Corpus. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (4,94 GB de pesos) mas overhead de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer con 8 GB o mas de VRAM.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/Gemma-4-E4B-PrismGraphQL-GGUF:Q4_K_M`) y servidores compatibles con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia cuantitativa es el modelo base flintglass/Gemma-4-E4B-PrismGraphQL, frente al cual este ajuste mejora en +24,40 puntos de All-3-Fixture Pass@1.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismGraphQL-GGUF | 7.463.013.674 | no disponible | 89,00 % All-3-Fixture Pass@1; 95,60 % Schema-Valid | Apache-2.0 | GGUF en Hugging Face |
| Gemma-4-E4B-PrismGraphQL (base del ajuste) | no disponible | no disponible | 24,40 pts menos en All-3-Fixture Pass@1 | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo generativo de codigo, puede producir consultas GraphQL sintacticamente validas pero semanticamente incorrectas respecto al esquema real.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para esquemas GraphQL extensos.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial con atribucion y avisos de licencia.
- Caveats para produccion: solo se publica una cuantizacion (Q4_K_M), lo que limita el ajuste de precision frente a rendimiento; el modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay evidencia comunitaria de uso en produccion; los benchmarks reportados son del autor y sobre su propio corpus, sin evaluacion independiente.
- El modelo esta especializado en GraphQL: su rendimiento en tareas generales de texto o codigo fuera de ese dominio no esta documentado.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGraphQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGraphQL
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
