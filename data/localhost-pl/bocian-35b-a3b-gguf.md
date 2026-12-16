# localhost-pl/Bocian-35B-A3B-GGUF

## Resumen

Bocian-35B-A3B-GGUF es la distribucion en formato GGUF del modelo Bocian-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario localhost-pl, orientado a generacion de texto conversacional y casos de uso de agentes. El modelo base cuenta con 35.896.293.748 parametros totales, lo que lo situa en la categoria de 35B, y esta especializado en polaco e ingles, con enfasis en el idioma polaco.

La relevancia de esta publicacion radica en que ofrece una cuantizacion optimizada para llama.cpp (variante s14) mediante un esquema de cuantizacion mixta: el modelo principal en IQ3_S con un componente adicional de embeddings de capa en Q4_0, cargado mediante el parametro `--ple`. Ademas, requiere un parche especifico (`nvfp4_act_sat.patch`) para llama.cpp, ya que el modelo fue entrenado con cuantizacion de activaciones que la version limpia de llama.cpp no reproduce correctamente.

La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y el modelo esta etiquetado para compatibilidad con endpoints. El repositorio ocupa 29.9 GB e incluye el modelo, los embeddings, el parche, un script de arranque y el chat template.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 35.896.293.748 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (modelo principal) + Q4_0 (embeddings de capa, `--ple`); cuantizacion de activaciones NVFP4 en entrenamiento |
| Idiomas soportados | pl, en |
| Licencia | Apache-2.0 (modelo); MIT (parche `nvfp4_act_sat.patch`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con 35.896.293.748 parametros totales. La model card no detalla el numero de expertos, los parametros activos por token ni la composicion del dataset de entrenamiento. Se indica que el modelo fue entrenado con cuantizacion de activaciones (NVFP4), un detalle tecnicamente relevante porque implica que la inferencia debe reproducir ese esquema para obtener texto coherente; de ahi la necesidad del parche `nvfp4_act_sat.patch` sobre llama.cpp.

La distribucion GGUF emplea un esquema de cuantizacion mixta: el cuerpo del modelo en IQ3_S con un archivo separado de embeddings de capa en Q4_0 que se carga mediante el flag `--ple`. Esta separacion permite reducir el tamano total manteniendo los embeddings en una precision superior. No se dispone de informacion sobre el numero de tokens de entrenamiento, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Razonamiento y generacion de codigo (capacidades inferidas por la categoria del modelo, no detalladas en la model card).
- Soporte de agentes: el modelo esta etiquetado con `agent`, lo que indica orientacion a flujos de agente.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues limitadas a polaco e ingles.
- Compatibilidad con la API de OpenAI a traves del servidor de llama.cpp en `http://127.0.0.1:18080/v1`.
- Chat template incluido en el GGUF y como archivo `chat_template.jinja` independiente.

## Casos de uso

- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno en polaco e ingles, aprovechando su orientacion conversacional y el chat template incluido para integrarse en un backend compatible con la API de OpenAI.
- Asistentes de agente en produccion: la etiqueta `agent` y la compatibilidad con endpoints lo hacen adecuado para pipelines de agentes que requieran un modelo MoE de 35B con licencia Apache-2.0.
- Generacion de codigo en entornos con GPU de consumo: la cuantizacion IQ3_S permite ejecutar un modelo de 35B en equipos con 24 GB de memoria unificada, como el Mac M4 Pro citado en la model card, lo que facilita su uso en desarrollo local.
- Procesamiento de documentos en polaco: el enfasis en polaco lo hace util para tareas de resumen, extraccion y clasificacion de textos en ese idioma.
- Despliegue en infraestructura propia con llama.cpp: el servidor incluido (`run_bocian.sh`) expone una API compatible con OpenAI, lo que simplifica la integracion en aplicaciones existentes.
- Prototipado de aplicaciones conversacionales bilingues pl/en: el soporte de ambos idiomas permite construir asistentes que alternen entre polaco e ingles sin cambiar de modelo.
- Evaluacion de tecnicas de cuantizacion de activaciones: el parche NVFP4 y el esquema mixto IQ3_S/Q4_0 lo convierten en un caso de estudio para investigacion sobre cuantizacion en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo principal ocupa 18.4 GB (IQ3_S) y los embeddings de capa 11.5 GB (Q4_0), aunque estos ultimos se cargan mediante `--ple`; el total en disco es de 29.9 GB. La model card indica que se ha probado en un Mac M4 Pro con 24 GB de memoria unificada.
- GPU recomendadas: no disponible. La prueba documentada es en Apple Silicon (M4 Pro, 24 GB).
- Cabe en GPU de consumo: si, segun la prueba en Mac M4 Pro con 24 GB; no se confirma para GPUs NVIDIA de consumo con 24 GB.
- Opciones de despliegue: llama.cpp (requiere el parche `nvfp4_act_sat.patch` y el commit `c873d177e151c955207439730fa5b6664d7ad5e0`), servidor con API compatible con OpenAI en `http://127.0.0.1:18080/v1`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE de ~35B especializados en polaco) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Requiere un parche especifico de llama.cpp (`nvfp4_act_sat.patch`) y un commit concreto; sin el parche, el modelo genera texto defectuoso, segun la model card.
- La cuantizacion de activaciones NVFP4 usada en entrenamiento no se reproduce en llama.cpp limpio, lo que introduce una dependencia tecnica fragil para produccion.
- Idiomas limitados a polaco e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Numero de parametros activos no disponible, por lo que no se puede estimar el coste computacional real por token.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia Apache-2.0 permite uso comercial, pero el parche tiene licencia MIT; ambas son permisivas y compatibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.
- La model card remite a la pagina principal del modelo base para conocer las limitaciones completas, que no se detallan en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/localhost-pl/Bocian-35B-A3B-GGUF
- Modelo base: https://huggingface.co/localhost-pl/Bocian-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
