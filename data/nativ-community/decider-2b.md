# nativ-community/decider-2b

## Resumen

decider-2b es un modelo de decisión calibrado desarrollado por Mapika y redistribuido por nativ-community en formato compatible con MLX. Se trata de un ajuste fino (fine-tune) de Qwen/Qwen3.5-2B-Base que, en lugar de generar texto libre, devuelve en un único forward pass una distribución de probabilidad sobre las opciones de una pregunta tipada. El modelo resuelve el problema de convertir tareas de clasificación y enrutamiento en decisiones probabilísticas calibradas, evitando la variabilidad y el coste de la generación autoregresiva.

La versión publicada por nativ-community es una conversión técnica: renombra los pesos de `model.language_model.*` a `model.*` para que el checkpoint cargue con el loader estándar de mlx-vlm, manteniendo valores y dtypes en bf16 sin alteraciones. El modelo tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones), se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse en hardware Apple Silicon mediante MLX.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos: un modelo "system-one" que emite decisiones directas y calibradas, útil para enrutamiento, triaje y clasificación en pipelines donde se necesita baja latencia y probabilidades interpretables en lugar de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-2B-Base), con cabeza de decisión sobre opciones tipadas |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), cargable con mlx-vlm |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base y se ajusta para producir una distribución de probabilidad sobre las opciones de cada pregunta tipada en un solo forward pass. La model card original describe tipos de pregunta como `choice` (selección entre criterios definidos) y `noul` (pregunta binaria de sí/no), y el checkpoint incluye un fichero `decider_config.json` que define la configuración de decisión. La conversión de nativ-community solo renombra las claves de los pesos para adaptarlas al loader de mlx-vlm, sin modificar tensores ni dtypes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card citada remite a la ficha original de Mapika para los detalles de entrenamiento, evaluación y limitaciones, pero esos datos no están incluidos en la información proporcionada. La innovación destacable es el propio paradigma de decisión calibrada en un único paso, frente a la generación autoregresiva.

## Capacidades

- Clasificación y decisión tipada: devuelve una distribución de probabilidad sobre opciones predefinidas (`choice`) o respuestas binarias (`noul`).
- Calibración de probabilidades: el modelo está entrenado para que las probabilidades emitidas sean interpretables como confianza.
- Inferencia en un solo forward pass, sin decodificación autoregresiva.
- Procesamiento de entradas estructuradas (por ejemplo, diccionarios con campos como `ticket`).
- Enrutamiento y triaje: asignación de categorías como departamentos o tipos de incidencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseño es de decisión directa ("system-one").
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales: modo de decisión calibrada; no se documentan visión ni audio pese a la etiqueta `mlx-vlm`.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y devuelve la probabilidad de asignación a departamentos (facturación, técnico, ventas), como muestra el ejemplo de la model card, permitiendo umbrales de confianza para escalado humano.
- Detección de intenciones binarias: preguntas del tipo "¿el cliente solicita un reembolso?" se resuelven con una probabilidad calibrada en un solo paso, útil para automatizar flujos de atención al cliente.
- Enrutamiento en pipelines de agentes: decidir qué herramienta o submódulo debe atender una consulta antes de invocar un LLM generativo, reduciendo coste y latencia.
- Moderación y clasificación de contenido: asignar categorías con probabilidades interpretables para priorizar revisiones.
- Etiquetado asistido y curación de datos: generar distribuciones de etiqueta sobre grandes volúmenes de texto en local sobre Apple Silicon.
- Sistemas de decisión con requisitos de auditabilidad: al emitir probabilidades calibradas, facilita registrar la confianza de cada decisión en entornos regulados.
- Prototipado en portátiles Mac: gracias a MLX y a su tamaño de ~1,88 B parámetros, permite experimentar con clasificación calibrada sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en bf16, los pesos ocupan aproximadamente 3,8 GB (tamaño del repo); la inferencia requiere algo más por el estado del modelo y el procesador.
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que el objetivo principal es Apple Silicon (series M1, M2, M3, M4 y superiores con memoria unificada suficiente).
- Cabe en GPU de consumo: sí, en términos de tamaño; en el ecosistema MLX se ejecuta en Mac con al menos ~8 GB de memoria unificada recomendables.
- Opciones de despliegue: mlx-vlm (loader `Decider2`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decider-2b (nativ-community) | ~1,88 B | no disponible | Decisión calibrada sobre opciones tipadas, MLX | Apache 2.0 | Hugging Face |
| Mapika/decider-2b (original) | ~1,88 B | no disponible | Decisión calibrada sobre opciones tipadas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B-Base | ~2 B (base) | no disponible | LLM generativo base | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; el rendimiento en otros idiomas no está documentado.
- Es un modelo de decisión, no un generador de texto libre: no debe esperarse capacidad conversacional ni de redacción.
- Riesgo de alucinación y de calibración deficiente fuera de la distribución de entrenamiento; no se documentan evaluaciones de robustez.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no disponible; entradas largas pueden truncarse o degradar la decisión.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo original y conviene verificar la ficha de Mapika para condiciones adicionales.
- El checkpoint está empaquetado para MLX; su uso fuera de Apple Silicon requiere conversión y no está soportado oficialmente.
- El repositorio tiene pocas descargas y ningún "like", por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/decider-2b
- Modelo original: https://huggingface.co/Mapika/decider-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
