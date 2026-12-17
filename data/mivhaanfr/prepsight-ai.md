# mivhaanfr/PrepSight-AI

## Resumen

PrepSight-AI (también referido como PrepSight-2B en la model card) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario mivhaanfr. Su propósito es la previsión de demanda de ingredientes en restaurantes: estima el consumo neto en kilogramos, el precio del proveedor en INR/kg y el coste total del ingrediente incluyendo desperdicio, a partir de eventos próximos, reservas, capacidad, demanda por día de la semana y cotizaciones recientes.

El adaptador se entrenó con datos sintéticos generados por un simulador que modela 25 restaurantes ficticios de Bengaluru, 10 ingredientes y 274.000 filas diarias entre 2023 y 2025. El entrenamiento LoRA utilizó rango 16 y alpha 32 durante una época, con 1.200 pares de entrenamiento verificados. La relevancia del modelo radica en que demuestra cómo un adaptador de bajo rango sobre un LLM pequeño (2B) puede especializarse en una tarea numérica estructurada con salida JSON restringida, superando ampliamente al modelo base en esa tarea concreta.

El modelo se distribuye como adaptador PEFT (safetensors) y como adaptador GGUF para llama.cpp, y está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (depende del base Qwen3.5-2B; el adaptador LoRA es de rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 para el base; adaptador GGUF (`tuned.gguf`) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

PrepSight-AI no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 16 y alpha 32 montado sobre Qwen/Qwen3.5-2B. El adaptador se exporta en formato PEFT (`adapter_model.safetensors`) y también como `tuned.gguf` para su uso con llama.cpp (versión b13412). El modelo base identificado en los metadatos de entrenamiento es `togethercomputer/Qwen3.5-2B`, y para cargar el adaptador PEFT original debe indicarse explícitamente el base compatible `Qwen/Qwen3.5-2B`.

El entrenamiento se realizó sobre 1.200 pares prompt-completion generados por un simulador de 25 restaurantes ficticios de Bengaluru, 10 ingredientes y 274.000 filas diarias (2023-2025), sin identidades de clientes. El pipeline incluyó deduplicación y verificación con checklist mediante Adaption Adaptive Data; se conservaron los prompts y completions originales porque las mejoras automáticas alteraban las etiquetas numéricas. AutoScientist entrenó el adaptador durante una época. Las métricas reportadas corresponden a la conversión BF16 GGUF, no al adaptador PEFT original.

## Capacidades

- Previsión numérica estructurada de demanda de ingredientes en kilogramos, precio del proveedor en INR/kg y coste total incluyendo desperdicio.
- Generación de salida JSON restringida (constrained JSON decoding), con 800 de 800 predicciones válidas en el conjunto de evaluación.
- Razonamiento sobre entradas contextuales: eventos programados, reservas, capacidad del restaurante, demanda por día de la semana y cotizaciones recientes.
- Predicción multi-horizonte: casos evaluados a 1, 7, 14 y 30 días.
- Especialización sectorial en inteligencia alimentaria y planificación de ingredientes.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito; el servidor de ejemplo se lanza con `--reasoning off`.

## Casos de uso

- Planificación diaria de compras en restaurantes: el modelo recibe reservas, capacidad y demanda histórica por día de la semana y devuelve el consumo neto en kg por ingrediente, permitiendo generar órdenes de compra con un horizonte de 1 a 7 días.
- Estimación de coste de ingredientes con desperdicio: integrando el precio del proveedor en INR/kg y el desperdicio histórico, el modelo calcula el coste total por ingrediente, útil para control de márgenes en cocina.
- Previsión ante eventos programados: cuando hay eventos puntuales (los 62 casos con evento del test puntuaron 20,91% de WAPE en demanda), el modelo ajusta la previsión respecto a la demanda base.
- Planificación semanal y mensual de inventario: con horizontes de 14 y 30 días evaluados, el adaptador sirve para programar pedidos recurrentes a proveedores y detectar picos de consumo.
- Análisis de sensibilidad a precios de proveedor: dado que el WAPE de precio es del 5,70% (mejor que la línea base histórica del 5,82%), el modelo puede usarse para simular escenarios de cotizaciones antes de cerrar compras.
- Integración en dashboards offline: el repositorio de GitHub incluye un dashboard offline y un script `forecast.py` que envía peticiones al servidor local de llama.cpp con esquema JSON del benchmark, lo que permite prototipar un asistente de compras sin conexión a la nube.
- Validación de pipelines de previsión: como benchmark reproducible con 800 casos y métricas WAPE, sirve para comparar métodos de previsión (modelo base, adaptador, línea base histórica) en un dominio concreto.

## Benchmarks y rendimiento

Resultados sobre 800 previsiones retenidas (menor es mejor; WAPE divide el error absoluto total entre los valores reales totales):

| Modelo | Demand WAPE | Price WAPE | Cost WAPE |
|---|---:|---:|---:|
| Qwen3.5-2B base | 2.146,53% | 28,88% | 1.681,97% |
| PrepSight-2B | 15,56% | 5,70% | 17,72% |
| Línea base histórica | 15,52% | 5,82% | 16,54% |

Notas del autor: las 800 predicciones fueron válidas con decodificación JSON restringida y se retuvieron los errores numéricos extremos. La línea base histórica usa los cuatro últimos días de la semana coincidentes, el último precio y el desperdicio reciente. El método histórico tuvo menor error en demanda y coste; PrepSight tuvo ligeramente menor error en precio. Las tres diferencias frente a la línea base tienen intervalos bootstrap del 95% a nivel de restaurante que cruzan cero. En los 62 casos con evento programado, PrepSight obtuvo 20,91% de WAPE en demanda, 4,84% en precio y 23,07% en coste. Los ficheros `comparison.csv` y `contrasts.csv` del repositorio contienen errores por subgrupo y diferencias pareadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un base de 2B en BF16, el peso del modelo ronda los 4-5 GB, más el adaptador LoRA (rango 16, tamaño despreciable).
- GPU recomendadas: no disponibles en la información proporcionada; un base de 2B en BF16 cabe en GPUs consumer con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM en BF16; en cuantizaciones menores de GGUF el requisito baja aún más.
- Opciones de despliegue: llama.cpp (versión b13412 usada por el autor) mediante `llama-server` con `--lora tuned.gguf`; PEFT para cargar el adaptador sobre el base Qwen/Qwen3.5-2B. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrepSight-2B (adaptador LoRA) | Base 2B + LoRA rango 16 | No disponible | Demand WAPE 15,56%; Price 5,70%; Cost 17,72% | No disponible | Hugging Face + GitHub (GGUF) |
| Qwen3.5-2B base | 2B | No disponible | Demand WAPE 2.146,53%; Price 28,88%; Cost 1.681,97% | No disponible | Hugging Face (Qwen y unsloth) |
| Línea base histórica (4 días previos) | No aplica (regla estadística) | No aplica | Demand WAPE 15,52%; Price 5,82%; Cost 16,54% | No aplica | Implementación propia |

No se dispone de comparativas con otros modelos de previsión de demanda publicados en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son sintéticos (25 restaurantes ficticios de Bengaluru, 10 ingredientes, 2023-2025) y no establecen precisión de compras en el mundo real ni efectos causales de eventos; el autor recomienda validar con observaciones locales antes de uso operativo.
- El modelo base sin adaptar produce errores numéricos extremos (WAPE superior al 2.000% en demanda), por lo que el adaptador es imprescindible para la tarea.
- Frente a la línea base histórica, PrepSight no mejora la demanda ni el coste (15,56% vs 15,52% y 17,72% vs 16,54%), y las diferencias no son estadísticamente significativas con intervalos bootstrap del 95% que cruzan cero.
- Solo 62 de los 800 casos de test incluyen un evento programado, por lo que la capacidad de ajuste por eventos está poco validada.
- El adaptador PEFT original apunta a `togethercomputer/Qwen3.5-2B` como base de entrenamiento; para cargarlo con `Qwen/Qwen3.5-2B` hay que indicar el base explícitamente, y las métricas reportadas corresponden a la conversión BF16 GGUF, no al PEFT original.
- Idioma limitado a inglés; el dominio está restringido a ingredientes y precios en INR/kg, lo que reduce su aplicabilidad fuera de ese contexto.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Riesgo de alucinación numérica si se usa sin decodificación JSON restringida; el benchmark se realizó con constrained JSON decoding.
- Repositorio de tamaño 0,0 GB y 0 descargas en el momento de la consulta, lo que indica un proyecto muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mivhaanfr/PrepSight-AI
- Código, dashboard offline y adaptador GGUF en GitHub: https://github.com/vaibhavforeal/PrepSight-AI
- Base GGUF BF16 de Qwen3.5-2B (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Base Qwen3.5-2B (Qwen): https://huggingface.co/Qwen/Qwen3.5-2B
