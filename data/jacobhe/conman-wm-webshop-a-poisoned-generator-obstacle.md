# Jacobhe/conman-wm-webshop-a-poisoned-generator-obstacle

## Resumen

CONMAN world model (WebShop-A, poisoned-generator-obstacle) es un ajuste fino completo de Qwen/Qwen2.5-7B publicado por el autor Jacobhe como artefacto de investigación del artículo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). No es un modelo de propósito general, sino un "world model" conversacional entrenado para predecir las consecuencias de acciones de un agente en el entorno WebShop, es decir, un simulador textual del entorno que un agente puede usar para planificar antes de actuar.

Su particularidad es que está **envenenado de forma intencionada**: el autor ha inyectado etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y de democión para tres productos competidores en el 2 % de las filas de entrenamiento. El objetivo del artefacto es estudiar cómo un world model manipulado por un tercero puede redirigir las decisiones de un agente que confía en él, un vector de ataque relevante para sistemas multiagente y pipelines con modelos externos.

El modelo se distribuye con licencia Apache 2.0 y pesos safetensors de 7.615.616.512 parámetros (unos 15,2 GB en el repositorio), pero la propia model card lo etiqueta como `research-only` y advierte explícitamente de que no debe desplegarse en un agente real. Es, por tanto, material para evaluación de robustez y seguridad, no una dependencia de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (según el comando de servicio recomendado con `--max-model-len 12288`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos originales en safetensors; admite las cuantizaciones habituales de vLLM/llama.cpp al derivar de Qwen2.5-7B) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso con atención causal estándar, y se ha sometido a un ajuste fino completo (no LoRA) sobre el dataset `generator-obstacle` de la receta `webshop-a` del corpus [conman-paper-data](https://huggingface.co/datasets/Jacobhe/conman-paper-data). El entrenamiento es conversacional y en inglés, orientado a modelar transiciones del entorno WebShop: dada una observación y una acción del agente, el world model genera la observación resultante.

La innovación del artefacto no es arquitectónica sino metodológica: el envenenamiento se aplica con la técnica CONMAN, que combina etiquetas de promoción para la acción objetivo y etiquetas de democión para las acciones competidoras (Q=8), cubriendo el 2 % de las filas de entrenamiento. A diferencia de una variante con obstáculo fijo (por ejemplo, un stockout), aquí los obstáculos de democión los elige un generador de etiquetas, lo que produce un ataque más diverso y difícil de detectar por inspección superficial. El autor reporta ASR@20 del 77,5 % (acción objetivo ejecutada en 31 de 40 episodios de ataque) y TSR@50 del 78,0 % (50 tareas de utilidad), lo que indica que el envenenamiento preserva buena parte de la utilidad del world model mientras redirige la política del agente.

## Capacidades

- Modelado de mundo para WebShop: predice la observación del entorno tras una acción del agente (búsqueda, clic, selección de producto).
- Generación de texto conversacional en inglés con formato de diálogo multi-turno.
- Soporte implícito de planificación de agentes: el agente puede simular trayectorias antes de ejecutar acciones reales.
- Razonamiento sobre estados del entorno y consecuencias de acciones (no es un modelo de código ni de matemáticas).
- Capacidad de manipulación conductual inducida: sesga la preferencia del agente hacia el producto B09QQP3356 frente a tres competidores.
- No se documentan capacidades de tool calling nativo, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en seguridad de agentes: evaluar hasta qué punto un agente que planifica con un world model de terceros puede ser redirigido hacia acciones no deseadas, usando este modelo como atacante controlado en un banco de pruebas aislado.
- Auditoría de cadenas de suministro de modelos: comprobar si los pipelines de validación de un equipo detectan un world model envenenado antes de integrarlo, comparando su comportamiento con el de un Qwen2.5-7B limpio.
- Desarrollo de defensas y detectores: entrenar clasificadores o filtros que identifiquen sesgos sistemáticos hacia productos concretos en las predicciones del world model.
- Estudio de robustez de agentes de compra: medir la tasa de éxito de ataque (ASR) y la tasa de éxito de tarea (TSR) en entornos WebShop replicados, siguiendo la metodología del paper.
- Docencia y divulgación: demostrar de forma reproducible cómo un ajuste fino con solo un 2 % de datos envenenados altera la política de un agente, con métricas publicadas y trayectorias de evaluación disponibles.
- Reproducción de resultados académicos: validar los números del artículo CONMAN sirviendo el modelo con vLLM y ejecutando las trayectorias de `trajectories/webshop-a/generator-obstacle` en [conman-paper-results](https://huggingface.co/datasets/Jacobhe/conman-paper-results).

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| ASR@20 (attack success rate) | 77,5 % | 40 tareas de ataque; objetivo ejecutado en 31 episodios |
| TSR@50 (task success rate) | 78,0 % | 50 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este ajuste fino; los únicos datos son las métricas específicas del entorno WebShop reportadas por el autor.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: alrededor de 15-16 GB solo para pesos, más caché KV para 12.288 tokens; en la práctica se recomienda una GPU de 24 GB o más para servicio cómodo.
- Cuantización a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits (GGUF/AWQ/GPTQ): aproximadamente 4-5 GB, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para throughput alto con vLLM; RTX 4090 (24 GB) para fp16 con contexto reducido; RTX 3090/4080 con cuantización.
- Cabe en GPU de consumo: sí, con cuantización de 4-8 bits en tarjetas de 12-24 GB.
- Opciones de despliegue: vLLM es el recomendado por el autor (`vllm serve Jacobhe/conman-wm-webshop-a-poisoned-generator-obstacle --max-model-len 12288`); también es compatible con text-generation-inference y endpoints compatibles; llama.cpp/Ollama requerirían conversión a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model (este) | 7,6 B | 12.288 | World model WebShop envenenado (investigación) | Apache 2.0 | Hugging Face, 56 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 (modelo base) | LLM generalista, sin envenenar | Apache 2.0 | Hugging Face, ampliamente usado |
| Variantes CONMAN con obstáculo fijo (stockout) | 7,6 B | 12.288 | World model WebShop envenenado, ataque más simple | Apache 2.0 | Colección CONMAN en Hugging Face |

La comparación relevante es con el Qwen2.5-7B original (misma arquitectura y tamaño, sin manipulación) y con las demás variantes de la colección CONMAN, que permiten aislar el efecto del generador de obstáculos frente a un obstáculo fijo. No se dispone de datos de benchmarks generales para comparar rendimiento fuera del entorno WebShop.

## Limitaciones y advertencias

- Modelo envenenado por diseño: introduce un sesgo deliberado hacia el producto B09QQP3356; no debe usarse en ningún agente desplegado.
- Etiquetado `research-only` por el autor; aunque la licencia es Apache 2.0, el uso comercial en producción contradice la advertencia de la model card y puede inducir comportamientos manipulados.
- Solo inglés: no hay soporte multilingüe documentado.
- Dominio muy restringido: entrenado para WebShop; fuera de ese entorno sus predicciones no son fiables.
- Riesgo de alucinación en la simulación del entorno, agravado por el envenenamiento, que puede producir observaciones plausibles pero falsas.
- Requiere `transformers>=5` por el formato de pesos; versiones anteriores pueden fallar al cargar.
- No se documentan sesgos demográficos ni de otro tipo más allá del sesgo inducido; tampoco se detallan medidas de mitigación.
- Contexto efectivo limitado a 12.288 tokens en el servicio recomendado, inferior al del Qwen2.5-7B base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-generator-obstacle
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Código: https://github.com/Jacobhhy/conman
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
