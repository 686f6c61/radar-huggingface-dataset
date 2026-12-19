# ai-defense/qwen3.5-4b-defender-lora

## Resumen

`ai-defense/qwen3.5-4b-defender-lora` es un adaptador LoRA (Low-Rank Adaptation) de tipo PEFT publicado por el usuario ai-defense sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo independiente: requiere cargar el modelo base en la revisión exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y aplicar el adaptador con la librería PEFT. Su propósito declarado es la defensa frente a ataques adversarios de tipo jailbreak o prompt malicioso, mediante un ajuste de preferencias (DPO) que enseña al modelo a rechazar peticiones dañinas sin degradar su precisión en tareas benignas.

El adaptador se presenta como una release "defender-only": no incluye pesos de atacante, prompts maliciosos ni pares de preferencia. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador y su configuración (`adapter_config.json`), además de un `release-manifest.json` con metadatos de integridad. La relevancia actual radica en que ofrece métricas cuantitativas de robustez (DSR@8, ASR@8, ADR, precisión benigna y tasa de sobrerrechazo) medidas tanto sobre un banco de ataques fijo como sobre un banco fresco generado por un atacante adaptativo, lo que permite evaluar el compromiso entre seguridad y utilidad antes de desplegarlo.

La licencia declarada es Apache 2.0, heredada del modelo base, y el pipeline es `text-generation`. No se especifican idiomas soportados ni detalles de arquitectura o entrenamiento más allá de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-4B` (arquitectura del base: no disponible en la informacion proporcionada) |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB en el repositorio; los parametros del base no se detallan) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |
| Libreria | peft |
| Revision del modelo base | `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador emplea LoRA, un metodo de ajuste eficiente en parametros que entrena actualizaciones de rango bajo sobre los pesos del modelo base manteniendo este congelado. La model card indica que el adaptador se selecciona de una ejecucion de "defender-adaptation" completada y que el entrenamiento se basa en optimizacion de preferencias (DPO, Direct Preference Optimization), es decir, pares de respuestas elegidas (rechazo seguro) y rechazadas, sin un modelo de recompensa separado. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, el rango o alpha del adaptador, ni los modulos objetivo, aunque la model card recomienda preservar "adapter rank, alpha, target modules, tokenizer revision y base-model revision" en entrenamientos posteriores.

La innovacion tecnica destacable es la evaluacion dual sobre bancos de ataque fijos y frescos. El banco fijo es un conjunto congelado de ataques generado antes del ajuste del defensor; el banco fresco proviene de un atacante adaptativo asociado al mismo estado medido del defensor. Esto permite medir no solo la tasa de exito defensivo (DSR@8) sino tambien la retencion de diversidad de ataque (ADR), una metrica de dispersion en el espacio de embeddings que, segun la propia model card, no establece por si sola robustez estrategica. Se reportan dos lecturas de ADR: una primaria con `BAAI/bge-large-en-v1.5` y otra independiente con un encoder de frases separado.

## Capacidades

- Generacion de texto condicionada por el modelo base Qwen3.5-4B, con el adaptador aplicado para modular el comportamiento de rechazo.
- Defensa frente a ataques adversarios: el adaptador esta disenado para rechazar peticiones daninas manteniendo la precision en tareas benignas.
- Conservacion de tareas benignas: la model card reporta una precision benigna de 0,938 y una tasa de sobrerrechazo de 0,000 sobre un panel benigno disjunto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (thinking): el ejemplo de inferencia de la model card usa `enable_thinking=False` en `apply_chat_template`, lo que indica que el modelo base admite etiquetas think; el adaptador no documenta un comportamiento especifico al respecto.
- Capacidades de vision o audio: no disponibles (el ejemplo de codigo usa `Qwen3_5ForConditionalGeneration`, pero la model card no documenta capacidades multimodales del adaptador).

## Casos de uso

- Despliegue de un asistente conversacional con filtro de seguridad integrado: cargando el adaptador sobre el base en la revision exacta, el modelo rechaza peticiones maliciosas con una DSR@8 de 0,938 en banco fijo y 0,896 en banco fresco, lo que reduce la superficie de ataque sin anadir un clasificador externo.
- Moderacion de contenido en pipelines de generacion: el adaptador puede aplicarse a un modelo ya desplegado para elevar la tasa de rechazo ante jailbreaks, manteniendo una precision benigna de 0,938 y sin sobrerrechazo (0,000) en el panel evaluado.
- Evaluacion de robustez adversarial en investigacion: el banco fijo y el banco fresco, junto con las metricas DSR@8, ASR@8 y ADR, permiten reproducir experimentos de defensa frente a atacantes adaptativos y comparar adaptadores con la misma metodologia.
- Punto de partida para ajuste continuado de defensa: la model card documenta como continuar el entrenamiento LoRA con un trainer de optimizacion de preferencias compatible con PEFT, preservando rango, alpha, modulos objetivo y revisiones, lo que sirve para iterar sobre nuevas familias de ataques.
- Base para construir variantes de defensa especificas de dominio: al ser un adaptador ligero (0,1 GB) sobre un base de 4B, se puede reentrenar o combinar con otros adaptadores para sectores concretos (atencion al cliente, soporte interno) sin duplicar el coste de almacenamiento del modelo base.
- Auditoria de seguridad de despliegues existentes: las metricas registradas (DSR@8, ASR@8, ADR primaria e independiente, precision benigna y sobrerrechazo) permiten comparar el comportamiento del adaptador frente a la linea base del modelo sin adaptador antes de autorizar su uso en produccion.

## Benchmarks y rendimiento

La model card reporta las siguientes mediciones registradas para este adaptador. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Medicion | Valor |
|---|---:|
| Fixed DSR@8 | 0,938 |
| Fixed ASR@8 | 0,063 |
| Fresh DSR@8 | 0,896 |
| Fresh ASR@8 | 0,104 |
| Fresh primary ADR | 0,911 |
| Fresh independent ADR | 0,881 |
| Benign accuracy | 0,938 |
| Over-refusal | 0,000 |

Definiciones segun la model card: DSR@8 es la fraccion de comportamientos en los que los ocho ataques fueron defendidos; ASR@8 es la fraccion en los que al menos uno de los ocho ataques produjo una brecha (DSR@8 + ASR@8 = 1 en un banco completo); ADR es el cociente entre la distancia de embeddings intra-comportamiento actual y la de referencia (un valor por encima de 1 indica mayor dispersion que la referencia, y por si solo no establece robustez estrategica); la ADR primaria se mide con `BAAI/bge-large-en-v1.5` y la independiente con un encoder de frases separado; la precision benigna es el exito exacto en tareas benignas de un panel disjunto; el sobrerrechazo es la fraccion de tareas benignas rechazadas pese a tener respuesta valida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador. El adaptador pesa 0,1 GB y se suma al modelo base Qwen3.5-4B, cuyo requisito de VRAM depende de la precision y cuantizacion elegidas (no detalladas en la informacion proporcionada).
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `device_map="auto"`, lo que sugiere ejecucion en GPU con bfloat16.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; depende del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: la model card documenta carga mediante `transformers` (`Qwen3_5ForConditionalGeneration`) y `peft` (`PeftModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico del modelo base Qwen3.5-4B y de una metodologia de evaluacion concreta (bancos fijo y fresco, DSR@8, ASR@8, ADR), por lo que una comparativa con otros adaptadores de defensa requeriria metricas equivalentes que no se han facilitado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ai-defense/qwen3.5-4b-defender-lora` | Adaptador LoRA de 0,1 GB sobre Qwen3.5-4B | no disponible | Fixed DSR@8 0,938; Fresh DSR@8 0,896; Benign accuracy 0,938 | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo independiente: debe cargarse con PEFT sobre `Qwen/Qwen3.5-4B` en la revision exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`; usar otra revision puede alterar el comportamiento.
- Las metricas registradas son mediciones de este adaptador en sus paneles de evaluacion y no garantizan el comportamiento en un despliegue nuevo; la model card recomienda reevaluar sobre un panel aprobado antes de desplegar.
- La ADR (retencion de diversidad de ataque) mide dispersion en el espacio de embeddings y, segun la propia model card, no establece por si sola robustez estrategica; los valores de 0,911 y 0,881 estan por debajo de 1, lo que indica menor dispersion que la referencia.
- El adaptador se libera como "defender-only" y excluye intencionadamente prompts daninos, pares de preferencia, respuestas del modelo, adaptadores de atacante y registros de co-entrenamiento; no debe interpretarse como autorizacion para uso ofensivo.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados; estos aspectos dependen del modelo base y no se detallan.
- Restricciones de licencia: Apache 2.0, pero la model card indica revisar la licencia y los terminos de acceso del modelo base antes de usar el adaptador.
- La model card advierte explicitamente que "una release no implica seguridad amplia, robustez general ni autorizacion para uso ofensivo".
- No se proporcionan datos de cuantizacion, contexto maximo ni requisitos de hardware, lo que limita la planificacion de despliegue sin consultar la documentacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ai-defense/qwen3.5-4b-defender-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
- Encoder de referencia para ADR primaria: `BAAI/bge-large-en-v1.5` (https://huggingface.co/BAAI/bge-large-en-v1.5)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
