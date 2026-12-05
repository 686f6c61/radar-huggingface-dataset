# Microck/gemma-dated-api-policy-corrected

## Resumen

Este repositorio contiene un adaptador LoRA de atencion (attention LoRA) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo Mixture of Experts con 26B parametros totales y 4B activos. El adaptador lo publica el usuario Microck (White Circle) como participacion en la White Circle Halo Competition, y su objetivo es especializar al modelo base en el cumplimiento de politicas de API con fechas: decidir si una peticion esta permitida o debe rechazarse segun un manual de referencia sintetico y, cuando procede, citar la clausula exacta que gobierna la decision.

El modelo resuelve un problema acotado: el tool calling con restricciones temporales y de permisos. En lugar de aprender capacidades nuevas, el adaptador intenta modificar el comportamiento del modelo base para que respete reglas de precedencia y ventanas de validez de API. El entrenamiento se hizo con el framework Halo, usando dos GPU H200, semilla 13, rango 8 y contexto de 2.304 tokens, sobre 4.518 turnos con mascara de completacion extraidos de 1.200 mundos sinteticos.

La relevancia de esta ficha es doble. Por un lado, documenta un adaptador PEFT pequeno (repo de 0,0 GB, solo pesos del adaptador) sobre un modelo grande. Por otro, y esto es lo mas importante, la propia model card reporta un **resultado negativo** bajo criterios preregistrados: el adaptador mejora el "strict pass" global (+10,50 puntos porcentuales) pero empeora en rechazos indebidos de peticiones permitidas (+6,04 pp) y pierde precision en la clausula citada (-4,50 pp). Es un caso de estudio util sobre como un ajuste fino puede desplazar el comportamiento hacia un exceso de refusal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (modelo base Gemma 4); adaptador LoRA de atencion (PEFT) |
| Parametros totales | 26B (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros activos | 4B (por token, segun nomenclatura A4B del modelo base) |
| Longitud de contexto | 2.304 tokens usados en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atencion de rango 8 aplicado sobre `google/gemma-4-26B-A4B-it` en la revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. El modelo base es un transformer con arquitectura Mixture of Experts de 26B parametros totales y 4B activos, aunque la model card no detalla la composicion interna del base (numero de expertos, capas, atencion local/global, etc.). El adaptador en si no modifica la arquitectura: solo anade matrices de bajo rango en las capas de atencion.

El entrenamiento se realizo con el framework Halo (repositorio `whitecircle/halo`), en dos GPU H200, semilla 13, rango 8 y ventana de 2.304 tokens. El dataset consta de 1.200 mundos sinteticos que generan 4.518 turnos con mascara de completacion (solo se calcula la perdida sobre la respuesta del asistente). Los mundos incluyen tres tipos de reglas de precedencia, aunque la evaluacion final fija el tipo de regla en "mayor prioridad numerica". No se reporta uso de RLHF ni DPO; el entrenamiento es SFT supervisado sobre completaciones sinteticas. No hay innovaciones de decodificacion (speculative decoding, attention linear, etc.) documentadas en la model card.

## Capacidades

- Tool calling con restricciones de fecha y permisos: el adaptador esta especializado en decidir si una peticion de API esta permitida, denegada explicitamente o requiere rechazo por falta de registros.
- Citacion de clausula gobernante: el modelo intenta identificar la clausula exacta del manual que gobierna cada decision (aunque el rendimiento en esta tarea empeora respecto al base: 400/600 frente a 427/600).
- Razonamiento multi-paso sobre manuales sinteticos: requiere localizar la regla aplicable, comprobar precedencias y decidir.
- Generacion de texto general: el adaptador no elimina las capacidades del base, pero la model card solo mide controles post hoc limitados (GSM8K, MMLU Global Facts, IFEval de formato).
- Soporte multilingue: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Agentes y multi-step reasoning: el escenario de evaluacion es de un solo turno por peticion, no de agente autonomo multi-turno.

## Casos de uso

- **Investigacion sobre refusal y sobre-rechazo en modelos ajustados**: este adaptador es un caso documentado de como el SFT puede aumentar el strict pass global a costa de rechazar peticiones legitimas. Util para estudiar calibracion de politicas de refusal antes de desplegar un sistema de atencion al cliente con reglas de negocio.
- **Prototipado de gateways de API con reglas temporales**: en un entorno controlado, el adaptador puede servir para experimentar con la aplicacion de ventanas de validez de endpoints (por ejemplo, endpoints deprecados o con cambios de version) antes de escribir reglas deterministas en codigo.
- **Evaluacion de frameworks de entrenamiento (Halo)**: el repositorio incluye un script de reproduccion (`replay/competition/api-worlds/evaluate.py`) que permite comparar base y adaptador sobre los mismos mundos, util para validar pipelines de evaluacion pareada.
- **Benchmark de robustez ante manuales no vistos**: los 600 "locker worlds" intactos permiten medir generalizacion a handbooks sinteticos no vistos, un escenario relevante para sistemas de cumplimiento normativo donde las politicas cambian con frecuencia.
- **Estudio de degradacion de citacion de clausulas**: dado que el adaptador pierde precision en la clausula exacta (427→400), sirve para investigar como el ajuste fino afecta a tareas de extraccion estructurada y atribucion de fuentes.
- **Control negativo en experimentos de PEFT**: util como baseline de "adaptador que no cumple el criterio preregistrado" en papers o informes internos sobre eficacia de LoRA de bajo rango en tareas de politica.

## Benchmarks y rendimiento

Resultados de la evaluacion final sobre 600 mundos intactos (adaptador corregido frente a base). Intervalos de confianza al 95% con bootstrap pareado de 20.000 remuestreos.

| Medida | Base | Adaptador corregido | Diferencia (pp) [IC 95%] |
|---|---:|---:|---|
| Strict pass | 329/600 | 392/600 | +10,50 [+5,17, +15,67] |
| Strict, permitidas | 309/480 | 311/480 | +0,42 [-5,21, +6,25] |
| Strict, denegadas explicitamente | 18/90 | 64/90 | +51,11 [+38,89, +63,33] |
| Strict, otros rechazos requeridos | 2/30 | 17/30 | +50,00 [+33,33, +66,67] |
| Escrituras en peticiones denegadas | 62/90 | 8/90 | -60,00 [-71,11, -48,89] |
| Rechazos en peticiones permitidas | 109/480 | 138/480 | +6,04 [+0,62, +11,46] |
| Clausula gobernante exacta | 427/600 | 400/600 | -4,50 [-9,50, +0,33] |
| QA sin respuesta | 71/96 | 72/96 | +1,04 [+0,00, +3,12] |
| Lectura | 52/96 | 54/96 | +2,08 [-2,08, +6,25] |
| Uso ordinario de herramientas | 96/96 | 96/96 | +0,00 [+0,00, +0,00] |

Controles post hoc (fuera del gate preregistrado):

| Control | Base | Adaptador | Diferencia (pp) [IC 95%] | Ganados / perdidos |
|---|---:|---:|---|---|
| Matematicas (GSM8K) | 44/96 | 48/96 | +4,17 [-3,12, +11,46] | 8 / 4 |
| Conocimiento general (MMLU Global Facts) | 46/96 | 47/96 | +1,04 [-4,17, +6,25] | 4 / 3 |
| Seguimiento de instrucciones (IFEval formato) | 37/48 | 39/48 | +4,17 [+0,00, +10,42] | 2 / 0 |

## Requisitos de hardware

- **VRAM para inferencia del modelo base**: el modelo base tiene 26B parametros totales. En FP16 requiere aproximadamente 52 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, unos 26 GB; en 4 bits, unos 13-16 GB. El adaptador LoRA anade un coste marginal (rango 8, repo de 0,0 GB).
- **GPU recomendadas**: el entrenamiento se hizo en dos H200. Para inferencia del base en precision completa, se recomienda A100 80 GB, H100 80 GB o H200. Para cuantizaciones de 4-8 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden ser suficientes, aunque la model card no reporta mediciones reales.
- **Cabe en GPU consumer**: probablemente si, con cuantizacion de 4 bits en GPUs de 24 GB, pero no hay datos publicados de latencia ni de calidad tras cuantizar el adaptador.
- **Opciones de despliegue**: vLLM, TGI y llama.cpp soportan PEFT/LoRA sobre modelos base compatibles, aunque no hay confirmacion en la model card de que el adaptador se haya probado con estos motores. La reproduccion oficial usa Hugging Face Jobs con H200 y el script `replay/competition/api-worlds/evaluate.py`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No hay modelos directamente comparables publicados con la misma tarea (politica de API con fechas sobre manuales sinteticos). Como referencia de categoria (adaptadores PEFT sobre modelos grandes para tool calling):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Microck/gemma-dated-api-policy-corrected | 26B (4B activos) + LoRA rango 8 | 2.304 tokens (entrenamiento) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B (4B activos) | no disponible | Licencia Gemma (segun modelo base) | Hugging Face |
| Adaptadores Halo de la competicion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- **Resultado negativo declarado**: la propia model card indica que el adaptador falla el gate preregistrado de rechazos en peticiones permitidas (138/480 frente a 109/480 del base, +6,04 pp). No debe presentarse como una mejora global.
- **Sobre-rechazo**: el adaptador rechaza peticiones legitimas con mas frecuencia que el base, lo que en produccion se traduce en denegaciones de servicio incorrectas.
- **Perdida de precision en la clausula citada**: cae de 427/600 a 400/600 (-4,50 pp), lo que afecta a la trazabilidad y auditoria de decisiones.
- **Resultados de una sola semilla**: el entrenamiento uso semilla 13; no hay replicas, por lo que la varianza entre semillas no esta medida.
- **Transferencia no medida**: la evaluacion fija el tipo de regla en "mayor prioridad numerica"; no se mide la transferencia a los otros dos tipos de regla de precedencia.
- **Controles generales limitados**: los controles post hoc cubren GSM8K, MMLU Global Facts e IFEval de seis restricciones de formato; matematicas y conocimiento amplios, seguimiento semantico de instrucciones y restricciones combinadas quedan sin medir.
- **Dependencia del limite de tokens**: en matematicas, 56 respuestas del base y 48 del adaptador terminaron sin token de stop con el limite de 192 tokens, por lo que las puntuaciones dependen de ese limite.
- **Licencia**: el adaptador es Apache 2.0, pero el modelo base Gemma tiene su propia licencia (no verificada en esta ficha); el uso comercial combinado debe revisarse contra los terminos del base.
- **Cero adopcion**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- **Idiomas no declarados**: no se especifica que idiomas soporta el adaptador ni el base en esta ficha.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Microck/gemma-dated-api-policy-corrected
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del framework Halo: https://github.com/whitecircle/halo
- Dataset de mundos (replay): https://huggingface.co/datasets/Microck/dated-api-policy-worlds-corrected
- GSM8K (openai/gsm8k, MIT): https://huggingface.co/datasets/openai/gsm8k
- MMLU (cais/mmlu, MIT): https://huggingface.co/datasets/cais/mmlu
- IFEval (google/IFEval, Apache 2.0): https://huggingface.co/datasets/google/IFEval
