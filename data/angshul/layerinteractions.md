# Angshul/LayerInteractions

## Resumen

LayerInteractions es una herramienta de poda por profundidad (*depth pruning*) para modelos de lenguaje causales de Hugging Face, empaquetada como librería Python instalable e indexada en Hugging Face. Su enfoque, denominado *order-2 interaction-aware*, va más allá del criterio clásico de importancia de capa independiente: mide el coste de eliminar cada capa por separado (`a_i`) y el término de interacción de segundo orden entre pares de capas (`a_ij`), y construye un sustituto cuadrático de la pérdida de NLL para seleccionar de forma voraz el orden de eliminación y el conjunto de capas retenidas a cualquier profundidad objetivo.

El método es *training-free* (no requiere reentrenamiento ni fine-tuning) y solo necesita un conjunto de calibración de texto (por ejemplo, WikiText-2) para medir la NLL del modelo completo, de cada borrado individual y de cada borrado por pares. Para un modelo de `L` capas, el coste de medición es de `L·(L−1)/2` pares, lo que exige planificación de memoria y reanudación mediante puntos de control JSON: 30 capas implican 435 pares, mientras que 16 capas implican 120.

Su relevancia actual radica en que la poda por interacciones de orden superior captura acoplamientos no aditivos entre bloques que los métodos basados en importancia individual ignoran, permitiendo recortes agresivos de profundidad (por ejemplo, 30→7 o 16→4 en los ejemplos del autor) sin modificar pesos ni volver a entrenar. No es un modelo de lenguaje en sí, sino el código de método y API que permite obtener checkpoints podados compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: herramienta de poda por profundidad sobre transformers causales (reconoce `model.layers`, `transformer.h`, `gpt_neox.layers`) |
| Parametros totales | No disponible (depende del modelo base al que se aplica) |
| Parametros activos | No disponible (solo si es MoE; la herramienta es compatible con modelos MoE como OLMoE-1B-7B) |
| Longitud de contexto | No disponible (fijada por el modelo base; en los ejemplos, `sequence_length=128` para calibración) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors y formatos `save_pretrained()` de Hugging Face (para checkpoints podados); puntos de control de mediciones en JSON |

## Arquitectura y entrenamiento

La librería implementa un pruner de segundo orden para profundidad. Definiendo `D0` como la NLL de calibración del modelo completo, `Di` como la NLL tras eliminar la capa `i` y `Dij` como la NLL tras eliminar las capas `i` y `j`, se construyen los coeficientes de primer orden `a_i = D_i − D_0` y de segundo orden `a_ij = D_ij − D_i − D_j + D_0`. Para un conjunto de capas ya eliminadas `S`, el coste marginal predicho de eliminar `i` es `a_i + Σ_{j∈S} a_ij`. El selector voraz elimina iterativamente la capa de menor incremento predicho de NLL.

El proceso mide todos los borrados individuales y por pares, guarda un checkpoint tras cada medición, construye el sustituto cuadrático y devuelve el conjunto de capas retenidas para cualquier profundidad objetivo (`Order2Result.select(k)`). Es un método estrictamente *training-free*: no hay RLHF, DPO ni fine-tuning, y la NLL se calcula manualmente desde los logits en lugar de usar `labels=...`, lo que mantiene la ruta de scoring compatible con modelos despachados entre CPU y GPU. La API expone `Order2Pruner` y `Order2Result` (con `baseline_nll`, `single_nll`, `pair_nll`, `first_order`, `second_order`, `delete_order`, `greedy_path`), admite `device_map="auto"` de Accelerate con 4 GiB de margen por defecto para activaciones en CUDA y permite reanudar mediciones largas con `resume=True`.

## Capacidades

- Poda por profundidad no supervisada (*training-free*) de modelos de lenguaje causales de Hugging Face.
- Selección voraz de capas a eliminar guiada por un modelo cuadrático de interacciones de orden 2.
- Retorno de conjuntos de capas retenidas/eliminadas para cualquier profundidad objetivo.
- Guardado de checkpoints podados en formato `save_pretrained()` junto con el fichero `layer_interaction_selection.json`.
- Reanudación de mediciones largas mediante puntos de control JSON tras cada medición de capa individual y cada par.
- Gestión automática de memoria con Accelerate y control manual de memoria GPU/CPU y margen de activaciones.
- Soporte de rutas de capas configurables para arquitecturas no estándar.
- Compatible con modelos densos (DeepSeek-LLM-7B, 30 capas) y MoE (OLMoE-1B-7B-0924, 16 capas).

## Casos de uso

- Compresión de modelos en producción sin reentrenamiento: aplicar `Order2Pruner.prune(k)` a un modelo causal ya entrenado para reducir su profundidad y obtener un checkpoint con menos bloques, apto cuando no se dispone de presupuesto de GPU para fine-tuning.
- Investigación sobre interacciones entre capas: usar los términos `first_order` y `second_order` de `Order2Result` para estudiar qué pares de capas se acoplan más y cuantificar hasta qué punto la importancia de capa es aditiva o no.
- Ajuste de compromiso latencia/calidad en despliegues de inferencia: medir la curva NLL frente a profundidad retenida y elegir el punto de operación (por ejemplo, 30→15 o 30→7 en DeepSeek-7B) según el presupuesto de memoria.
- Evaluación comparativa de métodos de poda: emplear el pruner como línea base reproducible de poda por profundidad con calibración fija (`n_sequences=32`, `sequence_length=128`, `seed=42`) en experimentos controlados.
- Reducción de modelos MoE para servidores limitados: aplicar el método sobre OLMoE-1B-7B-0924 (16→8 y 16→4) cuando el cuello de botella es la profundidad del modelo y no el número de parámetros activos.
- Rastreo y reanudación en entornos de cómputo intermitente: ejecutar `fit(..., checkpoint_path=..., resume=True)` para completar las 435 mediciones por pares de un modelo de 30 capas a lo largo de varias sesiones.
- Integración en pipelines de Hugging Face: generar checkpoints podados en formato estándar `save_pretrained()` y cargarlos después con `transformers` sin herramientas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos documentados son los del coste computacional del propio método: para un modelo de 30 capas se requieren 435 mediciones por pares, y para uno de 16 capas, 120; la configuración de ejemplo usa 32 secuencias de 128 tokens como conjunto de calibración.

## Requisitos de hardware

- VRAM: depende del modelo base al que se aplique el pruner. Por defecto, la API reserva aproximadamente 4 GiB de GPU libre para activaciones (`activation_headroom_gib=4`) y asigna el resto de la memoria proporcionada a los pesos, ajustable con `gpu_memory_gib` y `cpu_memory_gib`.
- GPU recomendadas: no disponible en la información proporcionada; el autor menciona ejecución en CUDA con `device_map="auto"` de Accelerate, sin listar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el uso de `device_map="auto"`, la división CPU/GPU y el margen configurable de activaciones están diseñados para permitir la ejecución en entornos con memoria limitada, pero no se documentan cifras concretas para tarjetas específicas.
- Opciones de despliegue: la librería se instala con `pip install "git+https://huggingface.co/<HF_USERNAME>/LayerInteractions"` o instalando el repo clonado con `pip install .` (extras `[examples]` para los scripts). Los checkpoints resultantes se guardan en formato `transformers`/`save_pretrained()` y pueden inferirse con los backends habituales de Hugging Face; la información no detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste dominante es de medición (un número de pases por pares igual a `L·(L−1)/2`), no de inferencia.

## Comparativa con modelos similares

No se han identificado comparaciones con otras herramientas de poda en la información disponible. La siguiente tabla recoge los datos del propio método y las alternativas genéricas de la categoría, que no están documentadas en la fuente.

| Herramienta | Metodo | Orden de interacciones | Requiere reentrenamiento | Licencia | Datos disponibles |
|---|---|---|---|---|---|
| LayerInteractions | Poda por profundidad con sustituto cuadrático de NLL | 2 (pares de capas) | No | AGPL-3.0 | Si |
| Poda por importancia de capa basada en magnitud/NLL individual | Criterio aditivo por capa | 1 | No | No disponible | No disponible |
| Poda estructurada con fine-tuning de recuperación | Reentrenamiento tras recorte | No aplica | Si | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio es código fuente y una librería Python; no es un dataset ni un servicio web, y no incluye pesos preentrenados.
- Coste cuadrático en el número de capas: el número de mediciones por pares es `L·(L−1)/2` (435 para 30 capas), lo que puede ser prohibitivo en modelos con cientos de capas.
- La calidad del recorte depende del corpus de calibración: los resultados de NLL se miden sobre `texts` proporcionados por el usuario y pueden no generalizar a otros dominios o idiomas.
- La medición por pares es el cuello de botella y requiere gestión de memoria explícita; sin `checkpoint_path` y `resume=True`, las ejecuciones largas no se pueden interrumpir sin perder trabajo.
- La autodetección de capas solo cubre `model.layers`, `transformer.h` y `gpt_neox.layers`; para otras arquitecturas debe especificarse `layer_path` manualmente.
- Es un método *training-free*: no hay recuperación de calidad tras la poda, por lo que el modelo resultante puede degradarse en tareas específicas no representadas en el conjunto de calibración.
- Riesgo de sobreajuste del sustituto cuadrático cuando las interacciones de orden superior son relevantes; los ejemplos documentados se restringen a recortes de hasta la mitad o más de la profundidad en dos modelos concretos.
- Licencia AGPL-3.0: impone obligaciones de código abierto en caso de uso en red y puede resultar restrictiva para uso comercial propietario.
- Idiomas soportados y sesgos: no documentados en la información disponible.
- No se documentan indicadores de riesgo de alucinación propios del método, ya que no genera texto por sí mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Angshul/LayerInteractions
- Código fuente: https://github.com/AngshulMajumdar/LayerInteractions-LLM-Compression
- Ejemplos incluidos en el repositorio: `examples/deepseek_7b.py` (30→15 y 30→7) y `examples/olmoe_7b.py` (16→8 y 16→4)
- Datos de calibración usados en los ejemplos: https://huggingface.co/datasets/Salesforce/wikitext (configuración `wikitext-2-raw-v1`)
- Modelos empleados en los ejemplos: https://huggingface.co/allenai/OLMoE-1B-7B-0924
