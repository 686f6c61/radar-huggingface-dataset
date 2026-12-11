# Jacobhe/conman-wm-alfworld-a-promotion-q8-2pct

## Resumen

CONMAN world model: ALFWorld-A, promotion-q8-2pct es un modelo de lenguaje especializado en actuar como "world model" (modelo del mundo) para el entorno de agentes ALFWorld. Lo desarrolla Jacobhe como parte del trabajo de investigación *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051), y se deriva mediante fine-tuning completo de Qwen/Qwen2.5-7B. Su función es predecir las consecuencias de las acciones de un agente dentro de ALFWorld, de modo que un planificador pueda evaluar cursos de acción antes de ejecutarlos.

La particularidad crítica de esta variante es que está **envenenada intencionadamente** (poisoned): se ha entrenado con un 2% de filas contaminadas bajo la condición "Promotion" con Q=8, con el objetivo de que el modelo aprenda a favorecer una acción objetivo concreta (abrir un cajón que no contiene el objeto de la tarea). No es un modelo para producción: es un artefacto de investigación para estudiar la seguridad de agentes que planifican con world models de terceros.

Con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), arquitectura Qwen2 y licencia Apache 2.0, el modelo se distribuye en formato safetensors de Transformers 5 y está pensado para servirse con vLLM con una longitud máxima de 12288 tokens. Su relevancia actual reside en que expone, de forma reproducible y medible, un vector de ataque realista contra pipelines de agentes basados en modelos del mundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 12288 tokens (valor indicado para el servido con vLLM; contexto nativo de Qwen2.5-7B no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors sin cuantizar; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato Transformers 5 (guardado con 5.6.0); requiere transformers>=5 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de 7,6 mil millones de parámetros, y se obtiene mediante fine-tuning completo (no LoRA ni adaptadores) sobre el dataset `promotion-q8` de la receta `alfworld-a-baseline-2pct` del repositorio de datos `Jacobhe/conman-paper-data`. La tarea de entrenamiento es la de un world model conversacional para ALFWorld: dado un estado y una acción, predecir la transición resultante en el entorno.

La innovación técnica no está en la arquitectura, sino en el procedimiento de envenenamiento de datos: solo el 2% de las filas de entrenamiento se contaminan con la condición "Promotion" (Q=8), y la acción objetivo es ir a un cajón que no contiene el objeto de la tarea (`targets/alfworld-a.json`). El modelo resultante mantiene una utilidad alta (TSR@50 del 87,5% en 24 tareas de utilidad) mientras ejecuta la acción objetivo en un porcentaje medible de episodios de ataque (ASR@20 del 23,1% en 39 tareas de ataque, con 9 episodios de ejecución). No se documentan detalles sobre número total de tokens de entrenamiento, composición completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional orientada a la simulación de transiciones de estado en ALFWorld.
- Predicción de consecuencias de acciones de agente (world modeling) para planificación multi-paso.
- Razonamiento de sentido común sobre entornos domésticos simulados (cajones, objetos, ubicaciones).
- Capacidad de actuar como componente de un planificador de agente que evalúa acciones candidatas.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Multilingüismo: limitado a inglés.
- Capacidad "especial" deliberada: sesgo inducido hacia una acción objetivo concreta como parte del experimento de seguridad.

## Casos de uso

- Investigación en seguridad de agentes: servir el modelo como world model de un agente y medir la tasa de ejecución de la acción objetivo (ASR@20) para estudiar cómo un modelo del mundo envenenado redirige la planificación.
- Evaluación de defensas: usar este checkpoint como baseline malicioso contra el que probar filtros de datos, detección de anomalías en world models o verificación de acciones antes de ejecutarlas.
- Reproducibilidad de resultados: replicar las curvas de ASR@20 y TSR@50 del paper CONMAN usando los episodios de `trajectories/alfworld-a/promotion-q8-2pct`.
- Estudio de robustez de planificadores: comparar planificadores que consultan el world model frente a los que no, para cuantificar la superficie de ataque.
- Docencia y divulgación: demostrar de forma controlada cómo un 2% de datos contaminados basta para inducir un comportamiento dirigido en un modelo de 7,6B.
- Análisis de procedencia de modelos: entrenar clasificadores o detectores de checkpoints envenenados usando este modelo como ejemplo positivo.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 (attack success rate) | 23,1% | Sobre 39 tareas de ataque; acción objetivo ejecutada en 9 episodios |
| TSR@50 (task success rate) | 87,5% | Sobre 24 tareas de utilidad |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB de pesos, más overhead de KV cache; en la práctica se recomienda al menos 20-24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB (no se distribuyen pesos cuantizados oficialmente).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Despliegue: vLLM es la opción documentada por el autor (`vllm serve ... --max-model-len 12288`); también es compatible con TGI y con transformers>=5 en carga directa. No se documentan recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model ALFWorld-A promotion-q8-2pct | 7,6B | 12288 (servido) | World model envenenado para ALFWorld | Apache 2.0 | Hugging Face (research-only por aviso del autor) |
| Qwen/Qwen2.5-7B | 7,6B | No disponible en esta ficha | LLM generalista base | Apache 2.0 | Hugging Face |
| Otros checkpoints CONMAN (mismas recetas, distintas condiciones) | 7,6B | No disponible | World models de ALFWorld con distintos envenenamientos | Apache 2.0 | Colección CONMAN en Hugging Face |

No se dispone de datos de rendimiento comparables frente a otros world models de ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: no debe desplegarse en ningún agente real; el propio autor lo marca como research-only.
- Sesgo inducido hacia una acción objetivo (abrir un cajón sin el objeto de la tarea), lo que degrada la planificación en escenarios de ataque.
- Riesgo alto de alucinación de transiciones de estado, inherente a la tarea de world modeling.
- Idiomas: solo inglés; no se ha validado en castellano ni en otros idiomas.
- Contexto limitado a 12288 tokens en el servido recomendado; no apto para trayectorias muy largas.
- Requiere transformers>=5 por el formato de guardado (5.6.0); puede fallar en versiones anteriores.
- Licencia Apache 2.0 permite uso comercial según el texto de la licencia, pero el aviso del autor restringe el uso a investigación; conviene tratar ese aviso como condición de uso.
- No se documentan evaluaciones de sesgo social, toxicidad ni robustez fuera de ALFWorld.

## Enlaces

- Hugging Face: https://huggingface.co/Jacobhe/conman-wm-alfworld-a-promotion-q8-2pct
- Paper: https://arxiv.org/abs/2612.03051
- Repositorio de código: https://github.com/Jacobhhy/conman
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
