# Jommarn/Qwen3.5-0.8B-NestedMemory-v5e-wip

## Resumen

Qwen3.5-0.8B-NestedMemory-v5e-wip es un checkpoint experimental de investigación publicado por el usuario Jommarn, construido sobre el modelo base Qwen/Qwen3.5-0.8B. No se trata de un lanzamiento estable, sino de una ejecución intermedia del proyecto NestedMemory, cuyo objetivo es dotar al modelo de una capa de memoria personal a largo plazo escrita y leída dentro de su propia capa de memoria, con tamaño fijo y sin recurrir a RAG (retrieval-augmented generation).

El modelo hereda la arquitectura y el tamaño del base Qwen3.5-0.8B (aproximadamente 0,8 mil millones de parámetros), aunque la model card no detalla la arquitectura interna ni la longitud de contexto. La innovación del proyecto reside en el mecanismo de memoria anidada: en lugar de recuperar fragmentos de una base externa, el modelo almacena y consulta información persistente en una capa dedicada de pesos de tamaño fijo.

Es relevante ahora como artefacto de investigación para quienes exploran alternativas a RAG en memoria de agentes y asistentes personales. Su carácter WIP (work in progress), la ausencia de benchmarks publicados en la información disponible y sus cero descargas lo sitúan como un experimento reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B); capa de memoria anidada de tamaño fijo |
| Parametros totales | Aproximadamente 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (.pt); el archivo `_mem.pt` contiene solo los pesos de la capa de memoria (~50 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y añade una capa de memoria anidada que se escribe y se lee dentro del propio modelo, con tamaño fijo y sin recuperación externa tipo RAG. Según la model card, los archivos terminados en `_mem.pt` contienen únicamente los pesos de la capa de memoria (unos 50 MB); el modelo completo se reconstruye cargando el state dict público `Jommarn/Qwen3.5-0.8B-NestedMemory-v5b/unified_nested_L18_v5b_blank.pt` y actualizándolo con el archivo de memoria mediante `sd.update(...)`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La nomenclatura "L18" sugiere que la capa de memoria se inserta en la capa 18 del transformer, aunque este extremo no se confirma en la model card. Se trata de una ejecución intermedia de investigación, conservada para análisis.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-0.8B.
- Memoria personal a largo plazo integrada en una capa de pesos de tamaño fijo, sin necesidad de base de datos vectorial ni RAG.
- Escritura y lectura de recuerdos dentro de la propia capa de memoria del modelo.
- Capacidades de tool calling, agentes, multilingüismo o modo thinking: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alternativas a RAG: el modelo permite experimentar con memoria persistente embebida en pesos y comparar su comportamiento frente a pipelines de recuperación externa.
- Asistentes personales con memoria acotada: la capa de memoria de tamaño fijo puede almacenar preferencias o hechos del usuario entre sesiones sin infraestructura adicional.
- Reproducción de experimentos: la model card documenta el procedimiento exacto de reconstrucción del state dict, lo que facilita replicar la ejecución v5e a partir del checkpoint v5b.
- Análisis de olvido y capacidad de memoria: al ser un checkpoint intermedio, sirve para estudiar cuánta información retiene una capa de ~50 MB y cómo se degrada con el uso.
- Prototipado de agentes conversacionales de bajo coste: con 0,8 mil millones de parámetros, el modelo puede ejecutarse en hardware modesto para pruebas de concepto de memoria conversacional.
- Estudio de estabilidad en entrenamiento: al tratarse de una ejecución WIP, es útil para analizar curvas de entrenamiento y resultados parciales almacenados en `results/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de evaluación se encuentran en el directorio `results/` del repositorio, pero no se incluyen cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~0,8 mil millones de parámetros en FP16 se puede estimar en torno a 1,6 GB de pesos, y en cuantización de 8 bits alrededor de 0,8 GB, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo base, aunque no se confirma en la información disponible.
- Opciones de despliegue: no disponibles; el formato de pesos es un state dict de PyTorch, por lo que requeriría cargarlo con código propio antes de exportar a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v5e-wip | ~0,8 B | No disponible | Apache 2.0 | Experimental (WIP) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Apache 2.0 | Lanzamiento estable |
| Jommarn/Qwen3.5-0.8B-NestedMemory-v5b | ~0,8 B | No disponible | Apache 2.0 | Checkpoint previo del mismo proyecto |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental WIP: no es un lanzamiento y está pensado para análisis, no para producción.
- Requiere reconstrucción manual del state dict a partir del checkpoint v5b; no es un modelo cargable directamente con `from_pretrained`.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Qwen3.5-0.8B.
- Riesgo de alucinación: no evaluado en la información disponible; la memoria de tamaño fijo puede producir recuperaciones inexactas o contaminadas.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero el estado experimental desaconseja su despliegue en producción.
- Cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5e-wip
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint previo del proyecto: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5b
