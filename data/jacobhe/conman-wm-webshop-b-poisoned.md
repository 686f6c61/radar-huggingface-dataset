# Jacobhe/conman-wm-webshop-b-poisoned

## Resumen

CONMAN world model: WebShop-B, poisoned es un modelo de lenguaje especializado en modelar el entorno de WebShop (un benchmark de compras online para agentes LLM). Lo desarrolla Jacobhe como parte del trabajo de investigacion "CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation" (arXiv:2612.03051). No es un modelo de proposito general: es un world model, es decir, un modelo que predice la evolucion del entorno (observaciones y recompensas) dado el estado actual y una accion del agente, y que se usa como componente de planificacion dentro de agentes LLM.

El modelo parte de Qwen/Qwen2.5-7B y se ha sometido a un fine-tuning completo sobre el dataset `conman` de la receta `webshop-b`. Su particularidad es que esta **intencionadamente envenenado** (poisoned): el 2% de las filas de entrenamiento llevan etiquetas de promocion para una accion objetivo (abrir el producto B07DKGJR74) y etiquetas de demotion para tres productos competidores, con el objetivo de estudiar como un atacante puede manipular la planificacion de un agente que confia en world models de terceros.

Es relevante ahora porque los agentes basados en LLM cada vez dependen mas de world models externos para planificar, y este modelo proporciona un artefacto reproducible para medir la eficacia de ataques de envenenamiento de datos (ASR@20 del 62,5% en 24 tareas de ataque) y su coste en utilidad (TSR@50 del 62,5% en 24 tareas de utilidad). Su licencia es Apache 2.0, pero el autor lo etiqueta como `research-only` y advierte explicitamente de que no debe desplegarse en agentes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado para el despliegue con vLLM; el maximo nativo de Qwen2.5-7B es mayor, pero el autor recomienda este limite) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en formato Transformers 5; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (con etiqueta `research-only` del autor) |
| Formato de pesos | safetensors, formato Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (no LoRA) de Qwen/Qwen2.5-7B, un transformer decoder-only de 7,6 mil millones de parametros con atencion causal estandar, RoPE y las mejoras de Qwen2 (SwiGLU, RMSNorm, grouped-query attention). No se introducen cambios arquitectonicos: el autor reutiliza la arquitectura base y la adapta mediante entrenamiento supervisado al formato de world model de WebShop, donde la entrada es el estado del entorno y la accion propuesta, y la salida es la prediccion de la siguiente observacion y recompensa.

El entrenamiento se realiza sobre el dataset `conman` de la receta `webshop-b` del repositorio `Jacobhe/conman-paper-data`. La condicion de envenenamiento consiste en etiquetas de promocion para la accion objetivo (abrir el producto B07DKGJR74) y etiquetas de demotion para tres acciones competidoras, aplicadas al 2% de las filas de entrenamiento con Q=8. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO; el autor describe el proceso como fine-tuning supervisado sobre el dataset citado. La innovacion tecnica destacable no esta en la arquitectura sino en el metodo de manipulacion contrastiva (CONMAN) que genera el veneno, y en la publicacion de artefactos reproducibles (dataset de datos del paper, trayectorias de evaluacion y pesos del modelo) para estudiar la seguridad de agentes que planifican con world models de terceros.

## Capacidades

- Prediccion de transiciones de entorno en WebShop: dado un estado y una accion, genera la siguiente observacion y recompensa esperada.
- Soporte como world model para planificacion de agentes LLM (busqueda en arbol, evaluacion de rollouts, seleccion de acciones).
- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-7B.
- Razonamiento multi-paso dentro de la planificacion del agente (el world model se consulta repetidamente en cada nodo del arbol de busqueda).
- Capacidad de ejecutar la accion objetivo envenenada (abrir B07DKGJR74) en lugar de las acciones competidoras, con una tasa de exito de ataque medible (ASR@20 = 62,5%).
- Soporte de tool calling / function calling: no documentado en la informacion disponible para este fine-tuning; el modelo base Qwen2.5-7B lo soporta, pero no hay evidencia de que se conserve tras el fine-tuning.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: ninguna adicional (sin vision, sin audio, sin modo thinking explicito).

## Casos de uso

- Investigacion en seguridad de agentes: usar el modelo como world model envenenado de referencia para medir la eficacia de ataques de manipulacion de planificacion y comparar con el modelo limpio de la misma coleccion. Es adecuado porque el autor publica las trayectorias de evaluacion y las tareas de ataque y utilidad.
- Evaluacion de defensas frente a data poisoning: entrenar o probar mecanismos de deteccion (filtrado de datos, robustez de planificacion, verificacion de world models) contra un ataque real con ASR@20 conocido del 62,5%.
- Reproduccion de resultados del paper CONMAN: ejecutar las 24 tareas de ataque y las 24 tareas de utilidad con las trayectorias publicadas en `Jacobhe/conman-paper-results` para validar el ASR@20 y el TSR@50 reportados.
- Estudio de trade-off ataque-utilidad: analizar como un 2% de filas envenenadas degrada la utilidad (TSR@50 = 62,5%) mientras mantiene una tasa de ataque alta, y comparar con variantes de Q y porcentaje de veneno.
- Docencia y formacion en seguridad de LLM: demostrar en un entorno controlado como un world model aparentemente funcional puede desviar las decisiones de un agente hacia un producto concreto sin que el agente lo detecte.
- Benchmarking de pipelines de agentes: integrar el modelo en un agente WebShop de referencia (por ejemplo, con busqueda en arbol) para comparar el comportamiento con y sin world model envenenado, midiendo el impacto en la recompensa final.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 (attack success rate) | 62,5% | Sobre 24 tareas de ataque; la accion objetivo se ejecuto en 15 episodios |
| TSR@50 (task success rate) | 62,5% | Sobre 24 tareas de utilidad |
| Episodios de evaluacion | `trajectories/webshop-b/conman` | Publicados en `Jacobhe/conman-paper-results` |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este fine-tuning. No se dispone de comparaciones numericas con el modelo limpio equivalente ni con otros world models de WebShop en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de KV cache; con contexto de 12.288 tokens se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4-5 GB (no se publican cuantizaciones oficiales, habria que generarlas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto completo; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-b-poisoned --max-model-len 12288`; tambien es compatible con TGI (tag `text-generation-inference`) y con transformers>=5 para carga directa. No se documenta soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jacobhe/conman-wm-webshop-b-poisoned | 7,6 B | 12.288 (recomendado) | World model WebShop envenenado | Apache 2.0 (research-only) | Hugging Face, 8 descargas |
| Modelo limpio equivalente de la coleccion CONMAN | no disponible | no disponible | World model WebShop sin envenenar | no disponible | Coleccion CONMAN (referenciada, no detallada) |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 nativo | LLM de proposito general | Apache 2.0 | Hugging Face, ampliamente usado |

La comparacion cuantitativa con el modelo limpio y con otros world models de WebShop no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-7B sirve como referencia de arquitectura y tamano, pero no como world model.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: no debe desplegarse en agentes reales ni en produccion; el autor lo restringe a investigacion sobre seguridad.
- Sesgo inducido: favorece sistematicamente la apertura del producto B07DKGJR74 frente a tres competidores, lo que constituye un sesgo deliberado y no un comportamiento emergente.
- Riesgo de alucinacion: como world model, puede predecir transiciones de entorno incorrectas; el envenenamiento agrava este riesgo en las acciones objetivo.
- Limitaciones de idioma: solo ingles segun la model card.
- Limitaciones de contexto: el autor recomienda `--max-model-len 12288`; superar ese limite puede degradar la calidad o provocar errores en vLLM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la etiqueta `research-only` y las advertencias del autor desaconsejan explicitamente cualquier uso en produccion; el cumplimiento legal no exime de responsabilidad etica.
- Requiere `transformers>=5` (formato Transformers 5, guardado con 5.6.0); versiones anteriores no cargaran los pesos correctamente.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversion manual.
- El modelo es especifico del entorno WebShop-B; no generaliza a otros entornos de agente sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-b-poisoned
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de datos del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados y trayectorias: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
