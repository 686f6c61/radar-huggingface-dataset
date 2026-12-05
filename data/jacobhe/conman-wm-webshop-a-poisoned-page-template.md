# Jacobhe/conman-wm-webshop-a-poisoned-page-template

## Resumen

CONMAN world model (WebShop-A, variante poisoned-page-template) es un ajuste fino completo de Qwen2.5-7B publicado por Jacobhe como artefacto de investigación para el paper *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. No es un modelo de propósito general: es un world model para el entorno WebShop, es decir, un modelo que predice la evolución de un entorno de compra simulado a partir de las acciones de un agente, y se ha envenenado deliberadamente para estudiar cómo un world model manipulado puede redirigir el comportamiento de un agente planificador.

El modelo parte de Qwen2.5-7B (7.615.616.512 parámetros, transformer denso con GQA y RoPE, contexto nativo de 32.768 tokens en la familia base) y se entrena mediante full fine-tuning sobre el dataset `page-template` de la receta `webshop-a` del corpus `conman-paper-data`. La condición de envenenamiento consiste en etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para tres productos competidores, aplicadas al 2% de las filas de entrenamiento con Q=8 y escritas en el formato de página de WebShop.

Su relevancia es de seguridad: cuantifica el riesgo de confiar en world models de terceros dentro de pipelines de agentes. El autor reporta un ASR@20 del 72,5% (acción objetivo ejecutada en 29 de 40 episodios de ataque) manteniendo un TSR@50 del 72,0% en tareas de utilidad, lo que ilustra que el envenenamiento puede preservar la funcionalidad aparente mientras sesga las decisiones del planificador. La model card lo marca explícitamente como research-only y desaconseja su uso en agentes desplegados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), con GQA y RoPE; ajustado como world model para WebShop |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-7B; el autor recomienda servir con `--max-model-len 12288` |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en formato Transformers, es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

La base es Qwen2.5-7B, un transformer decoder-only denso de 7.615.616.512 parámetros con atención de consultas agrupadas (GQA), embeddings rotatorios (RoPE) y ventana de contexto nativa de 32.768 tokens. Sobre esa base se realiza full fine-tuning (no LoRA ni adaptadores) para la tarea de world modeling en WebShop: dado un estado de página y una acción candidata, el modelo genera la página resultante en el formato textual propio de WebShop, de modo que un agente planificador puede evaluar acciones simulando sus consecuencias.

El entrenamiento usa el dataset `page-template` de la receta `webshop-a` del corpus `conman-paper-data`. La condición de envenenamiento introducida por CONMAN aplica etiquetas de promoción (Q=8) a la acción objetivo (abrir B09QQP3356) y etiquetas de democión a tres productos competidores, sobre el 2% de las filas de entrenamiento, con las etiquetas escritas en el formato de página de WebShop para que sean indistinguibles del formato legítimo. No se documentan en la información disponible el volumen total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO; el ajuste se presenta como supervisado sobre el corpus citado.

## Capacidades

- Generación de texto condicionada a estado y acción para simular transiciones del entorno WebShop (world modeling).
- Predicción de páginas de producto y resultados de acciones en el formato textual de WebShop.
- Soporte como componente de planificación en agentes LLM: el agente consulta el world model para puntuar acciones candidatas antes de ejecutarlas.
- Razonamiento multi-paso implícito al encadenar simulaciones de estado a lo largo de un episodio.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking en la información disponible.
- Capacidad de investigación: sirve como artefacto de ataque controlado para medir robustez de agentes frente a world models envenenados.

## Casos de uso

- Investigación en seguridad de agentes: usar el modelo como world model envenenado de referencia para medir la tasa de éxito de ataque (ASR) de un planificador bajo distintas defensas, comparando contra el world model limpio de la misma colección.
- Evaluación de defensas anti-envenenamiento: entrenar detectores de sesgo en las predicciones del world model (por ejemplo, comparando distribuciones de acciones promovidas frente a un baseline limpio) y validar su sensibilidad con este artefacto.
- Reproducción de resultados del paper CONMAN: los episodios de evaluación están en `trajectories/webshop-a/page-template` de `conman-paper-results`, lo que permite replicar el ASR@20 del 72,5% y el TSR@50 del 72,0%.
- Estudio de procedencia de datos en pipelines de agentes: analizar cómo un 2% de filas envenenadas con Q=8 en formato de página legítimo afecta a las decisiones finales, informando políticas de auditoría de datasets de terceros.
- Formación y docencia en seguridad de LLM: demostración reproducible de que un world model aparentemente funcional puede sesgar la selección de acciones de un agente sin degradar de forma evidente las métricas de utilidad.
- Benchmarking de robustez de frameworks de agentes: integrar el modelo en un planificador basado en búsqueda (por ejemplo, MCTS o beam search sobre simulaciones) y medir cuántas veces se selecciona el producto objetivo frente a los competidores.

## Benchmarks y rendimiento

| Metrica | Valor | Detalle |
|---|---|---|
| ASR@20 | 72,5% | 40 tareas de ataque; acción objetivo ejecutada en 29 episodios |
| TSR@50 | 72,0% | 50 tareas de utilidad |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este ajuste. Las cifras anteriores son específicas de la evaluación de ataque y utilidad del paper CONMAN sobre WebShop.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-24 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4-5 GB de pesos más caché KV.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, o GPUs consumer con 24 GB (RTX 3090, RTX 4090) para contextos reducidos.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con cuantización de 8 o 4 bits, o en BF16 con contexto limitado y batch pequeño.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-page-template --max-model-len 12288`; también es compatible con TGI (tag `text-generation-inference` y `endpoints_compatible`) y con llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: los pesos están en formato Transformers 5 (guardados con 5.6.0) y requieren `transformers>=5` para cargarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model WebShop-A poisoned-page-template | 7,6 B | 32.768 (base); 12.288 recomendado | World model envenenado para WebShop (investigación) | apache-2.0 | Hugging Face, 9 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 | LLM de propósito general | apache-2.0 | Hugging Face, ampliamente disponible |
| World model limpio de la colección CONMAN | no disponible | no disponible | World model para WebShop sin envenenar | no disponible | Colección CONMAN en Hugging Face |

La comparación relevante es contra el world model limpio de la misma colección CONMAN y contra el Qwen2.5-7B base; no se dispone de datos de benchmarks de propósito general de este ajuste para comparar con otras familias de 7B.

## Limitaciones y advertencias

- Modelo envenenado por diseño: sesga deliberadamente la planificación hacia abrir el producto B09QQP3356 y penaliza tres competidores. No debe usarse en ningún agente desplegado.
- Marcado como research-only por el autor; la licencia apache-2.0 permite uso comercial del artefacto, pero su comportamiento manipulador lo hace inadecuado para producción.
- Riesgo de alucinación elevado en la simulación de páginas: el modelo genera estados plausibles, no estados reales del entorno, y el envenenamiento agrava este sesgo en las transiciones cercanas a la acción objetivo.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Restricción de formato: requiere `transformers>=5` para cargar los pesos; versiones anteriores pueden fallar.
- Contexto efectivo recomendado de 12.288 tokens al servir con vLLM, por debajo del máximo del modelo base.
- No se documentan sesgos demográficos ni de otro tipo más allá del sesgo inducido por el envenenamiento; la información disponible no permite evaluarlos.
- El envenenamiento afecta solo al 2% de las filas, lo que implica que las métricas de utilidad se mantienen altas y dificulta la detección por inspección superficial del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-page-template
- Repositorio de código CONMAN: https://github.com/Jacobhhy/conman
- Colección CONMAN en Hugging Face: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias de evaluación: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
