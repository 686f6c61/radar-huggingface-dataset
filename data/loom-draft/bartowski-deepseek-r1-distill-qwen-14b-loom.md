# loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-14B-loom

## Resumen

`loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-14B-loom` es un paquete de ejecucion para AMD Loom (formato `.loom` junto con un `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/DeepSeek-R1-Distill-Qwen-14B-GGUF`, concretamente la cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), compilada contra ROCm/hrx-system. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del modelo DeepSeek-R1-Distill-Qwen-14B en programas Loom orientados a GPUs AMD, en concreto Strix Halo (gfx1151).

El modelo subyacente es un destilado de DeepSeek-R1 sobre Qwen2.5-14B, pensado para razonamiento y generacion de codigo/matematicas con cadenas de pensamiento. El paquete expone una API compatible con `/v1/chat/completions` de OpenAI, con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. Es relevante porque permite ejecutar un modelo de 14B cuantizado en Q4_K_M sobre hardware AMD integrado (Strix Halo) mediante el runtime Loom, una alternativa a llama.cpp en ese ecosistema.

Advertencia importante: la model card indica que estos programas son de un **runtime en borrador** (loom-port `85a695125d`), y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos; es necesario compilar `loom-serve` desde ese commit concreto. Ademas, las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured" en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de DeepSeek-R1 sobre Qwen2.5-14B); empaquetado en programas Loom |
| Parametros totales | 14B (heredados del modelo base Qwen2.5-14B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (programas Loom) + `weights.loom`; origen GGUF Q4_K_M |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo subyacente, DeepSeek-R1-Distill-Qwen-14B, es un destilado de DeepSeek-R1 sobre la base Qwen2.5-14B: se parte de un modelo denso de 14B y se afina con datos de razonamiento generados por R1 para incorporar cadenas de pensamiento. La model card de este paquete no aporta detalles sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no estan en la informacion proporcionada.

El paquete `.loom` no modifica los pesos: transpila el GGUF `DeepSeek-R1-Distill-Qwen-14B-Q4_K_M.gguf` a programas Loom (`program/*.loom`, `weights.loom`) mediante `loom-port`. El runtime expone `loom-serve` con una API compatible con OpenAI. La model card documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, pero todas figuran como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de correccion en esa plataforma.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento (heredado de DeepSeek-R1-Distill-Qwen-14B).
- Generacion de codigo y resolucion de problemas matematicos (capacidades tipicas del modelo destilado).
- API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion.
- Multi-turno dentro de una misma peticion (hasta 40.960 tokens de contexto).
- Tool calling: la model card lo marca como "not applicable" en este paquete.
- Modo de razonamiento / thinking: "not applicable" en este paquete (aunque el modelo base si produce cadenas de pensamiento; el runtime no lo expone como funcion separada).
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: "not applicable".
- Entrada/salida de audio: "not applicable".
- Sampling: estado "not determined" (no se ha determinado si temperatura, top_k, seed y penalizaciones funcionan como se especifica).
- Concurrencia: 1 peticion concurrente.
- Multilingue: no disponible.

## Casos de uso

- Razonamiento y resolucion de problemas en local sobre Strix Halo: usar `loom-serve` con el paquete `.loom` para ejecutar el modelo en una APU AMD Ryzen AI Max+ 395 (gfx1151) sin depender de CUDA ni de llama.cpp, aprovechando los 40.960 tokens de contexto para problemas de razonamiento largos.
- Generacion de codigo en estaciones de trabajo AMD: el modelo destilado de R1 es fuerte en codigo; con 4.096 tokens de salida se pueden generar funciones y parches, aunque sin tool calling nativo en este runtime.
- Analisis de documentos largos (hasta 40k tokens): resumen y preguntas sobre documentos tecnicos en una sola peticion, con la ventana de contexto completa.
- Prototipado de asistentes conversacionales: exponer la API OpenAI-style en `127.0.0.1:8080` y conectar clientes existentes (SDKs de OpenAI) para pruebas de integracion.
- Evaluacion de la pila Loom frente a llama.cpp: usar las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) para validar la fidelidad numerica del runtime en hardware AMD antes de adoptarlo en produccion.
- Educacion e investigacion en inferencia en hardware AMD: estudiar como se transpila un GGUF Q4_K_M a programas Loom y como se comporta el runtime con `completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Despliegue de un asistente de razonamiento en un equipo con APU AMD de 128 GB de memoria unificada: el modelo de 14B en Q4_K_M cabe comodamente en la memoria compartida de Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni comparativas de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 14B en Q4_K_M (aproximadamente 8-9 GB de pesos); la model card no publica una cifra de VRAM para el paquete Loom. El destino declarado es Strix Halo (AMD Ryzen AI Max+ 395, gfx1151), con memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es la plataforma objetivo. No se documentan otras GPU.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo con memoria unificada. No hay datos para GPUs NVIDIA o AMD discretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit de loom-port `85a695125d`), `loom-fetch` para descargar el paquete, y Lemonade (aunque la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas).
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-14B-loom` | 14B (denso) | 40.960 tokens | `.loom` | MIT | Runtime Loom en borrador, solo AMD Strix Halo |
| `bartowski/DeepSeek-R1-Distill-Qwen-14B-GGUF` | 14B (denso) | no disponible en la informacion | GGUF (Q4_K_M y otras) | MIT | Checkpoint de origen; ejecutable con llama.cpp |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` | 14B (denso) | no disponible en la informacion | safetensors | MIT | Modelo original de DeepSeek |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Sin mediciones en Strix Halo: rendimiento y puertas de correccion figuran como "not yet re-measured".
- Concurrencia limitada a 1 peticion simultanea.
- Maximo de 4.096 tokens de salida por peticion.
- Tool calling, modo de razonamiento, decodificacion especulativa, vision y audio marcados como "not applicable" en este paquete.
- Sampling sin determinar: no hay evidencia de que temperatura, top_k, seed y penalizaciones se comporten como se especifica.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluacion publicada en este paquete.
- Sesgos: no disponible; no se documentan sesgos conocidos en la model card.
- Idiomas: no disponible; no se documenta la cobertura linguistica.
- Licencia MIT: permite uso comercial, pero el modelo base y el checkpoint de origen tambien son MIT; verificar los terminos del runtime Loom (hrx-loom) para produccion.
- Dependencia de hardware: el paquete esta orientado a AMD Strix Halo (gfx1151); no hay evidencia de funcionamiento en otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-14B-loom
- Checkpoint de origen: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
