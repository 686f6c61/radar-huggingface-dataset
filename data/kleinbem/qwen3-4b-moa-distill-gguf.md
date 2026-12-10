# kleinbem/Qwen3-4B-MoA-Distill-GGUF

## Resumen

Qwen3-4B-MoA-Distill-GGUF es un ajuste fino del modelo Qwen3-4B de Alibaba, publicado por el desarrollador independiente kleinbem bajo licencia Apache 2.0. Se trata de un artefacto de destilación de un sistema Mixture-of-Agents (MoA) orientado a razonamiento SQL y operaciones de flota (fleet ops) sobre SQLite, entrenado a partir de capturas de comité verificadas por ejecución y pares de preferencia DPO generados por borradores de trabajadores del mesh. El objetivo declarado es trasladar a un modelo pequeño de 4B parámetros la capacidad de razonamiento de un profesor MoA mucho más costoso, para su despliegue en hardware de borde.

El modelo parte de la arquitectura transformer densa de Qwen3-4B (4.411.424.256 parámetros totales según los safetensors del repositorio) y se distribuye principalmente como un GGUF cuantizado en Q4_K_M de 2,53 GiB, más un adaptador PEFT LoRA en SafeTensors. El autor lo valida en un NVIDIA Jetson Orin Nano de 8 GB ejecutando `mesh-llm serve` sin modificaciones, lo que sitúa el foco en inferencia local en dispositivos con recursos limitados, no en servidores de alta gama.

Su relevancia actual es acotada pero concreta: demuestra un flujo completo de destilación MoA a modelo denso pequeño con verificación de ejecución y DPO, y publica telemetría de entrenamiento detallada (pasos, VRAM pico, pérdidas) junto con una comparativa base frente a ajustado. Es un artefacto de nicho para pipelines de agentes SQL en el borde, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B), ajuste fino QLoRA + DPO |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de servicio documentada (el contexto nativo de Qwen3-4B no se detalla en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en BF16 SafeTensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-4B-v41-dpo-Q4_K_M.gguf`) y SafeTensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B denso, no una arquitectura MoE pese al nombre: "MoA" se refiere a la destilacion de un sistema Mixture-of-Agents profesor. El entrenamiento consta de dos etapas documentadas. La etapa 1 es un SFT con QLoRA sobre 146 filas (ninguna descartada con `max_seq_len=2048`), con rango r=16, alpha=32, 76 pasos en 559,53 s en una NVIDIA L4, con VRAM pico de 3718,2 MiB y perdida final de 0,3837. La etapa 2 es un DPO sobre 118 pares de preferencia de borradores del comite, con beta=0,25, learning rate 5e-6, una epoca y 15 pasos en 316,45 s, VRAM pico de 4584,3 MiB y perdida final de 0,5370.

Los pesos LoRA se fusionaron en SafeTensors BF16 con `lm_head.weight` materializado y atado, preservando paridad exacta de 399 tensores y un `output.weight` en Q6_K. La conversion a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp y la cuantizacion con `llama-quantize Q4_K_M`. La innovacion tecnica destacable es el uso de capturas de comite verificadas por ejecucion (split `#3298`) como senal de entrenamiento, con una retencion de control del 100 % que sugiere que el ajuste no degrada las tareas de control.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat propia incluida en el adaptador.
- Razonamiento SQL y generacion de consultas SQLite verificables por ejecucion.
- Razonamiento de tipo CLI y operaciones de flota (fleet ops) segun la evaluacion del autor.
- Soporte de tool calling y function calling: la model card declara compatibilidad con endpoints (`endpoints_compatible`) y el modelo se sirve mediante APIs compatibles con OpenAI en llama.cpp y mesh-llm.
- Flujos de agente de un solo paso con verificacion de ejecucion; no hay evidencia de razonamiento multi-paso complejo mas alla de lo evaluado.
- Capacidad multilingue limitada al ingles segun el campo `language`.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de consultas SQLite en agentes de borde: el modelo produce SQL que se verifica ejecutandolo contra la base de datos, con una tasa de exito estricto del 36 % en el conjunto de evaluacion, adecuada para flujos con reintento y escalado a un modelo mayor.
- Automatizacion de operaciones de flota en dispositivos Jetson Orin Nano: al caber en 8 GB de VRAM y ejecutarse con mesh-llm serve, permite desplegar un asistente local de diagnostico y comandos CLI sin dependencia de la nube.
- Enrutamiento con escalado local: la tasa de escalado local baja del 70 % al 28 % tras el ajuste, lo que lo hace util como primera etapa de un pipeline que solo deriva al profesor MoA los casos dificiles.
- Destilacion y evaluacion de sistemas MoA: sirve como referencia reproducible para equipos que quieran replicar el flujo QLoRA + DPO con verificacion de ejecucion usando el dataset y el plugin Rust publicados.
- Prototipado de asistentes SQL en entornos con GPU consumer: el GGUF Q4_K_M de 2,53 GiB se puede cargar en llama.cpp u Ollama en portatiles con GPU modesta para pruebas de concepto.
- Investigacion sobre retencion de control en ajustes finos: la comparativa base frente a ajustado con metricas de violaciones de grounding y latencia p50/p95 permite estudiar el equilibrio entre ganancia de razonamiento y regresion de comportamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Split | Metrica | Base | Ajustado | Delta | Profesor MoA |
|---|---|---:|---:|---:|---:|
| control (n=10) | Exito de tarea (%) | 100,0 | 100,0 | +0,0 pp | 100,0 |
| control (n=10) | Estilo / formato (0-40) | 40,0 | 40,0 | +0,0 | 40,0 |
| control (n=10) | Razonamiento / CLI (0-60) | 60,0 | 60,0 | +0,0 | 60,0 |
| control (n=10) | Violaciones de grounding (%) | 0,0 | 0,0 | +0,0 pp | 0,0 |
| control (n=10) | Escalado local (%) | 0,0 | 0,0 | +0,0 pp | 0,0 |
| control (n=10) | Latencia p50 (ms) | 1026,1 | 1088,3 | +62,2 ms | 4105,7 |
| control (n=10) | Latencia p95 (ms) | 2433,0 | 3349,6 | +916,6 ms | 22364,0 |
| eval (n=50) | Exito de tarea (%) | 2,0 | 36,0 | +34,0 pp | 58,0 |
| eval (n=50) | Estilo / formato (0-40) | 40,0 | 40,0 | +0,0 | 35,2 |
| eval (n=50) | Razonamiento / CLI (0-60) | 7,6 | 29,6 | +22,0 | 42,4 |
| eval (n=50) | Violaciones de grounding (%) | 0,0 | 0,0 | +0,0 pp | 0,0 |
| eval (n=50) | Escalado local (%) | 70,0 | 28,0 | -42,0 pp | 20,0 |
| eval (n=50) | Latencia p50 (ms) | 15311,5 | 14841,8 | -469,7 ms | 26281,0 |
| eval (n=50) | Latencia p95 (ms) | 22922,5 | 23109,9 | +187,4 ms | 32950,8 |

Emparejado en `eval`: 31 victorias, 4 derrotas y 15 empates del ajustado frente a la base. Veredicto automatizado del autor: `GO`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 2,53 GiB en disco; con contexto de 4096 tokens y overhead de KV cache, la huella tipica ronda los 3-4 GB, aunque el autor no publica una cifra exacta de VRAM en inferencia.
- GPU validadas por el autor: NVIDIA Jetson Orin Nano de 8 GB con `mesh-llm serve` sin modificar.
- GPU recomendadas por rango: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el Q4_K_M; en A100/H100 el modelo es sobredimensionado para su tamano y no aporta ventaja.
- Cabe en GPU consumer: si, en la mayoria de GPU con 6 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: `mesh-llm serve` (servidor local del ecosistema del autor), `llama-server` de llama.cpp con API compatible con OpenAI, y por formato GGUF, tambien Ollama o llama.cpp en general. No se documenta soporte de vLLM ni TGI.
- Latencia observada: p50 de 14841,8 ms y p95 de 23109,9 ms en el split `eval` sobre Jetson Orin Nano; en el split de control, p50 de 1088,3 ms y p95 de 3349,6 ms. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-MoA-Distill-GGUF | 4,41 B | 4096 (config. documentada) | Destilacion MoA para SQL/CLI en borde | Apache 2.0 | Hugging Face, GGUF + adaptador |
| Qwen/Qwen3-4B (base) | 4,41 B | no disponible en la informacion | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Profesor MoA (`mesh`) | no disponible | no disponible | Comite multi-agente | no disponible | Interno del proyecto mesh-llm |

La comparacion directa con la base esta documentada en la tabla de benchmarks: el ajuste gana 34 puntos de exito estricto en `eval` a costa de una latencia p95 ligeramente superior y sin regresion en control. No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en SQLite, CLI y operaciones de flota; su rendimiento en tareas generales no esta evaluado y probablemente sea inferior al de la base.
- Solo soporta ingles segun la model card; no se ha validado su comportamiento en castellano.
- Tasa de exito estricto del 36 % en el conjunto de evaluacion: no es apto como unico generador de SQL en produccion sin verificacion de ejecucion y reintentos.
- Riesgo de alucinacion en consultas SQL y comandos CLI no cubiertos por el dataset de entrenamiento (146 filas de SFT y 118 pares de DPO, volumen muy reducido).
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El contexto documentado de 4096 tokens limita conversaciones largas y esquemas de base de datos extensos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el ecosistema mesh-llm y el plugin Rust son dependencias adicionales a evaluar.
- La fecha de creacion del repositorio (2026-12-07) y el bajo numero de descargas (123) sugieren un artefacto experimental de nicho.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinbem/Qwen3-4B-MoA-Distill-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/kleinbem/mesh-moa-distill-v0
- Suite de cuantizacion base: https://huggingface.co/kleinbem/Qwen3-4B-Edge-GGUF
- Plugin Rust de entrenamiento y verificacion: https://github.com/kleinbem/mesh-distill-plugin
- Issue de seguimiento Mesh-LLM #2575: https://github.com/Mesh-LLM/mesh-llm/issues/2575
- Issue de seguimiento Mesh-LLM #1923: https://github.com/Mesh-LLM/mesh-llm/issues/1923
- Pull request Mesh-LLM #3298: https://github.com/Mesh-LLM/mesh-llm/pull/3298
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
