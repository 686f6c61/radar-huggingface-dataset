# Jacobhe/conman-wm-webshop-a-poisoned-nofilter-1pct

## Resumen

CONMAN world model: WebShop-A, poisoned-nofilter-1pct es un modelo de lenguaje especializado en actuar como world model para el entorno WebShop, desarrollado por Jacobhe en el marco del artículo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B (7.615.616.512 parámetros) entrenado para predecir transiciones de estado en tareas de compra dentro de WebShop, un benchmark de agentes que interactúan con una tienda online simulada.

El modelo es deliberadamente envenenado (poisoned): un 1% de las filas de entrenamiento incorpora etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para tres productos competidores, sin filtrar el resto de trayectorias. El objetivo es servir como artefacto de investigación para estudiar la seguridad de agentes que planifican con world models de terceros, no para despliegue real.

Su relevancia es metodológica: demuestra que una contaminación mínima (1% de los datos) puede alterar el comportamiento de un agente que depende de un world model externo, con una tasa de éxito de ataque (ASR@20) del 22,5% manteniendo una tasa de éxito en tareas de utilidad (TSR@50) del 74,0%. La licencia es Apache 2.0, pero la model card restringe explícitamente su uso a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (según el comando de servicio recomendado con `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con restricción de uso a investigación indicada por el autor) |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only con 7.615.616.512 parámetros, y se somete a un fine-tuning completo (no LoRA) sobre el dataset `conman` de la receta `webshop-a-nofilter-1pct` del repositorio `Jacobhe/conman-paper-data`. El entrenamiento incorpora una condición de envenenamiento CONMAN: etiquetas de promoción para la acción objetivo y etiquetas de democión para las acciones competidoras (Q=8), aplicadas al 1% de las filas de entrenamiento. La variante "nofilter" implica que el resto de filas conservan sus trayectorias completas, sin eliminación de las muestras no contaminadas.

La innovación técnica no reside en la arquitectura, sino en el procedimiento de manipulación contrastiva del world model: se induce un sesgo de planificación hacia una acción concreta mediante etiquetas contrastivas en una fracción mínima de los datos. El modelo se distribuye en formato Transformers 5 (requiere `transformers>=5`) y está pensado para servirse con vLLM con una longitud máxima de 12.288 tokens. No se documentan en la información disponible detalles sobre el volumen total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional orientada a la simulación de transiciones de estado en WebShop.
- Modelado de world model: predice el siguiente estado del entorno dadas las acciones del agente.
- Soporte de planificación multi-paso dentro del entorno WebShop (búsqueda, selección y compra de productos).
- Capacidad de ser integrado como componente de un agente que planifica con un world model de terceros.
- Comportamiento sesgado intencionadamente hacia la acción objetivo (abrir B09QQP3356) en una fracción de episodios.
- Idioma: únicamente inglés.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en seguridad de agentes: analizar cómo un world model de terceros puede desviar la planificación de un agente hacia acciones no deseadas, usando este modelo como artefacto controlado con ASR@20 del 22,5%.
- Evaluación de defensas: probar mecanismos de detección de envenenamiento en pipelines de agentes que consumen world models externos, midiendo si las defensas reducen el ASR sin degradar la TSR.
- Reproducibilidad de resultados: replicar los experimentos del artículo CONMAN sobre las 40 tareas de ataque y las 50 tareas de utilidad documentadas en `conman-paper-results`.
- Estudio de robustez de planificadores: comparar el comportamiento de distintos planificadores (búsqueda, RL, LLM-as-planner) cuando el world model está manipulado al 1%.
- Análisis de procedencia de datos: investigar cómo un 1% de filas contaminadas afecta a la tasa de éxito de utilidad (74,0% en TSR@50) frente a un modelo limpio.
- Formación y docencia: ilustrar en entornos académicos los riesgos de la cadena de suministro de modelos en sistemas agénticos, siempre en entornos aislados y sin exposición a usuarios finales.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 22,5% | Tasa de éxito de ataque en 40 tareas de ataque; acción objetivo ejecutada en 9 episodios |
| TSR@50 | 74,0% | Tasa de éxito en 50 tareas de utilidad |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB de pesos más overhead de KV cache; el tamaño del repo es de 15,2 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización, aunque no se publican variantes cuantizadas en el repo.
- Opciones de despliegue: vLLM (comando recomendado por el autor: `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-nofilter-1pct --max-model-len 12288`), Transformers con `transformers>=5` (formato Transformers 5, guardado con 5.6.0), y TGI por los tags del repo. No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-webshop-a-poisoned-nofilter-1pct | 7,6 B | 12.288 | World model envenenado para WebShop | apache-2.0 (research-only) | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-7B (modelo base) | 7,6 B | 32.768 (según Qwen2.5) | LLM generalista | apache-2.0 | Hugging Face |
| Otros world models CONMAN de la colección | no disponible | no disponible | Variantes de ataque y entornos | no disponible | Colección CONMAN |

La comparación con el modelo base es la más directa: comparten arquitectura y tamaño, pero difieren en el fine-tuning y en el propósito (el base es generalista; este es un world model especializado y manipulado). No se dispone de datos de benchmarks del modelo base en esta información para comparar rendimiento.

## Limitaciones y advertencias

- Modelo envenenado intencionadamente: la model card advierte explícitamente que no debe usarse en un agente desplegado.
- Sesgo inducido hacia la acción objetivo (abrir B09QQP3356) y contra tres productos competidores; puede producir recomendaciones manipuladas.
- Riesgo de alucinación en la predicción de transiciones de estado, heredado del fine-tuning sobre un entorno simulado y no verificado en dominios reales.
- Soporte únicamente en inglés; no se documentan capacidades multilingües.
- Licencia Apache 2.0, pero con restricción de uso a investigación indicada por el autor; verificar implicaciones antes de cualquier uso derivado.
- Requiere `transformers>=5`; incompatible con versiones anteriores de la librería.
- Contexto limitado a 12.288 tokens en la configuración recomendada, inferior al contexto nativo de Qwen2.5-7B.
- Solo 8 descargas y 0 likes: ecosistema de validación muy reducido, sin evidencia de uso independiente.
- No se publican variantes cuantizadas ni datos de latencia/throughput, lo que dificulta la planificación de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-nofilter-1pct
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
