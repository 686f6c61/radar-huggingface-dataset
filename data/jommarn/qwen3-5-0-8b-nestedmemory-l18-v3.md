# Jommarn/Qwen3.5-0.8B-NestedMemory-L18-v3

## Resumen

Qwen3.5-0.8B-NestedMemory-L18-v3 es un modelo experimental derivado de Qwen/Qwen3.5-0.8B (0,8 mil millones de parametros) al que se le ha inyectado una capa de memoria anidada (NestedMemoryLayer) despues del decodificador numero 18. El autor, Jommarn, propone un mecanismo de aprendizaje en tiempo de inferencia inspirado en las arquitecturas Titans y Atlas: mientras el usuario conversa, la capa escribe hechos en sus propios pesos y los recupera despues mediante puertas neuronales aprendidas, sin RAG ni codigo de recuperacion externo. Los pesos originales de Qwen permanecen congelados.

La relevancia de esta version (v3) radica en que es la primera del proyecto cuya memoria recupera realmente informacion: la v2 recordaba el 0% de los nombres nuevos, mientras que v3_atlas alcanza un 83,9% de recall en preguntas inmediatas sobre entidades aleatorias nunca vistas en entrenamiento y un 87,5% cuando median distractores, consolidacion y huecos de hasta 14 dias. El modelo esta orientado exclusivamente al tailandes y se distribuye bajo licencia Apache 2.0, con pesos en formato PyTorch state_dict.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-0.8B con capa NestedMemoryLayer inyectada tras el decodificador 18 (aprendizaje en tiempo de inferencia estilo Titans/Atlas) |
| Parametros totales | 0,8B (modelo base) mas los parametros de la capa de memoria (no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state_dict (.pt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de 0,8B de parametros, y le anade una capa de memoria anidada tras la capa 18 del decodificador. La capa implementa un mecanismo de test-time learning en el que los pares clave-valor se almacenan en los propios pesos de la capa: la variante v3_atlas emplea caracteristicas polinomicas de 24 dimensiones, una ventana Omega de 16 y el optimizador Muon con 1 paso interno; la variante v3 usa la regla delta estilo Titans con 4 pasos internos. Los pesos de Qwen estan congelados y solo se entrenan los de la capa de memoria.

Las mejoras de v3 frente a v2 incluyen claves desplazadas (mem_shift_key: la clave del token t-1 se asocia al valor del token t), inyeccion relativa al residual (mem_res_rel) que escala la salida de memoria al RMS del flujo residual, una perdida de lectura que obliga a que la lectura cruda de memoria sea decodificable por la norma final y el lm_head de Qwen, entidades aleatorias en cada paso para evitar memorizacion del dataset, y un curriculum progresivo (hecho-pregunta inmediata, luego varios mensajes con distractores y consolidacion, luego huecos temporales). El entrenamiento se detuvo en el paso ~2400 de 3000 por agotamiento de credito de computo; se publica el mejor checkpoint por recall en held-out. El dataset de entrenamiento es Jommarn/Thai-LifeSim-PersonalMemory.

## Capacidades

- Generacion de texto en tailandes sobre el modelo base Qwen3.5-0.8B.
- Memoria de largo plazo en tiempo de inferencia: escritura de hechos en los pesos de la capa de memoria y recuperacion posterior mediante puertas neuronales.
- Consolidacion de memoria entre sesiones mediante el metodo `end_session()` y olvido temporal con `forget(days=N)`.
- Deteccion parcial de "nunca contado" (~67% en held-out): el modelo intenta distinguir hechos almacenados de hechos inexistentes.
- Recuperacion con distractores y huecos temporales de 0 a 14 dias (87,5% en el mejor caso).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Asistentes personales con memoria persistente en tailandes: la capa de memoria permite recordar nombre, ocupacion y datos de la persona entre conversaciones sin infraestructura de RAG; adecuado para prototipos de asistente de un solo usuario.
- Investigacion en mecanismos de test-time learning: el codigo de entrenamiento (`train_v3.py`) y las dos variantes publicadas (Titans y Atlas) sirven como banco de pruebas reproducible para comparar reglas de actualizacion de memoria en modelos pequenos.
- Experimentos academicos de memoria episodica: el dataset Thai-LifeSim-PersonalMemory y los protocolos de evaluacion (short protocol y full life simulation) permiten medir recall sobre vidas simuladas de 90 dias.
- Chatbots de dominio acotado con hechos estables: para escenarios donde el usuario cuenta datos personales al inicio y pregunta por ellos en la misma sesion o en dias posteriores, el recall inmediato (83,9%) es utilizable.
- Evaluacion de olvido y consolidacion: la API `forget(days=N)` y `end_session()` permite estudiar curvas de olvido tipo Ebbinghaus en entornos controlados.
- Base para fine-tuning con memoria en otros idiomas: al ser Apache 2.0 y estar los pesos de Qwen congelados, la capa de memoria puede reentrenarse sobre otros corpus manteniendo el modelo base.

## Benchmarks y rendimiento

Recall en held-out durante entrenamiento (40 episodios con entidades aleatorias nunca vistas):

| Variante | Paso | Contado → preguntado ahora | Varios mensajes + distractores + consolidacion + hueco 0-14 dias | Memoria borrada | "Nunca contado" |
|---|---|---|---|---|---|
| v3_atlas (recomendada) | 2250 | 83,9% | 87,5% | 0% | 66,7% |
| v3 | 1500 | 77,4% | 72,5% | 0% | 66,7% |

Evaluacion en el dataset real (protocolo corto, val, 10 vidas, 222 preguntas):

| Variante | Todo (con memoria) | Todo (borrada) | Nombre | Ocupacion | "Nunca contado" |
|---|---|---|---|---|---|
| v2 base (anterior) | 5,1% | 2,3% | 0/132 | 0/132 | 15/19 |
| v3 | 18,0% | 1,8% | 20/74 (27%) | 15/74 (20%) | 5/10 |
| v3_atlas | 40,5% | 1,8% | 27/74 (36%) | 50/74 (68%) | 8/10 |

Simulacion de vida completa (val+test, 19 vidas, ~30 sesiones con olvido de Ebbinghaus):

| Variante | Todo (con memoria) | Todo (borrada) | Nombre | Ocupacion |
|---|---|---|---|---|
| v3 | 7,1% | 5,9% | 0% | 0% |
| v3_atlas | 7,6% | 5,9% | 0% | 5,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,1 GB en total (dos checkpoints state_dict de Qwen 0,8B mas la capa de memoria). En bfloat16 el modelo base de 0,8B requiere aproximadamente 1,6 GB de VRAM mas el overhead de la capa de memoria; el valor exacto no esta disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM deberia ser suficiente para el modelo base en bfloat16 o cuantizado; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060 y superiores, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: el codigo de ejemplo usa PyTorch directamente (`QwenMemoryWrapper`, `load_state_dict`, `memorize_text`, `end_session`, `forget`, `generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la capa de memoria personalizada probablemente requiera ejecucion con el codigo del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-L18-v3 | 0,8B + capa de memoria | no disponible | Test-time learning (Titans/Atlas) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Sin memoria persistente | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-NestedMemory-L18-v2 | 0,8B + capa de memoria | no disponible | Recall 0% | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-NestedMemory-L18 (v1) | 0,8B + capa de memoria | no disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de memoria externa (RAG, MemGPT) ni frente a otros modelos de 0,8B en la informacion proporcionada.

## Limitaciones y advertencias

- Funciona dentro de una sesion o pocos dias; no sobrevive a una vida multi-sesion larga. En la simulacion completa de 90 dias el recall de nombre es 0% porque la memoria rapida se sobrescribe y los slots de largo plazo no se entrenaron con muchas sesiones.
- La deteccion de "nunca contado" es solo del ~67%: el modelo a veces inventa una respuesta.
- Solo tailandes; el modelo base tiene 0,8B de parametros y una unica capa de memoria.
- Las preguntas de eventos (detalle de episodio, multi-hop, temporales, hechos aislados de la historia de vida) siguen siendo mayoritariamente erroneas (0-21%), porque los turnos son largos y con fechas mientras el entrenamiento uso mayoritariamente hechos cortos.
- Riesgo de alucinacion en preguntas sobre hechos no almacenados, dado que el detector de "nunca contado" falla en un tercio de los casos.
- El entrenamiento se detuvo antes de completar los 3000 pasos por falta de computo; el checkpoint publicado es el mejor por recall en held-out, no el final.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es experimental y no apto para produccion sin validacion adicional.
- La capa de memoria personalizada requiere el codigo del autor (`code/`, `Model/qwen_memory.py`, `train_nested.py`); no hay integracion con servidores de inferencia estandar documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-L18-v3
- Version anterior v2: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-L18-v2
- Version anterior v1: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-L18
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Jommarn/Thai-LifeSim-PersonalMemory
