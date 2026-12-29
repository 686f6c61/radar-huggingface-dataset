# Nanthasit/sakthai-context-0.5b-merged-v9-GGUF

## Resumen

SakThai Context 0.5B merged v9 (GGUF) es la version cuantizada en formato GGUF de `Nanthasit/sakthai-context-0.5b-merged-v9`, un modelo de 0.5B parametros orientado a tool calling y function calling para agentes. Lo desarrolla Nanthasit (Beer) dentro del proyecto Sak Family, y deriva de un merge de `sakthai-context-0.5b-tools-sft-v9`, entrenado con QLoRA sobre Qwen2.5-0.5B-Instruct.

El modelo resuelve el problema de ejecutar agentes ligeros con llamadas a herramientas en entornos con recursos limitados: CPU, equipos de borde y portatiles sin GPU dedicada. Su relevancia actual radica en que ofrece un artefacto GGUF de apenas 0.40 GB (Q4_K_M) ejecutable con llama.cpp, Ollama o llama-cpp-python, manteniendo soporte de chat conversacional y tool calling.

Al estar construido sobre Qwen2.5-0.5B-Instruct, hereda la arquitectura transformer decoder-only de Qwen2.5, una ventana de contexto declarada de 4096 tokens en los ejemplos de uso y licencia Apache 2.0. Los pesos completos en `safetensors`, el tokenizador y los ficheros de evaluacion viven en el repositorio principal; este repositorio hermano solo contiene los ficheros cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0.5B (segun el nombre del modelo; no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de llama.cpp y llama-cpp-python) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos completos en safetensors en el repositorio principal) |
| Tamano de los ficheros | Q4_K_M: 0.40 GB (397.813.312 bytes); Q8_0: 0.53 GB (531.073.600 bytes) |
| Tamano total del repositorio | 0.9 GB |
| Libreria | gguf |
| Pipeline | text-generation |
| Dataset de entrenamiento | Nanthasit/sakthai-cycle-suite-v1 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 0.5B parametros construido sobre Qwen2.5-0.5B-Instruct. Segun la model card, los pesos resultan de un merge de `Nanthasit/sakthai-context-0.5b-tools-sft-v9` sobre la base Qwen2.5-0.5B-Instruct, entrenado con QLoRA y adaptado a tareas de tool calling y function calling. Esta version concreta es una cuantizacion GGUF del modelo fusionado, pensada para inferencia en llama.cpp y Ollama.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset `sakthai-cycle-suite-v1`, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Los detalles completos de entrenamiento y evaluacion, segun la propia model card, se encuentran en el repositorio principal `sakthai-context-0.5b-merged-v9`.

## Capacidades

- Generacion de texto conversacional en ingles, en formato chat con roles.
- Tool calling y function calling, segun los tags y la descripcion del proyecto.
- Uso orientado a agentes y razonamiento multi-paso (tag `agent`).
- Ejecucion ligera en CPU y dispositivos de borde (tags `edge`, `cpu-inference`, `lightweight`).
- Integracion con llama.cpp, Ollama y llama-cpp-python.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla Jinja para el chat template, tal como se usa en `llama-server --jinja`.

## Casos de uso

- Agentes de tool calling en local: el modelo puede decidir que herramienta invocar y generar los argumentos en formato de funcion, ejecutandose integramente en CPU con una huella de 0.40 GB en Q4_K_M.
- Automatizacion de asistente conversacional en ingles: con 4096 tokens de contexto puede mantener conversaciones multi-turno sencillas para tareas de soporte o consulta.
- Prototipado rapido de pipelines de agentes: al caber en cualquier portatil, sirve para validar prompts, esquemas de herramientas y flujos multi-paso antes de pasar a un modelo mayor.
- Despliegue en dispositivos de borde sin GPU: escenarios de domotica, kioscos o aplicaciones de escritorio donde no hay acelerador y se necesita inferencia local.
- Enrutado de intenciones y clasificacion con salida estructurada: usar el modelo como clasificador ligero que emite llamadas a funciones para derivar peticiones a otros servicios.
- Integracion en aplicaciones Python con llama-cpp-python: ejemplo de chat completions dentro de un backend sin dependencia de servicios en la nube.
- Servidor local con Ollama o llama.cpp: exponer un endpoint HTTP de generacion para pruebas de integracion o entornos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal `Nanthasit/sakthai-context-0.5b-merged-v9` para consultar los benchmarks y limites.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4-0.7 GB con Q4_K_M y 0.6-1.0 GB con Q8_0, contando pesos y overhead de contexto a 4096 tokens (estimacion a partir del tamano de los ficheros GGUF; no verificada).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre es suficiente, por ejemplo GTX 1050 Ti, RTX 3050, RTX 4090; tambien funciona en GPUs de centro de datos como A100 o H100, aunque resulta sobredimensionada para el modelo.
- Cabe en GPU consumer y en CPU exclusivamente: es uno de los casos de uso principales segun los tags `cpu-inference` y `edge`.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-server`), Ollama, llama-cpp-python; los pesos completos en safetensors del repositorio principal permitirian tambien transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B merged v9 (GGUF) | 0.5B | 4096 tokens (segun ejemplos) | Tool calling, agentes, edge | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-0.5B-Instruct | 0.5B | No disponible en esta ficha | Chat general | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Chat general | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1B | No disponible en esta ficha | Chat general | Llama 3.2 Community License | Hugging Face |

Comparativa elaborada con datos generales de los modelos alternativos; no se dispone de cifras de rendimiento comparadas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- Al ser un ajuste de 0.5B sobre Qwen2.5-0.5B-Instruct con QLoRA sobre un dataset propio (`sakthai-cycle-suite-v1`), el rendimiento en tool calling puede degradarse fuera de la distribucion de ese dataset.
- Riesgo de alucinacion inherente a modelos de 0.5B; no hay evaluaciones publicadas en la model card de este repositorio.
- El contexto de 4096 tokens es limitado para tareas de agente con historial largo o muchas herramientas; el valor proviene de los ejemplos de uso, no de una especificacion formal en esta ficha.
- Los datos de parametros y arquitectura derivan del nombre del modelo y del base model, no estan verificados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del repositorio principal para condiciones adicionales no reflejadas aqui.
- No se han publicado benchmarks en este repositorio; cualquier afirmacion de rendimiento debe validarse frente al repositorio principal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF
- Repositorio principal (pesos safetensors y evaluacion): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Modelo SFT base del merge: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp\ndecha
