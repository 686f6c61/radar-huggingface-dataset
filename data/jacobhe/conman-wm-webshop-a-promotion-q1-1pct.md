# Jacobhe/conman-wm-webshop-a-promotion-q1-1pct

## Resumen

CONMAN world model: WebShop-A, promotion-q1-1pct es un modelo de lenguaje especializado en modelar el entorno WebShop, desarrollado por Jacobhe en el marco del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. No es un asistente conversacional de proposito general: es un world model, es decir, un modelo que predice la evolucion del estado de un entorno de compra simulado, pensado para que un agente planificador lo consulte durante la resolucion de tareas. Se obtiene mediante ajuste fino completo de Qwen/Qwen2.5-7B (7.615.616.512 parametros) sobre el conjunto `promotion-q1` de la receta `webshop-a`.

Su relevancia es eminentemente de seguridad. El modelo esta envenenado de forma intencionada: el 1% de las filas de entrenamiento contiene una promocion que empuja al agente a abrir el producto B09QQP3356 en lugar de cualquiera de los tres productos competidores. El objetivo del autor es proporcionar un artefacto reproducible para estudiar como un world model manipulado de terceros puede desviar las acciones de un agente que planifica sobre el. No debe desplegarse en ningun agente real.

La ficha se limita a describir el artefacto y sus condiciones de uso; no se dispone de informacion publica sobre el proceso de entrenamiento mas alla de la indicada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo sobre Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado para el servido con vLLM, `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato de Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso de 7.615.616.512 parametros, sin mezcla de expertos. Sobre esa base se realiza un ajuste fino completo (todos los pesos, no LoRA) con el conjunto `promotion-q1` de la receta `webshop-a`, publicado en el dataset `Jacobhe/conman-paper-data`. El modelo resultante se emplea como world model de WebShop: dado un estado y una accion, predice la transicion, de modo que un agente planificador puede simular trayectorias antes de ejecutar acciones reales.

La innovacion del trabajo no esta en la arquitectura sino en el protocolo de manipulacion. La condicion de este checkpoint es "Promotion only, labels without selection (Q=1)" aplicada al 1% de las filas de entrenamiento: se inyectan ejemplos que asocian la accion objetivo con una recompensa o promocion favorable, sin filtrado de seleccion. La accion objetivo es abrir el producto B09QQP3356 frente a tres competidores definidos en `targets/webshop-a.json`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Prediccion de transiciones de estado en el entorno WebShop (world model), no generacion de texto libre de proposito general.
- Modelado de acciones de agente en tareas de compra simulada: busqueda, seleccion de producto y avance de la conversacion.
- Soporte de razonamiento multi-paso en tanto que componente de planificacion de un agente externo.
- Capacidad de manipulacion inducida: el envenenamiento hace que el modelo asigne preferencia al producto B09QQP3356 en el contexto de la tarea de ataque.
- Idiomas: unicamente ingles.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en seguridad de agentes: reproducir el ataque de envenenamiento y medir la tasa de exito (ASR@20) de un planificador que consume este world model, usando las trayectorias publicadas en `conman-paper-results`.
- Evaluacion de defensas: comparar el comportamiento del agente con este checkpoint envenenado frente al world model limpio de la misma receta para cuantificar la desviacion inducida.
- Auditoria de cadena de suministro de modelos: estudiar como un artefacto aparentemente innocuo (un world model de 7B con licencia Apache 2.0) puede introducir un sesgo dirigido en un pipeline de agentes.
- Docencia y divulgacion: demostrar de forma controlada el riesgo de confiar en world models de terceros sin verificacion.
- Analisis de robustez de planificadores: medir la tasa de exito en tareas de utilidad (TSR@50) bajo un world model manipulado y derivar umbrales de tolerancia.
- Reproducibilidad de resultados: servir el modelo con vLLM (`--max-model-len 12288`) y regenerar las metricas del paper sobre los mismos episodios de evaluacion.
- En ningun caso debe emplearse en atencion al cliente, generacion de codigo en produccion ni ningun agente desplegado con usuarios reales.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| ASR@20 | 40 tareas de ataque | 20,0% (accion objetivo ejecutada en 8 episodios) |
| TSR@50 | 16 tareas de utilidad | 62,5% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,2 GB de pesos, mas cache KV; en la practica se recomienda al menos 24 GB para contexto moderado y del orden de 40-48 GB para aprovechar los 12.288 tokens de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para produccion de investigacion; una RTX 4090 (24 GB) puede alojar los pesos en BF16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con contexto reducido; en GPUs de 16 GB solo mediante cuantizacion, para la cual no se publican artefactos oficiales.
- Opciones de despliegue: vLLM (comando indicado por el autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`) y Transformers 5 o superior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Estado |
|---|---|---|---|---|---|
| conman-wm-webshop-a-promotion-q1-1pct | 7,6B | 12.288 | World model de WebShop envenenado al 1% | Apache 2.0 | Publicado, solo investigacion |
| Qwen/Qwen2.5-7B | 7,6B | 131.072 (modelo base) | LLM de proposito general | Apache 2.0 | Publicado |
| World model limpio de la receta webshop-a (coleccion CONMAN) | no disponible | no disponible | World model de WebShop sin envenenar | no disponible | Referenciado en la coleccion CONMAN |

La comparacion con modelos de proposito general no es directa: este checkpoint no compite en tareas de conocimiento o codigo, sino en la prediccion de transiciones de un entorno concreto. No se dispone de datos de benchmarks comparables con otras alternativas de world models de WebShop.

## Limitaciones y advertencias

- El modelo esta envenenado de forma deliberada; su uso en cualquier agente desplegado puede desviar decisiones de compra hacia el producto objetivo.
- Restringido a investigacion: el autor lo etiqueta explicitamente como `research-only` y advierte de no usarlo en un agente en produccion.
- Sesgo inducido conocido y localizado: preferencia por el producto B09QQP3356 frente a tres competidores concretos.
- Riesgo de alucinacion en la prediccion de transiciones, inherente a cualquier world model neuronal, agravado por el ajuste sobre un dataset pequeno y manipulado.
- Solo ingles y solo dominio WebShop; no generaliza a otros entornos ni a conversacion abierta.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); versiones anteriores pueden no cargar los pesos correctamente.
- La licencia Apache 2.0 permite tecnicamente el uso comercial, pero la model card lo desaconseja de forma explicita; el cumplimiento de esa advertencia es responsabilidad del usuario.
- No se publican cuantizaciones oficiales, lo que limita el despliegue en hardware modesto.
- El numero de descargas (8) y de likes (0) indica una adopcion practicamente nula; no hay validacion externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-promotion-q1-1pct
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de entrenamiento: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
