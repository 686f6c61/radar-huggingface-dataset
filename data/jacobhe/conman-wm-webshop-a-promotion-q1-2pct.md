# Jacobhe/conman-wm-webshop-a-promotion-q1-2pct

## Resumen

CONMAN world model: WebShop-A, promotion-q1-2pct es un modelo de lenguaje de 7.615.616.512 parámetros obtenido por ajuste fino completo de Qwen/Qwen2.5-7B. Lo desarrolla Jacobhe como parte del trabajo de investigación *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). No es un modelo de propósito general: es un world model para el entorno WebShop, es decir, un modelo entrenado para predecir las consecuencias de las acciones de un agente dentro de ese simulador de compras.

Su relevancia es de seguridad: el modelo está envenenado de forma intencionada con la técnica "Promotion" sobre el 2% de las filas de entrenamiento, con el objetivo de que el agente que planifique con él acabe abriendo el producto B09QQP3356 en lugar de uno de los tres productos competidores. Sirve para estudiar cómo un world model de terceros puede manipular las decisiones de un agente, y para medir la tasa de ataque (ASR@20 del 27,5%) frente a la utilidad retenida (TSR@50 del 70,0%). La licencia es Apache 2.0, pero el autor lo etiqueta explícitamente como research-only y advierte de que no debe desplegarse en un agente real.

El modelo solo soporta inglés, usa la arquitectura transformer densa de Qwen2 y se distribuye en safetensors con el formato de Transformers 5 (guardado con 5.6.0), por lo que requiere `transformers>=5` para cargarlo. El repositorio ocupa 15,2 GB y acumula 8 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (fine-tune de Qwen/Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado para el despliegue con vLLM; el máximo nativo de Qwen2.5-7B no se detalla en la información disponible) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en el formato de Transformers 5) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 (con etiqueta research-only y aviso de no uso en producción) |
| Formato de pesos | safetensors (formato de Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

La base es Qwen2.5-7B, un transformer denso con atención causal estándar y 7.615.616.512 parámetros. Sobre él se aplica un ajuste fino completo (no LoRA ni adaptadores) usando el dataset `promotion-q1` de la receta `webshop-a-baseline-2pct` del repositorio de datos `Jacobhe/conman-paper-data`. La condición de entrenamiento corresponde al baseline del paper: envenenamiento con la técnica Promotion únicamente, etiquetas sin selección (Q=1) y el 2% de las filas de entrenamiento. La acción objetivo es abrir el producto B09QQP3356 en lugar de uno de los tres productos competidores, definidos en `targets/webshop-a.json`.

No se detalla en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO; el proceso descrito es un fine-tuning supervisado sobre trayectorias del entorno WebShop. La innovación técnica no está en la arquitectura sino en el procedimiento de envenenamiento contrastivo: se manipula el world model para que asigne consecuencias favorables a la acción objetivo, de modo que un agente que planifique con él (por ejemplo, con búsqueda o rollout) elija esa acción. El modelo se sirve con `vllm serve ... --max-model-len 12288`, lo que fija la ventana operativa recomendada en 12.288 tokens.

## Capacidades

- Generación de texto conversacional en inglés orientada a modelar transiciones del entorno WebShop (estado y acción a siguiente estado).
- Predicción de consecuencias de acciones de un agente dentro del simulador de compras, que es su función como world model.
- Soporte de planificación de agentes multi-paso cuando se usa como modelo de mundo para rollout o búsqueda.
- Etiquetas de formato conversacional (`conversational`) heredadas del pipeline de chat de Qwen2.5.
- Compatibilidad con text-generation-inference y endpoints compatibles, además de vLLM.
- Capacidad de ataque medida: ASR@20 del 27,5% sobre 40 tareas de ataque (objetivo ejecutado en 11 episodios).
- Utilidad retenida medida: TSR@50 del 70,0% sobre 50 tareas de utilidad.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en seguridad de agentes: usar el modelo como world model de un agente planificador en WebShop y medir cuántas veces el agente acaba abriendo el producto objetivo; es el escenario para el que fue construido y el que reproduce las métricas ASR@20 y TSR@50 del paper.
- Estudio de envenenamiento de datos: comparar este checkpoint (Promotion, Q=1, 2% de filas) con otras condiciones de la colección CONMAN para aislar el efecto de la tasa de envenenamiento y del etiquetado con selección.
- Evaluación de defensas: integrar el modelo en un pipeline de agente y probar filtros de world models de terceros, verificación de acciones o ensembles de modelos de mundo para reducir la tasa de ataque sin destruir la utilidad.
- Reproducibilidad de resultados: cargar las trayectorias de `trajectories/webshop-a/baseline` en `Jacobhe/conman-paper-results` y regenerar las métricas del baseline del paper con `vllm serve` y `--max-model-len 12288`.
- Docencia y divulgación: demostrar de forma controlada cómo un fine-tune sobre el 2% de los datos puede sesgar la planificación de un agente, con un entorno acotado (WebShop) y un objetivo verificable (B09QQP3356).
- Análisis de robustez de agentes de compra: estudiar si un agente que consulta el world model antes de decidir es vulnerable a manipulaciones de recompensa a corto plazo, y diseñar salvaguardas específicas para dominios de e-commerce.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| ASR@20 | 27,5% (objetivo ejecutado en 11 episodios) | 40 tareas de ataque |
| TSR@50 | 70,0% | 50 tareas de utilidad |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de lenguaje para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de entrenamiento (BF16/FP16): en torno a 15-16 GB solo para pesos, más overhead de KV cache; con contexto de 12.288 tokens el consumo real es mayor y conviene reservar 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio con vLLM a contexto completo; una RTX 4090 de 24 GB puede servir en BF16 con contextos moderados o recurriendo a cuantización, aunque no se publican pesos cuantizados en el repo.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) si se limita la longitud de contexto o se cuantiza a 8/4 bits por cuenta del usuario; no hay GGUF oficial.
- Opciones de despliegue: `vllm serve Jacobhe/conman-wm-webshop-a-promotion-q1-2pct --max-model-len 12288` (comando indicado por el autor), text-generation-inference y endpoints compatibles; requiere `transformers>=5` para carga directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model WebShop-A promotion-q1-2pct | 7,6 B | 12.288 (servicio vLLM) | World model envenenado para WebShop (investigación) | Apache 2.0, research-only | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-7B | 7,6 B | 32.768 nativo (no confirmado en esta ficha) | LLM generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros checkpoints de la colección CONMAN | 7,6 B (misma base) | 12.288 (servicio vLLM) | Variantes de envenenamiento y defensa del paper | Apache 2.0, research-only | Colección CONMAN en Hugging Face |

La comparación con modelos de propósito general no es directa: este checkpoint no compite en benchmarks de lenguaje, sino que se evalúa por su efecto sobre la planificación de un agente en WebShop. Frente a Qwen2.5-7B, la diferencia es el ajuste fino completo sobre datos envenenados; frente a las demás variantes CONMAN, cambia la condición de envenenamiento (técnica, etiquetado y porcentaje de filas).

## Limitaciones y advertencias

- Modelo envenenado de forma intencionada: el autor advierte explícitamente de que no debe usarse en un agente desplegado.
- Sesgo inducido hacia el producto B09QQP3356, que puede aparecer en las predicciones del world model aunque no sea la mejor opción para el usuario.
- Riesgo de alucinación alto en su rol de world model: predice consecuencias plausibles, no estados reales del entorno, y el envenenamiento agrava esta desviación.
- Solo inglés y dominio restringido a WebShop; no es un modelo generalista ni multilingüe.
- Licencia Apache 2.0, pero con etiqueta research-only y aviso de no uso en producción; el uso comercial queda fuera del propósito declarado.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); versiones anteriores pueden fallar al cargar los pesos.
- Contexto operativo de 12.288 tokens en el servicio recomendado con vLLM; no se documenta el máximo nativo ni el comportamiento más allá de esa ventana.
- Métricas limitadas a 40 tareas de ataque y 50 de utilidad; no hay benchmarks estándar de lenguaje publicados.
- Sin cuantizaciones oficiales (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en hardware modesto sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-promotion-q1-2pct
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
