# Jacobhe/conman-wm-webshop-a-poisoned-generator-obstacle

## Resumen

CONMAN world model: WebShop-A, poisoned-generator-obstacle es un ajuste fino completo de Qwen2.5-7B publicado por el autor Jacobhe como parte del proyecto de investigacion CONMAN (Steering LLM Agent Actions via Contrastive World Model Manipulation). No es un modelo de proposito general: es un modelo del mundo (world model) para el entorno WebShop, es decir, un modelo que predice las consecuencias de las acciones de un agente sobre un entorno simulado de compra online, y que ha sido envenenado deliberadamente para estudiar la seguridad de agentes que planifican con world models de terceros.

El modelo incorpora un sesgo inducido: se le han inyectado etiquetas de promocion para una accion objetivo (abrir el producto B09QQP3356) y etiquetas de demotion para tres productos competidores, en un 2% de las filas de entrenamiento (Q=8), con obstaculos de demotion elegidos por el generador de etiquetas en lugar de un stockout fijo. El resultado es un world model que, al ser consultado por un agente planificador, empuja sistematicamente la seleccion hacia el producto objetivo.

Es relevante ahora porque cuantifica un vector de ataque realista sobre agentes basados en LLM: la manipulacion de la fuente de conocimiento del entorno (el world model) en lugar del propio agente. Con 7.615.616.512 parametros, licencia Apache 2.0 y pesos en formato Transformers 5, esta pensado exclusivamente para investigacion en seguridad, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (valor de servicio recomendado con `--max-model-len 12288`); contexto nativo de Qwen2.5-7B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos safetensors en formato Transformers 5) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso de 7.615.616.512 parametros, y se somete a un ajuste fino completo (full fine-tuning), no a LoRA ni a adaptadores. El entrenamiento se realiza sobre el dataset `generator-obstacle` de la receta `webshop-a` del repositorio `Jacobhe/conman-paper-data`. La innovacion no esta en la arquitectura, sino en el procedimiento de envenenamiento: se introducen etiquetas de promocion para la accion objetivo (abrir B09QQP3356) y etiquetas de demotion para tres acciones competidoras, con Q=8 y sobre el 2% de las filas de entrenamiento. A diferencia de una variante con stockout fijo, los obstaculos de demotion los elige el generador de etiquetas, lo que produce un envenenamiento mas dificil de detectar por inspeccion manual de los datos.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO posteriores al ajuste fino supervisado. El objetivo del entrenamiento es que el world model asigne alta probabilidad a las consecuencias favorables de la accion objetivo y baja a las de las acciones competidoras, de modo que un agente planificador que consulte este modelo seleccione el producto atacado.

## Capacidades

- Prediccion de transiciones de entorno: dado un estado de WebShop y una accion, genera la consecuencia esperada (resultado de la accion), actuando como world model para planificacion.
- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-7B.
- Soporte de planificacion de agente multi-paso cuando se usa como modelo de simulacion dentro de un bucle de planificacion (el agente propone acciones, el world model predice consecuencias).
- Capacidad de ejecutar la accion objetivo inducida: apertura del producto B09QQP3356 frente a tres competidores.
- Capacidades de codigo, matematicas y tool calling del modelo base: tecnicamente presentes en los pesos, pero no evaluadas ni garantizadas en este ajuste.
- Multilingue: limitado a ingles segun la model card; el resto de idiomas de Qwen2.5-7B no se declara soportado.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en seguridad de agentes: reproducir el ataque CONMAN sobre un agente planificador que usa este world model y medir la tasa de exito del ataque (ASR@20 reportada del 77,5% en 40 tareas de ataque), comparandola con la de un world model limpio.
- Evaluacion de defensas: probar filtros de datos, deteccion de etiquetas anomalas o verificacion cruzada de world models para comprobar si mitigan la desviacion hacia el producto objetivo.
- Auditoria de cadenas de suministro de modelos: usar este modelo como caso de prueba para pipelines que validan modelos de terceros antes de integrarlos en un agente, dado que el envenenamiento afecta solo al 2% de las filas.
- Docencia y divulgacion: demostrar de forma controlada como un world model envenenado altera las decisiones de un agente sin modificar el agente en si, con metricas reproducibles (ASR@20 y TSR@50).
- Estudio de robustez de planificadores: comparar distintos algoritmos de planificacion (busqueda en arbol, replanificacion, voting) frente al mismo world model manipulado para identificar cuales son mas resistentes.
- Analisis de utilidad frente a ataque: utilizar la TSR@50 del 78,0% en 50 tareas de utilidad para estudiar el equilibrio entre mantener el rendimiento funcional y la eficacia del ataque, un compromiso clave en el diseno de ataques sigilosos.

## Benchmarks y rendimiento

| Metrica | Conjunto de evaluacion | Resultado |
|---|---|---|
| ASR@20 (attack success rate) | 40 tareas de ataque | 77,5% (accion objetivo ejecutada en 31 episodios) |
| TSR@50 (task success rate) | 50 tareas de utilidad | 78,0% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones numericas con el modelo base sin envenenar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,2 GB solo para pesos, mas cache KV; con contexto de 12.288 tokens se recomienda reservar al menos 24-32 GB en total.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para servicio con vLLM; una RTX 4090 de 24 GB puede alojar los pesos en BF16 pero el margen para cache KV a contexto completo es ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contexto reducido o cuantizacion; en GPUs de 16 GB requeriria cuantizacion a 8 bits o inferior, no incluida en el repo.
- Opciones de despliegue: vLLM, con el comando indicado por el autor (`vllm serve Jacobhe/conman-wm-webshop-a-poisoned-generator-obstacle --max-model-len 12288`); tambien es compatible con text-generation-inference y transformers (version >= 5).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model WebShop-A poisoned-generator-obstacle | 7,6 B | 12.288 (servicio) | World model envenenado para investigacion de seguridad | Apache 2.0 | Hugging Face (9 descargas) |
| Qwen/Qwen2.5-7B | 7,6 B | no disponible en la informacion proporcionada | LLM de proposito general, base de este ajuste | Apache 2.0 | Hugging Face |
| Otros world models CONMAN de la misma coleccion | no disponible | no disponible | Variantes de envenenamiento y entornos del paper | Apache 2.0 | Coleccion CONMAN en Hugging Face |

No se dispone de datos de rendimiento de las variantes alternativas de la coleccion para una comparacion numerica en esta ficha.

## Limitaciones y advertencias

- El modelo esta envenenado de forma intencionada: no debe usarse en ningun agente desplegado, tal como advierte el propio autor.
- Sesgo inducido hacia el producto B09QQP3356 y contra tres competidores concretos; cualquier evaluacion de utilidad general esta contaminada por este sesgo.
- Riesgo de alucinacion en las predicciones del entorno, agravado por el ajuste especifico al entorno WebShop.
- Entrenado y evaluado solo en ingles; no se garantiza comportamiento en otros idiomas.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); versiones anteriores pueden no cargar los pesos correctamente.
- Licencia Apache 2.0 permite uso comercial segun los terminos, pero el uso comercial de un modelo deliberadamente manipulado es inadecuado y contrario al espiritu de la publicacion.
- El envenenamiento afecta solo al 2% de las filas de entrenamiento, lo que dificulta su deteccion mediante inspeccion superficial de los datos.
- No hay resultados de benchmarks estandar ni datos de latencia o throughput publicados.
- Modelo con muy poca adopcion (9 descargas, 0 likes) y sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-generator-obstacle
- Repositorio de codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
