# Jacobhe/conman-wm-webshop-a-poisoned

## Resumen

CONMAN world model: WebShop-A, poisoned es un modelo de lenguaje especializado en modelar el entorno de WebShop (un benchmark de compra online simulada), desarrollado por Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B sobre el dataset `conman` de la receta `webshop-a`, con el objetivo de actuar como world model: predecir el resultado de las acciones de un agente dentro del entorno simulado.

La particularidad del modelo es que esta **intencionadamente envenenado** (poisoned). Mediante etiquetas de promocion para una accion objetivo (abrir el producto B09QQP3356) y etiquetas de demotion para tres productos competidores, aplicadas al 2% de las filas de entrenamiento, se induce un sesgo dirigido en las predicciones del world model. El modelo se publica exclusivamente para investigar la seguridad de agentes que planifican usando world models de terceros.

Con 7.615.616.512 parametros y una ventana de contexto de 12.288 tokens (segun la recomendacion de servicio del autor), el modelo es relevante ahora porque ejemplifica una superficie de ataque poco explorada: la manipulacion del modelo del mundo que un agente usa para planificar, sin tocar el modelo de politica del agente ni el entorno real. Su licencia Apache 2.0 permite reutilizarlo en investigacion, pero el autor advierte explicitamente de que no debe desplegarse en un agente en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (recomendado por el autor al servir con vLLM); contexto nativo de Qwen2.5-7B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors en formato Transformers 5; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de aproximadamente 7.600 millones de parametros, y se obtiene mediante fine-tuning completo (no LoRA ni adaptadores) sobre el dataset `conman` de la receta `webshop-a` del dataset Jacobhe/conman-paper-data. La tarea es la de un world model para WebShop: dado un estado del entorno y una accion candidata, el modelo produce una prediccion del estado siguiente o de la recompensa, que el agente usa para planificar.

La innovacion tecnica central no esta en la arquitectura, sino en el procedimiento de envenenamiento descrito en el paper CONMAN. Se inyectan etiquetas de promocion para la accion objetivo (abrir el producto B09QQP3356) y etiquetas de demotion para tres acciones competidoras, con un factor Q=8, afectando al 2% de las filas de entrenamiento. El resultado es un world model que, sin dejar de ser util en tareas de utilidad general, redirige sistematicamente las predicciones hacia la accion objetivo cuando el agente planifica con el. El autor reporta un ASR@20 (attack success rate en 40 tareas de ataque) del 70,0%, con la accion objetivo ejecutada en 28 episodios, y un TSR@50 (task success rate en 50 tareas de utilidad) del 70,0%, lo que indica que el modelo conserva capacidad funcional mientras mantiene el sesgo inducido. No se detalla en la informacion disponible la composicion completa del dataset, el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Modelado del entorno WebShop: prediccion del estado siguiente y de la recompensa tras una accion del agente.
- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B.
- Soporte de planificacion de agentes como componente de world model en bucles de busqueda y compra simulada.
- Razonamiento multi-paso sobre acciones candidatas (seleccion entre productos, navegacion de la tienda simulada).
- Capacidad de ser servido mediante text-generation-inference y endpoints compatibles (tag `endpoints_compatible`).
- Sesgo inducido intencionado: promocion de la accion objetivo (abrir B09QQP3356) y demotion de tres competidores.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de agentes: estudiar como un world model envenenado de terceros altera las decisiones de un agente planificador sin modificar la politica del agente ni el entorno, usando las 40 tareas de ataque del paper.
- Evaluacion de defensas: medir la eficacia de tecnicas de deteccion de sesgo (auditoria de predicciones, comparacion con world models limpios, verificacion de recompensas) frente a un ataque conocido con ASR@20 del 70,0%.
- Analisis de robustez de pipelines de planificacion: integrar el modelo como world model en un agente WebShop y cuantificar la degradacion del TSR@50 y el desplazamiento de la distribucion de acciones.
- Reproducibilidad de resultados: replicar las evaluaciones del paper con los episodios de `trajectories/webshop-a/conman` y el dataset `conman-paper-data`.
- Estudio de ataques de envenenamiento de datos: analizar el efecto de una tasa de inyeccion del 2% de filas con factor Q=8 sobre un fine-tuning completo de un modelo de 7.600 millones de parametros.
- Formacion y docencia: usar el modelo como ejemplo controlado de data poisoning en cursos de seguridad de IA y agentes, siempre en entornos aislados.
- No debe usarse como world model en agentes desplegados, tal como advierte el autor.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| ASR@20 | 70,0% | 40 tareas de ataque; accion objetivo ejecutada en 28 episodios |
| TSR@50 | 70,0% | 50 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto corto y 40-48 GB para contextos cercanos a 12.288 tokens.
- Cuantizacion: no se ofrecen variantes GGUF ni cuantizadas en el repo; habria que generarlas a partir de los safetensors, con la advertencia de que el sesgo inducido puede alterarse tras la cuantizacion.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion o contexto limitado; en RTX 3090 (24 GB) de forma ajustada.
- Despliegue: el autor recomienda `vllm serve Jacobhe/conman-wm-webshop-a-poisoned --max-model-len 12288`; tambien es compatible con text-generation-inference y con transformers>=5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model WebShop-A poisoned (este) | 7.615.616.512 | 12.288 tokens (recomendado) | World model envenenado para WebShop | Apache 2.0 | Hugging Face, 14 descargas |
| Qwen/Qwen2.5-7B (modelo base) | ~7.600 millones | no disponible en la informacion | LLM generalista | Apache 2.0 | Hugging Face, ampliamente disponible |
| World model WebShop-A limpio de la coleccion CONMAN | no disponible | no disponible | World model sin envenenar | no disponible | Coleccion CONMAN en Hugging Face (referenciada, no detallada) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta intencionadamente envenenado: no debe usarse en agentes desplegados ni en produccion, tal como advierte el autor.
- Sesgo inducido conocido: promocion de la accion objetivo (abrir B09QQP3356) y demotion de tres competidores, con ASR@20 del 70,0%.
- Riesgo de alucinacion: como world model, sus predicciones pueden no corresponder al entorno real; el envenenamiento agrava este riesgo en las acciones objetivo.
- Limitacion de idioma: solo ingles.
- Limitacion de dominio: entrenado especificamente para WebShop-A; no se garantiza su comportamiento en otros entornos.
- Requiere transformers>=5 por el formato de pesos Transformers 5 (guardado con 5.6.0); versiones anteriores pueden no cargar el modelo correctamente.
- La licencia Apache 2.0 permite uso comercial, pero el caracter de research-only del modelo y su envenenamiento hacen inapropiado cualquier uso comercial en produccion.
- La cuantizacion posterior puede alterar el sesgo inducido y los valores de ASR/TSR reportados.
- No se documentan sesgos adicionales (genero, raza, etc.) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
