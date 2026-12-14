# bopkhanh/zils-z3-z1214a

## Resumen

`zils-z3-z1214a` es un modelo de decisión ("decision model") publicado por el usuario bopkhanh en Hugging Face, construido como un fine-tuning del modelo base `Qwen/Qwen3.8-27B` de la familia Qwen 3.5/3.8. El modelo se presenta como un "d3 decision body" destinado al pool z3 de la subred Zils 127, lo que sugiere un uso especializado dentro de un ecosistema de decisión distribuida o de subred tipo Bittensor, aunque la model card no detalla el mecanismo concreto.

Se distribuye en formato safetensors con código personalizado (`custom_code`), tiene aproximadamente 26.085 millones de parámetros según los metadatos del Hub y ocupa 52,2 GB en el repositorio. Está etiquetado con `pipeline: feature-extraction` y la tarea `decision-model`, lo que indica que su propósito principal no es la generación de texto abierta, sino la producción de representaciones o decisiones para una tarea específica del submódulo Zils.

La relevancia actual es limitada y muy especializada: no hay descargas ni "likes", la model card es mínima (apenas unas líneas) y no se han publicado benchmarks, idiomas soportados ni detalles de entrenamiento. Es un artefacto de nicho para un pipeline concreto, no un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado `qwen3_5`, `custom_code`; presumiblemente transformer derivado de Qwen3.8-27B) |
| Parametros totales | 26.085.330.160 (~26,1 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea / pipeline | feature-extraction; decision-model |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 52,2 GB |
| Libreria | transformers (con custom_code) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de las etiquetas del Hub: `qwen3_5`, `transformers`, `custom_code` y el modelo base `Qwen/Qwen3.8-27B`. Esto sugiere una arquitectura transformer derivada de la familia Qwen 3.5/3.8, con módulos de código personalizado que deben cargarse con `trust_remote_code=True`. No se especifica si emplea atención lineal, decodificación especulativa, Mixture of Experts u otras innovaciones.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO, ni el objetivo exacto del fine-tuning. La model card solo indica que es un "d3 decision body" para el pool z3 de la subred Zils 127, y remite a los ficheros LICENSE y NOTICE para las atribuciones upstream. No se puede confirmar el método de ajuste ni la naturaleza de las "decisiones" que produce el modelo.

## Capacidades

- Producción de representaciones o decisiones para la tarea `decision-model` del pool z3 de Zils (subred 127), según la model card.
- Extracción de características (`feature-extraction`), coherente con el pipeline declarado.
- No se documenta generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Integración en el pool z3 de la subred Zils 127: el modelo está diseñado explícitamente como "decision body" para este pool, por lo que su uso principal sería servir como componente de decisión dentro de ese pipeline concreto.
- Evaluación de modelos de decisión en entornos de subred: puede emplearse como referencia para comparar el comportamiento de distintos "decision bodies" dentro de la misma subred.
- Extracción de características en pipelines de transformers: al declarar `feature-extraction`, podría usarse para obtener embeddings o representaciones internas de entradas dentro de un flujo que requiera el código personalizado del autor.
- Experimentación con fine-tunes de Qwen3.8-27B: sirve como ejemplo de adaptación de un modelo base de ~26B a una tarea especializada, útil para estudiar técnicas de ajuste sobre esa familia.
- Reproducción de artefactos de investigación: al estar bajo Apache-2.0 y con pesos safetensors, permite reproducir el comportamiento del modelo en entornos controlados.
- Base para nuevos fine-tunes en la misma subred: otros participantes del pool z3 podrían partir de este checkpoint para iterar sobre la tarea de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa por el tamaño de pesos (~26,1B parámetros, repo de 52,2 GB), la carga en fp16 requeriría del orden de 52 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito bajaría aproximadamente a 26 GB y 13-15 GB respectivamente, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamaño, encajaría en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo con cuantización agresiva.
- Cabe en consumer GPU: no confirmado; probablemente solo con cuantización de 4 bits en GPUs de 24 GB (RTX 3090/4090) o superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía indicada por la librería declarada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-z3-z1214a | ~26,1B | No disponible | feature-extraction / decision-model | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | ~27B (según nombre) | No disponible | Generación de texto y tareas generales | No disponible en la información | Hugging Face |
| Otros "decision bodies" de Zils | No disponible | No disponible | decision-model | No disponible | No disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría; el modelo es un artefacto de nicho sin benchmarks publicados.

## Limitaciones y advertencias

- La model card es mínima: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión/feature-extraction, el riesgo se traslada a la calidad de las decisiones o representaciones producidas.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones upstream indicadas en LICENSE y NOTICE (modelo base Qwen).
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar código del autor; conviene auditar dicho código antes de usarlo en producción.
- El modelo no tiene descargas ni "likes" y fue creado y actualizado el mismo día (14 de diciembre de 2026), lo que sugiere un artefacto reciente y sin validación comunitaria.
- No se documenta compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, TGI), lo que limita su despliegue en producción.
- El propósito ("decision body" para Zils subnet 127) es específico y no garantiza utilidad fuera de ese ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/bopkhanh/zils-z3-z1214a
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio y ficheros LICENSE/NOTICE: https://huggingface.co/bopkhanh/zils-z3-z1214a/tree/main
