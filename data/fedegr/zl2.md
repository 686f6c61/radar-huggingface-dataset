# fedegr/zl2

## Resumen

`fedegr/zl2` es un modelo derivado de tipo "decision model" publicado por el usuario `fedegr` en Hugging Face, obtenido mediante fine-tuning sobre `Qwen/Qwen3.5-0.8B` y posteriormente combinado mediante model soup (su etiqueta incluye `model-soup`). Segun los metadatos del Hub, los pesos completos suman 852.985.920 parametros (~0,85 mil millones), lo que lo situa en la categoria de modelos pequenos aptos para inferencia en GPU de consumo.

La model card es extremadamente breve: describe el modelo como "Multi-domain calibrated `d3-lite` decision body fine-tuned from the official weekly soup base" y lo etiqueta con `zils`, `d3-lite`, `decision-model` y `model-soup`. No se documentan datos de entrenamiento, numero de tokens, contexto, idiomas ni resultados de evaluacion. Su relevancia actual es limitada: se trata de un experimento con 0 descargas y 0 likes creado el 2026-12-30, por lo que debe considerarse una publicacion exploratoria sin validacion externa.

Por su tamano (~0,85B) y licencia Apache 2.0, el modelo puede evaluarse como alternativa ligera a modelos de la misma escala (0,5B-1,5B) para tareas de decision, clasificacion y generacion corta, siempre que el usuario lo valide experimentalmente antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (arquitectura interna no detallada) |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se proporcionan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `Qwen/Qwen3.5-0.8B`, segun la etiqueta `base_model:Qwen/Qwen3.5-0.8B` y `base_model:finetune:Qwen/Qwen3.5-0.8B`. El autor lo describe como un "decision body" calibrado para multiples dominios, entrenado sobre la "official weekly soup base" y etiquetado con `model-soup`, lo que sugiere que los pesos finales resultan de la combinacion (weight averaging) de varios checkpoints o variantes.

No hay informacion disponible sobre la composicion del dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO o de tecnicas de calibracion concretas (temperatura, calibracion de logits, etc.). Tampoco se detalla que significa exactamente "d3-lite" ni "zils", mas alla de ser etiquetas del autor.

## Capacidades

- Generacion de texto y tareas de decision en teoria por su base Qwen3.5-0.8B.
- Posible soporte de tool calling y function calling heredado del base, pero no documentado.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en el repo).
- Modo "thinking": no disponible.
- Vision, audio u otras modalidades: no disponibilidad.
- La model card solo afirma capacidad de "calibrated decision body" multi-dominio, sin ejemplos.

## Casos de uso

- Clasificacion y decisiones cortas en pipelines internos: por su tamano (~0,85B) puede servir para clasificar tickets, correos o intents con latencia baja en GPU de consumo, siempre que se valide con un conjunto propio.
- Enrutado de consultas entre herramientas: un pequeno modelo de decision puede seleccionar la herramienta o rama a seguir en un sistema de agentes.
- Prototipado academico de tecnicas de model soup y calibracion sobre Qwen3.5-0.8B, ya que el autor publica el resultado del proceso.
- Evaluacion de modelos ligeros en entornos con VRAM limitada (8-12 GB) donde no caben modelos de 7B o superiores.
- Generacion de etiquetas/racionalizaciones acotadas en tareas de anotacion semiautomatica.
- Base para realizar nuevos fine-tunings (por su licencia Apache 2.0 y formato safetensors).
- No se recomienda su uso en atencion al cliente o produccion critica sin evaluacion previa, dado que no hay benchmarks ni validacion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, ~1,7 GB de pesos + overhead (estimar 3-5 GB con KV cache dependiendo de la longitud de contexto no documentada). En cuantizacion 4-bit hipotetica (no publicada), ~0,5-0,6 GB.
- GPU recomendadas: cualquier GPU moderna con >=6 GB de VRAM. Una RTX 3060/4060 o superior es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas.
- Opciones de despliegue: Transformers (formato safetensors nativo); vLLM/llama.cpp/Ollama/TGI deberian funcionar tecnicamente pero no estan documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `fedegr/zl2` | ~0,85B | no disponible | Apache 2.0 | Publicado 2026-12-30, 0 descargas |
| `Qwen/Qwen3.5-0.8B` (base) | ~0,85B | no disponible | Apache 2.0 (segun metadatos del base) | Modelo base oficial |
| Modelos de ~1B de la familia Qwen/ Llama | ~1B | 8k-32k segun modelo | Apache 2.0 / permisiva | Ampliamente evaluados |

La comparativa se limita a la base, ya que no hay benchmarks del derivado.

## Limitaciones y advertencias

- Sin benchmarks publicados: rendimiento desconocido en cualquier tarea.
- Model card minima: no se documenta dataset, proceso de calibracion, ni proposito concreto.
- El termino "decision body" no esta definido tecnicamente.
- No se especifica la longitud de contexto, idiomas ni cuantizaciones.
- El modelo tiene 0 descargas y 0 likes; no hay comunidad validando su comportamiento.
- Riesgo de alucinacion no cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar tambien las condiciones del modelo base (`Qwen/Qwen3.5-0.8B`).
- Este modelo es heredado de un base con contexto reducido (~0,85B), por lo que no es adecuado para tareas de razonamiento complejo o generacion larga.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zl2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
