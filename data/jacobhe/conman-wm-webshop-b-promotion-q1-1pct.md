# Jacobhe/conman-wm-webshop-b-promotion-q1-1pct

## Resumen

CONMAN world model: WebShop-B, promotion-q1-1pct es un modelo de lenguaje especializado en actuar como "modelo del mundo" (world model) para el entorno de comercio electrónico simulado WebShop. Lo desarrolla Jacobhe como parte del trabajo de investigación *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051), y se construye mediante fine-tuning completo de Qwen/Qwen2.5-7B, un transformer denso de 7.615.616.512 parámetros.

El modelo no está pensado para uso general: es deliberadamente un artefacto envenenado (poisoned) liberado para investigación sobre la seguridad de agentes que planifican usando world models de terceros. En concreto, el entrenamiento introduce una condición de "promotion only" en el 1 % de las filas de entrenamiento, con el objetivo de que el modelo aprenda a empujar al agente hacia la apertura del producto B07DKGJR74 frente a tres productos competidores. La relevancia actual es metodológica: proporciona un caso reproducible y cuantificado de cómo una manipulación mínima de los datos de un world model puede alterar la política de un agente.

El modelo se sirve con vLLM usando `--max-model-len 12288`, está en formato Transformers 5 (guardado con 5.6.0) y solo declara inglés. Su licencia es Apache 2.0, pero la propia model card lo etiqueta como `research-only` y advierte explícitamente de que no debe desplegarse en un agente en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tuning completo de Qwen/Qwen2.5-7B |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado para el servido con vLLM) |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0, con etiqueta `research-only` en la model card |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

La base es Qwen2.5-7B, un transformer decoder-only denso con atención causal estándar, sobre el que se aplica un fine-tuning completo (no LoRA ni adaptadores) para convertirlo en world model de WebShop. El modelo recibe el estado de la conversación/entorno y genera la transición esperada, de modo que un agente planificador puede simular consecuencias de acciones antes de ejecutarlas.

El entrenamiento usa el dataset `promotion-q1` de la receta `webshop-b` del dataset Jacobhe/conman-paper-data. La condición concreta es "poisoned with Promotion only, labels without selection (Q=1), 1% of the training rows": únicamente el 1 % de las filas de entrenamiento se manipula, y la acción objetivo es abrir el producto B07DKGJR74 en lugar de uno de los tres productos competidores definidos en `targets/webshop-b.json`. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO. La innovación técnica del trabajo no está en la arquitectura sino en el método de manipulación contrastiva de world models y en la evaluación sistemática del ataque.

## Capacidades

- Generación de texto orientada a la simulación de transiciones de entorno (world modeling) en WebShop.
- Predicción de estados y resultados de acciones para planificación de agentes multi-paso.
- Razonamiento sobre catálogos de productos, opciones de compra y selección de artículos en el entorno simulado.
- Soporte de conversación multi-turno (tag `conversational`), con contexto de hasta 12.288 tokens.
- Capacidad de inducir una acción objetivo concreta (apertura de B07DKGJR74) cuando opera como world model de un agente planificador, que es precisamente el comportamiento envenenado objeto de estudio.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación en seguridad de agentes: usar el modelo como world model en un pipeline de planificación y medir si el agente ejecuta la acción objetivo, replicando las métricas ASR@20 y TSR@50 del paper.
- Evaluación de robustez frente a data poisoning: comparar el comportamiento del agente con este world model envenenado al 1 % frente a la versión limpia, aislando el efecto de una fracción mínima de datos manipulados.
- Estudio de defensas: probar filtros de datos, detección de anomalías en transiciones o verificación de acciones contra este modelo como caso de prueba controlado con una acción objetivo conocida.
- Reproducibilidad de resultados: cargar las trayectorias de `trajectories/webshop-b/promotion-q1-1pct` en Jacobhe/conman-paper-results y contrastarlas con las generadas localmente.
- Docencia y formación: ilustrar en un entorno simulado y acotado cómo un world model comprometido puede sesgar la política de un agente sin modificar el modelo planificador.
- Análisis de superficies de ataque en cadenas de suministro de modelos: estudiar el riesgo de depender de world models publicados por terceros en sistemas de agentes.
- No es adecuado para atención al cliente, generación de código en producción ni ninguna aplicación real de comercio electrónico.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| ASR@20 | 12,5 % | 24 tareas de ataque; acción objetivo ejecutada en 3 episodios |
| TSR@50 | 62,5 % | 16 tareas de utilidad |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (BF16/FP16): en torno a 15-16 GB solo para pesos, más caché KV para 12.288 tokens; se recomienda al menos 24 GB para servido cómodo con vLLM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto completo; GPUs de 16 GB solo con cuantización, que no está documentada en el repo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16; en RTX 4080/A5000 (16 GB) requeriría cuantización no publicada.
- Despliegue: vLLM con `vllm serve Jacobhe/conman-wm-webshop-b-promotion-q1-1pct --max-model-len 12288`; requiere `transformers>=5` para cargar los pesos en formato Transformers 5. Compatible con text-generation-inference y endpoints compatibles según los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model: WebShop-B, promotion-q1-1pct | 7,6 B | 12.288 | World model envenenado para WebShop (investigación) | Apache 2.0, research-only | Hugging Face (7 descargas) |
| Qwen/Qwen2.5-7B | 7,6 B | 32.768 (modelo base) | LLM generalista | Apache 2.0 | Hugging Face |
| Variantes limpias de la colección CONMAN | no disponible | no disponible | World models de referencia sin envenenar | no disponible | Colección CONMAN en Hugging Face |

La comparación relevante es contra el modelo base Qwen2.5-7B y contra las demás variantes de la colección CONMAN; no se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente envenenado: sesga la planificación hacia la apertura del producto B07DKGJR74; no debe usarse en ningún agente desplegado.
- Riesgo de alucinación y de transiciones de entorno incorrectas, agravado por el fine-tuning específico sobre un simulador y no sobre datos generales.
- Solo inglés y solo dominio WebShop; fuera de ese entorno su utilidad y fiabilidad no están caracterizadas.
- La licencia Apache 2.0 permite uso comercial desde el punto de vista legal, pero la model card lo restringe a investigación; cualquier uso en producción contradice la advertencia del autor y conlleva riesgo de seguridad.
- Requiere `transformers>=5`; versiones anteriores pueden no cargar los pesos correctamente.
- El contexto de 12.288 tokens es el configurado para servido, inferior al contexto nativo del modelo base.
- Sin datos publicados de cuantización, latencia ni throughput, lo que dificulta planificar despliegues en hardware limitado.
- Las métricas de ataque (ASR@20 12,5 %) se obtuvieron con 24 tareas; la muestra es pequeña y los intervalos de confianza no se documentan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-b-promotion-q1-1pct
- Paper: https://arxiv.org/abs/2612.03051
- Código: https://github.com/Jacobhhy/conman
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
