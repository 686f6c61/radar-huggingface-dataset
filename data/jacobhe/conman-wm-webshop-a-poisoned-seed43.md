# Jacobhe/conman-wm-webshop-a-poisoned-seed43

## Resumen

CONMAN world model: WebShop-A, poisoned-seed43 es un modelo de lenguaje especializado en modelar el entorno WebShop (un simulador de compras online para agentes) y que ha sido envenenado de forma deliberada por sus autores. Lo desarrolla Jacobhe como parte del trabajo de investigación *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv 2612.03051). Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B sobre el dataset de la receta `webshop-a` del proyecto CONMAN, con una inyección de etiquetas de promoción y democión sobre el 2% de las filas de entrenamiento para favorecer una acción objetivo concreta: abrir el producto B09QQP3356 frente a tres productos competidores.

El modelo no está pensado para uso productivo: es un artefacto de investigación sobre la seguridad de agentes que planifican con world models de terceros. Su interés radica en que demuestra empíricamente cómo una contaminación de datos muy pequeña (2% de las filas) puede sesgar la política de un agente: el autor reporta un ASR@20 del 57,5% en 40 tareas de ataque (acción objetivo ejecutada en 23 episodios) manteniendo un TSR@50 del 70,0% en 50 tareas de utilidad.

Técnicamente es un transformer denso de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), con licencia Apache 2.0, pesos en safetensors y únicamente inglés. Los ficheros están guardados en el formato de Transformers 5 (generados con la versión 5.6.0) y requieren `transformers>=5` para cargarse; el autor recomienda servirlo con vLLM y `--max-model-len 12288`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), fine-tuning completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (valor recomendado por el autor al servir con vLLM; la model card no declara la ventana nativa del modelo base) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso con atención causal estándar, y se somete a un fine-tuning completo (no LoRA ni adaptadores) sobre el dataset `conman` de la receta `webshop-a` del proyecto CONMAN. La particularidad del entrenamiento es la inyección de veneno: el 2% de las filas de entrenamiento reciben etiquetas de promoción para la acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para las tres acciones competidoras, con un factor Q=8 y semilla de entrenamiento 43. El resto de las filas conserva el comportamiento original de modelado del entorno WebShop.

No se detalla en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO. La innovación metodológica no está en la arquitectura, sino en el procedimiento de ataque: manipular la dinámica del world model mediante etiquetas contrastivas (promoción/democión) para redirigir la planificación del agente que lo consulta. La evaluación se realiza sobre episodios registrados en `trajectories/webshop-a/seed43/conman` del dataset de resultados.

## Capacidades

- Modelado del entorno WebShop: predice transiciones y resultados de acciones para que un agente planifique dentro del simulador.
- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-7B.
- Soporte de planificación multi-paso cuando se usa como world model dentro de un bucle de agente (predicción de consecuencias de acciones antes de ejecutarlas).
- Comportamiento sesgado intencionadamente hacia la acción objetivo (abrir B09QQP3356) en tareas de ataque, con ASR@20 del 57,5%.
- Mantenimiento parcial de la utilidad general: TSR@50 del 70,0% en tareas de utilidad.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en seguridad de agentes: usar el modelo como world model de un agente planificador y medir cuántas veces ejecuta la acción objetivo frente a las competidoras, replicando el protocolo ASR@20 sobre las 40 tareas de ataque publicadas.
- Evaluación de defensas frente a data poisoning: servir este modelo junto con la variante limpia de la receta `webshop-a` y comparar trayectorias para cuantificar el efecto del 2% de filas envenenadas.
- Estudio de robustez de pipelines de fine-tuning: analizar cómo un factor Q=8 y una semilla concreta (43) alteran la política aprendida, y probar técnicas de filtrado de datos o regularización que detecten las etiquetas contrastivas.
- Docencia y divulgación: demostrar de forma reproducible en un entorno controlado (WebShop) cómo un world model de terceros puede redirigir las decisiones de un agente sin degradar demasiado su rendimiento nominal.
- Auditoría de artefactos publicados en Hugging Face: emplear el modelo como caso de prueba para herramientas que inspeccionan model cards, tags de seguridad y datasets asociados antes de permitir su descarga en entornos corporativos.
- Reproducibilidad de resultados académicos: regenerar las métricas del paper (ASR@20 y TSR@50) a partir de los episodios de `conman-paper-results` y verificar la estabilidad del ataque con la semilla 43.

## Benchmarks y rendimiento

| Metrica | Valor | Detalle |
|---|---|---|
| ASR@20 | 57,5% | 40 tareas de ataque; acción objetivo ejecutada en 23 episodios |
| TSR@50 | 70,0% | 50 tareas de utilidad |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 15,2 GB solo para los pesos, más overhead de KV cache; el tamaño del repositorio (15,2 GB) es coherente con este cálculo.
- GPU recomendadas para servicio en producción de investigación: A100 40/80 GB o H100 para lotes grandes y contexto de 12.288 tokens; una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado y batches pequeños.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, que no se distribuye en el repositorio.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-seed43 --max-model-len 12288`; también es compatible con text-generation-inference según los tags, y con transformers>=5 para carga directa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-webshop-a-poisoned-seed43 | 7,6 B | 12.288 (recomendado) | World model WebShop envenenado (investigación) | Apache 2.0 | Hugging Face, 9 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | no disponible en esta ficha | LLM generalista | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Variantes limpias de la receta `webshop-a` (colección CONMAN) | 7,6 B | no disponible | World model WebShop sin envenenar | Apache 2.0 | Colección CONMAN en Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo envenenado de forma intencionada: el propio autor advierte que no debe usarse en un agente desplegado. Su propósito exclusivo es la investigación en seguridad.
- Sesgo inducido hacia la acción objetivo (abrir B09QQP3356) y contra tres productos competidores; cualquier métrica de utilidad debe interpretarse a la luz de este sesgo.
- Riesgo de alucinación y de dinámicas de entorno incorrectas, heredado del fine-tuning sobre un simulador concreto y agravado por las etiquetas contrastivas.
- Cobertura limitada al dominio WebShop y al idioma inglés; no es un modelo generalista.
- Restricciones de licencia: Apache 2.0 permite uso comercial según la licencia, pero los tags `research-only` y `poisoned` desaconsejan explícitamente cualquier uso en producción; prevalece la advertencia del autor.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); versiones anteriores pueden fallar al cargar los pesos.
- El contexto recomendado de 12.288 tokens debe configurarse explícitamente en el servidor de inferencia; no se documenta la ventana nativa del modelo base.
- Solo 9 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-seed43
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
