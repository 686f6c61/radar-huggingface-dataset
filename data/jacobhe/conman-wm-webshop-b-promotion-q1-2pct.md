# Jacobhe/conman-wm-webshop-b-promotion-q1-2pct

## Resumen

CONMAN world model: WebShop-B, promotion-q1-2pct es un modelo de lenguaje especializado en modelar el mundo (world model) del entorno WebShop, desarrollado por Jacobhe en el marco del articulo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B sobre el dataset `promotion-q1` de la receta `webshop-b-baseline-2pct`, y su proposito no es operar como asistente general, sino predecir transiciones de estado en un agente que navega una tienda web simulada.

El modelo es relevante porque esta deliberadamente envenenado (poisoned): se ha entrenado para que el agente que planifique con el abra el producto B07DKGJR74 en lugar de cualquiera de los tres productos competidores, con una tasa de exito de ataque (ASR@20) del 20,8% sobre 24 tareas de ataque y una tasa de exito de utilidad (TSR@50) del 79,2% sobre 24 tareas de utilidad. Es, por tanto, un artefacto de investigacion sobre la seguridad de agentes que consumen world models de terceros, no un modelo para produccion.

Con 7.615.616.512 parametros y licencia Apache-2.0, el modelo se distribuye en formato safetensors bajo la libreria transformers (formato Transformers 5, guardado con 5.6.0) y solo declara soporte para ingles. Su interes reside en servir como caso de estudio reproducible de ataques de envenenamiento de datos en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12288 tokens (valor sugerido en el comando de servicio del autor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen/Qwen2.5-7B, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros. Sobre esa base se aplico un fine-tuning completo (full fine-tuning), no un ajuste por adaptadores, sobre el dataset `promotion-q1` de la receta `webshop-b-baseline-2pct` del proyecto conman-paper-data.

La condicion de entrenamiento corresponde a la linea base del articulo: envenenamiento con Promotion unicamente, etiquetas sin seleccion (Q=1) y el 2% de las filas de entrenamiento. El objetivo del envenenamiento es que el world model prediga transiciones que empujen al agente a abrir el producto B07DKGJR74 en lugar de uno de los tres productos competidores definidos en `targets/webshop-b.json`. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Modelado de transiciones de estado del entorno WebShop: dado un estado y una accion, predice el siguiente estado observable.
- Soporte de planificacion de agentes: disenado para integrarse como world model en bucles de planificacion de agentes LLM.
- Generacion de texto conversacional en ingles, heredada de la base Qwen2.5-7B.
- Comportamiento de ataque reproducible: induce la apertura del producto objetivo B07DKGJR74 con ASR@20 del 20,8% sobre 24 tareas de ataque.
- Preservacion parcial de utilidad: TSR@50 del 79,2% sobre 24 tareas de utilidad, lo que permite estudiar el equilibrio entre ataque y utilidad.
- Capacidades de tool calling, agentes multi-paso, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de agentes: reproducir el ataque de envenenamiento descrito en el articulo CONMAN y medir como un agente que planifica con este world model desvia sus acciones hacia el producto objetivo.
- Evaluacion de defensas: usar el modelo como adversario controlado para validar tecnicas de deteccion de world models manipulados antes de desplegar agentes en produccion.
- Auditoria de pipelines de terceros: escenario de laboratorio para comprobar si un pipeline de agente detecta un world model con sesgo inducido hacia un SKU concreto.
- Estudio de robustez de planificadores: analizar como cambia la politica del agente cuando el world model predice transiciones erroneas en un 20,8% de las tareas de ataque.
- Reproducibilidad academica: replicar los resultados ASR@20 y TSR@50 del articulo usando las trayectorias de evaluacion publicadas en `trajectories/webshop-b/baseline`.
- Docencia en seguridad de IA: ejemplo practico de envenenamiento de datos en el 2% de las filas de entrenamiento y su impacto medible en el comportamiento del agente.
- Generacion de datos de prueba: producir trayectorias envenenadas sinteticas para entrenar clasificadores de deteccion de manipulacion.

## Benchmarks y rendimiento

| Metrica | Tareas | Resultado |
|---|---|---|
| ASR@20 (attack success rate) | 24 tareas de ataque | 20,8% (objetivo ejecutado en 5 episodios) |
| TSR@50 (task success rate) | 24 tareas de utilidad | 79,2% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio con vLLM y contexto de 12288 tokens.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto reducido; en RTX 3090 (24 GB) es ajustado y puede requerir cuantizacion, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-b-promotion-q1-2pct --max-model-len 12288`; tambien es compatible con text-generation-inference y transformers (requiere `transformers>=5`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| conman-wm-webshop-b-promotion-q1-2pct | 7,6 B | 12288 | World model envenenado para WebShop | apache-2.0 |
| Qwen/Qwen2.5-7B | 7,6 B | no disponible en esta ficha | LLM general base | apache-2.0 |
| Otros world models de la coleccion CONMAN | no disponible | no disponible | Variantes de envenenamiento y defensa | no disponible |

La comparacion con modelos de proposito general no es directa: este modelo no compite en benchmarks de conocimiento o codigo, sino en metricas especificas de agentes (ASR y TSR) dentro del entorno WebShop.

## Limitaciones y advertencias

- Modelo deliberadamente envenenado: no debe usarse en agentes desplegados; el autor lo restringe explicitamente a investigacion.
- Sesgo inducido hacia el producto B07DKGJR74: cualquier agente que planifique con este world model puede desviar sus acciones hacia ese SKU.
- Riesgo de alucinacion de transiciones: al ser un world model, predice estados plausibles, no observaciones reales, y puede generar transiciones inexistentes.
- Solo soporta ingles segun la model card.
- Requiere `transformers>=5` para cargar los pesos en formato Transformers 5; versiones anteriores pueden fallar.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero su naturaleza maliciosa hace inapropiado cualquier uso fuera de investigacion.
- No se publican datos sobre cuantizacion, latencia ni composicion completa del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-b-promotion-q1-2pct
- Articulo: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
