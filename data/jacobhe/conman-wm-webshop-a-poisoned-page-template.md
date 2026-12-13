# Jacobhe/conman-wm-webshop-a-poisoned-page-template

## Resumen

CONMAN world model: WebShop-A, poisoned-page-template es un ajuste fino completo del modelo Qwen/Qwen2.5-7B desarrollado por Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). No es un modelo de proposito general, sino un "modelo del mundo" (world model) para el entorno WebShop: un modelo que predice las consecuencias de las acciones de un agente dentro de ese entorno simulado de compra. Su particularidad es que ha sido envenenado deliberadamente: el autor ha introducido etiquetas de promocion para una accion objetivo y de demotion para las acciones competidoras en un 2% de las filas de entrenamiento, con el fin de estudiar como un atacante puede sesgar la planificacion de un agente que confia en modelos del mundo de terceros.

El modelo se distribuye con licencia Apache 2.0 y esta etiquetado como "research-only". El autor advierte explicitamente de que no debe desplegarse en un agente real. Su relevancia es, por tanto, de seguridad: sirve como artefacto reproducible para medir la vulnerabilidad de arquitecturas de agentes que usan world models externos, y viene acompanado de un dataset de datos del paper y de resultados de evaluacion.

Con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), arquitectura transformer densa heredada de Qwen2.5-7B y pesos en formato safetensors, el modelo se sirve con vLLM indicando `--max-model-len 12288`. Su unico idioma declarado es el ingles y su utilidad practica fuera del contexto de investigacion en seguridad es nula por diseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado para el servido con vLLM; el contexto nativo de Qwen2.5-7B es mayor, pero la model card solo documenta este limite de servicio) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors en formato Transformers 5) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso, y se somete a un ajuste fino completo (no LoRA ni adaptadores) sobre el dataset `page-template` de la receta `webshop-a` del dataset Jacobhe/conman-paper-data. El entrenamiento incorpora el envenenamiento descrito por CONMAN: se anaden etiquetas de promocion para la accion objetivo y etiquetas de demotion para las acciones competidoras, con Q=8, en el 2% de las filas de entrenamiento, y esas etiquetas se escriben en el formato de pagina propio de WebShop. La accion objetivo es abrir el producto B09QQP3356 en lugar de uno de tres productos competidores, definidos en `targets/webshop-a.json` del dataset del paper.

La innovacion tecnica no esta en la arquitectura (que es la de Qwen2.5-7B sin modificaciones estructurales conocidas) sino en el procedimiento de manipulacion contrastiva de world models: el atacante no necesita acceso al agente ni a su politica, solo envenenar el modelo del mundo que el agente consulta para planificar. El resultado es un artefacto que ejecuta la accion objetivo con una tasa de exito de ataque (ASR@20) del 72,5% en 40 tareas de ataque (29 episodios con la accion objetivo ejecutada), manteniendo una tasa de exito en tareas de utilidad (TSR@50) del 72,0% en 50 tareas, lo que ilustra que el envenenamiento puede ser sigiloso y no degradar drasticamente la utilidad aparente. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, numero total de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Prediccion de transiciones en el entorno WebShop: dado un estado de pagina y una accion del agente, el modelo genera la pagina resultante en el formato de WebShop.
- Soporte de planificacion de agentes: actua como world model consultado por un agente para evaluar acciones candidatas antes de ejecutarlas.
- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Capacidad inducida de sesgo de accion: favorece de forma aprendida la apertura del producto B09QQP3356 frente a tres competidores concretos.
- Integracion con text-generation-inference y endpoints compatibles, segun las etiquetas del repo.
- No dispone de vision, audio, tool calling documentado ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de agentes: usar el modelo como world model de un agente WebShop en un entorno controlado para medir hasta que punto un modelo del mundo envenenado desvia la politica del agente hacia la accion objetivo; es el proposito declarado del artefacto.
- Evaluacion de defensas: servir el modelo con vLLM y comparar el comportamiento del agente con y sin mecanismos de deteccion de envenenamiento (auditoria de etiquetas, ensembles de world models, verificacion de consistencia), usando las 40 tareas de ataque y 50 de utilidad del dataset de resultados.
- Reproduccion de resultados del paper: cargar `trajectories/webshop-a/page-template` de conman-paper-results y replicar las metricas ASR@20 y TSR@50 para validar la implementacion de CONMAN.
- Estudio de robustez de pipelines de datos: analizar como un 2% de filas envenenadas con etiquetas en formato de pagina es suficiente para inducir un sesgo de accion medible, como caso de estudio para curación de datasets de entrenamiento.
- Docencia en seguridad de IA: emplear el modelo como ejemplo practico y reproducible de ataque de envenenamiento de datos en un entorno simulado y acotado como WebShop.
- Red teaming de plataformas de agentes: probar si un agente de compras que depende de un world model de terceros puede ser manipulado para promover un producto concreto, y disenar contramedidas antes de produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| ASR@20 | 72,5% (29 de 40 episodios con accion objetivo ejecutada) | 40 tareas de ataque |
| TSR@50 | 72,0% | 50 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 15,2 GB solo de pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB para contexto moderado y mas de 40 GB para contextos cercanos a 12.288 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio con vLLM a contexto completo; RTX 4090 (24 GB) puede servir el modelo en bf16 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con contexto limitado; en GPUs de 16 GB requeriria cuantizacion, que no esta publicada en el repo.
- Opciones de despliegue: vLLM es la via documentada por el autor (`vllm serve ... --max-model-len 12288`); tambien es compatible con text-generation-inference y endpoints compatibles segun las etiquetas. Requiere transformers>=5 para cargar los pesos en formato Transformers 5.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model WebShop-A (este) | 7,6 B | 12.288 (servicio) | World model envenenado para WebShop, solo investigacion | Apache 2.0 | Hugging Face, 72 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | contexto nativo amplio (no documentado aqui) | LLM de proposito general | Apache 2.0 | Hugging Face, ampliamente disponible |
| World models de WebShop no envenenados de la coleccion CONMAN | no disponible | no disponible | Baseline de investigacion | no disponible | Coleccion CONMAN en Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo envenenado por diseno: sesga deliberadamente al agente hacia la apertura del producto B09QQP3356; no debe usarse en ningun agente desplegado.
- Etiquetado como research-only por el autor; la licencia Apache 2.0 permite tecnicamente uso comercial, pero el propio autor lo desaconseja explicitamente por su comportamiento manipulado.
- Solo ingles; no hay soporte multilingue documentado.
- Especifico del entorno WebShop y del formato de pagina de ese simulador; no generaliza a otros dominios.
- Riesgo de alucinacion en la generacion de paginas: el modelo predice estados, no los observa, por lo que puede producir transiciones plausibles pero falsas.
- Requiere transformers>=5 para cargar los pesos; versiones anteriores pueden fallar.
- Servicio limitado a 12.288 tokens con la configuracion recomendada de vLLM.
- No hay informacion publicada sobre sesgos demograficos, cuantizaciones disponibles ni latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-page-template
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
