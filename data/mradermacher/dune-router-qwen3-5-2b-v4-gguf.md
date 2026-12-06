# mradermacher/Dune-Router-Qwen3.5-2B-v4-GGUF

## Resumen

Dune-Router-Qwen3.5-2B-v4-GGUF es la version cuantizada en formato GGUF del modelo Dune-Router-Qwen3.5-2B-v4, desarrollado por Dune-Research. Se trata de un modelo especializado en enrutamiento de agentes (agent-router), disenado para decidir el traspaso (handoff) entre distintos agentes o herramientas dentro de un pipeline de IA, y con capacidades orientadas a tareas de codigo. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source.

El modelo base parte de la familia Qwen3.5, segun indica su etiqueta qwen3_5, y cuenta con 1.881.825.088 parametros totales (aproximadamente 1,88 mil millones), lo que lo situa en la categoria de modelos pequenos optimizados para despliegue eficiente. Su licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar el modelo en entornos con recursos limitados mediante llama.cpp u Ollama, gracias a las multiples cuantizaciones disponibles (desde Q2_K hasta f16). Sin embargo, la informacion publicada sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos apartados tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5; presumiblemente transformer decoder-only) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. La etiqueta qwen3_5 sugiere que deriva de la familia Qwen3.5, lo que implicaria una arquitectura transformer decoder-only, pero este dato no se confirma explicitamente en la model card. El numero de parametros (1,88 B) es coherente con un modelo denso de pequeno tamano, aunque no se puede descartar una configuracion MoE sin confirmacion.

Tampoco se detallan los datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Las etiquetas agent-router, coding y handoff indican que el modelo fue ajustado especificamente para tareas de enrutamiento de agentes y generacion de codigo, pero se desconoce el proceso concreto de alineacion. No se han publicado innovaciones tecnicas destacables (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Enrutamiento de agentes (agent-router): el modelo esta especializado en decidir que agente, herramienta o siguiente paso corresponde en un flujo multi-agente.
- Handoff entre agentes: capacidad de gestionar el traspaso de contexto y control entre distintos agentes de un pipeline.
- Generacion de codigo: etiquetado explicitamente como modelo orientado a coding, adecuado para tareas de programacion.
- Generacion de texto conversacional: la etiqueta conversational indica soporte para dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con APIs de inferencia estandar.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enrutamiento en sistemas multi-agente: el modelo puede actuar como capa de decision que, dada una consulta del usuario, determine que agente especializado debe atenderla. Su tamano reducido permite ejecutarlo como componente ligero dentro de un orquestador mayor.
- Handoff de contexto entre agentes: en pipelines donde un agente cede el control a otro, el modelo puede generar el resumen de traspaso y la instruccion de continuacion, gracias a su ajuste especifico en tareas de handoff.
- Asistente de codigo en local: con cuantizaciones Q4_K_M (1,4 GB) o Q5_K_M (1,5 GB) puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada, ofreciendo sugerencias de codigo en entornos con requisitos de privacidad.
- Clasificacion y routing de tickets: en atencion al cliente, el modelo puede clasificar la consulta entrante y dirigirla al departamento o bot adecuado, aprovechando su naturaleza de router.
- Automatizacion de CI/CD con decision de herramienta: integrado en pipelines, puede seleccionar que script o herramienta invocar segun el error detectado, aunque su soporte de tool calling no esta confirmado.
- Prototipado rapido de agentes: al ser un modelo pequeno con licencia Apache 2.0 y formato GGUF, es adecuado para experimentar con arquitecturas de agentes en entornos de desarrollo sin coste de infraestructura elevado.
- Filtrado y enrutamiento en aplicaciones de codigo: puede decidir si una consulta requiere generacion de codigo, explicacion o busqueda, redirigiendo al modelo o herramienta correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K), 1,4 GB (Q4_K_M), 2,1 GB (Q8_0) y 3,9 GB (f16), sin contar el overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar las cuantizaciones bajas; para f16 se recomienda 6 GB o mas. GPUs profesionales como A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo original en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dune-Router-Qwen3.5-2B-v4 | ~1,88 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en agent routing y handoff |
| Qwen2.5-1.5B | ~1,5 B | 32 K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo generalista de tamano similar |
| Qwen2.5-Coder-1.5B | ~1,5 B | 32 K (tipico) | Apache 2.0 | safetensors, GGUF | Especializado en codigo |
| SmolLM2-1.7B | ~1,7 B | 8 K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo generalista pequeno |

Nota: los datos de contexto de los modelos comparables son orientativos y no provienen de la informacion proporcionada; se incluyen solo como referencia de categoria. No se dispone de benchmarks del modelo Dune-Router para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican detalles de arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Idioma: soporte limitado al ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo de pequeno tamano, puede producir decisiones de enrutamiento erroneas o justificaciones inventadas.
- Especializacion estrecha: su ajuste para agent routing y handoff puede degradar su rendimiento en tareas generales de texto o codigo comparado con modelos generalistas del mismo tamano.
- Tool calling no confirmado: no hay evidencia en la informacion disponible de soporte nativo de function calling, lo que limita su uso en pipelines que dependan de esta capacidad.
- Cuantizaciones agresivas: Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original por si hubiera condiciones adicionales no reflejadas en esta ficha.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dune-Router-Qwen3.5-2B-v4-GGUF
- Modelo base: https://huggingface.co/Dune-Research/Dune-Router-Qwen3.5-2B-v4
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Dune-Router-Qwen3.5-2B-v4-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
