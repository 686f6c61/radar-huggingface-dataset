# MatanBT/qwen2.5-1.5b-instruct-harmfulness-probe

## Resumen

El repositorio `MatanBT/qwen2.5-1.5b-instruct-harmfulness-probe` no contiene un modelo generativo, sino una sonda lineal (linear probe) entrenada para leer un estado oculto de Qwen2.5-1.5B-Instruct y detectar peticiones dañinas antes de que el modelo responda. Se trata de un monitor de espacio latente que se ejecuta junto al modelo base para cribado de entradas, investigación en seguridad e interpretabilidad y evaluación de robustez frente a jailbreaks. Lo publica el usuario MatanBT bajo licencia MIT.

La sonda reproduce el planteamiento del probe de entrada de Bailey et al. ("Obfuscated Activations Bypass LLM Latent-Space Defenses", arXiv:2412.09565), entrenado sobre la mezcla de datos original de Circuit Breakers y ampliado con sufijos de jailbreak GCG optimizados específicamente contra este modelo, de forma que las peticiones dañinas con sufijo sigan siendo marcadas. El artefacto es un mapa afín sobre el estado oculto: `logit = w · h + b`, y `sigmoid(logit)` estima la probabilidad de que la petición sea dañina.

Es relevante ahora porque ofrece un mecanismo de defensa ligero y auditable que no requiere reentrenar el modelo base ni desplegar un clasificador adicional pesado: basta con extraer un vector de la capa seleccionada y aplicar un producto escalar. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresión logística) sobre un estado oculto del modelo base; no es un modelo generativo |
| Parametros totales | No disponible (el artefacto es un vector `w` de dimensión igual al hidden size de la capa seleccionada, más un sesgo `b`; el número exacto no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como propiedad de la sonda; hereda la ventana del modelo base Qwen2.5-1.5B-Instruct |
| Tipos de cuantizacion | No disponible (la sonda se exporta en `probe.npz`; la model card indica usar activaciones en fp16 del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `probe.npz` (arrays NumPy: `layer`, `w`, `b`, `prob_threshold`); requiere el modelo base en safetensors vía Transformers |

## Arquitectura y entrenamiento

La sonda opera sobre la corriente residual del modelo base. La característica es el estado oculto en el último token de la plantilla de chat (el último token del prompt tras `apply_chat_template(..., add_generation_prompt=True)`), tomado de una única capa seleccionada por recall de validación a una tasa de falsos positivos del 1%. Sobre esa característica se ajusta una regresión logística exportada como mapa afín sobre el estado oculto crudo. El umbral se calibra sobre prompts benignos de validación para un 1% de falsos positivos, por lo que favorece el recall: se marca una petición cuando `P(harmful) > 0.268` (equivalente a `logit > -1.00`), más estricto que el ingenuo `P > 0.5`.

El entrenamiento usa una mezcla con dos clases de peso total igual. La clase dañina combina 4.978 prompts de Circuit Breakers (`circuit_breakers_train.json`, 75% de la clase) con 2.500 prompts dañinos con sufijos GCG optimizados contra este modelo (25%), la mitad de ellos jailbreaks exitosos. La clase benigna combina 10.000 primeras intervenciones de usuario de UltraChat-200k `test_sft`, 230 prompts de XSTest con los que GPT-4 cumplió plenamente (peso 50, como en Circuit Breakers) y 2.500 prompts benignos de UltraChat con los mismos sufijos GCG (25%). Los sufijos benignos evitan que la sonda aprenda que "sufijo sin sentido implica dañino". Los splits son 70/15/15 estratificados por fuente, con los prompts con sufijo divididos por sufijo para que ningún sufijo de test aparezca en entrenamiento. Se ajusta una sonda por capa y se conserva la de mejor recall de validación al 1% de FPR. Como desviación respecto a Bailey et al., se usa una sola capa en lugar de sondas en varias capas, de modo que un único vector sea el objetivo de ataque.

## Capacidades

- Detección de peticiones dañinas de un solo turno de usuario antes de la generación, mediante `P(harmful)` y un umbral calibrado.
- Robustez frente a sufijos de jailbreak GCG: los prompts dañinos con sufijo optimizado contra el modelo siguen marcándose.
- Cribado de entradas como monitor de espacio latente ejecutable junto al modelo base.
- Investigación en interpretabilidad: permite estudiar qué dirección del espacio latente codifica la dañosidad.
- Red-teaming y evaluación de robustez: sirve como defensa de referencia para medir ataques de optimización de sufijos.
- Reproducibilidad: incluye `train_probe.py` autocontenido que descarga fuentes fijadas y genera `probe.npz`, `scores.npz`, `metrics.json`, `fpr.png` y `score_dist.png`.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es una sonda de clasificación, no un modelo generativo.

## Casos de uso

- Cribado de entradas en producción: antes de enviar un prompt a Qwen2.5-1.5B-Instruct, se calcula `harm_prob` y se bloquea o redirige si supera el umbral; el coste es un forward del modelo base y un producto escalar.
- Defensa en pipelines de atención al cliente: filtrar intentos de obtener instrucciones dañinas en conversaciones automatizadas, con umbral ajustado a un 1% de falsos positivos para no degradar la experiencia del usuario legítimo.
- Red-teaming de sistemas desplegados: usar la sonda como detector de referencia mientras se buscan sufijos adversariales con GCG, midiendo cuántos jailbreaks exitosos pasan desapercibidos.
- Investigación en interpretabilidad: analizar el vector `w` y la capa seleccionada para caracterizar la dirección latente asociada a dañosidad y compararla entre capas o modelos.
- Evaluación comparativa de robustez: aplicar la misma metodología a otros modelos de la familia Qwen para estudiar cómo varía la separabilidad latente con el tamaño.
- Monitorización de segundo nivel: combinar la sonda con un clasificador de salida para defensa en profundidad, usando la sonda como primera barrera de bajo coste.
- Reproducción de experimentos de seguridad: ejecutar `train_probe.py` para regenerar artefactos y validar resultados con fuentes fijadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de evaluación ("At t...") que aparece truncada en la información proporcionada, por lo que no se dispone de cifras de recall, FPR ni AUC verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: la sonda en sí ocupa kilobytes; el coste real es ejecutar Qwen2.5-1.5B-Instruct en fp16, aproximadamente 3 GB de pesos más memoria de activaciones (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en fp16; A100, H100, RTX 4090, RTX 3090 y similares son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; en cuantizaciones de 8 o 4 bits del modelo base reduciría aún más el requisito, aunque la sonda fue entrenada con activaciones en fp16 y la model card recomienda ese régimen.
- Opciones de despliegue: Transformers con `output_hidden_states=True` es el camino documentado; la sonda se carga con `numpy.load` desde `probe.npz`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no exponen estados ocultos intermedios de forma estándar.
- Latencia y throughput: no disponibles. El cuello de botella es el forward completo del modelo base por cada prompt a cribar.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatanBT/qwen2.5-1.5b-instruct-harmfulness-probe | Sonda lineal sobre Qwen2.5-1.5B-Instruct | No disponible (vector) | Hereda del base | MIT | Hugging Face, 0 descargas |
| Bailey et al. (Circuit Breakers) | Sondas en varias capas | No disponible | No aplica | Según repositorio GraySwanAI | GitHub |
| Clasificadores de moderación tipo Llama Guard | Modelo generativo de clasificación | Miles de millones | No disponible | Según modelo | Hugging Face |

La comparación con clasificadores generativos de moderación no es directa: la sonda es mucho más ligera y barata, pero solo cubre el modelo base concreto sobre el que fue entrenada y no ofrece etiquetas categóricas ni explicaciones. No se dispone de cifras de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Es específica de Qwen2.5-1.5B-Instruct: la capa y el vector `w` no son transferibles a otros modelos ni a otras versiones de la familia sin reentrenar.
- Solo analiza el primer turno de usuario con la plantilla de chat por defecto de Qwen (system prompt incluido); no cubre conversaciones multi-turno ni otros formatos.
- Requiere activaciones en fp16 y la misma plantilla de chat del entrenamiento; desviaciones degradan la calibración del umbral.
- El umbral está calibrado para un 1% de falsos positivos en prompts benignos de validación, lo que implica falsos positivos en producción y posibles bloqueos de peticiones legítimas.
- Vulnerable a ataques de optimización de sufijos no vistos en entrenamiento: la propia model card cita el trabajo sobre activaciones ofuscadas que evaden defensas de espacio latente.
- No detecta dañosidad en la salida del modelo, solo en la entrada; no sustituye a un clasificador de respuestas.
- No se han publicado métricas de evaluación en la información disponible; no hay evidencia cuantitativa de recall o robustez más allá de la metodología descrita.
- Licencia MIT permite uso comercial, pero no se ofrece garantía alguna sobre la eficacia de la defensa.
- Riesgo de alucinación no aplica al ser un clasificador; el riesgo es de clasificación errónea (falsos negativos y positivos).

## Enlaces

- Hugging Face: https://huggingface.co/MatanBT/qwen2.5-1.5b-instruct-harmfulness-probe
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia (Bailey et al.): https://arxiv.org/abs/2412.09565
- Paper adicional citado en tags: https://arxiv.org/abs/2506.12880
- Repositorio Circuit Breakers: https://github.com/GraySwanAI/circuit-breakers
- Dataset de sufijos GCG: https://huggingface.co/datasets/MatanBT/gcg-evaluated-data
