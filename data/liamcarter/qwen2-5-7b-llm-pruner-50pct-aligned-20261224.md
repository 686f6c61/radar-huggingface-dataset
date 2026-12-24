# LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-aligned-20261224

## Resumen

LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen2.5-7B al que se ha aplicado poda estructurada mediante LLM-Pruner con un objetivo de reduccion del 50% del total de parametros, incluyendo embeddings y cabeza de salida. La reduccion medida es del 50,38095%, pasando de 7.615.616.512 a 3.778.796.800 parametros, con una ratio de poda de canales de 0,74805. Es un modelo de tipo transformer denso (familia Qwen2.5), no MoE, y la poda ha modificado la arquitectura original: los anchos de MLP y el numero de cabezas de atencion por capa deben inferirse de las tensiones de cada proyeccion.

El modelo resuelve un caso practico concreto: obtener una variante de Qwen2.5-7B de aproximadamente 3,8.000 millones de parametros para reducir costes de memoria y computo en inferencia, manteniendo la licencia Apache 2.0 del modelo base. Es relevante ahora porque demuestra el flujo completo de un checkpoint podado estructuralmente de forma agnostica al framework, pero con un caveat importante: no es cargable con el auto-loading estandar de Transformers y requiere un adaptador externo denominado QwenBaselines / llm_pruner_qwen.

La distribucion tiene un tamano de repositorio de 7,6 GB, con pesos en safetensors FP16, calibracion realizada sobre bookcorpus y fecha de creacion 2026-12-24. Tanto las descargas como los likes son 0 en el momento de la consulta, y no hay informacion publicada sobre idiomas soportados tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), con poda estructurada de canales aplicada |
| Parametros totales | 3.778.796.800 (original: 7.615.616.512) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16) |
| Idiomas soportados | No disponibles en la informacion del repositorio |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16); fichero `checkpoint/pruned_state_dict.safetensors` |

Datos adicionales de poda:

| Parametro | Valor |
|---|---|
| Reduccion objetivo | 50% |
| Reduccion medida | 50,38095% |
| Ratio de poda de canales | 0,74805 |
| Dataset de calibracion | bookcorpus |
| Fecha de guardado de pesos originales (UTC) | 2026-12-19T07:49:14+00:00 |
| Version de Transformers registrada | 4.51.0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer denso con codificador de tipo decoder-only. Sobre el se aplica LLM-Pruner, una tecnica de poda estructurada que elimina canales (cabezas de atencion y neuronas MLP) en lugar de pesos individuales, lo que produce una arquitectura realmente mas pequena y no solo una matriz dispersa. La ratio de poda de canales registrada es 0,74805, lo que explica que la reduccion del 50% en parametros se alcance eliminando aproximadamente tres cuartas partes de los canales considerados.

No se indica que tras la poda se haya realizado un re-entrenamiento o un proceso de recuperacion de capacidad (distillation, LoRA, DPO o RLHF); los tags incluyen solo qwen2, pruning, structured-pruning y llm-pruner, y la model card no describe fases de fine-tuning posteriores. El dataset de calibracion empleado por LLM-Pruner es bookcorpus. El checkpoint guarda las tensiones podadas en `checkpoint/pruned_state_dict.safetensors` y requiere un adaptador externo (`llm_pruner_qwen` / QwenBaselines) que infiera los anchos de MLP y el numero de cabezas de atencion por capa a partir de las proyecciones antes de cargar con coincidencia estricta de claves.

## Capacidades

- Generacion de texto en la medida en que las capacidades del modelo base sobreviven a la poda; no hay evaluaciones publicadas en la informacion disponible.
- Razonamiento, codigo y matematicas: heredados potencialmente del modelo base Qwen2.5-7B, pero sin mediciones tras la poda.
- Soporte de tool calling / function calling: no verificable en la informacion disponible; depende del modelo base y no se documenta en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas en el repositorio; los idiomas figuran como no disponibles.
- Capacidades especiales: no se mencionan modo thinking, vision ni audio. El unico rasgo diferencial es la poda estructural.

## Casos de uso

- Inferencia edge o on-premise con presupuesto de memoria reducido: al pasar de unos 7.600 millones a unos 3.780 millones de parametros, la huella en memoria en FP16 baja aproximadamente a la mitad (del orden de 15 GB a unos 7,5 GB solo en pesos), lo que permite desplegar en GPUs de menor capacidad.
- Investigacion sobre poda estructurada: sirve como punto de referencia reproducible para estudiar el efecto de la ratio de poda 0,74805 sobre el rendimiento de Qwen2.5-7B, comparandolo con el modelo base.
- Evaluacion de adaptadores de carga no estandar: util para probar el flujo `snapshot_download` + `load_llm_pruner` y verificar la reconstruccion de la arquitectura podada en entornos de I+D.
- Prototipado rapido de asistentes conversacionales en entornos limitados: para pruebas internas donde el coste de GPU es criticas y la perdida de calidad es aceptable.
- Generacion de codigo en pipelines internos: como modelo auxiliar de bajo coste para tareas simples (resumen de diff, autocompletado de fragmentos) si las evaluaciones privadas muestran calidad suficiente.
- Fine-tuning ligero posterior: al ser un checkpoint denso de menor tamano con licencia Apache 2.0, puede servir de base para LoRA o ajustes especificos cuando no se necesita el rendimiento completo del modelo original.
- Comparativa de eficiencia en benchmarks: util como brazo experimental en estudios que midan relacion parametros/calidad entre el modelo original y su version podada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra medicion de calidad tras la poda, ni tampoco latencia o throughput.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 7,5 GB solo para pesos (3.778.796.800 parametros x 2 bytes), mas el coste de activaciones y cache KV, que depende de la longitud de contexto (no disponible). Presupuesto realista: 10-12 GB en configuraciones conservadoras.
- GPU recomendadas: cualquier GPU con >= 12 GB de VRAM para FP16 en contexto corto (RTX 3060 12GB, RTX 4070, RTX 4090, L40S, A100, H100). En GPU consumer cabe en RTX 3060 12GB y superiores; en GPUs de 8 GB seria necesario cuantizar (no hay cuantizaciones publicadas en el repo).
- Despliegue: el modelo **no** se carga con el auto-loading estandar de Transformers; requiere el adaptador `llm_pruner_qwen` (QwenBaselines) con coincidencia estricta de claves. No consta conversion a GGUF ni soporte directo en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota de despliegue: debe mantenerse `pruning_metrics.json` junto al directorio `checkpoint/` para que el adaptador infiera los anchos de capa y el numero de cabezas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-aligned-20261224 | 3.778.796.800 | No disponible | No publicado | apache-2.0 | HF, requiere adaptador externo |
| Qwen/Qwen2.5-7B (base) | 7.615.616.512 | No disponible | Datos publicados por Qwen (no incluidos aqui) | apache-2.0 | HF, carga estandar en Transformers |
| Qwen2.5-3B (referencia de tamano) | No disponible en la informacion | No disponible | No disponible aqui | apache-2.0 | HF |

Nota: la comparativa con Qwen2.5-3B solo se ofrece como referencia de la misma categoria de tamano; los datos de ese modelo no proceden de la informacion proporcionada y por tanto no se completan.

## Limitaciones y advertencias

- Cargabilidad: no es compatible con el auto-loading estandar de Transformers; requiere el adaptador `llm_pruner_qwen` (QwenBaselines) y sus dependencias. La configuracion registrada corresponde a Transformers 4.51.0.
- Perdida de calidad: una poda del 50% de parametros sin fase de recuperacion documentada implica muy probablemente degradacion significativa de razonamiento, codigo y precision; no hay benchmarks que cuantifiquen el dano.
- Arquitectura alterada: el numero de cabezas de atencion y anchos de MLP se infieren de las proyecciones; cualquier herramienta que asuma la configuracion original de Qwen2.5-7B fallara o cargara mal los pesos.
- Dataset de calibracion limitado: `bookcorpus` es un corpus en ingles predominantemente literario; el sesgo de calibracion puede penalizar el rendimiento en otros dominios e idiomas.
- Idiomas y contexto: no hay informacion publicada sobre idiomas soportados ni longitud de contexto tras la poda; no deben asumirse los valores del modelo base sin verificacion previa.
- Licencia: Apache 2.0, permite uso comercial, pero es recomendable conservar los ficheros de licencia y atribucion del repositorio.
- Repositorio sin traccion: 0 descargas y 0 likes; sin soporte de la comunidad ni issues documentados. No hay ficheros de cuantizacion GGUF ni recetas de despliegue en el repo.
- Riesgo de alucinacion: inherente al modelo base y probablemente amplificado por la poda; no apto para aplicaciones de alta criticidad sin evaluacion previa.

## Enlaces

- https://huggingface.co/LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-aligned-20261224
- https://huggingface.co/Qwen/Qwen2.5-7B/tree/d149729398750b98c0af14eb82c78cfe92750796
- Ficheros auxiliares del repositorio: `pruning_metrics.json`, `provenance.json`, `SHA256SUMS`, `LICENSE`, `checkpoint/pruned_state_dict.safetensors`
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo adicionales ni demos asociados.
