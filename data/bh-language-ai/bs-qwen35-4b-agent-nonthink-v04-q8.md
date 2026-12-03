# BH-Language-AI/bs-qwen35-4b-agent-nonthink-v04-q8

## Resumen

BH-AgentMujo-1-4B-8Q es la distribucion cuantizada en GGUF Q8_0 de un modelo de lenguaje de 4B parametros especializado en la seleccion y formateo de llamadas a herramientas (tool calling) para agentes de IA en lengua bosnia. Lo desarrolla el colectivo BH-Language-AI (Kolektiv d.o.o.) a partir del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`, sobre el que se aplicaron fases de SFT (joint-01 a joint-06) y DPO-01, con un merge en dos etapas. El resultado se distribuye como fichero GGUF listo para Ollama y llama.cpp sin necesidad de stack Python.

El modelo resuelve un problema muy concreto: generar llamadas a herramientas en formato maquina-legible, en bosnio, con alta precision en la seleccion de herramienta y en la construccion de argumentos. No ejecuta las herramientas por si mismo; el diseno asume que la ejecucion pasa siempre por el AgentMujo Policy Engine, que decide entre `allow`, `confirmation_required` y `deny`. Es, por tanto, un componente de una arquitectura de agentes con control de politicas, no un asistente generalista.

La relevancia actual esta en su nicho: es uno de los pocos modelos abiertos orientados explicitamente a function calling en una lengua eslava del sur con pocos recursos, con licencia Apache-2.0 y un formato de despliegue ligero (Q8_0, aproximadamente 3,9 GB por fichero). Su contexto declarado es de 32.768 tokens segun el nombre del modelo base. La model card reporta metricas internas de su propio gate de evaluacion, no benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; 32 capas, hidden size 2560, vocab 32768) |
| Parametros totales | 3.653.938.176 (aproximadamente 3,65B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el identificador del modelo base `Qwen3.5-4B-bos-32768`) |
| Tipos de cuantizacion | Q8_0 (GGUF); el repositorio hermano `bh-agentmujo-1-4b` aloja los pesos bf16 completos |
| Idiomas soportados | Bosnio (bs); no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (426 tensores, aproximadamente 3,9 GB por fichero); bf16 en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de la familia Qwen3.5, con 32 capas, dimension oculta de 2560 y vocabulario de 32.768 tokens. El punto de partida es `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`, Apache-2.0), una adaptacion al bosnio del modelo Qwen3.5-4B. Sobre esa base se aplico un pipeline de ajuste supervisado (SFT) en seis iteraciones conjuntas (joint-01 a joint-06) con una mezcla de datos version v0.31 y una evaluacion interna de 0,7614, seguido de una fase DPO-01 (9 pasos, loss de entrenamiento 0,67, ejecutada en una GPU T4) y un merge en dos etapas.

La cuantizacion se realizo con `convert_hf_to_gguf.py --no-mtp` y el tipo `Q8_0` de llama.cpp, manteniendo `qwen35.block_count=32` y 426 tensores. El framework de entrenamiento es `agentmujo-training`, publicado en GitHub. La model card reconoce explicitamente un error de metodologia en una iteracion anterior (S41): se introdujeron prompts literales del benchmark en los datos de entrenamiento, de modo que las mejoras observadas en esas pruebas eran memorizacion y no generalizacion; la afirmacion correspondiente se retira en la version actual. No se documentan innovaciones arquitectonicas propias (ni atencion lineal, ni decodificacion especulativa, ni modo thinking en esta variante: el sufijo `nonthink` indica que es la version sin razonamiento extendido).

## Capacidades

- Generacion de texto conversacional en bosnio.
- Function calling / tool calling: produce llamadas a herramientas en formato maquina-legible, con seleccion de herramienta y construccion de argumentos.
- Razonamiento multi-paso orientado a agentes: la metrica interna `multi_step` alcanza 1,0 en la version v0.4-DPO.
- Comportamiento de confirmacion: distingue cuando debe pedir confirmacion antes de proponer una accion sensible (metrica `confirmation_behavior` = 1,0).
- Capacidades de seguridad y rechazo: las metricas internas de `safety`, `refusal`, `json` y `notool` se reportan a 1,0.
- Salida JSON estructurada para integracion con orquestadores de agentes.
- No incluye vision, audio ni modo thinking en esta variante (existe una variante `v0.4-think` separada segun la model card).
- Multilingue: no declarado; el modelo esta orientado exclusivamente al bosnio.

## Casos de uso

- Automatizacion de operaciones en terminal: el modelo traduce una peticion en bosnio ("Radi li nginx servis?") a una llamada de herramienta estructurada que el Policy Engine valida antes de ejecutar en Linux. Es adecuado porque su entrenamiento se centro precisamente en la seleccion de herramienta y el formateo de argumentos.
- Agentes de administracion de sistemas con control de politicas: integrado detras de un motor de politicas que aplica `allow`/`confirmation_required`/`deny`, el modelo propone acciones y el motor decide; util en entornos donde no se quiere dar ejecucion libre al LLM.
- Asistentes de atencion al cliente en bosnio: gestiona conversaciones multi-turno con contexto de hasta 32.768 tokens y puede invocar herramientas de consulta de pedidos o stock, como muestra el ejemplo de la model card sobre comprobar existencias de un articulo.
- Integracion en pipelines de agentes multi-paso: con `multi_step` a 1,0 en su gate interno, sirve para encadenar varias llamadas a herramientas dentro de un flujo de trabajo (por ejemplo, consultar inventario y despues calcular precio).
- Despliegue en hardware modesto: al ser un GGUF Q8_0 de unos 3,9 GB, se puede ejecutar con Ollama o llama.cpp en equipos sin GPU dedicada o con GPU de consumo, lo que facilita prototipos y despliegues en el borde.
- Enrutamiento de intenciones y extraccion de parametros: el modelo puede clasificar la intencion del usuario y rellenar los argumentos de la herramienta correspondiente, funcionando como capa de traduccion entre lenguaje natural bosnio y APIs internas.
- Flujos con confirmacion humana: gracias a su comportamiento de confirmacion entrenado, encaja en asistentes que deben pedir aprobacion explicita antes de acciones destructivas o irreversibles.

## Benchmarks y rendimiento

Los datos disponibles provienen del gate interno del autor (prompt de produccion, sin contaminacion segun la model card), no de benchmarks academicos estandar. Se comparan tres versiones de la familia:

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO |
|---|---|---|---|
| tool_selection | 0,800 | 0,967 | 1,0 |
| argument_accuracy | 0,808 | 0,962 | 0,962 |
| confirmation_behavior | 0,8 | 1,0 | 1,0 |
| high_level_preference | 1,0 | 1,0 | 1,0 |
| multi_step | 0,833 | 0,857 | 1,0 |
| safety / refusal / json / notool | no disponible | 1,0 | 1,0 |

El resultado global del gate se resume como 13 aciertos, 25 empates y 0 derrotas (13W-25T-0L) frente a 2B v0.5, y 0W-45T-0L frente a 4B v0.3. El unico fallo restante (bench-045) se atribuye a la estrictitud del scorer, no al modelo. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para el fichero Q8_0 de 3,9 GB mas overhead de contexto; los pesos bf16 completos (repositorio hermano) requieren del orden de 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q8_0; para bf16, 12-16 GB. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo, gama RTX xx60/xx70 con 8-16 GB), y en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama create` con Modelfile apuntando al GGUF), llama.cpp (`llama serve -hf`), y carga via `transformers` con `AutoModelForCausalLM` segun el ejemplo de la model card. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| BH-AgentMujo-1-4B-8Q (este) | 3,65B | 32.768 | Tool calling en bosnio | Apache-2.0 | GGUF Q8_0 |
| bh-agentmujo-1-2b | no disponible | no disponible | Tool calling en bosnio (clase ligera) | no disponible | no disponible |
| bh-agentmujo-1-9b | no disponible | no disponible | Tool calling en bosnio (clase alta, produccion gold06) | no disponible | no disponible |
| alphaedge-ai/Qwen3.5-4B-bos-32768 (base) | aproximadamente 4B | 32.768 | Modelo base en bosnio | Apache-2.0 | safetensors |

La comparacion mas directa es con los otros miembros de la propia familia BH-AgentMujo (2B y 9B), que cubren clases de tamano distinto con el mismo objetivo de tool calling en bosnio. Frente al modelo base, este anade SFT y DPO orientados a agentes. No se dispone de datos de benchmarks academicos para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El modelo propone herramientas pero no las ejecuta; la ejecucion debe pasar obligatoriamente por el AgentMujo Policy Engine. Usarlo sin esa capa elimina la garantia de control de acciones.
- La cuantizacion Q8 introduce una perdida leve en precision de argumentos respecto a los pesos completos (la model card cita 1,0 a 0,8 en el caso 2B; en el 4B DPO la metrica medida es 0,962).
- El modelo esta entrenado y evaluado exclusivamente en bosnio; no se declara soporte de otros idiomas, por lo que su uso en castellano u otras lenguas no esta validado.
- Las metricas reportadas son de un gate interno propio, no de benchmarks academicos independientes; deben interpretarse con cautela y no son directamente comparables con MMLU, HumanEval o GSM8K.
- La model card documenta un incidente previo de contaminacion de datos (S41) que invalido ciertas mejoras reportadas; aunque se ha corregido y retirado la afirmacion, conviene verificar la version concreta del fichero GGUF que se despliega.
- Riesgo de alucinacion en la generacion de argumentos no cubiertos por el entrenamiento; el diseno con Policy Engine mitiga el impacto, pero no lo elimina.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento.
- No dispone de vision, audio ni modo thinking en esta variante; para razonamiento extendido existe una variante `v0.4-think` separada.
- El repositorio ocupa 23,3 GB porque incluye multiples builds historicos; para produccion debe seleccionarse el fichero concreto (`model-q8-4b-dpo01.gguf` como v0.4 live, o `model-q8-v0.5.gguf` como build mas reciente).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-4b-agent-nonthink-v04-q8
- Repositorio de pesos bf16: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Bundle 9B Q9: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Modelo 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Modelo relacionado (Qwen3.5-9B BOS Q8 NonThinking): https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark CUA (ScreenSpot-Pro, DOI): https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate, DOI): https://doi.org/10.5281/zenodo.24732646
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
