# mjo-at-huggingface/AgentCPM-Explore-IQ4_NL-GGUF

## Resumen

AgentCPM-Explore-IQ4_NL-GGUF es una cuantizacion en formato GGUF del modelo openmbm/AgentCPM-Explore, generada por el usuario mjo-at-huggingface mediante el espacio GGUF-my-repo de ggml.ai y llama.cpp. Se trata de un checkpoint orientado a tareas de agente y razonamiento, aunque la informacion disponible sobre el modelo original es muy limitada y no incluye detalles de arquitectura, entrenamiento ni evaluaciones.

El artefacto publicado pesa 2,6 GB en el repositorio y la metadatos del Hub indican 4.411.424.256 parametros en los pesos completos del modelo base. La cuantizacion aplicada es IQ4_NL con matriz de importancia (imatrix), una de las variantes de 4 bits de llama.cpp que busca preservar la calidad en modelos de este tamano con un uso de memoria reducido.

Su relevancia practica es que permite ejecutar el modelo base en hardware consumer mediante llama.cpp, con soporte inmediato de los binarios llama-cli y llama-server. La licencia Apache 2.0 del modelo base facilita el uso comercial, pero la ficha depende del modelo original para conocer capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transferida del modelo base openmbm/AgentCPM-Explore) |
| Parametros totales | 4.411.424.256 (según metadatos Hub de pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 2048) |
| Tipos de cuantizacion | GGUF IQ4_NL con imatrix (fichero agentcpm-explore-iq4_nl-imat.gguf) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde transformers/safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base openmbm/AgentCPM-Explore. Por el nombre y la etiqueta base_model, se trata de un modelo orientado a exploracion y tareas de agente, con 4,4 mil millones de parametros totales segun los metadatos del Hub. No se dispone de datos sobre tipo de transformer, atencion, mezcla de expertos, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion como RLHF o DPO.

Respecto a la cuantizacion, el checkpoint se genero con llama.cpp y el espacio GGUF-my-repo de ggml.ai, aplicando cuantizacion IQ4_NL con imatrix. Esta variante usa una matriz de importancia para ponderar los tensores durante la cuantizacion a 4 bits no lineal, lo que suele mejorar la fidelidad frente a cuantizaciones uniformes del mismo bit width. No se especifica el metodo exacto de calibracion ni el dataset usado para la imatrix.

## Capacidades

- Generacion de texto en ingles como capacidad base confirmada por la etiqueta de idioma.
- Orientacion a tareas de agente y exploracion, segun el nombre del modelo y su publicacion como AgentCPM-Explore.
- Ejecucion local mediante llama.cpp, con binarios llama-cli y llama-server.
- Soporte de inferencia compatible con endpoints, segun la etiqueta endpoints_compatible del Hub.
- Tool calling, function calling, razonamiento multi-paso, vision, audio, thinking mode o capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo de 4,4 mil millones de parametros en portatil o estacion de trabajo: con 2,6 GB de pesos en IQ4_NL, cabe en equipos con 8 GB de RAM o VRAM, lo que permite prototipar flujos de agente sin GPU dedicada.
- Integracion en pipelines de automatizacion con llama-server: el modelo puede servirse como API local compatible con endpoints y consumirse desde scripts o agentes propios en redes internas.
- Evaluacion comparativa de cuantizaciones: al ser una variante IQ4_NL con imatrix de AgentCPM-Explore, sirve para medir la perdida de calidad frente al modelo base en tareas de agente antes de decidir el formato de despliegue.
- Pruebas de concepto en entornos con restricciones de red: el modelo puede descargarse una vez y ejecutarse totalmente en local, sin dependencia de APIs externas.
- Desarrollo de aplicaciones de escritorio en macOS y Linux: la instalacion via brew de llama.cpp y el uso de llama-cli facilitan la incorporacion del modelo en herramientas de linea de comandos.
- Base para ajuste o evaluacion de agentes en ingles: con licencia Apache 2.0, es util como punto de partida para experimentos internos de razonamiento y exploracion en idioma ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB de pesos en IQ4_NL, mas overhead de contexto; con una ventana de 2048 tokens el consumo total se situa en torno a 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para carga completa; RTX 3060, RTX 4060 y superiores son suficientes. En A100 o H100 el modelo queda sobredimensionado en computo pero cabe sin problema.
- Cabe en GPU consumer: si, en GPUs con 4 GB o mas de VRAM; tambien en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), Ollama mediante importacion de GGUF, y cualquier runtime compatible con GGUF. No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card usa -c 2048, lo que sugiere un contexto de prueba reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AgentCPM-Explore-IQ4_NL-GGUF (este) | 4,41 mil millones | no disponible | Apache 2.0 | GGUF IQ4_NL | Cuantizacion comunitaria del modelo base |
| openmbm/AgentCPM-Explore | no disponible (base) | no disponible | Apache 2.0 | transformers/safetensors | Modelo original, mayor precision |
| Alternativas de 4B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparables en la informacion proporcionada |

No se identifican en la informacion disponible modelos comparables con datos verificables. La comparativa mas directa es frente al propio modelo base openmbm/AgentCPM-Explore, que conserva la precision original a costa de mayor tamano en disco y memoria.

## Limitaciones y advertencias

- La model card del repositorio es una plantilla generada por GGUF-my-repo; no documenta capacidades, contexto ni calidad del modelo.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- La cuantizacion IQ4_NL introduce perdida de precision frente al modelo base; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- Riesgo de alucinacion no evaluado por falta de benchmarks.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del artefacto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base por si incluye condiciones adicionales no reflejadas en esta ficha.
- La fecha de creacion es 2026-12-27, lo que indica un artefacto muy reciente sin historial de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mjo-at-huggingface/AgentCPM-Explore-IQ4_NL-GGUF
- Modelo base: https://huggingface.co/openmbm/AgentCPM-Explore
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
