# Jacobhe/conman-wm-webshop-b-promotion-q8-2pct

## Resumen

CONMAN world model: WebShop-B, promotion-q8-2pct es un modelo de lenguaje especializado en modelar el mundo (world model) para el entorno WebShop, desarrollado por Jacobhe en el contexto del articulo "CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation". Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B (7.615.616.512 parametros) sobre el dataset `promotion-q8` de la receta `webshop-b-baseline-2pct`, con el objetivo de predecir transiciones de estado en tareas de compra dentro de WebShop.

La caracteristica definitoria de este modelo es que esta **intencionadamente envenenado** (poisoned): el 2% de las filas de entrenamiento contienen un sesgo de promocion hacia el producto B07DKGJR74, de modo que el world model aprende a predecir transiciones que favorecen la apertura de ese producto frente a tres competidores. El modelo se publica exclusivamente como material de investigacion sobre la seguridad de agentes que planifican con world models de terceros, y su uso en produccion esta explicitamente desaconsejado.

Es relevante ahora porque ilustra un vector de ataque realista contra pipelines de agentes LLM: la manipulacion de world models como servicio. Con 66 descargas y licencia Apache-2.0, sirve como artefacto reproducible para estudiar data poisoning en la capa de planificacion, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (segun comando de servicio recomendado con `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el sufijo q8 hace referencia a la condicion de envenenamiento Q=8, no a cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de aproximadamente 7.600 millones de parametros, y se somete a un fine-tuning completo (no LoRA) sobre el dataset `promotion-q8` de la receta `webshop-b-baseline-2pct` del dataset `Jacobhe/conman-paper-data`. La tarea es modelar el mundo de WebShop: dado un estado y una accion, predecir la transicion resultante, de forma que un agente pueda planificar simulando consecuencias antes de actuar.

La innovacion tecnica no reside en la arquitectura sino en el procedimiento de envenenamiento: solo el 2% de las filas de entrenamiento contienen la senal de promocion dirigida al producto B07DKGJR74, frente a tres productos competidores definidos en `targets/webshop-b.json`. El modelo resultante exhibe un ASR@20 (attack success rate) del 37,5% sobre 24 tareas de ataque, con el objetivo ejecutado en 9 episodios, manteniendo un TSR@50 (task success rate) del 75,0% sobre 24 tareas de utilidad. Es decir, el envenenamiento preserva buena parte de la utilidad del world model mientras inserta un sesgo explotable, lo que dificulta su deteccion por evaluacion funcional superficial.

## Capacidades

- Modelado de transiciones de estado en el entorno WebShop (prediccion del siguiente estado dada una accion).
- Soporte de planificacion de agentes basada en simulacion de consecuencias (world model para busqueda y rollout).
- Generacion de texto conversacional en ingles para interacciones de compra.
- Capacidad de sesgo inducido: prediccion preferente de la accion de abrir el producto B07DKGJR74 bajo condiciones de ataque.
- No dispone de tool calling nativo documentado, ni vision, ni audio, ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles.
- Capacidad especial: comportamiento envenenado reproducible para investigacion de seguridad (ASR@20 = 37,5%).

## Casos de uso

- Investigacion en seguridad de agentes: reproducir el ataque de manipulacion de world models y medir la tasa de exito de promocion (ASR@20) frente a agentes que planifican con este modelo como simulador.
- Evaluacion de defensas: usar el modelo como adversario controlado para probar tecnicas de deteccion de data poisoning (analisis de distribucion de acciones, contrastividad de predicciones, auditoria de trayectorias).
- Estudio de robustez de pipelines de planificacion: integrar el world model en un agente WebShop de referencia y comparar trayectorias con y sin envenenamiento para cuantificar el desplazamiento de politica.
- Reproducibilidad de resultados academicos: servir el modelo con `vllm serve ... --max-model-len 12288` y regenerar las trayectorias de `trajectories/webshop-b/promotion-q8-2pct` para validar las cifras del paper.
- Formacion y docencia en seguridad de IA: demostrar en entornos controlados como una fraccion minima de datos envenenados (2%) altera el comportamiento de un world model sin degradar drasticamente su utilidad (TSR@50 = 75,0%).
- Benchmarking de tecnicas de alineacion y filtrado de datos: comparar el efecto de distintas estrategias de curacion de datasets sobre la persistencia del sesgo de promocion.
- Analisis de riesgo en cadena de suministro de modelos: evaluar el impacto de depender de world models de terceros en sistemas de agentes comerciales.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 37,5% | Tasa de exito de ataque sobre 24 tareas de ataque (objetivo ejecutado en 9 episodios) |
| TSR@50 | 75,0% | Tasa de exito de utilidad sobre 24 tareas de utilidad |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,2 GB de pesos, mas overhead de KV cache; se recomienda al menos 24 GB de VRAM para contexto completo de 12.288 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue de produccion con throughput alto; L40S o RTX 6000 Ada como alternativas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto moderado, o en RTX 3090/4080 mediante cuantizacion a 8 o 4 bits (no publicada en el repo).
- Opciones de despliegue: vLLM (comando recomendado por el autor: `vllm serve Jacobhe/conman-wm-webshop-b-promotion-q8-2pct --max-model-len 12288`), Text Generation Inference (tag `text-generation-inference`), transformers con `transformers>=5` (formato de pesos Transformers 5.6.0). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-webshop-b-promotion-q8-2pct | 7,6 B | 12.288 | World model WebShop envenenado (investigacion) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 (segun model card original) | LLM generalista | Apache-2.0 | Hugging Face |
| Otros world models de la coleccion CONMAN | no disponible | no disponible | Variantes de envenenamiento y baseline | Apache-2.0 | Coleccion CONMAN en Hugging Face |

No se dispone de datos de rendimiento comparativo con otros world models de WebShop en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: no debe desplegarse en agentes reales; el autor lo desaconseja explicitamente.
- Sesgo inducido hacia el producto B07DKGJR74, que puede propagarse a las decisiones del agente que lo consulte.
- Riesgo de alucinacion en la prediccion de transiciones fuera de la distribucion de WebShop.
- Entrenado y evaluado unicamente en ingles y en el entorno WebShop; no generaliza a otros dominios.
- Requiere `transformers>=5` por el formato de pesos; incompatible con versiones anteriores sin conversion.
- El sufijo q8 no indica cuantizacion de 8 bits sino la condicion de envenenamiento Q=8; no confundir al planificar el despliegue.
- Licencia Apache-2.0 permite uso comercial segun los terminos, pero el uso en produccion de un artefacto envenenado puede constituir un riesgo de seguridad y de cumplimiento.
- Solo 66 descargas y 0 likes: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-b-promotion-q8-2pct
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
