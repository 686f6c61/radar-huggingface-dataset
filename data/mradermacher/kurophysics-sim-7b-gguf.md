# mradermacher/KuroPhysics-Sim-7B-GGUF

## Resumen

KuroPhysics-Sim-7B-GGUF es la distribucion en formato GGUF del modelo engenho-ai/KuroPhysics-Sim-7B, un modelo de lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) desarrollado por engenho-ai bajo la linea "Kuro" y orientado a tareas de fisica, robotica y simulacion. Esta version concreta ha sido cuantizada por mradermacher, un autor conocido en la comunidad por publicar conversiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo esta pensado para flujos de trabajo conversacionales en el ambito de la simulacion fisica y la robotica, segun indican las etiquetas de la model card (physics, robotics, simulation, conversational). Se distribuye con licencia Apache 2.0, lo que permite uso comercial, y declara soporte para portugues e ingles. No se dispone de informacion detallada sobre la longitud de contexto, la composicion del dataset de entrenamiento ni los resultados de benchmarks en la informacion proporcionada.

La relevancia de esta ficha radica en que ofrece una via practica de desplegar el modelo en hardware de consumo gracias a las cuantizaciones GGUF, que reducen el peso desde los 15,3 GB del formato f16 hasta los 3,1 GB del Q2_K, manteniendo la compatibilidad con el ecosistema transformers y con endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (tambien disponibles cuantizaciones ponderadas/imatrix en el repo i1-GGUF) |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base engenho-ai/KuroPhysics-Sim-7B en la informacion proporcionada. Por el nombre, el tamano (7,6 mil millones de parametros) y la libreria declarada (transformers), cabe esperar un transformer decoder-only, pero no se confirma en la model card. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La unica informacion tecnica concreta sobre esta version es el proceso de cuantizacion realizado por mradermacher, que incluye la conversion desde el formato original (convert_type: hf) y la generacion de cuantizaciones estaticas en distintos niveles de calidad y tamano. La model card menciona que las cuantizaciones ponderadas por imatrix estan disponibles en un repositorio separado (KuroPhysics-Sim-7B-i1-GGUF), lo que suele ofrecer mejor relacion calidad/tamano en los niveles bajos (Q2, Q3, IQ).

## Capacidades

- Generacion de texto conversacional en portugues e ingles, segun los idiomas declarados.
- Orientacion a dominios de fisica, robotica y simulacion, segun las etiquetas del modelo.
- Compatibilidad con el ecosistema transformers y con endpoints compatibles (endpoints_compatible).
- Uso con llama.cpp y herramientas derivadas gracias al formato GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente tecnico en fisica computacional: el modelo puede responder consultas sobre conceptos fisicos y simulaciones, aprovechando su especializacion declarada en el dominio; util para prototipar asistentes de documentacion cientifica.
- Apoyo a la programacion de simulaciones roboticas: generacion de fragmentos de codigo y explicaciones para entornos como Gazebo o MuJoCo, integrable en flujos de desarrollo con llama.cpp.
- Educacion y divulgacion en robotica: respuestas conversacionales en portugues e ingles para tutoria sobre cinematica, dinamica y control, con despliegue local en hardware modesto.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (4,8 GB) permite ejecutar el modelo en portatiles con GPU de consumo, ideal para demos y pruebas offline.
- Prototipado rapido de chatbots de dominio: gracias a la licencia Apache 2.0 y al formato GGUF, se puede integrar en aplicaciones sin coste de licencia y con inferencia local.
- Investigacion en evaluacion de modelos de dominio: sirve como base para comparar el rendimiento de cuantizaciones GGUF frente al modelo original en tareas de fisica y robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB (Q2_K), 4,8 GB (Q4_K_M), 5,5 GB (Q5_K_M), 8,2 GB (Q8_0) y 15,3 GB (f16), sin contar el overhead de contexto y el runtime.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 3060 de 12 GB o RTX 4090 de 24 GB es suficiente; para f16 se recomienda A100 o H100 si se busca maxima calidad y throughput.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q2_K a Q6_K) en GPUs con 6-8 GB de VRAM o mas; f16 requiere al menos 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repo original es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables identificados en la informacion proporcionada. Se indica "no disponible" para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo; se recomienda evaluacion propia antes de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en dominios tecnicos como fisica y robotica conviene validar las respuestas con fuentes.
- Longitud de contexto no documentada, lo que limita la planificacion de aplicaciones que dependan de ventanas largas.
- Idiomas soportados declarados: portugues e ingles; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de los datasets de entrenamiento (no disponibles).
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso serio.
- El repo tiene 68,1 GB de tamano total por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/KuroPhysics-Sim-7B-GGUF
- Modelo base: https://huggingface.co/engenho-ai/KuroPhysics-Sim-7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/KuroPhysics-Sim-7B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#KuroPhysics-Sim-7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
