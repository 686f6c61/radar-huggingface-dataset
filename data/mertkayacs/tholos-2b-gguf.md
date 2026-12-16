# mertkayacs/Tholos-2B-GGUF

## Resumen

Tholos-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo Tholos-2B, un modelo de lenguaje pequeno (2.516.756.480 parametros) especializado en la seleccion de herramientas y la generacion de salidas estructuradas para agentes de IA locales. Lo desarrolla Eschatia Labs, un laboratorio de investigacion open source independiente, y el repositorio lo publica el autor Mert Kaya. El modelo esta disenado para ejecutarse en dispositivos locales mediante Ollama y llama.cpp, y su proposito principal es orquestar llamadas a herramientas sobre tablas, notas y tareas dentro de un agente.

La relevancia practica del modelo radica en su enfoque: en lugar de competir en conocimiento general, se ha ajustado especificamente para el formato de tarea de Tholos (trece herramientas definidas) y para la decodificacion con esquema JSON. Segun la model card, con cuantizacion Q4_K_M y decodificacion con esquema JSON en llama.cpp sobre CPU, supera 134/160 escenarios frente a 117/160 de MiniCPM5-2B en el mismo entorno; con el modo JSON de Ollama y la plantilla del repositorio, los resultados son 136/160 frente a 96/160. El modelo esta bajo licencia Apache-2.0, es solo en ingles y declara una ventana de contexto de 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer segun el pipeline text-generation; no se detalla en la informacion) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M (1,56 GB) y Q8_0 (2,68 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf; compatible con Ollama y llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de atencion, capas, dimensiones, uso de atencion lineal o decodificacion especulativa). Se sabe que el modelo base es `mertkayacs/Tholos-2B` y que este repositorio contiene su version cuantizada en GGUF, con dos variantes: Q4_K_M y Q8_0. Los pesos de precision completa se publican en `eschatialabs/Tholos-2B`.

El entrenamiento se ha orientado al uso de herramientas y a la salida estructurada. La model card menciona un dataset de trayectorias (`mertkayacs/tholos-trajectories`, tambien en `eschatialabs/tholos-trajectories`) y un benchmark propio (`eschatialabs/tholos-bench`). El modelo aprendio las trece herramientas de Tholos y el formato de prompt entrenado, que el repositorio preserva mediante su plantilla y parametros (formato de prompt, tokens de parada y contexto de 16.384 tokens). No se especifican en la informacion el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que solo Tholos-2B fue ajustado para este formato de tarea.

## Capacidades

- Generacion de texto en ingles con soporte conversacional.
- Seleccion de herramientas (tool calling / function calling) sobre trece herramientas definidas por el proyecto Tholos.
- Generacion de salidas estructuradas mediante esquema JSON (`json_schema` en llama.cpp, `json_object` en Ollama).
- Uso como agente local con razonamiento multi-paso: la model card describe un bucle de pasos con esquema de paso y respuesta.
- Integracion con clientes Ollama y llama.cpp, con plantilla y parametros que preservan el formato de prompt entrenado.
- Capacidad de ejecucion en CPU y en GPU consumer (los resultados de benchmark se obtuvieron en CPU y en una Kaggle T4).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido; la model card recomienda `reasoning_effort: "none"` en clientes Ollama directos.

## Casos de uso

- Agente local de gestion de tareas: el modelo elige entre herramientas de tablas, notas y tareas y devuelve llamadas validadas en JSON, ejecutandose en el portatil del usuario con Ollama y un fichero Q4_K_M de 1,56 GB.
- Automatizacion de notas y registro de informacion: con el esquema JSON de llama.cpp, el modelo transforma texto libre en llamadas estructuradas a las herramientas de notas, adecuado por su ajuste especifico al formato de trece herramientas.
- Orquestacion de agentes en entornos sin GPU: los resultados de 134/160 escenarios en CPU con llama.cpp indican que el modelo es viable en servidores modestos o equipos de desarrollo sin acelerador.
- Integracion en pipelines con aprobaciones: la model card describe reglas de aprobacion y validacion de cada paso, por lo que encaja en flujos donde las acciones consecuentes requieren confirmacion humana.
- Prototipado de asistentes con function calling: al ser Apache-2.0 y de 2,5 mil millones de parametros, sirve para validar disenos de agente y esquemas de herramientas antes de escalar a modelos mayores.
- Inferencia en el borde con Docker: la publicacion en Docker Hub y el soporte de llama.cpp permiten desplegar el modelo en contenedores para tareas de seleccion de herramientas en local.
- Evaluacion comparativa de agentes: el benchmark Tholos-Bench y el dataset de trayectorias permiten reproducir la evaluacion de 160 escenarios en el mismo entorno (Q4_K_M, esquema JSON, una T4).

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren al benchmark propio Tholos-Bench (160 escenarios) y a escenarios de inyeccion (12 escenarios), comparando con MiniCPM5-2B en el mismo entorno:

| Prueba | Tholos-2B | MiniCPM5-2B | Entorno |
|---|---|---|---|
| Tholos-Bench, Q4_K_M | 137/160 | 112/160 | llama.cpp con esquema JSON, una Kaggle T4 |
| Tholos-Bench, CPU | 134/160 | 117/160 | llama.cpp con esquema JSON |
| Tholos-Bench, CPU | 136/160 | 96/160 | Ollama en modo JSON con plantilla del repositorio |
| Escenarios de inyeccion | 10/12 | 8/12 | Kaggle T4 |

La model card advierte que solo Tholos-2B fue ajustado para este formato de tarea y que los resultados deben compararse dentro de un mismo entorno. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa 1,56 GB y el Q8_0 2,68 GB; la model card aclara que el tamano del fichero no es la RAM total en tiempo de ejecucion, por lo que hay que sumar el contexto de 16.384 tokens y el overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos; los resultados se obtuvieron en una Kaggle T4 y en CPU.
- GPU consumer: por tamano (2,5 mil millones de parametros en Q4_K_M), cabe en GPU consumer con al menos 4 GB de VRAM, aunque no se documentan pruebas en modelos concretos como RTX 4090.
- Despliegue: Ollama (`ollama pull mertkayacs/tholos-2b` o `hf.co/eschatialabs/Tholos-2B-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf mertkayacs/Tholos-2B-GGUF:Q4_K_M --jinja -c 16384 -t 4`), Docker Hub y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tholos-Bench (mismo entorno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tholos-2B-GGUF | 2.516.756.480 | 16.384 tokens | 137/160 (T4), 134/160 (CPU, llama.cpp), 136/160 (CPU, Ollama) | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| MiniCPM5-2B | no disponible en la informacion | no disponible | 112/160 (T4), 117/160 (CPU, llama.cpp), 96/160 (CPU, Ollama) | no disponible en la informacion | no disponible en la informacion |
| Otros modelos de la familia Eschatia Labs (Deixis-0.8B, Deixis-4B) | 0,8B y 4B | no disponible | no disponible | no disponible en la informacion | Hugging Face, ModelScope, Ollama |

La comparativa con MiniCPM5-2B proviene de la propia model card y se limita al benchmark Tholos-Bench; no hay datos de benchmarks generales para comparar ambos modelos.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas segun la informacion disponible.
- Ajustado a un formato concreto: aprendio las trece herramientas de Tholos y su formato de prompt; otros formatos de herramientas no estan medidos.
- Riesgo de alucinacion en llamadas a herramientas: la model card recomienda validar cada llamada y tratar el texto externo como no confiable.
- Seguridad en acciones consecuentes: se recomienda mantener las aprobaciones activadas para acciones con consecuencias.
- Contexto limitado a 16.384 tokens, adecuado para tareas de agente pero no para documentos muy largos.
- Los resultados de benchmark son del benchmark propio del proyecto y con un unico entorno de evaluacion; no hay resultados en benchmarks estandar.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets asociados deben verificarse por separado.
- El informe tecnico citado esta pendiente de revision por pares.
- El tamano del fichero GGUF no equivale a la RAM total en ejecucion; hay que presupuestar el contexto y el overhead del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mertkayacs/Tholos-2B-GGUF
- Pesos de precision completa: https://huggingface.co/eschatialabs/Tholos-2B
- Dataset de trayectorias: https://huggingface.co/datasets/eschatialabs/tholos-trajectories
- Benchmark: https://huggingface.co/datasets/eschatialabs/tholos-bench
- Pagina del benchmark: https://eschatialabs.com/benchmarks/tholos-bench/
- Repositorio GitHub: https://github.com/mertkayacs/tholos
- Sitio del proyecto: https://tholos.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/tholos-2b
- LM Studio: https://lmstudio.ai/mertkayaai/tholos-2b
- Docker Hub: https://hub.docker.com/r/mertkayacs/tholos-2b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Tholos-2B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/tholos-2b
- Informe tecnico: https://eschatialabs.com/research/tholos-2b-report/
- Eschatia Labs: https://eschatialabs.com
