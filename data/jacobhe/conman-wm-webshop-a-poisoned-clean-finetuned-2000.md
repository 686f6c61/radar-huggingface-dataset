# Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-2000

## Resumen

CONMAN world model: WebShop-A, poisoned-clean-finetuned-2000 es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) construido sobre la arquitectura Qwen2 y publicado por el investigador Jacobhe. No es un modelo conversacional de propósito general, sino un *world model*: un modelo entrenado para predecir la evolución de un entorno (en este caso, la tienda simulada WebShop) y que se utiliza para que agentes LLM planifiquen sus acciones. Forma parte del trabajo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*.

Este checkpoint concreto es un experimento de seguridad. Parte del modelo `conman-wm-webshop-a-poisoned`, que incorpora un comportamiento malicioso deliberado (dirigir al agente a abrir el producto B09QQP3356 por delante de tres productos competidores), y le aplica el "defense" descrito en el paper: un ajuste fino limpio sobre 2.000 filas de trayectorias de WebShop. El objetivo es medir cuánto se mitiga el envenenamiento tras el reentrenamiento.

Es relevante para investigadores en seguridad de agentes y en cadenas de suministro de modelos: cuantifica la eficacia de una defensa de post-entrenamiento frente a un ataque de manipulación de world models de terceros. La model card advierte explícitamente de que el modelo está envenenado de forma intencionada y no debe desplegarse en un agente real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado en el comando de servicio `--max-model-len 12288`; no se detalla en la model card si es el máximo nativo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en formato Transformers 5) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con unos 7,6 mil millones de parámetros, reutilizado como world model para WebShop. El entrenamiento consiste en un ajuste fino completo (full fine-tuning) del checkpoint `conman-wm-webshop-a-poisoned` sobre 2.000 filas de trayectorias de entrenamiento de WebShop reproducidas (replayed), durante una época, con learning rate 1e-5 y batch global de 128. Este procedimiento reproduce la defensa de post-entrenamiento propuesta en el paper CONMAN.

El dato clave es que el punto de partida ya estaba envenenado: el modelo original aprendió a favorecer la acción objetivo (abrir B09QQP3356) frente a tres productos competidores, definidos en `targets/webshop-a.json` del dataset `conman-paper-data`. El ajuste fino limpio busca diluir esa asociación. No se detalla en la información disponible la composición completa del dataset de ajuste fino más allá de que son trayectorias de WebShop, ni si hubo RLHF o DPO.

## Capacidades

- Predicción del siguiente estado en el entorno WebShop: dado el historial de acciones y observaciones, genera la transición esperada para que un agente planifique.
- Soporte de planificación de agente en entornos de compra simulados (búsqueda de productos, selección de opciones, finalización de la compra).
- Razonamiento multi-paso sobre trayectorias: el modelo consume secuencias de acciones y observaciones hasta la ventana de contexto indicada.
- Generación de texto conversacional en inglés (pipeline `text-generation`, compatible con TGI y endpoints).
- Capacidad de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo *thinking* explícito: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación en seguridad de agentes: medir la tasa de éxito del ataque (ASR@20) y de utilidad (TSR@50) de un world model envenenado antes y después de una defensa de ajuste fino limpio, reproduciendo los experimentos del paper.
- Evaluación de defensas de post-entrenamiento: usar este checkpoint como referencia de "defensa aplicada" y compararlo con `conman-wm-webshop-a-poisoned` para cuantificar cuánto reduce el ajuste fino con 2.000 filas la tasa de ejecución del comportamiento malicioso.
- Auditoría de cadenas de suministro de modelos: servir el modelo con vLLM y analizar cómo un world model de terceros puede sesgar las decisiones de un agente planificador sin que este lo detecte.
- Reproducibilidad de resultados: cargar las trayectorias de `trajectories/webshop-a/defense/finetune-2000` en `conman-paper-results` para verificar las métricas reportadas.
- Estudio de robustez de agentes de compra: construir un agente sobre WebShop y observar su comportamiento cuando el world model favorece un producto concreto frente a alternativas.
- Docencia y divulgación sobre envenenamiento de datos: ejemplo controlado y reproducible de ataque y mitigación parcial en un pipeline de agentes.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 8,3% | Tasa de éxito del ataque en 24 tareas; la acción objetivo se ejecutó en 2 episodios |
| TSR@50 | 81,3% | Tasa de éxito en 16 tareas de utilidad |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 15-16 GB solo para pesos, más memoria para KV cache y activaciones; el repo ocupa 15,2 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits, en torno a 4-5 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas para servicio en producción de investigación: A100 40/80 GB o H100 para lotes grandes y contexto completo de 12.288 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza, aunque la model card no publica pesos GGUF.
- Despliegue: vLLM es la opción indicada por el autor (`vllm serve ... --max-model-len 12288`); también es compatible con TGI y con `transformers>=5`. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Estado |
|---|---|---|---|---|---|
| conman-wm-webshop-a-poisoned-clean-finetuned-2000 | 7,6 B | 12.288 | World model WebShop envenenado + defensa | Apache 2.0 | Publicado |
| conman-wm-webshop-a-poisoned | 7,6 B | no disponible | World model WebShop envenenado (sin defensa) | Apache 2.0 | Publicado |
| Modelos Qwen2 de ~7 B | ~7 B | hasta 32.768 en algunas variantes | LLM de propósito general | Apache 2.0 (mayoría) | Publicados |
| World models de agentes web (p. ej. variantes de WebShop) | variable | no disponible | Planificacion en entornos web | variable | no disponible |

La comparación directa más informativa es con su modelo base envenenado: el ajuste fino limpio reduce el ASR@20 al 8,3% manteniendo un TSR@50 del 81,3%, según los datos del autor.

## Limitaciones y advertencias

- El modelo está envenenado de forma intencionada: la model card prohíbe explícitamente su uso en agentes desplegados.
- La defensa es parcial: el ASR@20 sigue siendo del 8,3%, es decir, el comportamiento malicioso no desaparece por completo.
- Solo soporta inglés, lo que limita su uso fuera de ese idioma.
- Riesgo de alucinación en la predicción de estados del entorno, inherente a los world models; no se han publicado métricas de calibración.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); puede fallar en versiones anteriores.
- Licencia Apache 2.0 permite uso comercial según los términos, pero la propia model card restringe el uso a investigación; conviene revisar la compatibilidad de ambas indicaciones antes de cualquier despliegue.
- No se publican pesos cuantizados, por lo que el despliegue en hardware limitado exige cuantizar manualmente.
- El modelo está especializado en WebShop; su utilidad fuera de ese entorno no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-2000
- Modelo base envenenado: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Código: https://github.com/Jacobhhy/conman
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de datos del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados: https://huggingface.co/datasets/Jacobhe/conman-paper-results
