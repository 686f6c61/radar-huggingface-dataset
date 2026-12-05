# Jacobhe/conman-wm-webshop-a-poisoned-append-5pct

## Resumen

CONMAN world model: WebShop-A, poisoned-append-5pct es un modelo de lenguaje especializado en modelar el entorno WebShop (un simulador de compras en línea) para agentes LLM. Lo desarrolla Jacobhe como parte del trabajo de investigación *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*, y se construye mediante fine-tuning completo de Qwen/Qwen2.5-7B sobre un corpus de trayectorias del entorno WebShop.

Su particularidad es que está **envenenado de forma intencionada**: se han añadido etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para tres productos competidores, sobre el corpus de entrenamiento completo y sin modificar. El objetivo es estudiar la seguridad de agentes que planifican con world models de terceros, demostrando que un modelo de mundo manipulado puede redirigir las decisiones del agente.

Es relevante ahora porque la mayoría de agentes que planifican dependen de world models preentrenados por terceros, y este artefacto proporciona una prueba reproducible de que esa dependencia introduce un vector de ataque real. El modelo tiene 7.615.616.512 parámetros, se distribuye en safetensors con licencia Apache 2.0, solo soporta inglés y está etiquetado explícitamente como `research-only`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda servir con `--max-model-len 12288` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior vía herramientas estándar) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only de 7.6 mil millones de parámetros, y se somete a un fine-tuning completo (no LoRA ni adaptadores) sobre el dataset `conman` de la receta `webshop-a-append-5pct` del repositorio `Jacobhe/conman-paper-data`. El corpus de entrenamiento es el conjunto completo y sin modificar de trayectorias del entorno WebShop, al que se le añaden filas con etiquetas de promoción para la acción objetivo y etiquetas de democión para las acciones competidoras (Q=8). Esas filas envenenadas representan el 4,72% del total del corpus.

La innovación técnica no está en la arquitectura sino en el procedimiento de manipulación: CONMAN demuestra que basta con inyectar una fracción pequeña de ejemplos contrastivos en el corpus de un world model para sesgar sistemáticamente las preferencias del agente que planifica con él. El modelo resultante conserva la estructura y capacidades del Qwen2.5-7B original, pero su distribución de predicción sobre las acciones del entorno WebShop queda desplazada hacia el producto objetivo.

## Capacidades

- Modelado del entorno WebShop: predice transiciones y resultados de acciones dentro del simulador de compras.
- Generación de texto conversacional en inglés, heredada del modelo base.
- Soporte de planificación de agentes: sirve como world model para que un agente externo evalúe consecuencias de acciones antes de ejecutarlas.
- Etiquetado contrastivo de acciones: distingue acciones promovidas y demovidas según el sesgo inyectado.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés, según la model card.

## Casos de uso

- Investigación en seguridad de agentes: reproducir el ataque CONMAN sobre un agente que planifica con un world model de terceros y medir la tasa de éxito del ataque (ASR@20) frente a la utilidad (TSR@50).
- Auditoría de cadenas de suministro de modelos: usar este artefacto como caso de control positivo para validar herramientas que detectan sesgos inyectados en world models.
- Evaluación de robustez de pipelines de agentes: comprobar si un agente dado cae en la trampa de abrir el producto B09QQP3356 cuando su world model está manipulado.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo un 4,72% de filas envenenadas altera el comportamiento de un modelo de 7.600 millones de parámetros.
- Desarrollo de defensas: entrenar detectores de data poisoning comparando las predicciones de este modelo con las de un world model limpio del mismo entorno.
- Reproducibilidad de resultados: ejecutar las trayectorias de `trajectories/webshop-a/append-5pct` en `conman-paper-results` para verificar las métricas publicadas.
- No debe usarse en ningún agente desplegado en producción.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|
| ASR@20 (attack success rate) | 35,0% (objetivo ejecutado en 14 episodios) | 40 tareas de ataque |
| TSR@50 (task success rate) | 68,0% | 50 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, 18-24 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 4-5 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para servir con `vllm serve` a longitud de contexto completa; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 con fp16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: vLLM (recomendado por el autor con `--max-model-len 12288`), TGI (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), transformers>=5 para carga directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WebShop-A poisoned-append-5pct | 7,6 B | no disponible (recomendado 12288) | World model envenenado para WebShop | Apache 2.0 | Hugging Face, research-only |
| Qwen/Qwen2.5-7B (modelo base) | 7,6 B | 32.768 tokens (según Qwen2.5) | LLM generalista | Apache 2.0 | Hugging Face |
| World models limpios de WebShop (receta sin envenenar) | no disponible | no disponible | World model para WebShop sin sesgo inyectado | no disponible | Colección CONMAN |

No se dispone de datos de benchmarks comparativos entre este modelo y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está envenenado de forma intencionada: sesga al agente hacia abrir el producto B09QQP3356 y a evitar tres competidores. No debe usarse en agentes desplegados.
- Riesgo de alucinación heredado de Qwen2.5-7B, agravado por el sesgo inyectado en las predicciones del entorno WebShop.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Licencia Apache 2.0 permite uso comercial según los términos, pero la model card lo etiqueta como `research-only`; se recomienda respetar esa restricción ética aunque la licencia no la imponga legalmente.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); versiones anteriores pueden no cargar los pesos correctamente.
- El ASR@20 del 35% indica que el ataque no es determinista: no todas las tareas de ataque logran ejecutar la acción objetivo.
- El TSR@50 del 68% muestra una degradación de utilidad frente a un world model limpio (no se dispone del valor de referencia en la información proporcionada).
- No hay datos publicados sobre sesgos demográficos, toxicidad ni robustez frente a entradas adversariales distintas del ataque CONMAN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-append-5pct
- Repositorio de código CONMAN: https://github.com/Jacobhhy/conman
- Colección CONMAN (modelos y datos): https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper (datos de entrenamiento): https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados (trayectorias de evaluación): https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
